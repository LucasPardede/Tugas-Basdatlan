# 01 — Setup Lingkungan (semua anggota)

## 1. Perangkat lunak
| Alat | Versi | Cek | Catatan |
|---|---|---|---|
| Docker Desktop | terbaru | `docker version` dan `docker compose version` | Windows: aktifkan **WSL2 backend** |
| Git | ≥ 2.40 | `git --version` | |
| Python (host) | ≥ 3.10 | `python --version` (Windows: `py --version`) | hanya untuk `scripts/run_experiment.py` |
| Editor | VS Code | | ekstensi Docker + Python |

> **Screenshot C01/H01**: hasil `docker version` dan `docker compose version` (lihat `06_CHECKLIST_SCREENSHOT.md`).

## 2. Alokasikan sumber daya ke Docker (Windows WSL2)
Docker Desktop memakai VM; batas `cpus`/`mem_limit` di compose **tidak boleh melebihi** yang tersedia di VM.
Buat/ubah `C:\Users\<nama>\.wslconfig`:
```ini
[wsl2]
memory=8GB
processors=4
swap=2GB
```
Lalu PowerShell: `wsl --shutdown` dan buka ulang Docker Desktop. (macOS/Linux: Docker Desktop → Settings → Resources.)

Anggaran bawaan `.env.example`: DB = 2 CPU + 4 GB (heap 2 GB); klien = 2 CPU + 2 GB. Hanya **satu DB** hidup, jadi total ≈ 4 CPU / 6 GB.
Laptop 8 GB? Turunkan semuanya, mis. `DB_CPUS=1`, `DB_MEM=3g`, `DB_HEAP=1536M`, `BENCH_CPUS=1`, `BENCH_MEM=1g` —
yang penting **sama untuk kedua DB**.

## 3. Kloning dan konfigurasi
```bash
git clone <URL-REPO>.git && cd bdl-kelompok1-nosql-benchmark
cp .env.example .env
```
Rapatkan kesepakatan nilai `.env` di grup chat lalu **bekukan**. Catat di `docs/KESEPAKATAN_LINGKUNGAN.md` (buat sendiri; satu paragraf).

## 4. Uji cepat bahwa Docker bekerja
```bash
docker run --rm hello-world
docker compose config          # harus mencetak YAML tanpa error; periksa nilai cpus/mem_limit
```

## 5. Membangun kontainer klien dan dataset
```bash
docker compose build bench
docker compose run --rm bench python dataset/generate_dataset.py
```
Keluaran harus berisi `[OK] 100000 record` dan **SHA-256**. SHA-256 **harus sama** di semua laptop
(karena seed tetap). Bila berbeda, versi Python/numpy berbeda — komunikasikan ke Josef.
Commit `dataset/dataset_manifest.json` (kecil), bukan CSV-nya.

## 6. Port yang dipakai
| Port | Layanan |
|---|---|
| 9042 | Cassandra CQL |
| 9090 | HBase Thrift |
| 16010 | HBase Master UI → buka `http://localhost:16010` untuk screenshot |
