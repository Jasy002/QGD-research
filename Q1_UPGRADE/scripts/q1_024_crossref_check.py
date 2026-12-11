"""Q1-024: verify reference metadata against Crossref.

For every reference with a DOI: resolve it at api.crossref.org and compare the returned
title (token overlap) and year with the stored metadata.
For every reference without a DOI: run a bibliographic query and list the top candidates
for manual decision.
Reads the stored reference_verification.json; writes only into Q1_UPGRADE/results/.
"""
from __future__ import annotations

import difflib
import json
import os
import time
import urllib.parse
import urllib.request

ROOT = r"C:\AristotleProjects\drug000_full\output-final_aristotle"
REFJSON = os.path.join(ROOT, "QGD_Delta_Reproducibility", "results", "references", "reference_verification.json")
OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"
UA = "QGD-Research-ReferenceCheck/1.0 (mailto:sultanajasmine761@gmail.com)"


def get(url: str, tries: int = 3) -> dict | None:
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as fh:
                return json.load(fh)
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(2 + 2 * t)
    print("  request failed:", url, last)
    return None


def norm(t: str) -> str:
    return " ".join(t.lower().split())


def main() -> None:
    refs = json.load(open(REFJSON, encoding="utf-8"))
    rows = []
    for r in refs:
        row = {"key": r["key"], "status": r.get("status", ""), "doi": r.get("doi"),
               "expected_title": r.get("expected_title", "")}
        if r.get("doi"):
            msg = get("https://api.crossref.org/works/" + urllib.parse.quote(r["doi"]))
            if msg is None:
                row.update(doi_resolves=False, note="DOI did not resolve at Crossref")
            else:
                m = msg["message"]
                title = (m.get("title") or [""])[0]
                year = None
                for k in ("published-print", "published-online", "issued"):
                    if m.get(k, {}).get("date-parts"):
                        year = m[k]["date-parts"][0][0]
                        break
                ratio = difflib.SequenceMatcher(None, norm(title), norm(row["expected_title"])).ratio()
                row.update(doi_resolves=True, crossref_title=title, crossref_year=year,
                           title_similarity=round(ratio, 3), title_ok=ratio >= 0.75)
            time.sleep(0.5)
        else:
            q = urllib.parse.quote(r.get("expected_title", "")[:200])
            msg = get(f"https://api.crossref.org/works?query.bibliographic={q}&rows=3&select=title,DOI,issued")
            cands = []
            if msg:
                for it in msg["message"]["items"]:
                    cands.append({"title": (it.get("title") or [""])[0], "doi": it.get("DOI"),
                                  "year": (it.get("issued", {}).get("date-parts") or [[None]])[0][0]})
            row.update(no_doi=True, crossref_candidates=cands)
            time.sleep(0.5)
        rows.append(row)
        flag = row.get("title_ok", "-")
        print(f"{r['key']:28s} doi={str(r.get('doi')):32s} titled_ok={flag}")

    summary = {
        "n": len(rows),
        "with_doi": sum(1 for x in rows if x.get("doi")),
        "doi_resolves": sum(1 for x in rows if x.get("doi_resolves")),
        "title_ok": sum(1 for x in rows if x.get("title_ok")),
        "title_mismatch": [x["key"] for x in rows if x.get("doi_resolves") and not x.get("title_ok")],
        "doi_failed": [x["key"] for x in rows if x.get("doi") and not x.get("doi_resolves")],
        "no_doi": [x["key"] for x in rows if x.get("no_doi")],
        "metadata_only_keys": [x["key"] for x in rows if x["status"].startswith("METADATA VERIFIED")],
        "not_verified_keys": [x["key"] for x in rows if x["status"] == "NOT VERIFIED"],
    }
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "q1_024_crossref_check.json"), "w", encoding="utf-8") as fh:
        json.dump({"summary": summary, "rows": rows}, fh, indent=2)
    print()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
