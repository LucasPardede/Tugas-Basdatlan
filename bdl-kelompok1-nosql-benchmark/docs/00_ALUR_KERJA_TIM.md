# 00 — Alur Kerja Tim (Git, Peran, Jadwal 3 Minggu)

## A. Prinsip
Penilaian individu mengacu pada **riwayat commit GitHub** dan **peer assessment**. Karena itu:
- Setiap anggota **mengerjakan di branch sendiri** dan commit **sedikit-sedikit tapi sering** (bukan satu commit raksasa di akhir).
- Hanya **Angga** yang me-*merge* Pull Request ke `main` agar riwayat bersih.
- Jangan pernah commit ke `main` secara langsung.

## B. Setup repositori (dikerjakan Angga, ±10 menit)
1. Buat repo privat di GitHub: `bdl-kelompok1-nosql-benchmark`. Tambahkan Lucas dan Josef sebagai *collaborator* (Settings → Collaborators).
   Tambahkan dosen/asisten setelah repo siap dinilai (atau jadikan publik bila diizinkan).
2. Di komputer Angga, dari folder repo ini:
   ```bash
   git init -b main
   git add . && git commit -m "chore: inisialisasi repo template benchmark Cassandra vs HBase"
   git remote add origin https://github.com/<akun>/bdl-kelompok1-nosql-benchmark.git
   git push -u origin main
   ```
3. Aktifkan proteksi `main`: Settings → Branches → *Add rule* → `main` → centang **Require a pull request before merging**.
4. Lucas dan Josef:
   ```bash
   git clone https://github.com/<akun>/bdl-kelompok1-nosql-benchmark.git
   cd bdl-kelompok1-nosql-benchmark
   git config user.name "Nama Anda"; git config user.email "email-github-anda"   # WAJIB: agar commit tercatat atas nama Anda
   git checkout -b lucas/cassandra        # Josef: josef/dataset-viz ; Angga: angga/hbase
   ```

## C. Siklus kerja harian
```bash
git checkout lucas/cassandra
git pull --rebase origin main          # ambil perubahan terbaru dari main
# ... kerjakan ...
git add cassandra/ screenshots/cassandra/
git commit -m "feat(cassandra): jalankan run 1 dan simpan log mentah"
git push -u origin lucas/cassandra
# Buka GitHub -> "Compare & pull request" -> isi templat PR -> minta review satu anggota lain
```
**Format pesan commit**: `jenis(ruang-lingkup): kalimat singkat` — jenis ∈ `feat`, `fix`, `docs`, `data`, `chore`, `refactor`.
Contoh: `data(hbase): tambah hasil mentah run 2`, `docs(report): lengkapi Bab 4.3 dataset`.

Cek kontribusi kapan saja: `git shortlog -sn --all` dan GitHub → Insights → Contributors.

## D. Konflik & kesalahan umum
| Masalah | Solusi |
|---|---|
| `git push` ditolak (non-fast-forward) | `git pull --rebase origin <branch-anda>` lalu push ulang |
| Konflik di `README.md` | Hanya Angga yang menyunting README; yang lain kirim usulan lewat PR kecil |
| Terlanjur commit `.env` / dataset 70 MB | Jangan push. `git rm --cached .env`, pastikan `.gitignore` berlaku, `git commit --amend` bila belum push |
| Screenshot terlalu besar | Simpan PNG ≤ 1 MB/berkas (gunakan Snipping Tool, bukan foto layar penuh 4K) |

## E. "Mesin Acuan" (penting untuk keadilan)
Perbandingan hanya adil bila Cassandra dan HBase diuji pada **spesifikasi mesin yang sama**. Pilih salah satu:
- **Opsi A (disarankan)**: satu laptop (mis. milik Angga atau Lucas) menjalankan **kedua** database secara berurutan. Anggota lain
  mengambil screenshot saat sesi bersama (Discord/Meet *screen share*) atau menjalankan sendiri bagian PIC-nya di sesi tersebut.
  Data mentah (`results/raw/`) di-commit oleh pemilik laptop lalu semua anggota menarik hasilnya.
- **Opsi B**: tiap anggota menjalankan **kedua** DB di laptopnya, dan tabel hasil dilaporkan per mesin. Lebih berat; gunakan hanya bila Opsi A mustahil.
- **Dilarang**: Cassandra di laptop X dan HBase di laptop Y lalu membandingkan angkanya langsung.

Catat spesifikasi (CPU, RAM, SSD/HDD, OS, versi Docker) — otomatis tersimpan di `results/raw/<db>/environment.txt`.

## F. Jadwal 3 minggu dan luaran (sesuai instruksi tugas)
| Minggu | Lucas | Angga | Josef | Luaran dikumpulkan |
|---|---|---|---|---|
| **1** | Docker Cassandra jalan, 7+ referensi Cassandra | Docker HBase jalan, 7+ referensi HBase | Dataset 100k, 7–8 referensi umum, setup Mendeley/Zotero | Nama anggota, 2 DB + alasan, rencana dataset, **≥ 10 referensi awal** |
| **2** | Profil Dimensi 1–7 Cassandra, eksperimen Cassandra 3× | Profil Dimensi 1–7 HBase, eksperimen HBase 3×, README | Draf paper Bab 1–5, kerangka analisis 5 kebutuhan AI | **Draf Laporan (Bab 1–5)** + **draf paper (Bab 1–5)** + hasil awal di GitHub |
| **3** | Tabel 8 dimensi, kendala, kompilasi laporan | Statistik, spesifikasi lingkungan, perbandingan vs literatur | Grafik 300 DPI, analisis 5 kebutuhan AI + studi kasus, kompilasi paper | **Laporan final (PDF+DOCX)**, **Paper final (PDF+DOCX)**, repo final |

Tenggat keterlambatan: **−10% per hari**. Targetkan selesai **2 hari sebelum** tenggat untuk cek Turnitin.

## G. Definition of Done (centang sebelum mengumpulkan)
- [ ] `main` memuat semua branch yang sudah di-merge; tiap anggota punya commit bermakna (cek `git shortlog -sn`)
- [ ] `results/raw/{cassandra,hbase}/` berisi `run1..3.json`, `run*_console.log`, `run*_docker_stats.csv`, `storage_run*.json`, `environment.txt`
- [ ] `dataset/dataset_manifest.json` ter-commit; SHA-256 sama dengan yang dihasilkan tiap anggota
- [ ] README lengkap dan **teruji**: satu anggota lain mengikuti README dari nol di laptopnya
- [ ] Semua screenshot di `docs/06_CHECKLIST_SCREENSHOT.md` tersedia dan sudah ditempel di laporan
- [ ] Laporan: A4, 12 pt, spasi 1,5, 10–20 hal, APA; Paper: 10–15 hal, template JICSA, Inggris, abstrak ≤ 300 kata, 3–5 kata kunci
- [ ] > 20 referensi tim, ≥ 80% artikel jurnal ≤ 5 tahun, semua punya DOI/URL **dan sudah diverifikasi benar-benar ada**
- [ ] Pernyataan AI ada di Laporan (bagian tersendiri) dan Paper (Acknowledgments)
- [ ] Turnitin: similarity ≤ 25% dan deteksi AI ≤ 25% (target paper < 15% similarity)
- [ ] Nama file sesuai: `BDL_Kelompok1_Laporan.docx/.pdf`, `BDL_Kelompok1_PaperJICSA.docx/.pdf`
