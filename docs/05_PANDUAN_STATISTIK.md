# 05 — Panduan Statistik & Cara Membaca Hasil

## 1. Metrik yang dilaporkan (sesuai Dimensi 8)
| Metrik | Cara dihitung | Dari mana |
|---|---|---|
| Throughput (ops/detik) | jumlah operasi ÷ total waktu operasi | `run*.json` → `throughput_ops_s` |
| Latensi rata-rata (ms) | rata-rata waktu tiap operasi (read, query, update) | `run*_latencies.csv` |
| Latensi p95 / p99 (ms) | persentil ke-95 / ke-99 dari latensi satu run (`numpy.percentile`) | idem |
| Waktu bulk load (detik) | total waktu memasukkan 100.000 record | `insert_bulk.total_s` |
| Waktu indeks (detik) | waktu `CREATE INDEX` + menunggu selesai (Cassandra; HBase = 0, tak ada indeks) | `create_index_s` |
| Ukuran penyimpanan (MB) | `du` folder data tabel setelah *flush* (dan setelah compaction bila `--compact`) | `storage_run*.json` |
| Memori (MiB) | puncak & rata-rata `docker stats` kontainer selama run | `run*_docker_stats.csv` |

Bulk load tidak punya latensi per operasi (dikirim massal/asinkron), jadi hanya total waktu dan throughput.

## 2. Rata-rata dan simpangan baku
Setiap metrik dihitung **per run** (3 nilai), lalu dirata-ratakan lintas run:
- rata-rata: μ = (x₁ + x₂ + x₃) / 3
- simpangan baku **sampel**: s = √( Σ(xᵢ − μ)² / (n − 1) )  (n = 3; `pandas.std(ddof=1)`)
Format di tabel: `μ ± s`. Ini dilakukan otomatis oleh `analysis/aggregate_results.py`; **jangan menghitung ulang manual lalu mengganti angka**.
Jika ingin memeriksa: buka `results/processed/per_run.csv` dan hitung di Excel (`=AVERAGE()`, `=STDEV.S()`).

## 3. Cara menafsirkan
- **s besar relatif terhadap μ** (> 20–30%) → hasil tidak stabil. Periksa: aplikasi lain berjalan? laptop *thermal throttling*? Ulangi run itu
  **dan laporkan** bahwa ada pengulangan beserta alasannya (jangan membuang run diam-diam).
- **p99 ≫ p95 ≫ rata-rata** → ada *tail latency* (GC JVM, compaction, flush). Bahas penyebab teknisnya.
- **Query filter**: Cassandra memakai indeks sekunder; HBase memindai tabel dengan filter server-side. Perbedaan desain ini **bagian dari temuan**, bukan kesalahan.
- **Ukuran penyimpanan**: bandingkan dengan ukuran CSV mentah (±70 MB): faktor ekspansi. Jelaskan peran kompresi, SSTable vs HFile, kolom, versi.
- **Memori**: JVM mengambil heap yang dialokasikan; angka tinggi ≠ boros. Bahas perbedaan heap vs off-heap vs page cache.

## 4. Membandingkan dengan literatur (wajib)
Untuk tiap temuan utama, cari 2–3 laporan benchmark/paper, lalu tulis tabel mini:
| Temuan kami | Literatur | Sama/beda? | Penjelasan |
|---|---|---|---|
Alasan perbedaan yang sah: perangkat keras (laptop vs klaster), jumlah node (1 vs banyak), klien (Python single-thread vs YCSB multi-thread),
ukuran dataset, versi DB, konsistensi/durabilitas, dataset sintetis. Cantumkan sitasi pada setiap klaim literatur.

## 5. Daftar periksa validitas eksperimen (tulis di bagian Methods/Threats to validity)
- [ ] Mesin, versi, batas sumber daya sama · [ ] dataset sama (SHA-256) · [ ] beban kerja identik (seed) · [ ] ≥ 3 pengulangan
- [ ] pemanasan (warm-up) 500 read tidak dihitung · [ ] DB di-restart antar-run (cache dingin) · [ ] satu DB hidup dalam satu waktu
- [ ] keterbatasan diakui: 1 node, klien Python, dataset sintetis, tanpa replikasi
