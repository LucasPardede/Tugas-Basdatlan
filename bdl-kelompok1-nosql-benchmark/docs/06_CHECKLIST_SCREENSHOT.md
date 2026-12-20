# 06 — Checklist Screenshot (nama berkas baku)

Aturan: simpan PNG ke folder yang ditunjuk, **tepat dengan nama di tabel**. Di templat laporan tiap kotak "TEMPEL SCREENSHOT" memuat
nama berkas yang sama, jadi Anda tinggal klik kotak → *Insert → Pictures*. Pastikan di setiap gambar **terlihat**:
(1) perintah yang diketik, (2) keluarannya utuh, (3) jam/tanggal atau nama pengguna bila memungkinkan. Teks harus terbaca saat dicetak.
Tip: Windows `Win+Shift+S`; perbesar font terminal (Ctrl + `+`) sebelum memotret; ukuran ≤ 1 MB.

## A. Cassandra — Lucas → `screenshots/cassandra/`
| ID | Nama berkas | Perintah | Yang harus terlihat | Bab laporan |
|---|---|---|---|---|
| C01 | `C01_versi_docker.png` | `docker version` · `docker compose version` | versi Client & Server | 4.1 |
| C02 | `C02_compose_ps_healthy.png` | `docker compose ps` | `bdl_cassandra` **healthy**, port 9042 | 4.2 |
| C03 | `C03_batas_sumber_daya.png` | `docker inspect bdl_cassandra --format "NanoCpus=… Memory=…"` + `docker stats --no-stream bdl_cassandra` | NanoCpus=2e9, Memory=4 GiB, MEM LIMIT | 4.1 |
| C04 | `C04_nodetool_status.png` | `nodetool version` · `nodetool status` | versi Cassandra, status **UN** | 4.2 |
| C05 | `C05_dataset_manifest.png` | `generate_dataset.py` + `cat dataset/dataset_manifest.json` | 100000 record, SHA-256 | 4.3 |
| C06 | `C06_run1_konsol.png` | akhir keluaran run 1 | 4 operasi + `[SAVED]` | 4.6 |
| C07 | `C07_run2_konsol.png` | run 2 | idem | 4.6 |
| C08 | `C08_run3_konsol.png` | run 3 | idem | 4.6 |
| C09 | `C09_docker_stats_saat_benchmark.png` | `docker stats bdl_cassandra` saat berjalan | MEM USAGE / CPU % | 4.6 |
| C10 | `C10_verifikasi_count.png` | `cqlsh -e "SELECT COUNT(*) FROM bdl.ai_corpus;"` | **100000** | 4.6 |
| C11 | `C11_contoh_baris.png` | `SELECT … LIMIT 5` | 5 baris data | 4.3 |
| C12 | `C12_skema_tabel.png` | `DESCRIBE TABLE bdl.ai_corpus;` | kolom + indeks | 4.2 |
| C13 | `C13_tablestats.png` | `nodetool tablestats bdl.ai_corpus` | Space used | 4.6 |

## B. HBase — Angga → `screenshots/hbase/`
| ID | Nama berkas | Perintah | Yang harus terlihat | Bab |
|---|---|---|---|---|
| H01 | `H01_versi_docker.png` | `docker version` · `docker compose version` | versi | 4.1 |
| H02 | `H02_compose_ps_healthy.png` | `docker compose ps` | `bdl_hbase` **healthy**, port 9090, 16010 | 4.2 |
| H03 | `H03_batas_sumber_daya.png` | `docker inspect bdl_hbase …` + `docker stats --no-stream` | **sama dengan C03** | 4.1 |
| H04 | `H04_versi_hbase.png` | `hbase version` · `status 'simple'` | versi HBase | 4.2 |
| H05 | `H05_webui_master.png` | browser `http://localhost:16010` | Master + 1 RegionServer | 4.2 |
| H06–H08 | `H06_run1_konsol.png` … `H08_run3_konsol.png` | akhir keluaran run 1–3 | 4 operasi + `[SAVED]` | 4.6 |
| H09 | `H09_docker_stats_saat_benchmark.png` | `docker stats bdl_hbase` | MEM/CPU | 4.6 |
| H10 | `H10_verifikasi_count.png` | `count 'ai_corpus', INTERVAL => 50000` | **100000** | 4.6 |
| H11 | `H11_describe_tabel.png` | `describe 'ai_corpus'` | column family `d` | 4.2 |
| H12 | `H12_contoh_scan.png` | `scan … LIMIT => 3` | baris data | 4.3 |
| H13 | `H13_webui_tabel.png` | Web UI → Tables → `ai_corpus` | region & ukuran | 4.6 |

## C. Bersama → `screenshots/shared/`
| ID | Nama berkas | Isi | Bab |
|---|---|---|---|
| S01 | `S01_tabel_ringkasan.png` | keluaran `aggregate_results.py` | 4.7 |
| S02 | `S02_grafik_*.png` (opsional) | grafik dari `results/figures/` (gunakan berkas `gr_*.png` aslinya di laporan) | 4.7 |
| S03 | `S03_pull_request_merged.png` | PR yang sudah di-merge | Lampiran |
| S04 | `S04_riwayat_commit_kontributor.png` | GitHub → Insights → Contributors / commit log | Bab 7 |
| S05 | `S05_struktur_repo.png` | halaman utama repo GitHub | Lampiran |
| S06 | `S06_environment_txt.png` | isi `environment.txt` tiap DB berdampingan | 4.1 |

## D. Catatan keamanan screenshot
Jangan memperlihatkan token GitHub, e-mail pribadi, atau data pribadi lain. Dataset ini sintetis, jadi aman ditampilkan.
