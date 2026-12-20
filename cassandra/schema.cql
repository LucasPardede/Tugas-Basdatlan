-- Skema Cassandra untuk dataset ai_corpus (setara dengan tabel HBase 'ai_corpus', CF 'd')
-- Satu node, RF=1 (sama-sama single node seperti HBase standalone).
CREATE KEYSPACE IF NOT EXISTS bdl
  WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};

CREATE TABLE IF NOT EXISTS bdl.ai_corpus (
  doc_id     text PRIMARY KEY,   -- = row key HBase
  category   text,
  label      int,
  text       text,
  score      double,
  created_at bigint,
  embedding  text                -- vektor 64-dim sebagai string "0.1234,-0.5678,..."
);
