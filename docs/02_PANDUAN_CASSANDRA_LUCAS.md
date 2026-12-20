# 02 — Panduan Lucas: PIC Apache Cassandra & Koordinator Laporan

Branch: `lucas/cassandra`. Semua perintah dari **root repo**. ID `C..` = nomor screenshot (lihat `06_CHECKLIST_SCREENSHOT.md`).

## Bagian 1 — Teknis & eksperimen

### Langkah 1. Nyalakan Cassandra dengan batas sumber daya
```bash
git checkout -b lucas/cassandra
cp .env.example .env            # nilai sudah disepakati tim
docker compose up -d cassandra
docker compose ps               # tunggu STATUS: healthy (±1–3 menit)
```
📸 **C01** `docker version` + `docker compose version` · 📸 **C02** `docker compose ps` (tampak `healthy`, port 9042)

### Langkah 2. Buktikan batas CPU/RAM terpasang
```bash
docker inspect bdl_cassandra --format "NanoCpus={{.HostConfig.NanoCpus}} Memory={{.HostConfig.Memory}}"
docker stats --no-stream bdl_cassandra
```
`NanoCpus=2000000000` = 2 CPU; `Memory=4294967296` = 4 GiB. 📸 **C03** (keluaran inspect + kolom MEM LIMIT pada stats).
Angka ini harus **sama** dengan yang Angga tunjukkan untuk HBase (H03).

### Langkah 3. Cek versi dan status node
```bash
docker exec bdl_cassandra nodetool version
docker exec bdl_cassandra nodetool status        # harus "UN" (Up/Normal)
```
📸 **C04**

### Langkah 4. Dataset
```bash
docker compose run --rm bench python dataset/generate_dataset.py
ls -lh dataset/data/  &&  cat dataset/dataset_manifest.json
```
📸 **C05** (jumlah record, SHA-256). Bandingkan SHA-256 dengan milik Josef/Angga — wajib identik.

### Langkah 5. Jalankan benchmark 3× lewat orkestrator
```bash
python scripts/run_experiment.py --db cassandra --runs 3 --compact
```
Yang terjadi otomatis: HBase dihentikan; Cassandra restart antar-run (cache dingin); RAM/CPU direkam; log konsol disimpan;
ukuran disk diukur setelah *flush* (dan setelah *compaction* bila `--compact`).
Perkiraan waktu total: 15–45 menit tergantung laptop. **Jangan membuka aplikasi berat** selama pengujian.

📸 **C06/C07/C08** — screenshot **keluaran konsol akhir** tiap run (bagian `OPERASI 1..4` dan baris `[SAVED]`).
Log penuh tersimpan juga di `results/raw/cassandra/run{1,2,3}_console.log` (bukti mentah).

📸 **C09** — saat benchmark berjalan, buka terminal lain: `docker stats bdl_cassandra` (tampak penggunaan MEM/CPU).

### Langkah 6. Verifikasi data benar-benar masuk
Setelah run terakhir (tabel sengaja **tidak** dihapus di akhir):
```bash
docker exec bdl_cassandra cqlsh --request-timeout=300 -e "SELECT COUNT(*) FROM bdl.ai_corpus;"
docker exec bdl_cassandra cqlsh -e "SELECT doc_id, category, label, score FROM bdl.ai_corpus LIMIT 5;"
docker exec bdl_cassandra cqlsh -e "DESCRIBE TABLE bdl.ai_corpus;"
docker exec bdl_cassandra nodetool tablestats bdl.ai_corpus
```
📸 **C10** COUNT = 100000 · 📸 **C11** contoh baris · 📸 **C12** skema tabel + indeks · 📸 **C13** `tablestats` (Space used)

### Langkah 7. Simpan ke GitHub (branch sendiri)
```bash
git add cassandra/ results/raw/cassandra/ screenshots/cassandra/
git commit -m "data(cassandra): hasil mentah 3 run, log konsol, environment"
git push -u origin lucas/cassandra
```
Buka Pull Request → minta Angga merge. 📸 **S03** (PR) kelak untuk lampiran.

### Variasi opsional (nilai tambah)
- Bandingkan `--extra --query-mode native` (agregasi di server Cassandra): `python scripts/run_experiment.py --db cassandra --runs 3 --extra --query-mode native`
  (simpan hasilnya di folder lain atau ganti nama berkas sebelum diproses; jangan campur dengan hasil utama).
- Bahas dampak konkurensi bulk load (`--extra --concurrency 128`).

## Bagian 2 — Riset & penulisan materi
1. **7+ referensi** Cassandra (utamakan artikel jurnal ≤ 5 tahun + dokumentasi resmi). Seed awal ada di `report/references_seed.bib`
   (klasik: perlu DOI diverifikasi). Panduan mencari referensi: `docs/07_...`, bagian C.
2. Tulis **Dimensi 1–7** Cassandra di templat laporan (Bab 2.1). Bahan poin: `report/bahan_dimensi_1-7.md`.
3. Isi kolom **Cassandra** pada tabel perbandingan 8 dimensi (Bab 3). Dimensi 8 = angka dari eksperimen.
4. Tulis **kendala eksperimen Cassandra** (Bab 6) — catat masalah **sungguhan** yang kamu temui (error, timeout, memori) dan solusinya.
   Mulai dari sekarang simpan catatan di `docs/CATATAN_KENDALA.md` (buat sendiri) supaya tidak lupa.
5. Tulis **perbandingan hasil Cassandra vs literatur** (Bab 4.8): cari angka benchmark di paper/laporan, jelaskan bila berbeda
   (mesin kecil Docker vs klaster produksi, 1 node vs multi-node, dataset sintetis, klien Python vs YCSB).

## Bagian 3 — Koordinator Laporan (Deliverable 1)
- Gunakan `report/BDL_Kelompok1_Laporan_TEMPLATE.docx` sebagai induk. Salin ke `BDL_Kelompok1_Laporan.docx` (hapus kata TEMPLATE).
- Minta kontribusi bagian dari Angga dan Josef paling lambat **4 hari sebelum tenggat**; gabungkan, rapikan gaya sitasi APA.
- Pastikan **semua teks kuning** (penanda placeholder) sudah diganti/dihapus sebelum diekspor ke PDF.
- Ekspor PDF dari Word (File → Save As → PDF), periksa halaman 10–20 dan A4.

## Bagian 4 — Kelengkapan pribadi & validasi
- Catatan kontribusi pribadi dan pernyataan AI: Bab 7 templat. Isi **apa adanya** (lihat contoh di `07_...`).
- Validasi akurasi teknis Cassandra pada analisis kebutuhan AI Josef: baca bagian Josef, beri komentar via PR/Word comment
  (periksa klaim seperti tunable consistency, tidak ada join, dukungan vector search pada Cassandra 5.x, dsb. terhadap dokumentasi resmi).

## Checklist akhir Lucas
- [ ] C01–C13 diambil & diberi nama sesuai checklist · [ ] `results/raw/cassandra/` lengkap (3 run) · [ ] Dimensi 1–7 + kolom tabel + kendala + perbandingan literatur
- [ ] ≥ 7 referensi terverifikasi · [ ] Laporan terkompilasi (DOCX+PDF) · [ ] Catatan kontribusi + pernyataan AI · [ ] Validasi bagian Josef
