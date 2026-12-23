#!/usr/bin/env python3
"""Automated final quality audit for BDL Kelompok 1 deliverables."""
import json
import re
from pathlib import Path
from docx import Document

REPO = Path(__file__).resolve().parents[1]
LAP_DOCX = REPO / "report" / "final" / "BDL_Kelompok1_Laporan.docx"
LAP_PDF = REPO / "report" / "final" / "BDL_Kelompok1_Laporan.pdf"
PAP_DOCX = REPO / "paper" / "final" / "BDL_Kelompok1_PaperJICSA.docx"
PAP_PDF = REPO / "paper" / "final" / "BDL_Kelompok1_PaperJICSA.pdf"
BIB = REPO / "report" / "referensi_tim.bib"


def extract_text(docx_path: Path) -> str:
    doc = Document(str(docx_path))
    parts = [p.text for p in doc.paragraphs]
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(parts)


def main():
    checks = []

    def add(name, status, detail):
        checks.append((name, status, detail))

    # 1. File existence
    for lbl, p in [
        ("Laporan DOCX", LAP_DOCX),
        ("Laporan PDF", LAP_PDF),
        ("Paper DOCX", PAP_DOCX),
        ("Paper PDF", PAP_PDF),
        ("referensi_tim.bib", BIB),
    ]:
        add(f"File: {lbl}", "LULUS" if p.exists() else "GAGAL",
            f"{p.stat().st_size:,} bytes" if p.exists() else "TIDAK ADA")

    # 2. Check Laporan key numbers & honesty markers
    if LAP_DOCX.exists():
        lt = extract_text(LAP_DOCX)
        d = Document(str(LAP_DOCX))
        add("Laporan: concurrency_bulk=64 tercatat", "LULUS" if "concurrency_bulk=64" in lt else "GAGAL", "Wajib sesuai run1-3.json")
        add("Laporan: MemTotal 3,47 GiB tercatat", "LULUS" if "3,47 GiB" in lt else "GAGAL", "Ancaman validitas RAM VM")
        add("Laporan: median Cassandra 273,72–328,16", "LULUS" if "273,72" in lt and "328,16" in lt else "GAGAL", "Distribusi query_filter_agg")
        add("Laporan: gambar tertanam", "LULUS" if len(d.inline_shapes) >= 10 else "GAGAL", f"{len(d.inline_shapes)} inline shapes")
        cek_cnt = len(re.findall(r"\[CEK", lt))
        add("Laporan: jumlah penanda [CEK]", "INFO", f"{cek_cnt} item tersisa untuk dilengkapi tim")
        add("Laporan: tidak ada 'Petunjuk (hapus'", "LULUS" if "Petunjuk (hapus" not in lt else "GAGAL", "Bebas teks template")

    # 3. Check Paper JICSA rules
    if PAP_DOCX.exists():
        pt = extract_text(PAP_DOCX)
        d = Document(str(PAP_DOCX))
        # Abstract word count
        m_abs = re.search(r"Abstract\s*\n(.*?)\nKeywords:", pt, re.S)
        abs_words = len(m_abs.group(1).split()) if m_abs else 0
        add("Paper: jumlah kata abstrak (<=300)", "LULUS" if 0 < abs_words <= 300 else "GAGAL", f"{abs_words} kata")
        # Keywords count
        m_kw = re.search(r"Keywords:\s*(.+)", pt)
        kw_cnt = len([k.strip() for k in m_kw.group(1).split(";") if k.strip()]) if m_kw else 0
        add("Paper: jumlah keywords (3-5)", "LULUS" if 3 <= kw_cnt <= 5 else "GAGAL", f"{kw_cnt} keywords")
        # Required sections
        req_secs = ["Introduction", "Related Work", "Methods", "Results", "Discussion",
                    "Conclusion", "Acknowledgments", "Conflict of Interest", "Author Contribution", "References"]
        missing = [s for s in req_secs if s not in pt]
        add("Paper: urutan bagian lengkap", "LULUS" if not missing else "GAGAL", "Lengkap" if not missing else f"Kurang: {missing}")
        add("Paper: gambar tertanam", "LULUS" if len(d.inline_shapes) >= 6 else "GAGAL", f"{len(d.inline_shapes)} inline shapes")
        add("Paper: concurrency 64 tercatat", "LULUS" if "concurrency_bulk = 64" in pt or "concurrency 64" in pt else "GAGAL", "Wajib sesuai run1-3.json")
        add("Paper: pernyataan AI di Acknowledgments", "LULUS" if "AI Disclosure" in pt else "GAGAL", "Wajib ada")
        cek_p = len(re.findall(r"\[CEK", pt))
        add("Paper: jumlah penanda [CEK]", "INFO", f"{cek_p} item tersisa untuk dilengkapi tim")

    # 4. BibTeX stats
    if BIB.exists():
        bt = BIB.read_text(encoding="utf-8")
        entries = re.findall(r"@\w+\{", bt)
        years = [int(y) for y in re.findall(r"year\s*=\s*\{(\d{4})\}", bt)]
        recent = sum(1 for y in years if y >= 2021)
        add("BibTeX: total entri (>20)", "LULUS" if len(entries) > 20 else "GAGAL", f"{len(entries)} entri")
        add("BibTeX: artikel 2021-2026", "INFO", f"{recent}/{len(entries)} ({recent/len(entries)*100:.1f}%) — Paper memakai 22/26 = 84,6%")

    lines = ["# FINAL AUDIT — BDL Kelompok 1 (23 Desember 2026)", "", "| Pemeriksaan | Status | Keterangan |", "|---|---|---|"]
    for n, s, d in checks:
        lines.append(f"| {n} | **{s}** | {d} |")
    out = REPO / "FINAL_AUDIT.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
