# BDL Kelompok 1 — Benchmark Apache Cassandra vs Apache HBase untuk Kebutuhan AI

Mata Kuliah **12S3102 Basis Data Lanjut** · Institut Teknologi Del · Tugas W14S01
Anggota: **Lucas** (PIC Cassandra, koordinator Laporan) · **Angga** (PIC HBase, koordinator repositori & statistik) · **Josef** (koordinator Paper JICSA, dataset, grafik)

Repositori ini berisi **semua yang dibutuhkan untuk menjalankan, mendokumentasikan, dan melaporkan** benchmark:
kontainer Docker kedua database, dataset, skrip benchmark, pengolah statistik, pembuat grafik 300 DPI,
templat laporan (Word), panduan kerja tim, dan daftar periksa screenshot. Anda tinggal **menjalankan perintah,
mengambil screenshot, dan menempelkannya** ke templat.

---

## 1. Peta repositori

```
.
├── docker-compose.yml          # Cassandra + HBase + kontainer klien (batas CPU/RAM identik)
├── .env.example                # parameter sumber daya -> salin jadi .env lalu BEKUKAN
├── hbase/                      # Dockerfile, hbase-site.xml, skrip start, benchmark_hbase.py
├── cassandra/                  # schema.cql, index.cql, benchmark_cassandra.py
├── dataset/generate_dataset.py # pembangkit dataset 100.000 record (deterministik)
├── lib/benchmark_common.py     # beban kerja & pengukuran identik utk kedua DB
├── scripts/run_experiment.py   # orkestrator: jalankan 3x, rekam RAM/CPU, ukur disk
├── analysis/                   # aggregate_results.py (rata-rata±SD), median_latency.py, & make_charts.py (300 DPI)
├── results/{raw,processed,figures}/   # keluaran eksperimen (di-commit sebagai bukti)
├── screenshots/{cassandra,hbase,shared}/  # TEMPEL screenshot di sini (nama file lihat docs/06)
├── report/                     # Templat Laporan (.docx), bahan dimensi 1-7, referensi awal (.bib)
├── paper/                      # Templat JICSA + panduan paper
└── docs/                       # PANDUAN LENGKAP (baca berurutan 00 -> 08)
```

## 2. Mulai cepat (±15 menit pertama)

Prasyarat: **Docker Desktop** (Windows: backend WSL2), **Git**, **Python 3.10+** di host (hanya untuk
orkestrator; pustaka benchmark berjalan di dalam kontainer). RAM laptop disarankan ≥ 8 GB, CPU ≥ 4 core.

```bash
git clone <URL-REPO-KELOMPOK>.git && cd bdl-kelompok1-nosql-benchmark
cp .env.example .env            # Windows PowerShell: Copy-Item .env.example .env
# edit .env bila perlu (SEMUA anggota memakai nilai yang sama), lalu:

python scripts/run_experiment.py --db cassandra --runs 3     # Windows: py scripts\run_experiment.py ...
python scripts/run_experiment.py --db hbase --runs 3

docker compose run --rm bench python analysis/aggregate_results.py     # tabel rata-rata ± SD
python analysis/median_latency.py                                      # cek median & max query_filter_agg
docker compose run --rm bench python analysis/make_charts.py --lang id # grafik laporan
docker compose run --rm bench python analysis/make_charts.py --lang en # grafik paper
```

Hasilnya: `results/raw/` (data mentah + log konsol), `results/processed/` (tabel), `results/figures/` (grafik).

### Cek Median Latensi Query

Untuk memverifikasi median dan nilai maksimum (deteksi *outlier*) operasi `query_filter_agg` per run serta gabungannya dari berkas `results/raw/*/run*_latencies.csv`:

```bash
python analysis/median_latency.py
```

*(Pada Windows PowerShell, jika `python` belum ada di PATH, jalankan dengan `py analysis\median_latency.py` atau path lengkap ke `python.exe`.)*

## 3. Aturan keadilan benchmark (jangan dilanggar — ini inti penilaian 25%)

1. **Satu mesin acuan**: perbandingan Cassandra-HBase hanya sah bila kedua DB dijalankan pada **mesin yang sama**.
   Jalankan eksperimen final keduanya di *satu* laptop (lihat `docs/00_ALUR_KERJA_TIM.md`, bagian "Mesin Acuan").
2. **Satu DB hidup dalam satu waktu** (orkestrator otomatis menghentikan yang lain).
3. **Batas CPU/RAM/heap identik** (`.env`), versi image dicatat, dataset identik (SHA-256 di `dataset/dataset_manifest.json`).
4. **Beban kerja identik**: urutan kunci acak dibangkitkan dari seed yang sama untuk kedua DB.
5. **3 pengulangan**, dilaporkan rata-rata ± simpangan baku. **Jangan mengedit angka hasil.** Data rekayasa = pelanggaran akademik.
6. Perbedaan desain (mis. indeks sekunder Cassandra vs scan+filter HBase) **dicatat dan dibahas**, bukan disembunyikan.

## 4. Pembagian peran → berkas yang menjadi tanggung jawab

| Anggota | Branch | Berkas utama | Panduan |
|---|---|---|---|
| Lucas | `lucas/cassandra` | `cassandra/`, `screenshots/cassandra/`, `report/` | `docs/02_PANDUAN_CASSANDRA_LUCAS.md` |
| Angga | `angga/hbase` | `hbase/`, `scripts/`, `analysis/aggregate_results.py`, `analysis/median_latency.py`, README | `docs/03_PANDUAN_HBASE_ANGGA.md`, `docs/05_...` |
| Josef | `josef/dataset-viz` | `dataset/`, `analysis/make_charts.py`, `paper/`, `.bib` | `docs/04_PANDUAN_DATASET_GRAFIK_PAPER_JOSEF.md` |

## 5. Integritas akademik

Dataset bersifat **sintetis** (dibangkitkan dari templat + embedding acak terstruktur) dan **wajib diungkapkan**
di laporan dan paper. Pernyataan penggunaan AI generatif wajib ada di kedua deliverable
(templat ada di `docs/07_PANDUAN_LAPORAN_DAN_PAPER.md`). Batas Turnitin: similarity dan deteksi AI masing-masing ≤ 25%.

## 6. Tautan

- Pengumpulan e-learning: https://ecourse2.del.ac.id/mod/assign/view.php?id=797963
- Nama berkas: `BDL_Kelompok1_Laporan.docx/.pdf` · `BDL_Kelompok1_PaperJICSA.docx/.pdf`

## 7. Lisensi & kontak
Untuk keperluan akademik tugas BDL IT Del. Isi `LISENSI` sesuai kesepakatan kelompok bila repo dipublikasikan.