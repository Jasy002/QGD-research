#!/usr/bin/env python3
"""Build references.bib from verified_seeds.json (stdlib only).

Keys are the seed labels. Entries include DOI/arXiv where verified.
Run: python3 build_bib.py -> references.bib next to this file.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEEDS = HERE.parent / "docs/review/search_logs/verified_seeds.json"
ENRICH = HERE / "doi_enrichment.json"


def esc(s):
    return re.sub(r"([&%#_])", r"\\\1", str(s or "")).replace("{", "").replace("}", "")


def main():
    seeds = json.loads(SEEDS.read_text())
    enrich = json.loads(ENRICH.read_text()).get("entries", {}) if ENRICH.exists() else {}
    out = []
    for r in seeds:
        if not r.get("found"):
            continue
        e = enrich.get(r["seed"], {})
        authors = " and ".join(esc(a) for a in r.get("authors", []) if a)
        year = e.get("year") or {"lee2023": "2023", "lei2018": "2018", "gibbs2021": "2021", "bates2021_crc": "2023", "jin2023_selection": "2023"}.get(r["seed"], r.get("year") or "n.d.-wall")
        fields = [f"  author = {{{authors}}}",
                  f"  title = {{{esc(r.get('title', ''))}}}",
                  f"  year = {{{year}}}"]
        venue = e.get("journal") or r.get("venue")
        if venue:
            fields.append(f"  journal = {{{esc(venue)}}}")
        doi = e.get("doi") or r.get("doi", "")
        if doi:
            fields.append(f"  doi = {{{doi.replace('https://doi.org/', '')}}}")
        if r.get("arxiv_id"):
            fields.append(f"  eprint = {{{r['arxiv_id']}}}")
            fields.append("  archivePrefix = {arXiv}")
        out.append(f"@article{{{r['seed']},\n" + ",\n".join(fields) + "\n}")
    path = HERE / "references.bib"
    path.write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {path} entries={len(out)}")


if __name__ == "__main__":
    main()
