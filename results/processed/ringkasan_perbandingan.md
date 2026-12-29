# Ringkasan Perbandingan Statistik (JALUR B — Data Run Final 20 Des 2026)

Seluruh angka dihitung langsung dari berkas mentah `results/raw/cassandra/` dan `results/raw/hbase/` (`n = 3` pengulangan; `seed = 43, 44, 45`). Tidak ada data yang dimodifikasi atau dihapus.

## 1. Statistik `query_filter_agg` per Run (`n = 50` query per run)

| DB | Run | n | Min (ms) | p25 (ms) | **Median (ms)** | p75 (ms) | IQR (ms) | p95 (ms) | p99 (ms)* | Max / Outlier (ms) | Indeks Outlier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cassandra | 1 | 50 | 216,96 | 265,82 | **312,96** | 506,17 | 240,35 | 2.316,88 | 73.514,86 | 141.625,76 | #26 |
| Cassandra | 2 | 50 | 198,71 | 233,50 | **273,72** | 430,70 | 197,20 | 1.808,84 | 52.819,42 | 101.503,11 | #24 |
| Cassandra | 3 | 50 | 214,49 | 263,06 | **328,16** | 527,33 | 264,27 | 1.633,41 | 55.325,61 | 106.452,47 | #24 |
| HBase | 1 | 50 | 331,00 | 382,19 | **429,20** | 767,33 | 385,14 | 1.880,87 | 3.229,41 | 3.572,39 | #0 |
| HBase | 2 | 50 | 347,64 | 378,59 | **428,11** | 521,28 | 142,68 | 1.410,84 | 1.656,04 | 1.837,34 | #1 |
| HBase | 3 | 50 | 345,80 | 388,01 | **428,34** | 515,62 | 127,61 | 958,85 | 1.094,96 | 1.153,00 | #4 |

*\*Catatan penting: p95 dan p99 untuk `query_filter_agg` dihitung dari **n = 50** query per run (sampel kecil), sehingga satu nilai ekstrem mendominasi p99. Median dan IQR lebih representatif untuk latensi tipikal.*

## 2. Ringkasan Lintas Run (`n = 3` run, rata-rata ± simpangan baku sampel `ddof=1`)

| Metrik | Cassandra | HBase | Catatan Metodologis |
|---|---:|---:|---|
| Insert / bulk load (ops/s) | 555,4 ± 105,5 | 4.556,7 ± 1.380,9 | Tidak setara: async single-row INSERT (`concurrency=64`) vs batch Put 1.000 via Thrift |
| Waktu bulk load 100k (detik) | 184,23 ± 33,17 | 23,42 ± 7,39 | — |
| Waktu buat indeks sekunder (detik) | 21,82 ± 3,88 | N/A (tidak ada indeks) | Sebelumnya ditulis `0,00` di `summary_tables.md`; direvisi ke `N/A` di `origin/angga/hbase` |
| Read by key (ops/s) | 278,3 ± 30,9 | 298,8 ± 43,4 | Klien Python berutas tunggal |
| Read by key — mean / p95 / p99 (ms) | 3,341 / 5,765 / 10,551 | 3,335 / 5,555 / 13,291 | n = 10.000/run |
| Query filter+agg (ops/s) | 0,4 ± 0,1 | 1,7 ± 0,3 | Terpengaruh 1 outlier ekstrem per run pada Cassandra |
| Query filter+agg — **median gabungan** (ms) | **273,72–328,16** | **428,11–429,20** | Cassandra lebih cepat secara tipikal, tetapi tidak stabil di ekor |
| Query filter+agg — mean / p95 / p99 (ms) | 2.851,534 / 1.919,709 / 60.553,297 | 596,869 / 1.416,854 / 1.993,469 | n = 50/run (p99 rentan outlier) |
| Update (ops/s) | 346,3 ± 171,5 | 336,3 ± 26,9 | n = 10.000/run |
| Update — mean / p95 / p99 (ms) | 3,716 / 7,907 / 21,732 | 2,981 / 4,406 / 7,711 | — |
| Penyimpanan setelah flush (MB) | 47,3 ± 0,0 | 94,8 ± 0,0 | Asimetri konfigurasi: LZ4Compressor vs `COMPRESSION=>'NONE'` |
| Memori puncak kontainer (MiB) | 2.514,6 ± 45,7 | 1.340,4 ± 172,9 | Total heap terkonfigurasi: Cassandra 2G vs HBase ±2,5G |
| Memori rata-rata kontainer (MiB) | 2.441,4 ± 54,1 | 1.066,0 ± 42,4 | — |
| CPU rata-rata kontainer (%) | 93,9 ± 5,4 | 135,0 ± 4,2 | Batas kontainer 200% (2 CPU) |
