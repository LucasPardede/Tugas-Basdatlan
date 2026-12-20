# Bahan Dimensi 1–7 (poin bantu — BUKAN teks final)

> Ini kerangka poin umum agar Anda tahu **apa yang dicari**. Setiap poin **wajib** diverifikasi dan dikutip dari dokumentasi resmi/jurnal
> pada versi yang dipakai (Cassandra 4.1, HBase 2.5.x) lalu **ditulis ulang dengan kata sendiri** (Turnitin!). Tandai `[CEK]` sampai terverifikasi.

| Dim. | Apache Cassandra — poin yang dibahas | Apache HBase — poin yang dibahas |
|---|---|---|
| 1 Tujuan & latar belakang | Dikembangkan di Facebook untuk pencarian inbox (Lakshman & Malik, 2010) [CEK]; gabungan ide Dynamo (distribusi) & Bigtable (model data); jadi proyek Apache; target: skala besar, tanpa *single point of failure* | Terinspirasi Bigtable Google (Chang dkk., 2008) [CEK]; berjalan di atas ekosistem Hadoop/HDFS; target: tabel sangat besar, akses baca/tulis acak real-time [CEK sejarah & pengembang] |
| 2 Model data | Wide-column: keyspace → tabel → partition key + clustering columns; skema ditetapkan (CQL), kolom dapat ditambah | Wide-column: tabel → row key → column family → qualifier; family ditetapkan, qualifier bebas (schema-flexible); multiversi bertimestamp |
| 3 Penyimpanan & arsitektur | LSM-tree (commit log, memtable, SSTable, compaction); **peer-to-peer tanpa master**, ring konsisten hashing, replikasi antar-node, vnodes | LSM-tree (WAL, MemStore, HFile, compaction); arsitektur **master–RegionServer**; data dibagi ke *region*, bergantung ZooKeeper & HDFS [CEK] |
| 4 Bahasa query & API | CQL (mirip SQL, tanpa join), indeks sekunder/SAI [CEK versi], agregasi dasar, driver resmi (Python, Java) | Java API, shell, Thrift/REST; scan + filter; tanpa SQL native (Phoenix opsional); agregasi lewat coprocessor/klien |
| 5 Konsistensi & transaksi | AP pada CAP [CEK]; *tunable consistency* (ONE, QUORUM, ALL); tanpa ACID multi-baris penuh; lightweight transactions (Paxos) untuk kondisional | CP condong konsistensi kuat per baris [CEK]; atomik pada level baris; tanpa transaksi multi-baris umum |
| 6 Skalabilitas & ketersediaan | Skala horizontal dengan menambah node; tanpa SPOF; RF dan *hinted handoff/repair* | Skala horizontal via split region; master HA perlu konfigurasi; bergantung ketersediaan HDFS/ZooKeeper; pemulihan via WAL replay |
| 7 Ekosistem & operasional | Lisensi Apache 2.0; layanan terkelola (mis. Astra DB, Amazon Keyspaces) [CEK]; driver Python; integrasi Spark | Lisensi Apache 2.0; terkelola via distribusi Hadoop/cloud [CEK]; klien Python via Thrift (happybase); integrasi Spark/MapReduce |
| 8 Performansi | **dari eksperimen kita** (Bab 4) | **dari eksperimen kita** (Bab 4) |

## Pertanyaan yang sering diajukan penguji (siapkan jawaban)
1. Mengapa Cassandra masuk kategori AP dan HBase CP? Apa artinya bagi sistem AI yang butuh data terbaru?
2. Mengapa write LSM-tree cepat, dan apa harga yang dibayar saat read (read amplification)?
3. Mengapa query filter pada HBase lambat tanpa indeks sekunder, dan apa solusinya?
4. Mengapa hasil kita berbeda dari literatur (1 node Docker vs klaster)?
5. Basis data mana yang Anda rekomendasikan untuk feature store vs memori agen, dan mengapa?
