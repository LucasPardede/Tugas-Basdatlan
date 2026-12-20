"""Utilitas bersama skrip benchmark. Dipakai identik oleh Cassandra dan HBase agar adil."""
import argparse, csv, json, platform, random, time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

CATEGORIES_QUERY_ORDER = ["akademik", "keuangan", "kemahasiswaan", "magang", "perpustakaan",
                          "asrama", "beasiswa", "kemahasiswaan_lab", "wisuda", "layanan_it"]


def build_parser(db_name, default_host):
    p = argparse.ArgumentParser(description=f"Benchmark {db_name}")
    p.add_argument("--host", default=default_host)
    p.add_argument("--run-id", type=int, required=True, help="Pengulangan ke-berapa (1, 2, 3)")
    p.add_argument("--dataset", default="dataset/data/ai_corpus_100k.csv")
    p.add_argument("--read-ops", type=int, default=10000, help="Jumlah operasi read by key")
    p.add_argument("--update-ops", type=int, default=10000, help="Jumlah operasi update")
    p.add_argument("--query-ops", type=int, default=50, help="Jumlah query filter+agregasi")
    p.add_argument("--warmup-ops", type=int, default=500, help="Read pemanasan (tidak dicatat)")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out-dir", default=None, help="Default: results/raw/<db>")
    return p


def load_dataset(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def make_workload(rows, args):
    """Urutan kunci/nilai dibangkitkan dari seed + run_id -> IDENTIK untuk kedua database."""
    rng = random.Random(args.seed + args.run_id)
    keys = [r["doc_id"] for r in rows]
    return {
        "warmup_keys": [rng.choice(keys) for _ in range(args.warmup_ops)],
        "read_keys": [rng.choice(keys) for _ in range(args.read_ops)],
        "update_items": [(rng.choice(keys), round(rng.random(), 6), rng.randint(0, 1))
                         for _ in range(args.update_ops)],
        "query_cats": [CATEGORIES_QUERY_ORDER[i % len(CATEGORIES_QUERY_ORDER)]
                       for i in range(args.query_ops)],
    }


def run_timed(fn, items):
    """Jalankan fn(item) satu per satu; kembalikan (total_detik, daftar_latensi_ms)."""
    lat = []
    t0 = time.perf_counter()
    for it in items:
        s = time.perf_counter()
        fn(it)
        lat.append((time.perf_counter() - s) * 1000.0)
    return time.perf_counter() - t0, lat


def op_summary(n_ops, total_s, lat=None):
    d = {"ops": n_ops, "total_s": total_s, "throughput_ops_s": n_ops / total_s if total_s > 0 else 0.0}
    if lat:
        a = np.array(lat)
        d.update({"latency_mean_ms": float(a.mean()), "latency_p95_ms": float(np.percentile(a, 95)),
                  "latency_p99_ms": float(np.percentile(a, 99)), "latency_min_ms": float(a.min()),
                  "latency_max_ms": float(a.max())})
    return d


def banner(title):
    print("\n" + "=" * 72 + f"\n{title}\n" + "=" * 72, flush=True)


def print_op(name, d):
    line = f"[{name:<18}] ops={d['ops']:<7} total={d['total_s']:.3f}s  throughput={d['throughput_ops_s']:.1f} ops/s"
    if "latency_mean_ms" in d:
        line += (f"  mean={d['latency_mean_ms']:.3f}ms p95={d['latency_p95_ms']:.3f}ms "
                 f"p99={d['latency_p99_ms']:.3f}ms")
    print(line, flush=True)


def save_results(db, args, config, operations, extra, latencies):
    out = Path(args.out_dir or f"results/raw/{db}")
    out.mkdir(parents=True, exist_ok=True)
    payload = {"db": db, "run_id": args.run_id,
               "timestamp_utc": datetime.now(timezone.utc).isoformat(),
               "python": platform.python_version(), "config": config,
               "operations": operations, "extra": extra}
    (out / f"run{args.run_id}.json").write_text(json.dumps(payload, indent=2))
    with open(out / f"run{args.run_id}_latencies.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["operation", "latency_ms"])
        for op, vals in latencies.items():
            for v in vals:
                w.writerow([op, f"{v:.5f}"])
    print(f"\n[SAVED] {out}/run{args.run_id}.json  dan  run{args.run_id}_latencies.csv", flush=True)
