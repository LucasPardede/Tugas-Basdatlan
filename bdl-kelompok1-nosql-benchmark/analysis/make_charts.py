#!/usr/bin/env python3
"""
Grafik perbandingan performa 300 DPI dari results/processed/summary.csv.
  python analysis/make_charts.py --lang id    # laporan (Bahasa Indonesia)
  python analysis/make_charts.py --lang en    # paper JICSA (Bahasa Inggris)
Keluaran: results/figures/gr_*.png
"""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

COL = {"cassandra": "#1f77b4", "hbase": "#ff7f0e"}   # aman untuk buta warna ringan
NAME = {"cassandra": "Apache Cassandra", "hbase": "Apache HBase"}
OPS = ["insert_bulk", "read_by_key", "query_filter_agg", "update"]
L = {
 "id": {"ops": ["Insert/bulk load", "Read by key", "Query filter+agregasi", "Update"],
        "thr": "Throughput (operasi/detik)", "thr_t": "Perbandingan Throughput",
        "lat": "Latensi (ms)", "lat_t": "Perbandingan Latensi", "mean": "Rata-rata", "n": "n = 3 pengulangan, batang galat = simpangan baku",
        "bulk": "Waktu insert massal (detik)", "bulk_t": "Waktu Bulk Load 100.000 Record",
        "stor": "Ukuran penyimpanan (MB)", "stor_t": "Ukuran Penyimpanan setelah Flush",
        "mem": "Memori kontainer (MiB)", "mem_t": "Penggunaan Memori Kontainer", "peak": "Puncak", "avg": "Rata-rata"},
 "en": {"ops": ["Insert/bulk load", "Read by key", "Filter+aggregation query", "Update"],
        "thr": "Throughput (operations/second)", "thr_t": "Throughput Comparison",
        "lat": "Latency (ms)", "lat_t": "Latency Comparison", "mean": "Mean", "n": "n = 3 runs, error bars = standard deviation",
        "bulk": "Bulk load time (seconds)", "bulk_t": "Bulk Load Time for 100,000 Records",
        "stor": "Storage size (MB)", "stor_t": "On-disk Size after Flush",
        "mem": "Container memory (MiB)", "mem_t": "Container Memory Usage", "peak": "Peak", "avg": "Mean"},
}


def get(df, db, op, metric):
    r = df[(df.db == db) & (df.operation == op) & (df.metric == metric)]
    return (np.nan, 0.0) if r.empty else (r.iloc[0]["mean"], r.iloc[0]["std"])


def grouped(ax, groups, series, ylabel, title, lg, logy=False):
    x = np.arange(len(groups)); w = 0.8 / len(series)
    for i, (label, db, vals) in enumerate(series):
        m = [v[0] for v in vals]; s = [v[1] for v in vals]
        ax.bar(x + (i - (len(series) - 1) / 2) * w, m, w, yerr=s, capsize=3, label=label, color=COL.get(db))
    ax.set_xticks(x); ax.set_xticklabels(groups, fontsize=8); ax.set_ylabel(ylabel); ax.set_title(title, fontsize=11)
    if logy: ax.set_yscale("log")
    ax.grid(axis="y", alpha=.3); ax.legend(fontsize=8)


def save(fig, name, out, note):
    fig.text(0.5, 0.005, note, ha="center", fontsize=7, color="gray")
    fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(out / name, dpi=300); plt.close(fig)
    print("[OK]", out / name)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lang", choices=["id", "en"], default="id")
    ap.add_argument("--summary", default="results/processed/summary.csv"); ap.add_argument("--out", default="results/figures")
    a = ap.parse_args(); t = L[a.lang]; out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(a.summary); dbs = ["cassandra", "hbase"]
    sfx = "" if a.lang == "id" else "_en"

    fig, ax = plt.subplots(figsize=(7, 4))
    grouped(ax, t["ops"], [(NAME[d], d, [get(df, d, o, "throughput_ops_s") for o in OPS]) for d in dbs], t["thr"], t["thr_t"], t, logy=True)
    save(fig, f"gr_throughput{sfx}.png", out, t["n"])

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), sharey=False)
    for ax, (key, nm) in zip(axes, [("latency_mean_ms", t["mean"]), ("latency_p95_ms", "p95"), ("latency_p99_ms", "p99")]):
        grouped(ax, t["ops"][1:], [(NAME[d], d, [get(df, d, o, key) for o in OPS[1:]]) for d in dbs], t["lat"], f"{t['lat_t']} - {nm}", t, logy=True)
        ax.tick_params(axis="x", labelrotation=20)
    save(fig, f"gr_latency{sfx}.png", out, t["n"])

    fig, ax = plt.subplots(figsize=(4.5, 3.8))
    grouped(ax, [""], [(NAME[d], d, [get(df, d, "insert_bulk", "total_s")]) for d in dbs], t["bulk"], t["bulk_t"], t)
    save(fig, f"gr_bulkload{sfx}.png", out, t["n"])

    fig, ax = plt.subplots(figsize=(4.5, 3.8))
    grouped(ax, [""], [(NAME[d], d, [get(df, d, "storage", "flushed_mb")]) for d in dbs], t["stor"], t["stor_t"], t)
    save(fig, f"gr_storage{sfx}.png", out, t["n"])

    fig, ax = plt.subplots(figsize=(5.5, 3.8))
    grouped(ax, [t["peak"], t["avg"]], [(NAME[d], d, [get(df, d, "memory", "mem_peak_mib"), get(df, d, "memory", "mem_mean_mib")]) for d in dbs], t["mem"], t["mem_t"], t)
    save(fig, f"gr_memory{sfx}.png", out, t["n"])


if __name__ == "__main__":
    main()
