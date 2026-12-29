import csv, statistics

for db in ("cassandra", "hbase"):
    medians = []
    for run in (1, 2, 3):
        with open(f"results/raw/{db}/run{run}_latencies.csv") as f:
            values = [float(r["latency_ms"]) for r in csv.DictReader(f)
                      if r["operation"] == "query_filter_agg"]
        medians.append(statistics.median(values))
    print(db, f"{statistics.mean(medians):.1f} ± {statistics.stdev(medians):.1f}")