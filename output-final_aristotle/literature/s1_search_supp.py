"""Stage-1 supplementary targeted prior-art queries (arXiv with abstracts + Crossref). Output: s1_supp_results.json"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

Q = ["distribution-free inference hierarchical data unseen group", "conformal prediction two-layer hierarchical model",
     "conformal prediction energy difference molecules", "uncertainty relative energies conformers isomers machine learning calibration",
     "cycle closure relative binding free energy network what can see", "systematic error estimation chemical reaction energies",
     "simultaneous prediction intervals clustered data conformal", "conformal prediction supremum score joint coverage multiple outputs",
     "correlated errors ranking molecules density functional approximations", "error cancellation similar molecules density functional isomer ranking"]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "S1-audit (mailto:none@example.org)"}
out = {}
for q in Q:
    rec = {}
    try:
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": " AND ".join("all:" + w for w in q.replace("-", " ").split()), "max_results": 8, "sortBy": "relevance"})
        root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read())
        rec["arxiv"] = [dict(id=e.find(ATOM + "id").text.split("/abs/")[-1], title=" ".join(e.find(ATOM + "title").text.split()),
                             published=e.find(ATOM + "published").text[:10], summary=" ".join(e.find(ATOM + "summary").text.split())[:700])
                        for e in root.findall(ATOM + "entry")]
    except Exception as ex:
        rec["arxiv_error"] = str(ex)
    time.sleep(3)
    try:
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query": q, "rows": 8, "select": "DOI,title,issued,container-title,author"})
        its = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read())["message"]["items"]
        rec["crossref"] = [dict(doi=it.get("DOI"), title=(it.get("title") or [""])[0], year=(it.get("issued", {}).get("date-parts") or [[None]])[0][0],
                                venue=(it.get("container-title") or [""])[0],
                                authors=", ".join((a.get("family") or "") for a in (it.get("author") or [])[:4])) for it in its]
    except Exception as ex:
        rec["crossref_error"] = str(ex)
    out[q] = rec
    print(q, len(rec.get("arxiv", [])), len(rec.get("crossref", [])), flush=True)
json.dump(out, open("s1_supp_results.json", "w"), indent=1)
