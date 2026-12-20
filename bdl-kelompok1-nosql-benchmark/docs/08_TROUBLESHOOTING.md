# 08 — Troubleshooting

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `docker compose up -d cassandra` tidak pernah `healthy` | RAM kurang / JVM OOM | `docker logs bdl_cassandra`; naikkan `DB_MEM` atau turunkan `DB_HEAP` (jaga HEAP < ½ MEM) **untuk kedua DB** |
| Cassandra: `OperationTimedOut` saat bulk load | Konkurensi terlalu tinggi untuk laptop | jalankan dengan `--extra --concurrency 32` (catat & terapkan konsisten) |
| Cassandra: `nodetool` error `Connection refused` | Node belum selesai start | tunggu `healthy`, ulangi |
| `cqlsh` `COUNT(*)` timeout | default 10 detik | `cqlsh --request-timeout=300 -e ...` |
| Build HBase gagal pada `curl ... archive.apache.org` | versi tidak ada / jaringan | cek https://archive.apache.org/dist/hbase/ ; ganti `HBASE_VERSION` di `.env` ke versi 2.5.x yang ada; ulangi `docker compose build hbase` |
| HBase healthy tapi benchmark: `TTransportException` | Thrift belum siap / protokol | `docker logs bdl_hbase`; tunggu; skrip mencoba ulang 60× |
| HBase `hbase shell` mengeluh JAVA_HOME | variabel tidak tersedia | `docker exec -it bdl_hbase bash -c 'echo $JAVA_HOME'`; image Temurin seharusnya mengisi `JAVA_HOME` |
| HBase Web UI tidak terbuka di `localhost:16010` | Master belum siap / port bentrok | tunggu; `docker compose ps`; ubah mapping port di compose |
| Pengukuran disk HBase kosong (`flushed_kb: 0`) | path data berbeda | `docker exec bdl_hbase find /hbase-data -maxdepth 4 -name "ai_corpus*"`; sesuaikan path pada `measure_storage()` di `scripts/run_experiment.py` |
| `docker compose` tidak mengenali `cpus:` | Compose versi lama | perbarui Docker Desktop (Compose v2) |
| Hasil sangat berfluktuasi | aplikasi lain berjalan, laptop panas, mode hemat daya | tutup aplikasi, colokkan charger, mode performa, ulangi |
| `run_experiment.py`: `docker: command not found` | Docker tidak di PATH | buka Docker Desktop; jalankan dari terminal baru |
| `SHA-256` dataset berbeda antar-anggota | versi Python/numpy berbeda | bandingkan `docker compose run --rm bench python -V`; jalankan generator **di kontainer** (bukan Python host) |
| Port 9042/9090 dipakai | proses lain | `docker ps -a`; hentikan yang bentrok; ubah mapping port |
| Hapus semua dan mulai bersih | | `docker compose --profile cassandra --profile hbase --profile tools down -v` (menghapus volume data!) |

> **Penting untuk laporan**: setiap masalah nyata yang Anda alami dan cara menyelesaikannya adalah bahan **Bab 6 (Kendala)**. Catat sambil jalan.
> Catatan kejujuran: konfigurasi HBase dan skrip dalam repo ini belum diuji pada Docker nyata oleh penyusun templat; jika ada langkah yang gagal,
> perbaiki, commit perbaikannya, dan catat sebagai kendala — itu valid dan menunjukkan kontribusi.
