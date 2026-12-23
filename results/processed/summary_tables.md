# Ringkasan hasil (rata-rata ± simpangan baku sampel, n = jumlah run)

## Throughput (operasi/detik)

| Operasi                 | Cassandra     | HBase           |
|:------------------------|:--------------|:----------------|
| Insert / bulk load      | 555.4 ± 105.5 | 4556.7 ± 1380.9 |
| Read by key             | 278.3 ± 30.9  | 298.8 ± 43.4    |
| Query filter + agregasi | 0.4 ± 0.1     | 1.7 ± 0.3       |
| Update                  | 346.3 ± 171.5 | 336.3 ± 26.9    |

## Latensi rata-rata (ms)

| Operasi                 | Cassandra          | HBase             |
|:------------------------|:-------------------|:------------------|
| Read by key             | 3.341 ± 0.349      | 3.335 ± 0.510     |
| Query filter + agregasi | 2851.534 ± 499.125 | 596.869 ± 110.482 |
| Update                  | 3.716 ± 2.545      | 2.981 ± 0.231     |

## Latensi p95 (ms)

| Operasi                 | Cassandra          | HBase              |
|:------------------------|:-------------------|:-------------------|
| Read by key             | 5.765 ± 0.933      | 5.555 ± 0.801      |
| Query filter + agregasi | 1919.709 ± 354.966 | 1416.854 ± 461.038 |
| Update                  | 7.907 ± 7.564      | 4.406 ± 0.589      |

## Latensi p99 (ms)

| Operasi                 | Cassandra             | HBase               |
|:------------------------|:----------------------|:--------------------|
| Read by key             | 10.551 ± 1.653        | 13.291 ± 3.706      |
| Query filter + agregasi | 60553.297 ± 11294.771 | 1993.469 ± 1106.508 |
| Update                  | 21.732 ± 24.935       | 7.711 ± 2.069       |

## Waktu bulk load, indeks, penyimpanan, memori

| Metrik                                     | Cassandra      | HBase          |
|:-------------------------------------------|:---------------|:---------------|
| Waktu insert massal 100.000 record (detik) | 184.23 ± 33.17 | 23.42 ± 7.39   |
| Waktu pembuatan indeks sekunder (detik)    | 21.82 ± 3.88   |      N/A       |
| Ukuran penyimpanan setelah flush (MB)      | 47.3 ± 0.0     | 94.8 ± 0.0     |
| Ukuran penyimpanan setelah compaction (MB) | -              | -              |
| Memori puncak kontainer (MiB)              | 2514.6 ± 45.7  | 1340.4 ± 172.9 |
| Memori rata-rata kontainer (MiB)           | 2441.4 ± 54.1  | 1066.0 ± 42.4  |
| CPU rata-rata kontainer (%)                | 93.9 ± 5.4     | 135.0 ± 4.2    |

_n terkecil per metrik = 3. Simpangan baku sampel (ddof=1). Format: rata-rata ± simpangan baku._
