"""Stage-2 targeted prior-art queries (arXiv with abstracts + Crossref titles). Output: s2_targeted.json"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
ATOM = "{http://www.w3.org/2005/Atom}"
Q = ["pairwise difference regression chemical search uncertainty", "Pernot uncertainty energy differences correlated errors",
     "transductive conformal inference full ranking", "conformal prediction relative energies molecules",
     "max-rank conformal family-wise error", "conformal prediction repeated measurements hierarchical Lee Barber Willett",
     "conformal prediction new groups Dunn Wasserman Ramdas", "functional conformal prediction bands Diquigiovanni",
     "uncertainty quantification conformer energy ranking machine learning potential", "error cancellation similar molecules DFT benchmark relative energies uncertainty",
     "confidence intervals for rankings simultaneous", "conformal selection top candidates drug discovery Jin Candes",
     "adaptive stopping expensive evaluations ranking certified", "probabilistic ordering molecules quantum chemistry uncertainty decision"]
UA = {"User-Agent": "S2-audit"}
out = {}
for q in Q:
    rec = {}
    try:
        x = urllib.request.urlopen(urllib.request.Request("http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query="all:" + q, max_results=10)), headers=UA), timeout=40).read()
        rec["arxiv"] = [dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()), year=e.find(ATOM + "published").text[:4],
                             abstract=" ".join(e.find(ATOM + "summary").text.split())) for e in ET.fromstring(x).findall(ATOM + "entry")]
    except Exception as ex:
        rec["arxiv_error"] = str(ex)
    time.sleep(3)
    try:
        x = json.loads(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works?" + urllib.parse.urlencode(dict(query=q, rows=8, select="DOI,title,issued")), headers=UA), timeout=40).read())
        rec["crossref"] = [dict(doi=i["DOI"], title=(i.get("title") or [""])[0]) for i in x["message"]["items"]]
    except Exception as ex:
        rec["crossref_error"] = str(ex)
    out[q] = rec
    print(q, len(rec.get("arxiv", [])), len(rec.get("crossref", [])), flush=True)
json.dump(out, open("s2_targeted.json", "w"), indent=1)
