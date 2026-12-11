"""FINAL novelty audit: targeted queries on several scholarly indexes (FINAL_NOVELTY_AUDIT.md).

usage (from analysis/FINAL): python3 scripts/final_literature.py
Output: results/literature_final.json (every returned record: source, query, title, year, doi/id) and
        results/literature_final_summary.csv (per source x query hit counts). Network results change over time;
        the output records what was returned on the run date.
"""
import json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
import pandas as pd

UA = {"User-Agent": "final-novelty-audit/1.0 (mailto:audit@example.org)"}
Q = ["conformal prediction molecular energy ordering",
     "conformal prediction isomer energy ranking",
     "differential error cancellation isomer energies uncertainty",
     "simultaneous conformal prediction graph calibration",
     "group conditional conformal prediction clusters new groups",
     "conformal prediction molecular property uncertainty quantum chemistry",
     "certified ranking uncertainty molecular screening",
     "uncertainty-aware molecular screening adaptive expensive evaluation",
     "multi-fidelity active learning quantum chemistry decision",
     "decision-relevant uncertainty molecular ranking",
     "conservative comparison molecular energies semiempirical error bound",
     "formula-level calibration isomers machine learning uncertainty",
     "Bonferroni versus max statistic conformal simultaneous coverage",
     "pairwise comparison certification error bound ranking conformal",
     "delta learning uncertainty G4MP2 isomer"]


def get(u, tries=3):
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e:
            err = e; time.sleep(4 * (t + 1))
    raise err


recs, summ = [], []
for q in Q:
    for src in ("openalex", "crossref", "arxiv", "europepmc", "semanticscholar"):
        n = 0
        try:
            if src == "openalex":
                d = json.loads(get("https://api.openalex.org/works?per-page=25&mailto=audit@example.org&search=" + urllib.parse.quote(q)))
                for x in d["results"]:
                    recs.append(dict(source=src, query=q, title=x.get("title"), year=x.get("publication_year"), id=x.get("doi") or x.get("id"))); n += 1
            elif src == "crossref":
                d = json.loads(get("https://api.crossref.org/works?rows=25&query=" + urllib.parse.quote(q)))
                for x in d["message"]["items"]:
                    recs.append(dict(source=src, query=q, title=(x.get("title") or [""])[0], year=(x.get("issued", {}).get("date-parts") or [[None]])[0][0], id=x.get("DOI"))); n += 1
            elif src == "arxiv":
                x = get("http://export.arxiv.org/api/query?max_results=25&search_query=" + urllib.parse.quote("all:" + q.replace(" ", " AND all:")))
                root = ET.fromstring(x); nsA = {"a": "http://www.w3.org/2005/Atom"}
                for e in root.findall("a:entry", nsA):
                    recs.append(dict(source=src, query=q, title=" ".join(e.find("a:title", nsA).text.split()), year=e.find("a:published", nsA).text[:4], id=e.find("a:id", nsA).text)); n += 1
                time.sleep(3)
            elif src == "europepmc":
                d = json.loads(get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&pageSize=25&query=" + urllib.parse.quote(q)))
                for x in d.get("resultList", {}).get("result", []):
                    recs.append(dict(source=src, query=q, title=x.get("title"), year=x.get("pubYear"), id=x.get("doi") or x.get("id"))); n += 1
            elif src == "semanticscholar":
                d = json.loads(get("https://api.semanticscholar.org/graph/v1/paper/search?limit=25&fields=title,year,externalIds&query=" + urllib.parse.quote(q)))
                for x in d.get("data", []):
                    recs.append(dict(source=src, query=q, title=x.get("title"), year=x.get("year"), id=(x.get("externalIds") or {}).get("DOI") or x.get("paperId"))); n += 1
                time.sleep(3)
            status = "ok"
        except Exception as e:
            status = f"error: {e}"
        summ.append(dict(source=src, query=q, n=n, status=status))
        time.sleep(1)
json.dump(recs, open("results/literature_final.json", "w"), indent=1)
S = pd.DataFrame(summ)
S.to_csv("results/literature_final_summary.csv", index=False)
T = pd.DataFrame(recs)
print("records", len(T), "unique titles", T.title.str.lower().str.strip().nunique())
print(S.groupby("source").agg(n=("n", "sum"), errors=("status", lambda s: int((s != "ok").sum()))))
