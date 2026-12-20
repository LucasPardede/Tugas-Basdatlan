#!/usr/bin/env python3
"""
Benchmark Apache Cassandra - 4 operasi wajib:
  1) insert / bulk load      2) read by key
  3) query filter + agregasi 4) update
Jalankan lewat orkestrator:  python scripts/run_experiment.py --db cassandra --runs 3
Atau manual:  docker compose run --rm bench python cassandra/benchmark_cassandra.py --run-id 1
"""
import argparse, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import os
from benchmark_common import *  # noqa
from cassandra import ConsistencyLevel
from cassandra.cluster import Cluster
from cassandra.concurrent import execute_concurrent_with_args


def connect(host, retries=60):
    for i in range(1, retries + 1):
        try:
            cluster = Cluster([host], port=9042, protocol_version=4, connect_timeout=15)
            return cluster, cluster.connect()
        except Exception as e:  # noqa
            print(f"[WAIT] Cassandra belum siap ({i}/{retries}): {type(e).__name__}", flush=True)
            time.sleep(5)
    sys.exit("Gagal terhubung ke Cassandra")


def run_cql_file(session, path):
    text = "\n".join(l for l in Path(path).read_text().splitlines() if not l.strip().startswith("--"))
    for stmt in [s.strip() for s in text.split(";") if s.strip()]:
        session.execute(stmt)


def wait_index_built(session, name, timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        rows = session.execute("SELECT index_name FROM system.\"IndexInfo\" WHERE table_name = 'bdl'")
        if any(name in r.index_name for r in rows):
            return
        time.sleep(1)
    print("[WARN] Timeout menunggu indeks selesai dibangun", flush=True)


def main():
    p = build_parser("Cassandra", os.environ.get("CASSANDRA_HOST", "localhost"))
    # Diturunkan dari 64 ke 16 untuk menghindari WriteTimeout (code=1100) pada single-node Docker.
    p.add_argument("--concurrency", type=int, default=16, help="Konkurensi bulk load (async)")
    p.add_argument("--query-mode", choices=["client", "native"], default="client",
                   help="client: ambil kolom score lalu hitung di klien (setara HBase); native: COUNT/AVG di server")
    args = p.parse_args()

    banner(f"CASSANDRA  run={args.run_id}  dataset={args.dataset}  query_mode={args.query_mode}")
    rows = load_dataset(args.dataset)
    wl = make_workload(rows, args)
    print(f"[INFO] {len(rows)} record dimuat; seed={args.seed + args.run_id}", flush=True)

    cluster, session = connect(args.host)
    session.default_timeout = 300
    session.default_consistency_level = ConsistencyLevel.ONE

    # ---- setup bersih ----
    session.execute("DROP TABLE IF EXISTS bdl.ai_corpus")
    run_cql_file(session, "cassandra/schema.cql")
    session.set_keyspace("bdl")
    ops, lats, extra = {}, {}, {}

    # ---- 1) INSERT / BULK LOAD ----
    banner("OPERASI 1: INSERT / BULK LOAD")
    ins = session.prepare("INSERT INTO ai_corpus (doc_id, category, label, text, score, created_at, embedding) "
                          "VALUES (?, ?, ?, ?, ?, ?, ?)")
    params = [(r["doc_id"], r["category"], int(r["label"]), r["text"], float(r["score"]),
               int(r["created_at"]), r["embedding"]) for r in rows]
    t0 = time.perf_counter()
    execute_concurrent_with_args(session, ins, params, concurrency=args.concurrency, raise_on_first_error=True)
    total = time.perf_counter() - t0
    ops["insert_bulk"] = op_summary(len(params), total)
    print_op("insert_bulk", ops["insert_bulk"])
    del params

    # ---- indeks sekunder (biaya dicatat terpisah) ----
    banner("PEMBUATAN INDEKS SEKUNDER (category)")
    t0 = time.perf_counter()
    run_cql_file(session, "cassandra/index.cql")
    wait_index_built(session, "ai_corpus_category_idx")
    extra["create_index_s"] = time.perf_counter() - t0
    print(f"[index] create_index_s = {extra['create_index_s']:.3f}", flush=True)

    # ---- 2) READ BY KEY ----
    banner("OPERASI 2: READ BY KEY")
    rd = session.prepare("SELECT * FROM ai_corpus WHERE doc_id = ?")
    for k in wl["warmup_keys"]:
        session.execute(rd, (k,)).one()
    total, lat = run_timed(lambda k: session.execute(rd, (k,)).one(), wl["read_keys"])
    ops["read_by_key"] = op_summary(len(lat), total, lat); lats["read_by_key"] = lat
    print_op("read_by_key", ops["read_by_key"])

    # ---- 3) QUERY FILTER + AGREGASI ----
    banner("OPERASI 3: QUERY FILTER + AGREGASI (category = ?)")
    if args.query_mode == "client":
        q = session.prepare("SELECT score FROM ai_corpus WHERE category = ?")
        def run_q(cat):
            n = s = 0
            for r in session.execute(q, (cat,)):
                n += 1; s += r.score
            return n, (s / n if n else 0.0)
    else:
        q = session.prepare("SELECT COUNT(*) AS n, AVG(score) AS a FROM ai_corpus WHERE category = ?")
        def run_q(cat):
            r = session.execute(q, (cat,)).one(); return r.n, r.a
    first = run_q(wl["query_cats"][0])
    print(f"[check] kategori '{wl['query_cats'][0]}' -> baris={first[0]}, rata2 score={first[1]:.4f}", flush=True)
    total, lat = run_timed(run_q, wl["query_cats"])
    ops["query_filter_agg"] = op_summary(len(lat), total, lat); lats["query_filter_agg"] = lat
    print_op("query_filter_agg", ops["query_filter_agg"])

    # ---- 4) UPDATE ----
    banner("OPERASI 4: UPDATE")
    up = session.prepare("UPDATE ai_corpus SET score = ?, label = ? WHERE doc_id = ?")
    total, lat = run_timed(lambda it: session.execute(up, (it[1], it[2], it[0])), wl["update_items"])
    ops["update"] = op_summary(len(lat), total, lat); lats["update"] = lat
    print_op("update", ops["update"])

    cfg = {"concurrency_bulk": args.concurrency, "query_mode": args.query_mode, "consistency": "ONE",
           "records": len(rows), "read_ops": args.read_ops, "update_ops": args.update_ops,
           "query_ops": args.query_ops, "warmup_ops": args.warmup_ops, "seed": args.seed + args.run_id}
    save_results("cassandra", args, cfg, ops, extra, lats)
    cluster.shutdown()


if __name__ == "__main__":
    main()
