"""E1 literature falsification search (section AA of analysis/E1/E1_REPORT.md).
arXiv API + Crossref, one query per topic of the E1 brief section 40. Output: e1_results.json, e1_titles.txt"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

Q = [
    "conformal prediction molecular property",
    "conformal prediction quantum chemistry uncertainty",
    "conformal prediction pairwise differences",
    "conformal prediction ranking certification",
    "uncertainty aware ranking molecules",
    "correlated errors computational chemistry uncertainty",
    "pairwise error bounds energy differences",
    "structured conformal prediction graph",
    "cluster conformal prediction hierarchical exchangeability",
    "simultaneous conformal prediction multiple outputs",
    "relative energy prediction uncertainty machine learning",
    "error correlation density functional theory relative energies",
    "systematic error cancellation isodesmic",
    "uncertainty bounds reaction energy differences",
    "selective conformal inference selection conditional coverage",
    "conformal prediction covariate shift weighted",
    "delta learning error prediction quantum chemistry",
    "false coverage rate selected intervals",
]
ATOM = "{http://www.w3.org/2005/Atom}"
out = {}
for q in Q:
    rec = {"arxiv": [], "crossref": []}
    try:
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": " AND ".join("all:" + w for w in q.split()), "max_results": 10, "sortBy": "relevance"})
        root = ET.fromstring(urllib.request.urlopen(url, timeout=30).read())
        for e in root.findall(ATOM + "entry"):
            rec["arxiv"].append(dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                                     published=e.find(ATOM + "published").text[:10],
                                     summary=" ".join(e.find(ATOM + "summary").text.split())[:600]))
    except Exception as ex:
        rec["arxiv_error"] = str(ex)
    time.sleep(3)
    try:
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query": q, "rows": 10, "select": "DOI,title,issued,container-title"})
        req = urllib.request.Request(url, headers={"User-Agent": "E1-audit (mailto:none@example.org)"})
        for it in json.loads(urllib.request.urlopen(req, timeout=30).read())["message"]["items"]:
            rec["crossref"].append(dict(doi=it.get("DOI"), title=(it.get("title") or [""])[0],
                                        year=(it.get("issued", {}).get("date-parts") or [[None]])[0][0],
                                        venue=(it.get("container-title") or [""])[0]))
    except Exception as ex:
        rec["crossref_error"] = str(ex)
    out[q] = rec
    print(q, len(rec["arxiv"]), len(rec["crossref"]), flush=True)
    time.sleep(1)
json.dump(out, open("e1_results.json", "w"), indent=1)
with open("e1_titles.txt", "w") as fh:
    for q, r in out.items():
        fh.write(f"## {q}\n")
        for a in r["arxiv"]:
            fh.write(f"  [arXiv {a['id'].split('/abs/')[-1]} {a['published']}] {a['title']}\n")
        for c in r["crossref"]:
            fh.write(f"  [doi {c['doi']} {c['year']}] {c['title']} — {c['venue']}\n")
