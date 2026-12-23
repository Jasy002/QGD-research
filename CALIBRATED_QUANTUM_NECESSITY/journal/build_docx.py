#!/usr/bin/env python3
"""Convert MANUSCRIPT.md to a QMI-submittable Word draft (python-docx).

Handles headings, paragraphs, lists, pipe tables, code fences (SES box),
and Figure 1/2 image lines (TIFF -> PNG via Pillow for Word embedding).
Run: python3 build_docx.py -> MANUSCRIPT.docx next to this file.
"""
import re
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "MANUSCRIPT.md"
OUT = HERE / "MANUSCRIPT.docx"
TMP = Path("/data/data/com.termux/files/usr/tmp/opencode/cqn-docx")
TMP.mkdir(parents=True, exist_ok=True)


def add_runs(p, text):
    for part in re.split(r"(\*\*.+?\*\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**"):
            p.add_run(part[2:-2]).bold = True
        elif part.startswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"
        else:
            p.add_run(part)


def main():
    doc = Document()
    for s in doc.styles:
        if s.name.startswith("Heading"):
            s.font.name = "Calibri"
    lines = SRC.read_text().splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                p = doc.add_paragraph()
                r = p.add_run(lines[i]); r.font.name = "Consolas"; r.font.size = Pt(9)
                i += 1
            i += 1; continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            def cells(row):
                return [c.strip() for c in row.strip().strip("|").split("|")]
            rows = [cells(s)]; i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            ncol = max(len(r) for r in rows)
            tbl = doc.add_table(rows=0, cols=ncol)
            tbl.style = "Table Grid"
            for ri, r in enumerate(rows):
                cells_out = tbl.add_row().cells
                for ci in range(ncol):
                    cells_out[ci].text = (r + [""] * ncol)[ci].replace("**", "").replace("`", "")
                    for par in cells_out[ci].paragraphs:
                        for run in par.runs:
                            run.font.size = Pt(9)
                            if ri == 0:
                                run.bold = True
            doc.add_paragraph()
            continue
        if s.startswith("!["):
            m = re.search(r"\(([^)]+)\)", s)
            cap = re.match(r"!\[([^\]]*)\]", s)
            caption = cap.group(1) if cap else "Figure"
            tiff = HERE / "figures_tiff" / ("fig1_floors.tiff" if "Figure 1" in caption else "fig2_margins.tiff")
            png = TMP / (tiff.stem + ".png")
            Image.open(tiff).convert("RGB").save(png)
            doc.add_picture(str(png), width=Inches(6.0))
            doc.paragraphs[-1].alignment = 1
            p = doc.add_paragraph(); r = p.add_run(caption); r.italic = True; r.font.size = Pt(10)
            i += 1; continue
        if s.startswith("# "):
            doc.add_heading(s[2:].replace("**", ""), level=0); i += 1; continue
        if s.startswith("## "):
            doc.add_heading(s[3:], level=1); i += 1; continue
        if s.startswith("### "):
            doc.add_heading(s[4:], level=2); i += 1; continue
        if s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet"); add_runs(p, s[2:]); i += 1; continue
        if s in ("", "---"):
            i += 1; continue
        para = [s]; i += 1
        while i < len(lines):
            nx = lines[i].strip()
            if not nx or nx.startswith(("#", "-", "|", "!", "```")):
                break
            para.append(nx); i += 1
        add_runs(doc.add_paragraph(), " ".join(para))
    doc.save(str(OUT))
    print(f"wrote {OUT} ({OUT.stat().st_size//1024} KiB)")


if __name__ == "__main__":
    main()
