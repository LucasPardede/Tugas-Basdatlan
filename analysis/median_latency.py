import csv
import statistics
from pathlib import Path

ROOT = Path("results/raw")
TARGET_OP = "query_filter_agg"

for db in ("cassandra", "hbase"):
    medians = []
    all_values = []
    print(f"=== {db.upper()} ({TARGET_OP}) ===")
    for r in (1, 2, 3):
        csv_path = ROOT / db / f"run{r}_latencies.csv"
        if not csv_path.exists():
            print(f"  run{r}: file tidak ditemukan ({csv_path})")
            continue
        with csv_path.open(encoding="utf-8") as f:
            values = [
                float(row["latency_ms"])
                for row in csv.DictReader(f)
                if row["operation"] == TARGET_OP
            ]
        med = statistics.median(values)
        medians.append(med)
        all_values.extend(values)
        print(f"  run{r}: median={med:.1f} ms | max={max(values):.1f} ms | n={len(values)}")
    if all_values:
        print(
            f"  --> Gabungan (n={len(all_values)}): median={statistics.median(all_values):.1f} ms "
            f"| rata-rata median={statistics.mean(medians):.1f} ms\n"
        )
