# Benchmark Basis Data NoSQL untuk Kebutuhan AI: Apache Cassandra vs Apache HBase

**Mata Kuliah:** 12S3102 Basis Data Lanjut — Institut Teknologi Del (FITE, Prodi Sistem Informasi)  
**Dosen Pengampu:** Humasak Tommy Argo Simanjuntak, ST, M.ISD  
**Kelompok 1:**
- **Lucas Pardede** (`12S24015`) — PIC Apache Cassandra & Koordinator Laporan
- **Angga Brillyant Pratama Sianipar** (`12S24032`) — PIC Apache HBase & Koordinator Statistik/Repositori
- **Josef Christian Marpaung** (`12S24036`) — Koordinator Paper JICSA & Analisis Kebutuhan AI

---

## 1. Berkas Final Pengumpulan (`deliverables/`)

| Deliverable | Berkas | Format Sitasi |
| :--- | :--- | :--- |
| **Laporan Tugas** | [`deliverables/BDL_Kelompok1_Laporan.pdf`](deliverables/BDL_Kelompok1_Laporan.pdf) · [`.docx`](deliverables/BDL_Kelompok1_Laporan.docx) | **IEEE** (28 referensi) |
| **Paper JICSA** | [`deliverables/BDL_Kelompok1_PaperJICSA.pdf`](deliverables/BDL_Kelompok1_PaperJICSA.pdf) · [`.docx`](deliverables/BDL_Kelompok1_PaperJICSA.docx) | **APA 7** |
| **Daftar Referensi** | [`deliverables/referensi_tim.bib`](deliverables/referensi_tim.bib) | BibTeX (terverifikasi Crossref API) |

---

## 2. Struktur Repositori

```text
Tugas-Basdatlan/
├── deliverables/          # Berkas final pengumpulan (Laporan, Paper JICSA, .bib)
├── cassandra/             # Skema CQL, indeks sekunder, dan skrip benchmark Cassandra
├── hbase/                 # Dockerfile, konfigurasi HBase, dan skrip benchmark HBase
├── docker/                # Dockerfile kontainer klien benchmark (Python 3.11)
├── lib/                   # Modul beban kerja dan pengukuran latensi bersama
├── dataset/               # Generator dataset sintetis 100k record & manifest SHA-256
├── scripts/               # Orkestrator eksperimen (run_experiment.py)
├── analysis/              # Agregasi statistik (aggregate_results.py) & grafik 300 DPI (make_charts.py)
├── results/
│   ├── raw/               # Data mentah 3 run (JSON, log konsol, CSV latensi & docker stats)
│   ├── processed/         # Tabel statistik olahan (CSV, MD, XLSX, ringkasan_perbandingan.md)
│   └── figures/           # Grafik 300 DPI (ID & EN) + diagram arsitektur RAG
├── screenshots/           # Bukti keluaran terminal (cassandra/, hbase/, shared/)
├── docker-compose.yml     # Konfigurasi kontainer Cassandra, HBase, dan bench
├── .env.example           # Template batas sumber daya kontainer
├── requirements.txt       # Dependensi Python
└── README.md              # Dokumentasi utama repositori
```

---

## 3. Ringkasan Hasil Eksperimen (`n = 3` run, rata-rata ± SD sampel)

| Metrik | Apache Cassandra (4.1.12) | Apache HBase (2.5.10) |
| :--- | :---: | :---: |
| **Insert / bulk load** (ops/detik) | 555,4 ± 105,5 | 4.556,7 ± 1.380,9 |
| **Waktu bulk load 100.000 record** (detik) | 184,23 ± 33,17 | 23,42 ± 7,39 |
| **Read by key** (ops/detik · mean / p95 ms) | 278,3 ± 30,9 · 3,341 / 5,765 | 298,8 ± 43,4 · 3,335 / 5,555 |
| **Query filter + agregasi** (ops/detik · mean / p99\* ms) | 0,4 ± 0,1 · 2.851,5 / 60.553,3 | 1,7 ± 0,3 · 596,9 / 1.993,5 |
| **Query filter — median per run** (ms) | **273,72 – 328,16** | **428,11 – 429,20** |
| **Update** (ops/detik · mean / p95 ms) | 346,3 ± 171,5 · 3,716 / 7,907 | 336,3 ± 26,9 · 2,981 / 4,406 |
| **Ukuran disk setelah flush** (MB) | 47,3 ± 0,0 (`LZ4`) | 94,8 ± 0,0 (`NONE`) |
| **Memori puncak / rata-rata kontainer** (MiB) | 2.514,6 / 2.441,4 | 1.340,4 / 1.066,0 |
| **CPU rata-rata kontainer** (%) | 93,9 ± 5,4 | 135,0 ± 4,2 |

*\*Catatan: `p95`/`p99` pada query filter dihitung dari `n = 50` query/run; satu outlier ekstrem (101,5–141,6 detik) muncul per run pada Cassandra sehingga median lebih representatif untuk latensi tipikal.*

---

## 4. Cara Reproduksi dari Awal

Prasyarat: **Docker Desktop**, **Git**, dan **Python 3.10+**.

```bash
# 1. Clone repo dan salin konfigurasi lingkungan
git clone https://github.com/LucasPardede/Tugas-Basdatlan.git
cd Tugas-Basdatlan
cp .env.example .env           # Windows PowerShell: Copy-Item .env.example .env

# 2. Bangkitkan dataset sintetis (100.000 record, seed 42, ±75,9 MB)
python dataset/generate_dataset.py

# 3. Jalankan benchmark (masing-masing 3 run secara terpisah)
python scripts/run_experiment.py --db cassandra --runs 3
python scripts/run_experiment.py --db hbase --runs 3

# 4. Olah statistik dan buat ulang grafik 300 DPI
python analysis/aggregate_results.py
python analysis/make_charts.py --lang id
python analysis/make_charts.py --lang en
```

---

## 5. Catatan Transparansi & Reproduksibilitas

- **Dataset sintetis:** `dataset/data/ai_corpus_100k.csv` tidak di-commit ke Git (ditahan `.gitignore`). Integritas diverifikasi via `dataset/dataset_manifest.json` (`SHA-256: f0682e93d5842a36f0bab3a07ee3df0482186e550a7af2a164a1a768fc475912`).
- **Lingkungan acuan:** Windows 11 (`10.0.26300`), Docker Engine `29.10.2`, Docker Compose `v5.8.1`, `NCPU=8`, `MemTotal=3,47 GiB`. Batas kontainer DB identik (`2 CPU`, `4 GiB`), dijalankan satu basis data dalam satu waktu.
- **Konfigurasi eksperimen:** `results/raw/cassandra/run1-3.json` mencatat `concurrency_bulk=64` (default CLI diturunkan ke `16` pada commit `134f158` setelah run selesai). Cassandra menggunakan `LZ4Compressor`, sedangkan HBase memakai default Thrift (`COMPRESSION => 'NONE'`, `BLOOMFILTER => 'NONE'`, `BLOCKCACHE => 'false'`).
- **Asal bukti gambar:** Gambar di `screenshots/cassandra/` dan `screenshots/shared/S01_aggregate_results.png` dirender dari keluaran log teks asli untuk keterbacaan laporan.
