#!/usr/bin/env python3
"""DOI enrichment round 2 (OpenAlex): journal-version DOIs for entries
still lacking one after round 1 (see DOI_ENRICHMENT_LOG.md).

For each seed without a DOI in verified_seeds.json / doi_enrichment.json,
query OpenAlex by exact title; accept only similarity >= 0.90 with a DOI
present. Merges accepted entries into doi_enrichment.json (never
overwrites round-1 entries) and writes DOI_ENRICHMENT_LOG2.md.
Stdlib only. Run: python3 enrich_doi2.py
"""
import difflib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEEDS = HERE.parent / "docs/review/search_logs/verified_seeds.json"
UA = {"User-Agent": "CQN-LitReview/1.0 (MTech thesis; repo Jasy002/QGD-research)"}


def norm(t):
    return " ".join("".join(c.lower() if c.isalnum() else " " for c in (t or "")).split())


def main():
    seeds = json.loads(SEEDS.read_text())
    enrich_path = HERE / "doi_enrichment.json"
    enrich = json.loads(enrich_path.read_text())
    entries = enrich.setdefault("entries", {})
    log = ["# DOI enrichment round 2 (OpenAlex, 2026-12-21)", "",
           "Method: OpenAlex title search per seed lacking a DOI; accept iff",
           "normalized-title similarity >= 0.90 and a DOI is present. Results:", ""]
    added = 0
    for r in seeds:
        if not r.get("found"):
            continue
        seed = r["seed"]
        if seed in entries or r.get("doi"):
            continue
        q = urllib.parse.urlencode({"search": r["title"], "per-page": 5})
        req = urllib.request.Request(f"https://api.openalex.org/works?{q}", headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read())
        except Exception as ex:
            log.append(f"| {seed} | query error: {ex} |")
            continue
        best, best_sim = None, 0.0
        for w in data.get("results", []):
            sim = difflib.SequenceMatcher(None, norm(r["title"]), norm(w.get("display_name"))).ratio()
            if sim > best_sim:
                best, best_sim = w, sim
        doi = (best or {}).get("doi") or ""
        doi = doi.replace("https://doi.org/", "")
        if best is not None and best_sim >= 0.90 and doi:
            venue = ((best.get("primary_location") or {}).get("source") or {}).get("display_name")
            entries[seed] = {"doi": doi, "journal": venue,
                             "year": str(best.get("publication_year")),
                             "match": f"OpenAlex title similarity {best_sim:.2f} (round 2)"}
            added += 1
            log.append(f"| {seed} | {doi} | {venue} | {best.get('publication_year')} | sim {best_sim:.2f} |")
        else:
            log.append(f"| {seed} | no accepted DOI (best sim {best_sim:.2f}) | | | |")
        time.sleep(0.5)
    enrich_path.write_text(json.dumps(enrich, indent=1) + "\n", encoding="utf-8", newline="\n")
    (HERE / "DOI_ENRICHMENT_LOG2.md").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n")
    print(f"added {added} DOIs; log at DOI_ENRICHMENT_LOG2.md")


if __name__ == "__main__":
    main()
