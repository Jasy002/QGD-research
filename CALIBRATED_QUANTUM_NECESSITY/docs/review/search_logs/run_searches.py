#!/usr/bin/env python3
"""Rigorous-review database searches (2026-12-21 run).

arXiv API (all-field AND + phrase queries) and OpenAlex (fulltext/title-abstract
search), top-10 relevance records saved with counts. Stdlib only.
Outputs search_log.json next to this script. Re-running appends nothing:
it overwrites with the new run's date-stamped results.
"""
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "CQN-LitReview/1.0 (MTech thesis; contact via GitHub repo Jasy002/QGD-research)"}
NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}

QUERIES = [
    ("Q01", "quantum advantage ground-state chemistry evidence",
     'all:"quantum advantage" AND all:"ground state" AND all:chemistry',
     "quantum advantage ground state quantum chemistry evidence"),
    ("Q02", "QPE cost active space dynamic correlation",
     'all:"quantum phase estimation" AND all:"active space" AND all:"dynamic correlation"',
     "quantum phase estimation active space dynamic correlation cost"),
    ("Q03", "DMRG benchmark spin-state energetics accuracy",
     'all:DMRG AND all:"spin-state" AND all:benchmark',
     "DMRG spin state energetics benchmark transition metal"),
    ("Q04", "conformal prediction molecular property uncertainty calibration",
     'all:"conformal prediction" AND all:chemistry',
     "conformal prediction molecular property uncertainty calibration"),
    ("Q05", "conformal prediction exchangeability failure distribution shift",
     'all:"conformal prediction" AND all:exchangeability',
     "conformal prediction exchangeability distribution shift failure"),
    ("Q06", "QML benchmarking classical baseline pitfalls matched control",
     'all:"machine learning" AND all:benchmarking AND all:"quantum" AND all:pitfalls',
     "quantum machine learning benchmarking pitfalls classical baseline"),
    ("Q07", "dequantization classical simulation quantum machine learning kernels",
     'all:dequantization AND all:"quantum machine learning"',
     "dequantization classical algorithm quantum machine learning kernel"),
    ("Q08", "best arm identification fixed confidence top-k LUCB",
     'all:"best arm identification" AND all:"fixed confidence"',
     "best arm identification fixed confidence top-k LUCB"),
    ("Q09", "multi-fidelity best arm identification algorithms",
     'all:"multi-fidelity" AND all:"best arm identification"',
     "multi-fidelity best arm identification"),
    ("Q10", "sample-based quantum diagonalization SQD chemistry accuracy",
     'all:"sample-based quantum diagonalization"',
     "sample-based quantum diagonalization chemistry"),
    ("Q11", "CASPT2 NEVPT2 spin crossover benchmark error kcal",
     'all:CASPT2 AND all:"spin" AND all:benchmark AND all:error',
     "CASPT2 NEVPT2 spin crossover benchmark error"),
    ("Q12", "decision-aware quantum measurement allocation shot",
     'all:"quantum" AND all:"shot allocation" AND all:decision',
     "quantum shot allocation decision aware"),
    ("Q13", "chemical accuracy target quantum phase estimation critique",
     'all:"chemical accuracy" AND all:"phase estimation" AND all:chemistry',
     "chemical accuracy one kcal mol quantum phase estimation critique"),
    ("Q14", "advantage eligible OR decision level quantum necessity frontier",
     'all:"quantum necessity" OR all:"advantage-eligible"',
     "quantum necessity decision level frontier advantage eligible"),
]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def arxiv_search(q):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": 10, "sortBy": "relevance"})
    root = ET.fromstring(fetch(url))
    total = root.findtext("o:totalResults", namespaces=NS)
    entries = []
    for e in root.findall("a:entry", NS):
        aid = e.findtext("a:id", namespaces=NS, default="")
        entries.append({
            "arxiv_id": aid.rsplit("/abs/", 1)[-1],
            "title": " ".join((e.findtext("a:title", namespaces=NS, default="") or "").split()),
            "published": e.findtext("a:published", namespaces=NS, default="")[:10],
        })
    return int(total or 0), entries


def openalex_search(q):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
        {"search": q, "per-page": 5})
    data = json.loads(fetch(url))
    tops = [{
        "id": w.get("id"), "title": w.get("display_name"),
        "year": w.get("publication_year"), "cited_by": w.get("cited_by_count"),
        "doi": w.get("doi"),
    } for w in data.get("results", [])]
    return int(data.get("meta", {}).get("count", 0)), tops


def main():
    out = []
    for qid, desc, aq, oq in QUERIES:
        try:
            atotal, atop = arxiv_search(aq)
        except Exception as ex:
            atotal, atop = None, [{"error": str(ex)}]
        time.sleep(3)  # arXiv API polite-use guidance
        try:
            ototal, otop = openalex_search(oq)
        except Exception as ex:
            ototal, otop = None, [{"error": str(ex)}]
        rec = {"id": qid, "description": desc, "arxiv_query": aq, "openalex_query": oq,
               "arxiv_total": atotal, "arxiv_top10": atop,
               "openalex_total": ototal, "openalex_top5": otop}
        out.append(rec)
        print(f"{qid} arxiv={atotal} openalex={ototal}  {desc}")
        time.sleep(1)
    (HERE / "search_log.json").write_text(json.dumps(
        {"run_date": "2026-12-21 (session clock)", "queries": out}, indent=1) + "\n")
    print("wrote search_log.json")


if __name__ == "__main__":
    main()
