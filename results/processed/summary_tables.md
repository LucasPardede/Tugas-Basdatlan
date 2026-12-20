# Ringkasan hasil (rata-rata ± simpangan baku sampel, n = jumlah run)

## Throughput (operasi/detik)

| Operasi                 | Cassandra      | HBase            |
|:------------------------|:---------------|:-----------------|
| Insert / bulk load      | 5852.8 ± 498.4 | 21215.6 ± 1942.2 |
| Read by key             | 1429.6 ± 115.2 | 1578.9 ± 104.6   |
| Query filter + agregasi | 5.1 ± 0.5      | 4.6 ± 0.1        |
| Update                  | 2365.4 ± 58.7  | 1852.7 ± 40.4    |

## Latensi rata-rata (ms)

| Operasi                 | Cassandra        | HBase           |
|:------------------------|:-----------------|:----------------|
| Read by key             | 0.701 ± 0.059    | 0.634 ± 0.042   |
| Query filter + agregasi | 196.364 ± 17.577 | 216.958 ± 4.202 |
| Update                  | 0.422 ± 0.011    | 0.539 ± 0.012   |

## Latensi p95 (ms)

| Operasi                 | Cassandra        | HBase            |
|:------------------------|:-----------------|:-----------------|
| Read by key             | 1.102 ± 0.141    | 1.162 ± 0.056    |
| Query filter + agregasi | 226.751 ± 32.816 | 292.227 ± 23.608 |
| Update                  | 0.630 ± 0.047    | 0.919 ± 0.077    |

## Latensi p99 (ms)

| Operasi                 | Cassandra         | HBase            |
|:------------------------|:------------------|:-----------------|
| Read by key             | 1.457 ± 0.222     | 1.794 ± 0.093    |
| Query filter + agregasi | 904.085 ± 211.496 | 360.362 ± 49.896 |
| Update                  | 0.882 ± 0.148     | 1.315 ± 0.113    |

## Waktu bulk load, indeks, penyimpanan, memori

| Metrik                                     | Cassandra    | HBase         |
|:-------------------------------------------|:-------------|:--------------|
| Waktu insert massal 100.000 record (detik) | 17.17 ± 1.40 | 4.74 ± 0.41   |
| Waktu pembuatan indeks sekunder (detik)    | 5.11 ± 0.66  | 0.00 ± 0.00   |
| Ukuran penyimpanan setelah flush (MB)      | 47.3 ± 0.0   | 94.8 ± 0.0    |
| Ukuran penyimpanan setelah compaction (MB) | 77.5 ± 26.5  | 125.6 ± 54.7  |
| Memori puncak kontainer (MiB)              | 2514.6 ± 8.5 | 1038.2 ± 97.8 |
| Memori rata-rata kontainer (MiB)           | 2479.2 ± 3.1 | 942.1 ± 117.7 |
| CPU rata-rata kontainer (%)                | 129.7 ± 9.0  | 129.2 ± 18.2  |

_n terkecil per metrik = 3. Simpangan baku sampel (ddof=1). Format: rata-rata ± simpangan baku._
