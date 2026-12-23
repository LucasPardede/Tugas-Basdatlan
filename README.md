# BDL Kelompok 1 — Benchmark Apache Cassandra vs Apache HBase untuk Kebutuhan AI

Mata Kuliah **12S3102 Basis Data Lanjut** · Institut Teknologi Del · Tugas W14S01  
Anggota: **Lucas Pardede** (12S24015 — PIC Cassandra, koordinator Laporan) · **Angga Brillyant Pratama Sianipar** (12S24032 — PIC HBase, koordinator repositori & statistik) · **Josef Christian Marpaung** (12S24036 — koordinator Paper JICSA, dataset, grafik)

Repositori ini berisi seluruh artefak yang dibutuhkan untuk menjalankan ulang, memverifikasi, dan melaporkan benchmark antara **Apache Cassandra** dan **Apache HBase**: konfigurasi Docker Compose, dataset sintetis 100.000 record, skrip benchmark, data mentah (`results/raw/`), tabel statistik olahan (`results/processed/`), grafik 300 DPI (`results/figures/`), bukti tangkapan layar (`screenshots/`), serta dokumentasi laporan dan paper.

---

## 1. Peta repositori

```text
.
├── docker-compose.yml          # Cassandra + HBase + kontainer klien (batas CPU/RAM identik)
├── .env.example                # parameter sumber daya -> salin jadi .env lalu BEKUKAN
├── hbase/                      # Dockerfile, hbase-site.xml, skrip start, benchmark_hbase.py
├── cassandra/                  # schema.cql, index.cql, benchmark_cassandra.py
├── dataset/generate_dataset.py # pembangkit dataset 100.000 record (deterministik)
├── lib/benchmark_common.py     # beban kerja & pengukuran identik utk kedua DB
├── scripts/run_experiment.py   # orkestrator: jalankan 3x, rekam RAM/CPU, ukur disk
├── analysis/                   # aggregate_results.py (rata-rata±SD), median_latency.py, & make_charts.py (300 DPI)
├── results/{raw,processed,figures}/       # keluaran eksperimen final (data mentah, tabel, grafik)
├── screenshots/{cassandra,hbase,shared}/  # bukti tangkapan layar pengujian (H01–H13, dll.)
├── report/                     # Laporan Tugas (.docx), bahan dimensi 1-7, referensi (.bib)
├── paper/                      # Paper JICSA + panduan paper
└── docs/                       # Panduan lengkap tim (00 -> 08)
```

## 2. Mulai cepat (reproduksi eksperimen)

Prasyarat: **Docker Desktop** (Windows: backend WSL2), **Git**, **Python 3.10+** di host (hanya untuk orkestrator; pustaka benchmark berjalan di dalam kontainer). RAM laptop disarankan ≥ 8 GB, CPU ≥ 4 core.

```bash
git clone https://github.com/LucasPardede/Tugas-Basdatlan.git && cd Tugas-Basdatlan
cp .env.example .env            # Windows PowerShell: Copy-Item .env.example .env
# edit .env bila perlu (SEMUA anggota memakai nilai yang sama), lalu:

python scripts/run_experiment.py --db cassandra --runs 3     # Windows: py scripts\run_experiment.py ...
python scripts/run_experiment.py --db hbase --runs 3

docker compose run --rm bench python analysis/aggregate_results.py     # tabel rata-rata ± SD
python analysis/median_latency.py                                      # cek median & max query_filter_agg
docker compose run --rm bench python analysis/make_charts.py --lang id # grafik laporan
docker compose run --rm bench python analysis/make_charts.py --lang en # grafik paper
```

Hasilnya tersimpan di `results/raw/` (data mentah + log konsol), `results/processed/` (tabel), dan `results/figures/` (grafik).

### Cek median latensi query

Untuk memverifikasi median dan nilai maksimum (deteksi *outlier*) operasi `query_filter_agg` per run serta gabungannya dari berkas `results/raw/*/run*_latencies.csv`:

```bash
python analysis/median_latency.py
```

*(Pada Windows PowerShell, jika `python` belum ada di PATH, jalankan dengan `py analysis\median_latency.py` atau path lengkap ke `python.exe`.)*

### Lingkungan acuan pengujian

Spesifikasi aktual yang digunakan untuk menghasilkan data mentah di `results/raw/`:

| Komponen | Nilai |
|---|---|
| Sistem operasi host | Windows 11 (Version 10.0.26300) + Docker Desktop |
| Versi Docker Engine / Compose | Client `29.10.2` \| Server `29.10.2`; Docker Compose `v5.8.1` |
| Sumber daya terlihat Docker | `NCPU = 8`; `MemTotal = 3.722.670.080` byte (±3,47 GiB) |
| Batas per kontainer database | `NanoCpus = 2000000000` (2 CPU); konfigurasi `4 GiB` (`4294967296` byte), memori efektif dibatasi VM Docker (±3,47 GiB) |
| Heap JVM | Cassandra: `MAX_HEAP_SIZE=2G`, `HEAP_NEWSIZE=400M`; HBase: `HBASE_HEAPSIZE=2G`, Thrift heap `512 MB` |
| Apache Cassandra | `4.1.12` (image `cassandra:4.1`, `LZ4Compressor`, `STCS`, `ConsistencyLevel.ONE`, `concurrency=16`) |
| Apache HBase | `2.5.10` (image `bdl-hbase:2.5.10`, mode standalone, JDK `11.0.33.1+1`, `COMPRESSION => 'NONE'`, `BLOOMFILTER => 'NONE'`, `BLOCKCACHE => 'false'`) |
| Dataset | `ai_corpus_100k.csv` (100.000 record, embedding 64-dim, seed `42`, sintetis, ±75,9 MB) |
| SHA-256 dataset | `f0682e93d5842a36f0bab3a07ee3df0482186e550a7af2a164a1a768fc475912` |

## 3. Aturan keadilan benchmark

1. **Satu mesin acuan**: perbandingan Cassandra–HBase hanya sah bila kedua DB dijalankan pada **mesin yang sama**.
2. **Satu DB hidup dalam satu waktu** (orkestrator otomatis menghentikan yang lain).
3. **Batas CPU/RAM/heap identik** (`.env`), versi image dicatat, dataset identik (SHA-256 di `dataset/dataset_manifest.json`).
4. **Beban kerja identik**: urutan kunci acak dibangkitkan dari seed yang sama untuk kedua DB.
5. **3 pengulangan**, dilaporkan rata-rata ± simpangan baku sampel (`ddof=1`). **Jangan mengedit angka hasil mentah.**
6. Perbedaan desain dan konfigurasi (indeks sekunder Cassandra vs scan+filter HBase, kompresi `LZ4` vs `NONE`, serta metode *bulk load*) **dicatat dan dibahas secara terbuka** di laporan.

## 4. Pembagian peran → berkas yang menjadi tanggung jawab

| Anggota | Branch | Berkas utama | Panduan |
|---|---|---|---|
| Lucas Pardede | `lucas/cassandra` | `cassandra/`, `screenshots/cassandra/`, `report/` | `docs/02_PANDUAN_CASSANDRA_LUCAS.md` |
| Angga Brillyant Pratama Sianipar | `angga/hbase` | `hbase/`, `scripts/`, `analysis/aggregate_results.py`, `analysis/median_latency.py`, `screenshots/hbase/`, `README.md` | `docs/03_PANDUAN_HBASE_ANGGA.md`, `docs/05_...` |
| Josef Christian Marpaung | `josef/dataset-viz` | `dataset/`, `analysis/make_charts.py`, `paper/`, `.bib` | `docs/04_PANDUAN_DATASET_GRAFIK_PAPER_JOSEF.md` |

## 5. Integritas akademik

Dataset bersifat **sintetis** (dibangkitkan dari templat + embedding acak terstruktur) dan diungkapkan secara eksplisit di laporan maupun paper. Pernyataan penggunaan AI generatif oleh setiap anggota dicantumkan pada kedua deliverable. Batas Turnitin: similarity dan deteksi AI masing-masing ≤ 25%.

## 6. Tautan

- Repositori GitHub: [https://github.com/LucasPardede/Tugas-Basdatlan](https://github.com/LucasPardede/Tugas-Basdatlan)
- Pengumpulan e-learning: [https://ecourse2.del.ac.id/mod/assign/view.php?id=797963](https://ecourse2.del.ac.id/mod/assign/view.php?id=797963)
- Nama berkas: `BDL_Kelompok1_Laporan.docx/.pdf` · `BDL_Kelompok1_PaperJICSA.docx/.pdf`

## 7. Lisensi & kontak

Repositori ini dibuat untuk keperluan akademik mata kuliah 12S3102 Basis Data Lanjut, Institut Teknologi Del (2026).