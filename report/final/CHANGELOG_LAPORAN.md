# CHANGELOG Laporan (`report/final/BDL_Kelompok1_Laporan.docx`)

Tanggal: **23 Desember 2026** | Jalur: **JALUR B** (data run 20 Des 2026, tanpa eksperimen ulang)

## Perubahan Utama dibanding versi awal (`origin/main:report/BDL_Kelompok1_Laporan.docx`)
1. **Koreksi fakta T1 (Concurrency Cassandra)**: diubah dari klaim `16` menjadi **`concurrency_bulk=64`** sesuai bukti `results/raw/cassandra/run1-3.json` (+ catatan bahwa default kode diturunkan ke `16` di commit `134f158` setelah run selesai).
2. **Penambahan distribusi lengkap `query_filter_agg` (Tabel 4.4)**: menampilkan min, p25, **median**, p75, IQR, max/outlier ekstrem, dan indeks query (`#26`, `#24`, `#24`) untuk `n = 50` query/run. Mengungkap fakta bahwa median Cassandra (**273,72–328,16 ms**) justru lebih cepat daripada median HBase (**428,11–429,20 ms**).
3. **Koreksi waktu indeks sekunder HBase**: diubah dari `0,00` menjadi **`N/A (tidak ada indeks)`**.
4. **Pengungkapan penuh ancaman validitas (Bab IV & VI)**: asimetri kompresi/cache/bloom (LZ4 vs NONE), asimetri heap (Cassandra `2G` vs HBase `2G` + Thrift `512m` ≈ `2,5G`), `MemTotal` Docker ±3,47 GiB < batas kontainer total, bulk load tidak setara, dan `n=50` query filter.
5. **Penambahan Subbab 4.4 Perbandingan dengan Literatur** (Tabel 4.6, 4 baris: bulk load, read by key, query filter/ekor, penyimpanan).
6. **Penambahan Gambar 5.1** (`gr_arsitektur_chatbot_rag.png`, 300 DPI konseptual).
7. **Koreksi asal-usul gambar (R5)**: keterangan gambar C01–C13 dan S01 diubah menjadi *"Cuplikan keluaran terminal (dirender dari log teks asli: ...)"*.
8. **Pembaruan Bab VII**: bukti git akurat (Lucas 4 commit, Angga 8 commit di `origin/angga/hbase`, Josef 0 commit dengan `[CEK]`).
9. **Daftar Pustaka APA 7 terverifikasi Crossref API**: diperluas dari 8 entri menjadi **30 entri** (22 jurnal 2021–2026 + 6 klasik + 2 dokumentasi resmi).
10. **Pengisian identitas resmi**: Dosen Pengampu `Humasak Tommy Argo Simanjuntak, ST, M.ISD`, NIM seluruh anggota, kota `Laguboti, 2026`.
