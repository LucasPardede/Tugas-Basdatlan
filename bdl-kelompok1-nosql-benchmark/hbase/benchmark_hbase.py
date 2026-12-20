#!/usr/bin/env python3
"""
Benchmark Apache HBase (via Thrift + happybase) - 4 operasi wajib, beban kerja IDENTIK dengan Cassandra.
Jalankan lewat orkestrator:  python scripts/run_experiment.py --db hbase --runs 3
Atau manual:  docker compose run --rm bench python hbase/benchmark_hbase.py --run-id 1
"""
import os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from benchmark_common import *  # noqa
import happybase

TABLE = "ai_corpus"


def connect(host, retries=60):
    for i in range(1, retries + 1):
        try:
            conn = happybase.Connection(host, port=9090, timeout=600000)  # timeout 10 menit (ms)
            conn.tables()
            return conn
        except Exception as e:  # noqa
            print(f"[WAIT] HBase Thrift belum siap ({i}/{retries}): {type(e).__name__}", flush=True)
            time.sleep(5)
    sys.exit("Gagal terhubung ke HBase Thrift")


def main():
    p = build_parser("HBase", os.environ.get("HBASE_HOST", "localhost"))
    p.add_argument("--batch-size", type=int, default=1000, help="Ukuran batch put saat bulk load")
    args = p.parse_args()

    banner(f"HBASE  run={args.run_id}  dataset={args.dataset}")
    rows = load_dataset(args.dataset)
    wl = make_workload(rows, args)
    print(f"[INFO] {len(rows)} record dimuat; seed={args.seed + args.run_id}", flush=True)

    conn = connect(args.host)
    name = TABLE.encode()
    if name in conn.tables():
        conn.disable_table(TABLE); conn.delete_table(TABLE)
    conn.create_table(TABLE, {"d": dict(max_versions=1)})
    table = conn.table(TABLE)
    ops, lats, extra = {}, {}, {}

    # ---- 1) INSERT / BULK LOAD ----
    banner("OPERASI 1: INSERT / BULK LOAD")
    payload = [(r["doc_id"].encode(), {
        b"d:category": r["category"].encode(), b"d:label": r["label"].encode(),
        b"d:text": r["text"].encode(), b"d:score": r["score"].encode(),
        b"d:created_at": r["created_at"].encode(), b"d:embedding": r["embedding"].encode()}) for r in rows]
    t0 = time.perf_counter()
    with table.batch(batch_size=args.batch_size) as b:
        for k, v in payload:
            b.put(k, v)
    total = time.perf_counter() - t0
    ops["insert_bulk"] = op_summary(len(payload), total)
    print_op("insert_bulk", ops["insert_bulk"])
    del payload

    extra["create_index_s"] = 0.0  # HBase tidak memakai indeks sekunder; filter = scan + filter server-side

    # ---- 2) READ BY KEY ----
    banner("OPERASI 2: READ BY KEY")
    for k in wl["warmup_keys"]:
        table.row(k.encode())
    total, lat = run_timed(lambda k: table.row(k.encode()), wl["read_keys"])
    ops["read_by_key"] = op_summary(len(lat), total, lat); lats["read_by_key"] = lat
    print_op("read_by_key", ops["read_by_key"])

    # ---- 3) QUERY FILTER + AGREGASI ----
    banner("OPERASI 3: QUERY FILTER + AGREGASI (category = ?)  [scan + SingleColumnValueFilter]")
    def run_q(cat):
        flt = f"SingleColumnValueFilter('d','category',=,'binary:{cat}',true,true)"
        n = s = 0
        for _, data in table.scan(columns=[b"d:category", b"d:score"], filter=flt, batch_size=1000):
            n += 1; s += float(data[b"d:score"])
        return n, (s / n if n else 0.0)
    first = run_q(wl["query_cats"][0])
    print(f"[check] kategori '{wl['query_cats'][0]}' -> baris={first[0]}, rata2 score={first[1]:.4f}", flush=True)
    total, lat = run_timed(run_q, wl["query_cats"])
    ops["query_filter_agg"] = op_summary(len(lat), total, lat); lats["query_filter_agg"] = lat
    print_op("query_filter_agg", ops["query_filter_agg"])

    # ---- 4) UPDATE ----
    banner("OPERASI 4: UPDATE")
    total, lat = run_timed(lambda it: table.put(it[0].encode(),
                           {b"d:score": str(it[1]).encode(), b"d:label": str(it[2]).encode()}),
                           wl["update_items"])
    ops["update"] = op_summary(len(lat), total, lat); lats["update"] = lat
    print_op("update", ops["update"])

    cfg = {"batch_size_bulk": args.batch_size, "records": len(rows), "read_ops": args.read_ops,
           "update_ops": args.update_ops, "query_ops": args.query_ops, "warmup_ops": args.warmup_ops,
           "seed": args.seed + args.run_id, "client": "happybase/thrift1"}
    save_results("hbase", args, cfg, ops, extra, lats)
    conn.close()


if __name__ == "__main__":
    main()
