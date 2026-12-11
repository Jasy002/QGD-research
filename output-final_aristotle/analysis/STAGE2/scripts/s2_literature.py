"""STAGE 2 literature novelty screen (protocol section 12): arXiv API + Crossref, title/abstract level.
Logs every query, hit count and record.  usage (repo root): python analysis/STAGE2/scripts/s2_literature.py"""
import os, json, time, datetime, urllib.request, urllib.parse, xml.etree.ElementTree as ET

TOPICS = {
    "quantum graph representations": ["quantum graph kernel", "quantum walk graph representation", "quantum evolution kernel graph"],
    "quantum graph neural networks": ["quantum graph neural network", "equivariant quantum graph neural network molecules"],
    "quantum molecular representations": ["quantum feature map molecular representation", "qubit encoding molecular graph"],
    "quantum dynamics molecular descriptors": ["quantum reservoir computing molecular property", "Rydberg atom graph machine learning",
                                               "Ising Hamiltonian time evolution features graph classification"],
    "quantum kernel molecular learning": ["quantum kernel molecular property prediction", "quantum kernel ridge regression chemistry"],
    "quantum delta-learning": ["quantum machine learning delta learning", "quantum kernel correction semiempirical"],
    "hybrid quantum-classical molecular ML": ["hybrid quantum classical machine learning molecular property", "hybrid quantum classical kernel concatenated features"],
    "molecular error correction": ["delta machine learning GFN2-xTB correction", "machine learning correction semiempirical energies G4MP2"],
    "molecular energy difference prediction": ["machine learning isomer energy difference", "machine learning relative energies isomers"],
    "conformal prediction molecular ML": ["conformal prediction molecular property", "conformal prediction chemistry uncertainty"],
    "QML uncertainty quantification": ["quantum machine learning uncertainty quantification", "quantum conformal prediction"],
    "QML selective prediction": ["quantum machine learning selective prediction abstention", "quantum classifier reject option"],
    "E1 decision-aligned selection": ["conformal prediction efficiency hyperparameter selection", "conformal training optimize set size",
                                      "model selection conformal prediction efficiency", "pairwise loss kernel ridge regression ranking energy"],
    "E2 hybrid classical+quantum kernels": ["projected quantum kernel classical features combined", "quantum classical multiple kernel learning",
                                            "quantum feature augmentation classical descriptors"],
}


def arxiv(q, n=30):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        dict(search_query="all:" + " AND all:".join(q.split()), start=0, max_results=n))
    x = urllib.request.urlopen(url, timeout=60).read()
    root = ET.fromstring(x); ns = {"a": "http://www.w3.org/2005/Atom"}
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    out = []
    for e in root.findall("a:entry", ns):
        out.append(dict(id=e.find("a:id", ns).text, title=" ".join(e.find("a:title", ns).text.split()),
                        published=e.find("a:published", ns).text[:10], abstract=" ".join(e.find("a:summary", ns).text.split())))
    return int(tot.text) if tot is not None else None, out


def crossref(q, n=15):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": n,
                                                                      "select": "DOI,title,issued,container-title"})
    req = urllib.request.Request(url, headers={"User-Agent": "lit-audit (mailto:none@example.org)"})
    j = json.loads(urllib.request.urlopen(req, timeout=60).read())["message"]
    return j.get("total-results"), [dict(id=i.get("DOI"), title=" ".join((i.get("title") or [""])[0].split()),
                                         year=(i.get("issued", {}).get("date-parts") or [[None]])[0][0],
                                         venue=(i.get("container-title") or [""])[0]) for i in j["items"]]


LOG, REC = [], {}
for topic, qs in TOPICS.items():
    for q in qs:
        for src, fn in (("arxiv", arxiv), ("crossref", crossref)):
            try:
                tot, recs = fn(q)
                LOG.append(dict(topic=topic, src=src, q=q, total=tot, retrieved=len(recs), ok=True))
                for r in recs:
                    REC.setdefault(r["id"], dict(r, src=src, queries=[]))["queries"].append(q)
            except Exception as ex:
                LOG.append(dict(topic=topic, src=src, q=q, ok=False, err=str(ex)))
            time.sleep(3.1 if src == "arxiv" else 1)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "s2_literature.json")
json.dump(dict(date=str(datetime.date.today()), log=LOG, records=REC), open(out, "w"), indent=1)
print(len(REC), sum(l["ok"] for l in LOG), len(LOG))
