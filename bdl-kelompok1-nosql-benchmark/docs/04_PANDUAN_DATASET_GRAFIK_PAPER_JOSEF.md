# 04 — Panduan Josef: Koordinator Paper JICSA, Dataset AI & Analisis Kebutuhan AI

Branch: `josef/dataset-viz`. Hasil kerjamu harus **ter-commit di branch sendiri** (dataset, grafik, `.bib`).

## Bagian 1 — Dataset & visualisasi
### 1.1 Dataset (≥ 100.000 record, sama untuk kedua DB)
Pembangkit sudah ada: `dataset/generate_dataset.py` (korpus tanya-jawab layanan akademik + metadata + embedding 64-dim, seed tetap).
```bash
docker compose build bench
docker compose run --rm bench python dataset/generate_dataset.py --n 100000 --dim 64 --seed 42
git add dataset/ && git commit -m "feat(dataset): pembangkit dataset ai_corpus 100k + manifest SHA-256"
```
Wajib kamu tulis di paper/laporan (Methods): dataset **sintetis**, skema kolom, dimensi embedding, seed, SHA-256, alasan relevan dengan AI (RAG).
Pertimbangan peningkatan (opsional, bila waktu cukup): ganti embedding acak dengan embedding nyata (mis. `sentence-transformers`) —
dokumentasikan modelnya; jangan lupa ukuran vektor ikut memengaruhi ukuran penyimpanan.

### 1.2 Grafik 300 DPI
Setelah Angga menyerahkan `results/processed/summary.csv`:
```bash
docker compose run --rm bench python analysis/make_charts.py --lang id    # laporan
docker compose run --rm bench python analysis/make_charts.py --lang en    # paper (berakhiran _en)
```
Keluaran `results/figures/gr_throughput.png`, `gr_latency.png`, `gr_bulkload.png`, `gr_storage.png`, `gr_memory.png` (+ `_en`).
Penamaan `gr_*` mengikuti aturan "gr = figure" pada templat JICSA. Verifikasi DPI: `python -c "from PIL import Image; print(Image.open('results/figures/gr_throughput.png').info['dpi'])"` → ±(300, 300).
📸 **S02** grafik untuk lampiran. Bila ingin mengubah tampilan, sunting `analysis/make_charts.py` (satu-satunya sumber grafik — jangan buat grafik manual di Excel agar dapat direproduksi).

### 1.3 Referensi (`.bib`)
Ekspor pustaka Mendeley/Zotero tim ke `report/referensi_tim.bib` (BibTeX) dan commit. Pakai satu pustaka bersama (Group Library Zotero atau Mendeley Group).

## Bagian 2 — Riset & analisis kebutuhan AI
- Kumpulkan **7–8 referensi** (sistem AI, NoSQL wide-column, metodologi benchmark). Total tim > 20, ≥ 80% jurnal ≤ 5 tahun, tiap entri DOI/URL.
- Susun **Analisis 5 Kebutuhan AI** dan **1 studi kasus bonus** (mis. chatbot layanan akademik IT Del berbasis RAG). Kerangka tiap kebutuhan:

| Kebutuhan AI | Tanya dirimu | Cassandra | HBase | Bukti yang dibutuhkan |
|---|---|---|---|---|
| Data latih & metadata | Semi-terstruktur? skema fleksibel? | ? | ? | dokumentasi + hasil insert/read kita |
| Vector search & RAG | Ada tipe vektor + ANN native? | (cek dok resmi Cassandra versi terbaru) | (cek) | dokumentasi resmi; jangan menebak |
| Feature store & inferensi real-time | Latensi read by key p95/p99 | hasil eksperimen | hasil eksperimen | tabel latensi kita |
| Knowledge graph | Relasi antar-entitas? | ? | ? | argumen + literatur |
| Logging, monitoring, memori agen | Tulis berat, deret waktu | ? | ? | hasil insert/update + literatur |

> Hati-hati: klaim fitur (mis. dukungan vektor Cassandra 5.x) harus **diperiksa ke dokumentasi resmi versi yang dipakai** dan dikutip.
> Lucas dan Angga memvalidasi akurasi bagian ini untuk DB masing-masing.

- Rekomendasi kombinasi DB untuk studi kasus beserta alasan (trade-off), didiskusikan bertiga.

## Bagian 3 — Kompilasi Paper JICSA (Deliverable 2)
Panduan rinci: `docs/07_PANDUAN_LAPORAN_DAN_PAPER.md` bagian D dan `paper/README_PAPER.md`. Ringkas:
1. Template: `paper/Template_JICSA_english.docx` → salin menjadi `BDL_Kelompok1_PaperJICSA.docx`.
2. Urutan bagian: **Title, Abstract, Keywords, Introduction, Related Work, Methods, Results, Discussion, Conclusion, Acknowledgments (isi pernyataan AI), Conflict of Interest, Author Contribution, References**.
3. 10–15 halaman, 12 pt, spasi tunggal, abstrak ≤ 300 kata, 3–5 kata kunci, bahasa Inggris, gambar/tabel dekat pembahasannya.
4. **Konfirmasi ke dosen** ketidaksesuaian sitasi/format (draf pesan ada di `07_...` bagian D.3). Lakukan **di Minggu 1–2**, jangan menunggu akhir.
5. Paper **bukan ringkasan laporan**: fokus sintesis literatur, temuan benchmark utama, implikasi bagi sistem AI.

## Bagian 4 — Kontrol kualitas
- Koordinasi cek **Turnitin** final: laporan & paper masing-masing similarity ≤ 25% dan deteksi AI ≤ 25% (target paper < 15%).
- Jadwalkan cek Turnitin pertama pada draf, bukan di hari terakhir; kutipan langsung ditulis ulang/parafrase; daftar pustaka biasanya dikecualikan, tanyakan asisten.
- Catatan kontribusi + pernyataan AI pribadi.

## Checklist akhir Josef
- [ ] Dataset 100k + manifest + dokumentasi · [ ] Grafik 300 DPI (ID+EN) · [ ] `.bib` ter-commit · [ ] 7–8 referensi + total tim > 20
- [ ] Analisis 5 kebutuhan AI + studi kasus tervalidasi Lucas & Angga · [ ] Paper DOCX+PDF sesuai template · [ ] Konfirmasi dosen soal sitasi
- [ ] Turnitin kedua deliverable ≤ 25% · [ ] Catatan kontribusi + pernyataan AI
