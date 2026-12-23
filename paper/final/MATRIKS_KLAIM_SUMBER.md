# Matriks Klaim-ke-Sumber — Paper JICSA

| Bagian | Klaim Utama | Kunci Referensi (`report/referensi_tim.bib`) | Jenis Bukti |
|---|---|---|---|
| 1. Introduction | AI pipelines need heterogeneous storage beyond static relational tables | `mouhiha2025nosql`, `prasetio2026rag` | Jurnal 2025–2026 (Crossref) |
| 1. Introduction | Cassandra & HBase share LSM-tree & Bigtable lineage with different topologies | `oneil1996lsm`, `chang2008bigtable`, `lakshman2010cassandra`, `tsai2022hbase` | Klasik + Jurnal 2022 |
| 2.1 Wide-column | HBase multi-versioning & Hadoop/Spark analytics integration | `tsai2022hbase`, `razavi2021bigdata` | Jurnal 2021–2022 |
| 2.1 Wide-column | Cassandra timed causal consistency & adaptive column-family schemas | `sharifaldin2026cassandra`, `hafiane2026column`, `mouhiha2026clustering` | Jurnal 2026 |
| 2.2 Benchmarking | YCSB workload baselines & configuration/energy sensitivity | `cooper2010ycsb`, `rita2024nosql`, `acss2025cassandra`, `azhir2022hadoop`, `hein2021nosql` | Klasik + Jurnal 2021–2025 |
| 2.3 LSM-tree | Partial MemTable flush, parallel filter/index reads, compaction & disk profiling | `jeon2023lsm`, `han2023lsm`, `lee2025lsm`, `zhao2026lsm`, `chandramohan2025cassandra` | Jurnal 2023–2026 |
| 2.4 AI / RAG | Hybrid polyglot persistence, IoT/cloud logging, real-time ML, KG, & RAG | `sharqi2026hybrid`, `ariyani2022cassandra`, `jia2026cloud`, `thirugnanasammandamoorthi2026rt`, `tiddi2022kg`, `falaq2025rag`, `prasetio2026rag` | Jurnal 2022–2026 |
| 3–4 Results | All throughput, latency, median/IQR/outlier, disk, RAM, CPU numbers | `results/raw/*/run*.json`, `run*_latencies.csv`, `environment.txt` | Data eksperimen asli (Jalur B) |
