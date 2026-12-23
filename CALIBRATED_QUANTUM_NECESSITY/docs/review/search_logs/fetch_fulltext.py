#!/usr/bin/env python3
"""Download arXiv PDFs for core seeds, extract text with pdftotext.

Full texts and extracted snippets stay in /tmp/cqn-lit (not committed).
Committed output: reading_log.json (per-seed pages/chars/headings/keyword
counts only -- enough to audit what was read and where claims are located,
without redistributing publisher/arXiv text beyond metadata).
"""
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TMP = Path("/data/data/com.termux/files/usr/tmp/opencode/cqn-lit")
(TMP / "pdfs").mkdir(parents=True, exist_ok=True)
(TMP / "txt").mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "CQN-LitReview/1.0 (MTech thesis literature review)"}
A = {"a": "http://www.w3.org/2005/Atom"}
TERMS = ["active space", "dynamic correlation", "chemical accuracy", "error floor",
         "bias", "conformal", "exchangeab", "spin-state", "spin crossover",
         "classical hardness", "toffoli", "limitation", "conclusion", "benchmark",
         "matched", "baseline", "selection", "covariate shift"]

TARGETS = [  # seed label -> (verified arxiv id or None)
    ("lee2023", "2208.02199"), ("chan2024", "2407.11235"), ("goings2022", "2202.01244"),
    ("bellonzi2024", "2406.06335"), ("lin2026_sqd", "2609.16558"),
    ("castaldo2026", "2603.19081"), ("reiher2021_uq", "2109.03732"),
    ("simm2016", "1603.08557"), ("legeza2026", "2603.28648"),
    ("hosseini2026", "2603.08883"), ("oh2026", "2604.26813"),
    ("bowles2024", "2403.07059"), ("danaci2026", "2605.21346"),
    ("matsuura2026", "2609.03220"), ("hafid2025", "2504.12893"),
    ("angelopoulos2021", "2107.07511"), ("bates2021_crc", "2208.02814"),
    ("jin2023_selection", "2210.01408"), ("gibbs2021", "1904.06019"),
    ("howquantum2020", "2009.12472"), ("iqpe_wang2023", "2304.09827"),
    ("robust_rpe", "2007.08697"),
    ("ollitrault2020", None), ("lei2018", None), ("cao2019", None),
    ("vonburg2021", None), ("low2019_qubitization", None),
    ("kaufmann2016", None), ("tang2018", None), ("cerezo2022", None),
]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def arxiv_id_by_title(title):
    q = f'ti:"{title}"'
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": 3})
    root = ET.fromstring(fetch(url))
    best, best_sim = None, 0.0
    for e in root.findall("a:entry", A):
        t = " ".join((e.findtext("a:title", namespaces=A, default="") or "").split())
        sim = __import__("difflib").SequenceMatcher(
            None, title.lower(), t.lower()).ratio()
        if sim > best_sim:
            best, best_sim = e, sim
    if best is not None and best_sim >= 0.8:
        aid = best.findtext("a:id", namespaces=A, default="")
        return aid.rsplit("/abs/", 1)[-1].split("v")[0] if "/" in aid else aid, best_sim
    return None, best_sim


def headings_of(txt):
    heads = []
    for line in txt.splitlines():
        s = line.strip()
        if re.match(r"^(\d+(\.\d+)*\.?\s+[A-Z][A-Za-z ]{2,60}|[IVX]+\.\s+[A-Z].{2,60})$", s):
            if s not in heads:
                heads.append(s)
    return heads[:25]


def main():
    seeds = {r["seed"]: r for r in json.loads((HERE / "verified_seeds.json").read_text())}
    log, notes = [], ["# Full-text extraction notes (local only, not committed)\n"]
    for label, aid in TARGETS:
        rec = {"seed": label}
        try:
            if aid is None:
                aid, sim = arxiv_id_by_title(seeds[label]["title"])
                rec["title_search_similarity"] = round(sim, 3)
                time.sleep(3)
            rec["arxiv_id"] = aid
            if not aid:
                rec["status"] = "no_arxiv_id_found"
                log.append(rec); print(label, rec["status"]); continue
            pdf = TMP / "pdfs" / f"{label}.pdf"
            if not pdf.exists() or pdf.stat().st_size < 10000:
                pdf.write_bytes(fetch(f"https://arxiv.org/pdf/{aid}"))
                time.sleep(2)
            txt_path = TMP / "txt" / f"{label}.txt"  # noqa
            subprocess.run(["pdftotext", "-layout", str(pdf), str(txt_path)],
                           check=True, capture_output=True, timeout=300)
            txt = txt_path.read_text(errors="ignore")
            rec.update({
                "status": "read", "pdf_bytes": pdf.stat().st_size,
                "pages": txt.count("\f"), "chars": len(txt),
                "headings": headings_of(txt),
                "keyword_counts": {t: len(re.findall(re.escape(t), txt, re.I)) for t in TERMS},
            })
            notes.append(f"\n## {label} (arXiv {aid}, {rec['pages']} pp)\n")
            low = txt.lower()
            for term in TERMS:
                idxs = [m.start() for m in re.finditer(re.escape(term), low)][:3]
                for i in idxs:
                    snippet = " ".join(txt[max(0, i - 220): i + 260].split())
                    notes.append(f"- [{term}] ...{snippet}...")
            print(f"{label:20s} READ {rec['pages']}pp {rec['chars']//1000}k chars")
        except Exception as ex:
            rec["status"] = f"error: {str(ex)[:160]}"
            print(label, rec["status"])
        log.append(rec)
    (TMP / "notes.md").write_text("\n".join(notes))
    (HERE.parent / "fulltext_notes").mkdir(exist_ok=True)
    (HERE.parent / "fulltext_notes/reading_log.json").write_text(
        json.dumps(log, indent=1) + "\n")
    print(f"read {sum(r.get('status')=='read' for r in log)}/{len(log)} -> reading_log.json, notes in {TMP}/notes.md")


if __name__ == "__main__":
    main()
