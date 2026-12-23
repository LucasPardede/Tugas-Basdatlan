# Baseline Audit Repo — BDL Kelompok 1 (Cassandra vs HBase)

Tanggal audit: **23 Desember 2026**  
Branch saat ini (lokal): `angga/hbase` (`ea006a7`, 4 commit di belakang `origin/angga/hbase` `a2f9b6e`)  
Jalur dipilih: **JALUR B** (tanpa eksperimen ulang; angka tetap dari `results/raw/` yang ada)

## 1. Status Branch Git (semua branch remote)

| Branch | Commit HEAD | Jumlah Commit Sendiri | Penulis | Catatan |
|---|---|---|---|---|
| `origin/main` | `134f158` | 4 | LucasPardede | Memuat inisialisasi template, hasil 3 run + grafik, screenshot CMD dirender, `BDL_Kelompok1_Laporan.docx` awal |
| `origin/lucas/cassandra` | `134f158` | 0 (sama dengan `main`) | LucasPardede | — |
| `origin/josef/dataset-viz` | `134f158` | 0 (sama dengan `main`) | — | Belum ada commit dari Josef |
| `origin/angga/hbase` | `a2f9b6e` | 8 (8 ahead, 2 behind `main`) | Angga B. P. Sianipar | Memuat batas heap Thrift 512m, H01–H13, raw HBase, `median_latency.py`, README nyata |
| `origin/feat/hbase` | `2572713` | 0 (usang) | — | Ancestor bersama |

## 2. Verifikasi SHA-256 `results/raw/hbase/` (`origin/main` vs `origin/angga/hbase`)

- Total berkas dibandingkan: **17**
- Identik byte-per-byte: **17 / 17** (`diff=0`, `only_one=0`)

## 3. Verifikasi Temuan T1–T6

| Kode | Status | Temuan Terverifikasi |
|---|---|---|
| **T1** | COCOK | `results/raw/cassandra/run1-3.json` (selesai ±15.21 WIB) seluruhnya mencatat **`concurrency_bulk=64`**. Default `cassandra/benchmark_cassandra.py` baru diturunkan ke `16` pada commit `134f158` (±18.42 WIB). Laporan & paper **wajib** menulis `64` untuk data final. |
| **T2** | COCOK | `describe 'ai_corpus'` pada HBase menunjukkan CF `d` memakai `COMPRESSION=>'NONE'`, `BLOOMFILTER=>'NONE'`, `BLOCKCACHE=>'false'` (default Thrift), sedangkan Cassandra memakai `LZ4Compressor`. |
| **T3** | COCOK | `environment.txt` kedua DB: `Windows-11-10.0.26300`, `Docker 29.10.2`, `Compose v5.8.1`, `NCPU=8`, **`MemTotal=3722670080` (±3,47 GiB)** < batas kontainer DB (4 GiB) + klien (2 GiB). |
| **T4** | COCOK | `query_filter_agg` (`n=50` per run) pada Cassandra memiliki **1 outlier ekstrem per run**: Run 1 indeks #26 (`141.625,76 ms`), Run 2 indeks #24 (`101.503,11 ms`), Run 3 indeks #24 (`106.452,47 ms`). Median Cassandra justru **273,72–328,16 ms** (lebih cepat dari median HBase **428,11–429,20 ms**). |
| **T5** | DIPERBARUI | Kontribusi **Angga nyata di git** (8 commit di `origin/angga/hbase`). **Lucas**: 4 commit di `origin/main`. **Josef**: belum ada commit sendiri. |
| **T6** | COCOK | Total heap HBase ≈ 2,5 GB (`HBASE_HEAPSIZE=2G` + Thrift `512m` di commit `a8b2485`) vs Cassandra `MAX_HEAP_SIZE=2G`. Asimetri dimasukkan sebagai ancaman validitas. |

## 4. Berkas Sensitif & Besar

- `.env` ter-commit di `origin/main`: **TIDAK** (aman).
- `dataset/data/*.csv` ter-commit di `origin/main`: **TIDAK** (aman).
- Total berkas ter-track di `origin/main`: **111**.

## 5. Audit Asal-Usul Gambar (`screenshots/`)

| Folder / Berkas | Asal-Usul | Keputusan |
|---|---|---|
| `screenshots/cassandra/C01..C13` (di `main`) | **Dirender** dari teks keluaran CMD asli (`#0C0C0C` / `#1F1F1F`) | Pakai dengan keterangan eksplisit *"Cuplikan keluaran terminal (dirender dari log teks asli: `<path>`)"* + pengungkapan di Bab IV & AI |
| `screenshots/hbase/H01..H06` (di `main`) | **Dirender** dari teks keluaran CMD asli | **Usang** — ganti dengan `H01..H13` dari `origin/angga/hbase` saat merge |
| `screenshots/hbase/H01..H13` (di `origin/angga/hbase`) | Tampak **tangkapan layar nyata** milik Angga (13 PNG) | Pakai versi Angga setelah integrasi branch `[CEK: konfirmasi manual visual semua H01–H13]` |
| `screenshots/shared/S01_aggregate_results.png` (di `main`) | **Dirender** dari `results/processed/summary_tables.md` | Pakai dengan keterangan eksplisit *"dirender dari `results/processed/summary_tables.md`"* |
