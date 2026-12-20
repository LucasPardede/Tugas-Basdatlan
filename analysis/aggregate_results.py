#!/usr/bin/env python3
"""
Olah data mentah (results/raw/<db>/run*.json, *_docker_stats.csv, storage_run*.json)
menjadi tabel siap pakai: rata-rata dan simpangan baku sampel (ddof=1) dari 3 pengulangan.
Keluaran:
  results/processed/per_run.csv          nilai tiap run (bukti perhitungan)
  results/processed/summary.csv          rata-rata & simpangan baku (dipakai grafik)
  results/processed/summary_tables.md    tabel Markdown (tempel ke laporan)
  results/processed/summary_tables.xlsx  tabel Excel (salin ke Word)
"""
import json, re, sys
from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path("results/raw"); OUT = Path("results/processed")
OPS = ["insert_bulk", "read_by_key", "query_filter_agg", "update"]
OPS_LABEL = {"insert_bulk": "Insert / bulk load", "read_by_key": "Read by key",
             "query_filter_agg": "Query filter + agregasi", "update": "Update"}
UNIT = {"KIB": 1 / 1024, "MIB": 1, "GIB": 1024, "KB": 1000 / 1024 ** 2, "MB": 1000 ** 2 / 1024 ** 2,
        "GB": 1000 ** 3 / 1024 ** 2, "B": 1 / 1024 ** 2}  # semua dikonversi ke MiB


def parse_mem(s):
    m = re.match(r"\s*([\d.]+)\s*([A-Za-z]+)", s.split("/")[0])
    return float(m.group(1)) * UNIT[m.group(2).upper()] if m else np.nan


def collect():
    rows = []
    for db in ["cassandra", "hbase"]:
        for jf in sorted((RAW / db).glob("run*.json")):
            d = json.loads(jf.read_text()); run = d["run_id"]
            for op in OPS:
                o = d["operations"].get(op, {})
                for k, v in o.items():
                    if k in ("ops",):
                        continue
                    rows.append(dict(db=db, run=run, operation=op, metric=k, value=v))
            rows.append(dict(db=db, run=run, operation="index", metric="create_index_s",
                             value=d["extra"].get("create_index_s", 0.0)))
            sf = RAW / db / f"storage_run{run}.json"
            if sf.exists():
                for k, v in json.loads(sf.read_text()).items():
                    rows.append(dict(db=db, run=run, operation="storage", metric=k.replace("_kb", "_mb"), value=v / 1024))
            st = RAW / db / f"run{run}_docker_stats.csv"
            if st.exists():
                df = pd.read_csv(st)
                if len(df):
                    mem = df["mem_usage"].map(parse_mem)
                    cpu = df["cpu_percent"].str.rstrip("%").astype(float)
                    rows += [dict(db=db, run=run, operation="memory", metric="mem_peak_mib", value=mem.max()),
                             dict(db=db, run=run, operation="memory", metric="mem_mean_mib", value=mem.mean()),
                             dict(db=db, run=run, operation="memory", metric="cpu_mean_percent", value=cpu.mean())]
    return pd.DataFrame(rows)


def main():
    if not any(RAW.glob("*/run*.json")):
        sys.exit("Belum ada data mentah di results/raw/. Jalankan eksperimen dulu.")
    OUT.mkdir(parents=True, exist_ok=True)
    per = collect()
    if per.empty:
        sys.exit("Data mentah kosong.")
    per.to_csv(OUT / "per_run.csv", index=False)
    g = per.groupby(["db", "operation", "metric"])["value"]
    summ = pd.DataFrame({"n_runs": g.count(), "mean": g.mean(), "std": g.std(ddof=1)}).reset_index()
    summ["std"] = summ["std"].fillna(0.0)
    summ.to_csv(OUT / "summary.csv", index=False)

    def cell(db, op, metric, nd=2):
        r = summ[(summ.db == db) & (summ.operation == op) & (summ.metric == metric)]
        return "-" if r.empty else f"{r.iloc[0]['mean']:.{nd}f} ± {r.iloc[0]['std']:.{nd}f}"

    tables = {}
    tables["Throughput (operasi/detik)"] = pd.DataFrame(
        [[OPS_LABEL[o], cell("cassandra", o, "throughput_ops_s", 1), cell("hbase", o, "throughput_ops_s", 1)] for o in OPS],
        columns=["Operasi", "Cassandra", "HBase"])
    for key, title in [("latency_mean_ms", "Latensi rata-rata (ms)"), ("latency_p95_ms", "Latensi p95 (ms)"),
                       ("latency_p99_ms", "Latensi p99 (ms)")]:
        tables[title] = pd.DataFrame(
            [[OPS_LABEL[o], cell("cassandra", o, key, 3), cell("hbase", o, key, 3)] for o in OPS[1:]],
            columns=["Operasi", "Cassandra", "HBase"])
    tables["Waktu bulk load, indeks, penyimpanan, memori"] = pd.DataFrame([
        ["Waktu insert massal 100.000 record (detik)", cell("cassandra", "insert_bulk", "total_s", 2), cell("hbase", "insert_bulk", "total_s", 2)],
        ["Waktu pembuatan indeks sekunder (detik)", cell("cassandra", "index", "create_index_s", 2), cell("hbase", "index", "create_index_s", 2)],
        ["Ukuran penyimpanan setelah flush (MB)", cell("cassandra", "storage", "flushed_mb", 1), cell("hbase", "storage", "flushed_mb", 1)],
        ["Ukuran penyimpanan setelah compaction (MB)", cell("cassandra", "storage", "compacted_mb", 1), cell("hbase", "storage", "compacted_mb", 1)],
        ["Memori puncak kontainer (MiB)", cell("cassandra", "memory", "mem_peak_mib", 1), cell("hbase", "memory", "mem_peak_mib", 1)],
        ["Memori rata-rata kontainer (MiB)", cell("cassandra", "memory", "mem_mean_mib", 1), cell("hbase", "memory", "mem_mean_mib", 1)],
        ["CPU rata-rata kontainer (%)", cell("cassandra", "memory", "cpu_mean_percent", 1), cell("hbase", "memory", "cpu_mean_percent", 1)],
    ], columns=["Metrik", "Cassandra", "HBase"])

    md = ["# Ringkasan hasil (rata-rata ± simpangan baku sampel, n = jumlah run)\n"]
    for t, df in tables.items():
        md.append(f"## {t}\n\n{df.to_markdown(index=False)}\n")
    n = summ["n_runs"].min()
    md.append(f"_n terkecil per metrik = {n}. Simpangan baku sampel (ddof=1). Format: rata-rata ± simpangan baku._\n")
    (OUT / "summary_tables.md").write_text("\n".join(md), encoding="utf-8")
    with pd.ExcelWriter(OUT / "summary_tables.xlsx") as xw:
        for i, (t, df) in enumerate(tables.items(), 1):
            df.to_excel(xw, sheet_name=f"T{i}", index=False)
        per.to_excel(xw, sheet_name="per_run", index=False)
        summ.to_excel(xw, sheet_name="summary", index=False)
    print("\n".join(md))
    print(f"[OK] tersimpan di {OUT}/ (per_run.csv, summary.csv, summary_tables.md, summary_tables.xlsx)")


if __name__ == "__main__":
    main()
