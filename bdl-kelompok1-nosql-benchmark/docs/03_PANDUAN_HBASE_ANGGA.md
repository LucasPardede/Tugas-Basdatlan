# 03 — Panduan Angga: PIC Apache HBase & Koordinator Repositori / Olah Data

Branch: `angga/hbase`. ID `H..` = nomor screenshot (lihat `06_CHECKLIST_SCREENSHOT.md`).

## Bagian 1 — Teknis & eksperimen HBase

### Langkah 1. Bangun dan nyalakan HBase (batas sama persis dengan Cassandra)
```bash
git checkout -b angga/hbase
cp .env.example .env
docker compose up -d --build hbase       # pertama kali mengunduh HBase ±300 MB: sabar
docker compose ps                        # tunggu STATUS healthy
docker logs --tail 30 bdl_hbase          # pastikan Thrift server berjalan (port 9090)
```
📸 **H01** `docker version` + `docker compose version` · 📸 **H02** `docker compose ps`
> Bila build gagal saat `curl` unduhan: lihat `08_TROUBLESHOOTING.md` (versi HBase, mirror).

### Langkah 2. Buktikan batas sumber daya identik
```bash
docker inspect bdl_hbase --format "NanoCpus={{.HostConfig.NanoCpus}} Memory={{.HostConfig.Memory}}"
docker stats --no-stream bdl_hbase
```
📸 **H03** — angka harus **sama persis** dengan C03 Lucas.

### Langkah 3. Versi, status, Web UI
```bash
docker exec bdl_hbase hbase version
echo "status 'simple'" | docker exec -i bdl_hbase hbase shell -n      # sama di bash maupun PowerShell
```
Buka browser: **http://localhost:16010** → tampak Master, RegionServer (1 live). 📸 **H04** (versi) · 📸 **H05** (Web UI)

### Langkah 4. Jalankan benchmark 3×
```bash
python scripts/run_experiment.py --db hbase --runs 3 --compact
```
📸 **H06/H07/H08** keluaran konsol akhir tiap run · 📸 **H09** `docker stats bdl_hbase` saat berjalan.
Log penuh: `results/raw/hbase/run{1,2,3}_console.log`.

### Langkah 5. Verifikasi data
```bash
echo "count 'ai_corpus', INTERVAL => 50000" | docker exec -i bdl_hbase hbase shell -n
echo "describe 'ai_corpus'" | docker exec -i bdl_hbase hbase shell -n
echo "scan 'ai_corpus', {LIMIT => 3, COLUMNS => ['d:category','d:score']}" | docker exec -i bdl_hbase hbase shell -n
```
📸 **H10** count = 100000 · 📸 **H11** skema `describe` · 📸 **H12** contoh scan · 📸 **H13** Web UI → **Table Details → ai_corpus** (region, ukuran)

### Langkah 6. Simpan ke GitHub
```bash
git add hbase/ results/raw/hbase/ screenshots/hbase/
git commit -m "data(hbase): hasil mentah 3 run, log konsol, environment"
git push -u origin angga/hbase
```

## Bagian 2 — Pengelolaan repo & reproduksibilitas
1. **Struktur folder**: sudah disiapkan; jaga agar rapi (tidak ada berkas acak di root).
2. **docker-compose** tunggal: sudah ada; uji `docker compose config` dan seluruh alur dari *clone* bersih.
3. **README.md**: lengkapi dengan (a) spesifikasi Mesin Acuan, (b) hasil ringkas, (c) cara menjalankan ulang. Minta **anggota lain mengikuti README dari nol** — temukan langkah yang kurang.
4. **Mengelola Pull Request**: tinjau, minta perbaikan bila perlu, lalu **Squash and merge** atau **Rebase and merge** (pilih satu, konsisten).
   Jangan *force push* ke `main`.
5. Tandai rilis akhir: `git tag v1.0-final && git push origin v1.0-final`.

## Bagian 3 — Pengolahan statistik
Setelah kedua DB selesai dijalankan di mesin yang sama:
```bash
docker compose run --rm bench python analysis/aggregate_results.py
```
Keluaran di `results/processed/`: `per_run.csv`, `summary.csv`, `summary_tables.md`, `summary_tables.xlsx` — **tabel siap tempel**.
Penjelasan rumus: `05_PANDUAN_STATISTIK.md`. 📸 **S01** (keluaran tabel ringkasan).
Serahkan `summary.csv` ke Josef untuk grafik (commit ke `main` lewat PR).

## Bagian 4 — Riset & dokumentasi
1. **7+ referensi** HBase (jurnal ≤ 5 tahun + dokumentasi resmi).
2. **Dimensi 1–7 HBase** (Bab 2.2) dan kolom **HBase** pada tabel 8 dimensi (Bab 3).
3. **Spesifikasi lingkungan, langkah eksperimen** (Bab 4.1–4.5; sebagian teks sudah terisi di templat — periksa kecocokan dengan kenyataan).
4. **Kendala HBase** dan **perbandingan hasil vs literatur**.
   Catatan teknis yang layak dibahas: HBase standalone satu region awal (auto-split), WAL, tidak ada indeks sekunder (filter = scan),
   agregasi klien vs server, Thrift sebagai lapisan tambahan (overhead RPC).

## Checklist akhir Angga
- [ ] H01–H13 · [ ] `results/raw/hbase/` lengkap · [ ] README teruji dari nol · [ ] PR semua anggota ter-merge, riwayat bersih
- [ ] Tabel statistik + `summary.csv` diserahkan ke Josef · [ ] Dimensi 1–7, kolom tabel, lingkungan, kendala, perbandingan literatur
- [ ] ≥ 7 referensi terverifikasi · [ ] Catatan kontribusi + pernyataan AI · [ ] Validasi bagian HBase pada analisis Josef
