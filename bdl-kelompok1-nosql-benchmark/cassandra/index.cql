-- Dibuat SETELAH bulk load agar waktu insert tidak tercampur biaya indeks.
-- Waktu pembuatan indeks dicatat terpisah (create_index_s) dan WAJIB dibahas di laporan.
CREATE INDEX IF NOT EXISTS ai_corpus_category_idx ON bdl.ai_corpus (category);
