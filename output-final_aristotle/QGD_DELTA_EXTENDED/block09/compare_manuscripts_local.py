"""
QGD-Delta local manuscript comparison
Reads two DOCX files locally. No upload/network use; originals are not modified.
Install: py -m pip install python-docx
Run:     py compare_manuscripts_local.py
"""
from pathlib import Path
from collections import Counter
from difflib import SequenceMatcher
import re
import sys

try:
    from docx import Document
except ImportError:
    print("Install dependency with: py -m pip install python-docx")
    sys.exit(1)

ROOT = Path(r"C:\AristotleProjects\drug000_full\output-final_aristotle")
DOC_A = ROOT / "QGD_Delta_Manuscript" / "02_FINAL_MANUSCRIPT.docx"
DOC_B = ROOT / "QGD_Delta_Final" / "02_FINAL_MANUSCRIPT.docx"
OUT = ROOT / "QGD_DELTA_EXTENDED" / "block09" / "manuscript_comparison"

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def read_doc(path):
    doc = Document(path)
    paras = [clean(p.text) for p in doc.paragraphs if clean(p.text)]
    tables = []
    ordered = list(paras)
    for i, table in enumerate(doc.tables, 1):
        rows = [" | ".join(clean(c.text) for c in row.cells) for row in table.rows]
        tables.append((i, rows))
        ordered.append(f"[TABLE {i}]")
        ordered.extend(rows)
    return {"paras": paras, "tables": tables, "all": ordered,
            "words": len(re.findall(r"\b[\w'-]+\b", "\n".join(ordered)))}

def write_lines(path, lines):
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

def is_heading(s):
    return len(s) <= 150 and (
        bool(re.match(r"^(abstract|introduction|background|related work|methods?|methodology|results?|discussion|conclusion|limitations?|references|acknowledg(e)?ments?|supplementary)", s, re.I))
        or bool(re.match(r"^\d+(?:\.\d+)*\.?\s+\S", s))
    )

def number_counts(lines):
    pat = re.compile(r"(?<![A-Za-z])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][-+]?\d+)?%?")
    c = Counter()
    for line in lines:
        c.update(pat.findall(line))
    return c

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for p in (DOC_A, DOC_B):
        if not p.is_file():
            print(f"ERROR: Missing file: {p}")
            sys.exit(2)

    a, b = read_doc(DOC_A), read_doc(DOC_B)
    write_lines(OUT / "manuscript_A_extracted.txt", a["all"])
    write_lines(OUT / "manuscript_B_extracted.txt", b["all"])

    sa, sb = set(a["paras"]), set(b["paras"])
    shared = [x for x in a["paras"] if x in sb]
    only_a = [x for x in a["paras"] if x not in sb]
    only_b = [x for x in b["paras"] if x not in sa]
    write_lines(OUT / "shared_paragraphs.txt", shared)
    write_lines(OUT / "A_only_paragraphs.txt", only_a)
    write_lines(OUT / "B_only_paragraphs.txt", only_b)

    ha = [x for x in a["paras"] if is_heading(x)]
    hb = [x for x in b["paras"] if is_heading(x)]
    na, nb = number_counts(a["all"]), number_counts(b["all"])
    sim = SequenceMatcher(None, "\n".join(a["all"]), "\n".join(b["all"])).ratio()

    r = [
        "# Local Manuscript Comparison Report", "",
        "## Privacy and safety",
        "- Processed locally; this script contains no network or upload code.",
        "- Original DOCX files were read only and were not modified.", "",
        "## File inventory",
        f"- A: `{DOC_A}`",
        f"- B: `{DOC_B}`",
        f"- A: {len(a['paras'])} paragraphs, {len(a['tables'])} tables, {a['words']} words",
        f"- B: {len(b['paras'])} paragraphs, {len(b['tables'])} tables, {b['words']} words",
        f"- Rough whole-text similarity: {sim:.3f}", "",
        "## Heading-like lines (heuristic)",
        "### Manuscript A", *[f"- {x}" for x in ha],
        "### Manuscript B", *[f"- {x}" for x in hb], "",
        "## Exact paragraph overlap",
        f"- Shared: {len(shared)}",
        f"- A-only: {len(only_a)}",
        f"- B-only: {len(only_b)}",
        "- See the three paragraph text files in this folder.", "",
        "## Numeric-token differences",
        "- Literal text-token counts only; this is not a numerical correctness audit.",
        "### Tokens appearing more often in A",
    ]
    r += [f"- `{k}`: {v}" for k, v in sorted((na - nb).items())]
    r += ["### Tokens appearing more often in B"]
    r += [f"- `{k}`: {v}" for k, v in sorted((nb - na).items())]
    r += ["", "## Table inventory", f"- A tables: {len(a['tables'])}", f"- B tables: {len(b['tables'])}"]
    for name, data in (("A", a), ("B", b)):
        r.append(f"### {name}")
        r.extend([f"- Table {i}: {len(rows)} rows" for i, rows in data["tables"]])
    r += [
        "", "## Limitations",
        "- Heading detection is heuristic and needs manual review.",
        "- Exact paragraph matching will treat rewritten equivalents as different.",
        "- Similarity is not a measure of scientific quality or correctness.",
        "- Numeric differences may come from tables, references, formatting, or revisions.",
        "- This script does not verify calculations, citations, methods, statistics, or scientific validity.",
        "- Do not automatically merge based on this report; review the extracted text and claim-evidence matrix.", "",
        f"## Output folder\n`{OUT}`"
    ]
    (OUT / "MANUSCRIPT_COMPARISON_REPORT.md").write_text("\n".join(r) + "\n", encoding="utf-8")
    print("SUCCESS: comparison completed locally.")
    print(f"Report: {OUT / 'MANUSCRIPT_COMPARISON_REPORT.md'}")
    print(f"All outputs: {OUT}")
    print("Original DOCX files were not modified.")

if __name__ == "__main__":
    main()
