"""QML novelty audit: arXiv API + Crossref queries. Logs every query and hit count; saves all records.
usage (from analysis/QML): python3 scripts/qml_literature.py"""
import json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, datetime
Q = [
 "quantum machine learning molecular energy", "quantum kernel molecular properties", "quantum kernel molecular energy",
 "quantum kernel ridge regression molecules", "quantum kernel delta learning", "quantum machine learning delta learning chemistry",
 "quantum machine learning density functional error correction", "quantum kernel semiempirical correction",
 "quantum machine learning xTB", "quantum machine learning ranking molecules", "quantum kernel pairwise ranking",
 "quantum machine learning isomer", "quantum machine learning uncertainty quantification", "quantum conformal prediction",
 "conformal prediction quantum machine learning", "quantum machine learning selective prediction",
 "quantum machine learning virtual screening", "quantum machine learning drug discovery kernel",
 "quantum active learning quantum chemistry", "quantum kernel active learning", "quantum graph kernel",
 "quantum walk graph kernel molecules", "quantum evolution kernel graphs", "quantum graph neural network chemistry",
 "quantum machine learning resource allocation", "quantum kernel Gaussian process molecules",
 "projected quantum kernel chemistry", "quantum kernel exponential concentration", "quantum kernel classical surrogate dequantization",
 "quantum machine learning QM9", "quantum reservoir computing molecular properties", "quantum kernel metric learning",
 "quantum kernel reaction energy", "quantum machine learning atomization energy", "quantum kernel neutral atom graph",
 "Ising dynamics graph kernel neutral atoms", "quantum kernel benchmarking classical kernels",
]
def arxiv(q, n=40):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query="all:" + " AND all:".join(q.split()), start=0, max_results=n))
    x = urllib.request.urlopen(url, timeout=60).read()
    root = ET.fromstring(x); ns = {"a": "http://www.w3.org/2005/Atom"}
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    out = []
    for e in root.findall("a:entry", ns):
        out.append(dict(id=e.find("a:id", ns).text, title=" ".join(e.find("a:title", ns).text.split()),
                        published=e.find("a:published", ns).text[:10],
                        abstract=" ".join(e.find("a:summary", ns).text.split())))
    return int(tot.text) if tot is not None else None, out
def crossref(q, n=20):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": n, "select": "DOI,title,issued,container-title"})
    req = urllib.request.Request(url, headers={"User-Agent": "lit-audit (mailto:none@example.org)"})
    j = json.loads(urllib.request.urlopen(req, timeout=60).read())["message"]
    return j.get("total-results"), [dict(id=i.get("DOI"), title=" ".join((i.get("title") or [""])[0].split()),
            year=(i.get("issued", {}).get("date-parts") or [[None]])[0][0], venue=(i.get("container-title") or [""])[0]) for i in j["items"]]
LOG, REC = [], {}
for q in Q:
    for src, fn in (("arxiv", arxiv), ("crossref", crossref)):
        try:
            tot, recs = fn(q)
            LOG.append(dict(src=src, q=q, total=tot, retrieved=len(recs), ok=True))
            for r in recs:
                REC.setdefault(r["id"], dict(r, src=src, queries=[]))["queries"].append(q)
        except Exception as ex:
            LOG.append(dict(src=src, q=q, ok=False, err=str(ex)))
        time.sleep(3.1 if src == "arxiv" else 1)
json.dump(dict(date=str(datetime.date.today()), log=LOG, records=REC), open("literature/qml_search.json", "w"), indent=1)
print(len(REC), sum(l["ok"] for l in LOG), len(LOG))
