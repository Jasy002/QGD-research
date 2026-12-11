"""Q1-020: data-driven comparison of the manuscript variants.

Extracts paragraph text from each DOCX (and the canonical markdown), normalises it,
and computes a coverage matrix: what fraction of each document's substantive
paragraphs (>= 60 chars after normalisation) appear verbatim in every other document.
Also lists the paragraphs unique to A or B that are missing from the merged drafts.

Outputs: Q1_UPGRADE/results/q1_020_manuscript_coverage.json and a markdown report on stdout.
"""
from __future__ import annotations

import json
import os
import re

import docx

ROOT = r"C:\AristotleProjects\drug000_full\output-final_aristotle"
OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"

FILES = {
    "A_original": os.path.join(ROOT, "QGD_Delta_Manuscript", "02_FINAL_MANUSCRIPT.docx"),
    "A_updated_2026-11-12": os.path.join(ROOT, "QGD_Delta_Manuscript", "02_FINAL_MANUSCRIPT_UPDATED_2026-11-12.docx"),
    "B_QGD_Delta_Final": os.path.join(ROOT, "QGD_Delta_Final", "02_FINAL_MANUSCRIPT.docx"),
    "CONS_review_draft": os.path.join(ROOT, "QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx"),
    "CORR_review_draft": os.path.join(ROOT, "QGD_DELTA_CORRECTED_REVIEW_DRAFT.docx"),
    "CAND_final_candidate": os.path.join(ROOT, "QGD_DELTA_FINAL_MANUSCRIPT_CANDIDATE.docx"),
}
MD = os.path.join(ROOT, "QGD_Delta_Manuscript", "01_FINAL_MANUSCRIPT.md")


def norm(t: str) -> str:
    t = re.sub(r"\s+", " ", t).strip().lower()
    return t


def docx_paras(path: str) -> list[str]:
    d = docx.Document(path)
    return [p.text for p in d.paragraphs if len(norm(p.text)) >= 60]


def md_paras(path: str) -> list[str]:
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if len(norm(line)) >= 60 and not line.startswith(("#", "|", "```", "<!--")):
            out.append(line)
    return out


def main() -> None:
    os.makedirs(OUTDIR, exist_ok=True)
    docs: dict[str, set[str]] = {}
    counts: dict[str, int] = {}
    for name, path in FILES.items():
        paras = [norm(p) for p in docx_paras(path)]
        docs[name] = set(paras)
        counts[name] = len(paras)
    md = [norm(p) for p in md_paras(MD)]
    docs["MD_01_FINAL"] = set(md)
    counts["MD_01_FINAL"] = len(md)

    names = list(docs)
    matrix = {a: {b: round(len(docs[a] & docs[b]) / len(docs[a]), 3) for b in names} for a in names}

    print(f"substantive paragraphs per document: {counts}")
    print()
    print("| source \\ covered by | " + " | ".join(n[:14] for n in names) + " |")
    print("|---" * (len(names) + 1) + "|")
    for a in names:
        print(f"| {a} | " + " | ".join(f"{matrix[a][b]:.3f}" for b in names) + " |")

    # paragraphs unique to A or B, missing from the merged drafts
    a, b = docs["A_original"], docs["B_QGD_Delta_Final"]
    merged = docs["CORR_review_draft"] | docs["CONS_review_draft"] | docs["CAND_final_candidate"]
    uniq_a = a - b - merged
    uniq_b = b - a - merged
    print()
    print(f"paragraphs unique to A and missing from all merged drafts: {len(uniq_a)}")
    print(f"paragraphs unique to B and missing from all merged drafts: {len(uniq_b)}")
    for label, s in (("A-only", uniq_a), ("B-only", uniq_b)):
        for p in sorted(s)[:12]:
            print(f"  [{label}] {p[:150]}")

    json.dump({"counts": counts, "coverage_matrix": matrix,
               "missing_from_merged": {"A_only": len(uniq_a), "B_only": len(uniq_b)}},
              open(os.path.join(OUTDIR, "q1_020_manuscript_coverage.json"), "w"), indent=2)
    with open(os.path.join(OUTDIR, "q1_020_A_only_missing.txt"), "w", encoding="utf-8") as fh:
        for p in sorted(uniq_a):
            fh.write(p + "\n")
    with open(os.path.join(OUTDIR, "q1_020_B_only_missing.txt"), "w", encoding="utf-8") as fh:
        for p in sorted(uniq_b):
            fh.write(p + "\n")


if __name__ == "__main__":
    main()
