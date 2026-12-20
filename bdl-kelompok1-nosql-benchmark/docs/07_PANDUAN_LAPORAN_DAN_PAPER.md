# 07 — Panduan Laporan, Paper JICSA, Referensi, Pernyataan AI, Turnitin

## A. Laporan (Deliverable 1) — spesifikasi
Bahasa Indonesia · A4 · 12 pt · spasi 1,5 · ±10–20 halaman · sitasi **APA 7** · berkas `BDL_Kelompok1_Laporan.docx` dan `.pdf`.
Templat `report/BDL_Kelompok1_Laporan_TEMPLATE.docx` sudah A4, Times New Roman 12 pt, spasi 1,5, dengan bab:
1 Pendahuluan · 2 Profil Basis Data (Dim. 1–7) · 3 Tabel Perbandingan 8 Dimensi · 4 Dokumentasi Eksperimen · 5 Analisis Kebutuhan AI & Studi Kasus ·
6 Kesimpulan & Kendala · 7 Kontribusi & Pernyataan AI · Daftar Pustaka · Lampiran. **Teks berlatar kuning** = harus diisi/diganti; **kotak putus-putus** = tempel screenshot.

Cara menempel screenshot: klik di dalam kotak → *Insert → Pictures → This Device* → pilih berkas bernama sama → hapus teks petunjuk di kotak →
atur *Wrap text: In line with text*, lebar ±14 cm. Tinggalkan *caption* di bawahnya (sudah ada, ubah nomor bila perlu).
Daftar isi: klik kanan → *Update Field* → *Update entire table* (setelah semua bab terisi).

Peringatan panjang halaman: 10–20 halaman **dengan** screenshot. Bila melebihi: pindahkan screenshot minor ke **Lampiran B** dan tulis rujukan ("Lampiran B, Gambar B.3").

## B. Sitasi APA 7 (laporan & daftar pustaka)
- Dalam teks: (Lakshman & Malik, 2010) · Chang dkk. (2008) · tiga penulis atau lebih: (Cooper dkk., 2010).
- Artikel jurnal: `Penulis, A. B., & Penulis, C. D. (Tahun). Judul artikel. *Nama Jurnal*, *vol*(no), hal–hal. https://doi.org/xxxx`
- Dokumentasi web: `Apache Software Foundation. (n.d.). *Judul halaman*. Diakses 18 Desember 2026, dari https://...`
- Urutkan daftar pustaka alfabet; setiap sitasi di teks harus ada di daftar dan sebaliknya.
- Kelola dengan Zotero/Mendeley (pilih gaya "APA 7th edition") agar konsisten antar-anggota.

## C. Mencari referensi yang sah (JANGAN mengarang)
Rubrik: *"referensi fiktif atau data rekayasa dinilai sebagai pelanggaran akademik."* Untuk **setiap** referensi:
1. Buka DOI di browser (`https://doi.org/<DOI>`) — harus menampilkan artikel yang sama. 2. Cocokkan judul, penulis, tahun, jurnal.
3. Baca minimal abstrak dan bagian yang Anda kutip. 4. Simpan PDF/tautan di pustaka bersama.
Kata kunci pencarian (Google Scholar, IEEE Xplore, ACM DL, ScienceDirect, MDPI, Springer, Scopus): `"Apache Cassandra" performance evaluation`,
`"HBase" vs "Cassandra" benchmark YCSB`, `NoSQL wide-column AI pipeline`, `feature store low latency NoSQL`, `vector database retrieval-augmented generation survey`,
`LSM-tree write amplification`, `NoSQL benchmarking methodology reproducibility`. Filter tahun: **2022–2026** (≤ 5 tahun dari Desember 2026 → mulai 2021/2022; ikuti interpretasi dosen).
Target komposisi paper: > 20 referensi, ≥ 80% artikel jurnal, sisanya prosiding/buku/laporan/dokumentasi resmi.
`report/references_seed.bib` hanya berisi **klasik** (sumber awal) + dokumentasi resmi — verifikasi DOI-nya, dan **tambahkan artikel terbaru hasil pencarian Anda sendiri**.

## D. Paper JICSA (Deliverable 2)
### D.1 Urutan bagian
Title → Authors/Affiliations → Abstract (≤ 300 kata) → Keywords (3–5) → 1 Introduction → 2 Related Work → 3 Methods → 4 Results → 5 Discussion → 6 Conclusion →
Acknowledgments (**pernyataan AI**) → Conflict of Interest → Author Contribution → References. Gambar dan tabel diletakkan dekat pembahasannya.
Struktur isi yang disarankan: Intro (masalah + kontribusi) · Related Work (disintesis per tema, bukan satu per satu) · Methods (lingkungan, dataset sintetis, beban kerja, metrik, validitas) ·
Results (tabel + grafik) · Discussion (trade-off, kaitan 5 kebutuhan AI, studi kasus, keterbatasan, perbandingan literatur) · Conclusion.

### D.2 Ketidaksesuaian yang ditemukan pada dokumen tugas dan templat (konfirmasi ke dosen)
| Hal | Sumber A | Sumber B |
|---|---|---|
| Gaya sitasi | Panduan tugas & contoh referensi di templat: **APA** | Rubrik penilaian: "sitasi **IEEE** konsisten"; teks templat: indikasi kutipan "[1], [2]" |
| Ukuran huruf | Panduan tugas: **12 pt**, spasi tunggal | Templat: judul bagian dan isi dinyatakan 10 pt |
| Jumlah kata kunci | Panduan tugas: **3–5** | Templat: "umumnya 3–7" |
| Batas similarity | Panduan paper: **< 15%** | Aturan integritas: maks **25%** |
| Pernyataan AI | Panduan: di **Acknowledgments** | Templat: Acknowledgement hanya contoh ucapan terima kasih (tambahkan kalimat AI di sana) |
Sambil menunggu jawaban, pakai: APA + 12 pt (sesuai panduan tugas yang eksplisit) dan simpan jawaban dosen sebagai bukti (tangkapan layar chat/e-mail).

### D.3 Draf pesan konfirmasi (Josef kirim)
> Selamat pagi/siang, Pak/Bu. Kami Kelompok 1 (Lucas, Angga, Josef) mata kuliah Basis Data Lanjut. Kami menemukan ketidaksesuaian pada instruksi
> Tugas Benchmark NoSQL: (1) panduan tugas dan templat JICSA memakai gaya sitasi APA, tetapi rubrik menyebut sitasi IEEE; (2) panduan tugas meminta
> huruf 12 pt sedangkan templat JICSA menyatakan 10 pt. Mohon arahan: untuk paper, apakah kami memakai APA 12 pt (sesuai panduan tugas) atau mengikuti
> rubrik/templat? Terima kasih atas arahannya.

## E. Pernyataan penggunaan AI generatif (wajib di kedua deliverable)
Aturan tugas: sebutkan **alat AI**, **untuk bagian apa**, dan **bagaimana hasilnya diperiksa**. Isi **dengan jujur** sesuai kejadian nyata masing-masing anggota — templat di bawah hanyalah kerangka.

**Laporan (bagian tersendiri, Bab 7.2) — kerangka:**
> Dalam pengerjaan tugas ini, [nama anggota] menggunakan [nama alat AI, versi/tanggal akses] untuk [membantu memahami konsep X / memperbaiki tata bahasa bagian Y / debugging skrip Z / membuat kerangka repositori].
> Hasil eksperimen dan referensi **tidak** dihasilkan oleh AI: seluruh angka berasal dari eksekusi skrip pada [mesin]; setiap referensi diperiksa melalui DOI/URL dan dibaca sendiri.
> Keluaran AI diverifikasi dengan [membandingkan dengan dokumentasi resmi Apache Cassandra/HBase, menjalankan ulang skrip, ditinjau anggota lain]. Dataset bersifat sintetis dan dibangkitkan dengan skrip pada repositori.

**Paper (Acknowledgments):** versi singkat bahasa Inggris:
> The authors used [tool, version] to [purpose]. All experimental results were produced by the authors' scripts and all references were verified against their DOIs. AI-assisted text was reviewed and edited by the authors, who take full responsibility for the content.

## F. Turnitin (batas ≤ 25% similarity DAN ≤ 25% deteksi AI)
- Tulis dengan kata sendiri; **parafrase mendalam**, bukan sinonim; kutipan langsung < 15 kata dan bertanda kutip.
- Teks yang disusun sepenuhnya oleh AI cenderung terdeteksi AI → gunakan AI hanya sebagai bantu (sesuai aturan), tulis analisis dan interpretasi sendiri.
- Kode dan tabel angka biasanya tidak bermasalah; teks dokumentasi resmi yang disalin akan memicu similarity.
- Cek draf lebih awal; perbaiki bagian merah/kuning; cek ulang sebelum mengumpulkan.

## G. Pengumpulan
1. Ekspor PDF dari DOCX final (jangan *print to PDF* dari browser). 2. Periksa nama berkas. 3. Unggah ke e-learning:
`https://ecourse2.del.ac.id/mod/assign/view.php?id=797963` (laporan .docx+.pdf, paper .docx+.pdf, **tautan repo GitHub**). 4. Simpan bukti pengumpulan (screenshot).
