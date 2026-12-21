#!/usr/bin/env python3
"""Render MIDTERM_REPORT.md to a draft PDF (reportlab, stdlib md subset).

This is a plain-format draft render for review; apply the institute
template (front matter from ../INPUTS.md) for the submission copy.
Run: python3 build_pdf.py  ->  MIDTERM_REPORT.pdf next to this file.
"""
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (HRFlowable, ListFlowable, ListItem,
                                PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

HERE = Path(__file__).resolve().parent
SRC = HERE / "MIDTERM_REPORT.md"
OUT = HERE / "MIDTERM_REPORT.pdf"

TRANS = {"≤": "<=", "≥": ">=", "→": "->", "⊆": "<=", "∈": "in", "φ": "phi",
         "·": "-", "—": "-", "–": "-", "×": "x", "≈": "~", "Δ": "Delta",
         "μ": "mu", "√": "sqrt", "₂": "2", "₁": "1", "₀": "0", "⁺": "+",
         "⁻": "-", "hat": "hat", "┃": "|"}


def clean(s):
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"[Figure: \1]", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    for k, v in TRANS.items():
        s = s.replace(k, v)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.encode("latin-1", "ignore").decode("latin-1")


def build():
    ss = getSampleStyleSheet()
    title = ParagraphStyle("T2", parent=ss["Title"], fontSize=19, alignment=TA_CENTER)
    h1 = ParagraphStyle("H1", parent=ss["Heading1"], fontSize=15, spaceBefore=14, spaceAfter=6)
    h2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=12.5, spaceBefore=10, spaceAfter=4)
    h3 = ParagraphStyle("H3", parent=ss["Heading3"], fontSize=11, spaceBefore=8, spaceAfter=3)
    body = ParagraphStyle("B", parent=ss["BodyText"], fontSize=10.5, leading=14.5, spaceAfter=5)
    mono = ParagraphStyle("M", parent=ss["Code"], fontSize=8.5, leading=11, leftIndent=10)
    cell = ParagraphStyle("C", parent=ss["BodyText"], fontSize=8.2, leading=10.5)
    cellh = ParagraphStyle("CH", parent=cell, fontName="Helvetica-Bold")

    story, lines = [], SRC.read_text().splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(clean(lines[i])); i += 1
            story.append(Spacer(1, 4))
            for b in block:
                story.append(Paragraph(b.replace(" ", "&nbsp;") or "&nbsp;", mono))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            rows = []
            def cells(row):
                return [c.strip() for c in row.strip().strip("|").split("|")]
            rows.append(cells(ln)); i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            ncol = max(len(r) for r in rows)
            data = [[Paragraph(clean(c), cellh if ri == 0 else cell)
                      for c in (r + [""] * ncol)[:ncol]] for ri, r in enumerate(rows)]
            t = Table(data, colWidths=[16.6 * cm / ncol] * ncol, repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3B57")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF2F7")]),
            ]))
            story.append(t); story.append(Spacer(1, 6))
            continue
        if s.startswith("# "):
            story.append(Paragraph(clean(s[2:]), title)); i += 1; continue
        if s.startswith("## "):
            story.append(Paragraph(clean(s[3:]), h1)); i += 1; continue
        if s.startswith("### "):
            story.append(Paragraph(clean(s[4:]), h2)); i += 1; continue
        if s.startswith("#### "):
            story.append(Paragraph(clean(s[5:]), h3)); i += 1; continue
        if s in ("---", "***", ""):
            if s:
                story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#BBBBBB")))
            i += 1; continue
        if s.startswith("- ") or s.startswith("* "):
            items = []
            while i < len(lines) and lines[i].strip().startswith(("- ", "* ")):
                items.append(ListItem(Paragraph(clean(lines[i].strip()[2:]), body)))
                i += 1
            story.append(ListFlowable(items, bulletType="bullet", leftIndent=14))
            continue
        if s.startswith("> "):
            story.append(Paragraph(clean(s[2:]), body)); i += 1; continue
        # paragraph: join until blank/heading/table/list
        para = [s]; i += 1
        while i < len(lines):
            nx = lines[i].strip()
            if not nx or nx.startswith(("#", "-", "|", ">", "```")):
                break
            para.append(nx); i += 1
        story.append(Paragraph(clean(" ".join(para)), body))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8); canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(2 * cm, 1.1 * cm, "CQN midterm thesis (draft render) — apply institute template for submission")
        canvas.drawRightString(A4[0] - 2 * cm, 1.1 * cm, f"p. {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(str(OUT), pagesize=A4,
                            leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                            title="Calibrated Quantum Necessity — Midterm Thesis (draft)")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"wrote {OUT} ({OUT.stat().st_size//1024} KiB)")


if __name__ == "__main__":
    build()
