#!/usr/bin/env python3
"""
Pembangkit dataset ai_corpus (deterministik, seed tetap).

Skenario: korpus tanya-jawab layanan akademik kampus untuk chatbot RAG, lengkap dengan
metadata dan vektor embedding. Setiap record:
  doc_id, category, label, text, score, created_at, embedding

CATATAN INTEGRITAS AKADEMIK (wajib ditulis di laporan & paper):
  * Teks dibangkitkan dari templat dan embedding dibangkitkan secara acak terstruktur
    (pusat kategori + derau Gaussian). Ini data SINTETIS, bukan keluaran model embedding nyata.
  * Dataset sintetis diperbolehkan SEBAGAI MASUKAN benchmark selama diungkapkan jujur.
    Yang dilarang adalah merekayasa HASIL eksperimen.
  * Jika ingin embedding nyata, lihat opsi --real-embeddings (butuh sentence-transformers).

Contoh:
  python dataset/generate_dataset.py --n 100000 --dim 64 --seed 42
"""
import argparse, csv, hashlib, json, random, time
from pathlib import Path
import numpy as np

CATEGORIES = ["akademik", "keuangan", "kemahasiswaan", "magang", "perpustakaan",
              "asrama", "beasiswa", "kemahasiswaan_lab", "wisuda", "layanan_it"]
SUBJECTS = ["pendaftaran mata kuliah", "pembayaran uang kuliah", "pengajuan cuti akademik",
            "jadwal ujian", "peminjaman ruangan", "permohonan surat keterangan aktif",
            "pengambilan transkrip nilai", "pendaftaran magang", "perpanjangan peminjaman buku",
            "pengajuan beasiswa", "pengurusan wisuda", "reset akun e-learning",
            "pergantian kamar asrama", "konsultasi dosen wali", "pendaftaran organisasi mahasiswa",
            "akses jaringan kampus", "peminjaman alat laboratorium", "pengajuan remedial"]
ASPECTS = ["syarat dan ketentuan", "tenggat waktu", "prosedur langkah demi langkah",
           "dokumen yang diperlukan", "biaya yang berlaku", "pihak yang dihubungi",
           "kendala yang sering terjadi", "contoh kasus", "jam layanan", "tautan formulir"]
TEMPLATES = [
    "Bagaimana {a} untuk {s} di Institut Teknologi Del? Mahasiswa perlu memeriksa {a} secara berkala melalui portal resmi.",
    "Informasi {a} terkait {s}: pastikan data pribadi sudah diperbarui sebelum mengajukan permohonan kepada bagian layanan.",
    "Mahasiswa bertanya mengenai {s}. Jawaban mencakup {a} serta rujukan ke peraturan akademik yang berlaku pada semester berjalan.",
    "Panduan {s}: jelaskan {a}, sertakan batas waktu pengajuan, dan arahkan pengguna ke unit yang bertanggung jawab.",
]

def build_rows(n, dim, seed):
    rng = random.Random(seed)
    nrng = np.random.default_rng(seed)
    centers = nrng.normal(size=(len(CATEGORIES), dim))
    base_epoch = 1_735_689_600  # 1 Jan 2025 (UTC), nilai tetap agar deterministik
    for i in range(1, n + 1):
        ci = rng.randrange(len(CATEGORIES))
        text = rng.choice(TEMPLATES).format(a=rng.choice(ASPECTS), s=rng.choice(SUBJECTS))
        text = f"[{i}] {text}"
        vec = centers[ci] + 0.5 * nrng.normal(size=dim)
        vec = vec / np.linalg.norm(vec)
        yield {
            "doc_id": f"doc_{i:07d}",
            "category": CATEGORIES[ci],
            "label": rng.randint(0, 1),
            "text": text,
            "score": round(rng.random(), 6),
            "created_at": base_epoch + rng.randint(0, 365 * 24 * 3600),
            "embedding": ",".join(f"{x:.5f}" for x in vec),
        }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100000)
    ap.add_argument("--dim", type=int, default=64)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="dataset/data/ai_corpus_100k.csv")
    a = ap.parse_args()
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["doc_id", "category", "label", "text", "score", "created_at", "embedding"])
        w.writeheader()
        for row in build_rows(a.n, a.dim, a.seed):
            w.writerow(row)
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    manifest = {"file": out.name, "records": a.n, "embedding_dim": a.dim, "seed": a.seed,
                "sha256": sha, "size_bytes": out.stat().st_size, "synthetic": True}
    (out.parent.parent / "dataset_manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"[OK] {a.n} record -> {out}  ({out.stat().st_size/1e6:.1f} MB, {time.time()-t0:.1f} detik)")
    print(f"[OK] SHA-256 : {sha}")
    print("[OK] manifest: dataset/dataset_manifest.json  (commit file ini sebagai bukti dataset sama)")

if __name__ == "__main__":
    main()
