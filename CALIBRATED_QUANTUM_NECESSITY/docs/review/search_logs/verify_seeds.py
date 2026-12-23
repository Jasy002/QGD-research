#!/usr/bin/env python3
"""Verify core seed references by arXiv id / DOI / title search.

Routes: arXiv API (id_list), Crossref (/works/{doi} and bibliographic),
OpenAlex (title search, best-match similarity logged). Every seed ends as
FOUND (with canonical metadata) or NOT-FOUND with the route attempted.
Output: verified_seeds.json + verified_seeds.csv. Stdlib only.
"""
import csv
import difflib
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "CQN-LitReview/1.0 (MTech thesis; repo Jasy002/QGD-research)"}
A = {"a": "http://www.w3.org/2005/Atom"}

# (label, kind, value)  kind in {arxiv, doi, title}
SEEDS = [
    ("lee2023", "arxiv", "2208.02199"),
    ("chan2024", "arxiv", "2407.11235"),
    ("goings2022", "arxiv", "2202.01244"),
    ("bellonzi2024", "arxiv", "2406.06335"),
    ("lin2026_sqd", "arxiv", "2609.16558"),
    ("castaldo2026", "arxiv", "2603.19081"),
    ("ollitrault2020", "title", "Improving the Runtime of Quantum Phase Estimation for Chemistry Through Basis Set Optimization"),
    ("reiher2021_uq", "arxiv", "2109.03732"),
    ("simm2016", "arxiv", "1603.08557"),
    ("rado_sse17", "doi", "10.1039/D4SC05471G"),
    ("legeza2026", "arxiv", "2603.28648"),
    ("hosseini2026", "arxiv", "2603.08883"),
    ("oh2026", "arxiv", "2604.26813"),
    ("bowles2024", "arxiv", "2403.07059"),
    ("danaci2026", "title", "Evidence of Quantum Machine Learning Advantage with Tens of Noisy Qubits"),
    ("matsuura2026", "title", "Discretization-Aware Fine-Tuning for QML with Chemical Foundation Models"),
    ("hafid2025", "title", "Hardness of classically sampling quantum chemistry circuits"),
    ("angelopoulos2021", "arxiv", "2107.07511"),
    ("lei2018", "title", "Distribution-Free Predictive Inference for Regression"),
    ("bates2021_crc", "title", "Conformal Risk Control"),
    ("jin2023_selection", "title", "Selection by Prediction with Conformal p-values"),
    ("gibbs2021", "title", "Conformal Prediction under Covariate Shift"),
    ("kaufmann2016", "title", "On the Complexity of Best Arm Identification in Multi-Armed Bandit Models"),
    ("kalyanakrishnan2012", "title", "PAC Subset Selection in Stochastic Multi-Armed Bandits"),
    ("evendar2006", "title", "Action Elimination and Learning in Game Theory Even-Dar Mannor Mansour"),
    ("gabillon2012", "title", "Best Arm Identification: A Unified Approach to Fixed Budget and Fixed Confidence"),
    ("poiani2022", "title", "Multi-Fidelity Best-Arm Identification"),
    ("poiani2024", "title", "multi-fidelity best arm identification Poiani"),
    ("tang2018", "title", "A quantum-inspired classical algorithm for recommendation systems"),
    ("cao2019", "title", "Quantum Chemistry in the Age of Quantum Computing"),
    ("vonburg2021", "title", "Quantum Computing Enhanced Computational Catalysis"),
    ("howquantum2020", "arxiv", "2009.12472"),
    ("low2019_qubitization", "title", "Hamiltonian Simulation by Qubitization"),
    ("iqpe_wang2023", "arxiv", "2304.09827"),
    ("robust_rpe", "arxiv", "2007.08697"),
    ("cerezo2022", "title", "Challenges and opportunities in quantum machine learning"),
    ("sqd_openalex_top", "title", "Quantum-centric computation of molecular excited states with extended sample-based quantum diagonalization"),
    ("gundlach2025", "title", "Quantum Advantage in Computational Chemistry"),
]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def norm(t):
    return " ".join("".join(c.lower() if c.isalnum() else " " for c in (t or "")).split())


def via_arxiv(aid):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"id_list": aid, "max_results": 1})
    root = ET.fromstring(fetch(url))
    e = root.find("a:entry", A)
    if e is None:
        return None
    return {
        "found": True, "route": f"arXiv id_list {aid}",
        "arxiv_id": aid,
        "title": " ".join((e.findtext("a:title", namespaces=A, default="") or "").split()),
        "authors": [a.findtext("a:name", namespaces=A, default="")
                    for a in e.findall("a:author", A)],
        "year": (e.findtext("a:published", namespaces=A, default="") or "")[:4],
        "summary": " ".join((e.findtext("a:summary", namespaces=A, default="") or "").split())[:400],
    }


def via_doi(doi):
    data = json.loads(fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")))
    m = data["message"]
    return {
        "found": True, "route": f"Crossref DOI {doi}", "doi": doi,
        "title": (m.get("title") or [""])[0],
        "authors": [" ".join(filter(None, [a.get("given", ""), a.get("family", "")]))
                    for a in m.get("author", [])],
        "year": str(((m.get("published-print") or m.get("published-online") or {})
                     .get("date-parts") or [[None]])[0][0]),
        "venue": (m.get("container-title") or [""])[0],
        "cited_by_crossref": m.get("is-referenced-by-count"),
    }


def via_title(title):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
        {"search": title, "per-page": 5})
    data = json.loads(fetch(url))
    best, best_sim = None, 0.0
    for w in data.get("results", []):
        sim = difflib.SequenceMatcher(None, norm(title), norm(w.get("display_name"))).ratio()
        if sim > best_sim:
            best, best_sim = w, sim
    if best is None:
        return {"found": False, "route": "OpenAlex title search", "similarity": 0}
    return {
        "found": best_sim >= 0.80, "route": "OpenAlex title search",
        "similarity": round(best_sim, 3),
        "openalex_id": best.get("id"), "title": best.get("display_name"),
        "year": best.get("publication_year"), "doi": best.get("doi"),
        "cited_by_openalex": best.get("cited_by_count"),
        "authors": [a["author"]["display_name"] for a in best.get("authorships", [])[:8]],
        "venue": (best.get("primary_location") or {}).get("source", {}).get("display_name")
                 if (best.get("primary_location") or {}).get("source") else None,
    }


def main():
    out = []
    for label, kind, val in SEEDS:
        try:
            rec = {"seed": label, "kind": kind, "query": val}
            rec.update(via_arxiv(val) if kind == "arxiv" else
                       via_doi(val) if kind == "doi" else via_title(val))
        except Exception as ex:
            rec = {"seed": label, "kind": kind, "query": val, "found": False,
                   "route": "error", "error": str(ex)[:200]}
        out.append(rec)
        print(f"{label:22s} found={rec.get('found')} sim={rec.get('similarity','-')} "
              f"{(rec.get('title') or rec.get('error') or '')[:80]}")
        time.sleep(2 if kind == "arxiv" else 0.5)
    (HERE / "verified_seeds.json").write_text(json.dumps(out, indent=1) + "\n")
    fields = ["seed", "found", "route", "similarity", "arxiv_id", "doi", "title",
              "year", "venue", "cited_by_openalex", "openalex_id"]
    with (HERE / "verified_seeds.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in out:
            w.writerow({k: r.get(k, "") for k in fields})
    print(f"found {sum(r.get('found', False) for r in out)}/{len(out)}")


if __name__ == "__main__":
    main()
