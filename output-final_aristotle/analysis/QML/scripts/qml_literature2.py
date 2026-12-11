"""Second (targeted, exact-phrase) arXiv pass for the QML novelty audit. usage (from analysis/QML): python3 scripts/qml_literature2.py"""
import json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, datetime
Q = ['ti:"quantum kernel" AND abs:molecular', 'abs:"quantum kernel" AND abs:QM9', 'abs:"quantum kernel" AND abs:energy AND abs:molecular',
     'abs:"quantum kernel" AND abs:conformal', 'abs:"quantum" AND abs:"conformal prediction" AND abs:molecular',
     'abs:"quantum kernel" AND abs:"Gaussian process"', 'abs:"quantum kernel" AND abs:rank', 'abs:"quantum kernel" AND abs:"pairwise"',
     'abs:"geometric difference" AND abs:"quantum kernel"', 'ti:"power of data in quantum machine learning"',
     'abs:"exponential concentration" AND abs:"quantum kernel"', 'ti:"better than classical" AND abs:"quantum machine learning"',
     'abs:"quantum kernel" AND abs:"delta"', 'abs:"quantum machine learning" AND abs:isomer',
     'abs:"quantum kernel" AND abs:"active learning" AND abs:chemistry', 'abs:"quantum kernel" AND abs:"uncertainty"',
     'abs:"quantum" AND abs:"certification" AND abs:"molecular" AND abs:"kernel"', 'abs:"quantum kernel" AND abs:"graph" AND abs:molecular',
     'abs:"projected quantum kernel"', 'abs:"quantum kernel" AND abs:"regression" AND abs:chemistry',
     'abs:"quantum support vector regression" AND abs:molecular', 'abs:"quantum machine learning" AND abs:"error correction" AND abs:DFT',
     'abs:"quantum kernel" AND abs:"dequantization"', 'abs:"quantum kernel" AND abs:"shot noise" AND abs:regression',
     'abs:"quantum kernel" AND abs:"bandwidth"']
def arxiv(q, n=50):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query=q, start=0, max_results=n))
    root = ET.fromstring(urllib.request.urlopen(url, timeout=60).read()); ns = {"a": "http://www.w3.org/2005/Atom"}
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    return int(tot.text), [dict(id=e.find("a:id", ns).text, title=" ".join(e.find("a:title", ns).text.split()),
             published=e.find("a:published", ns).text[:10], abstract=" ".join(e.find("a:summary", ns).text.split()))
             for e in root.findall("a:entry", ns)]
LOG, REC = [], {}
for q in Q:
    try:
        tot, recs = arxiv(q); LOG.append(dict(q=q, total=tot, retrieved=len(recs), ok=True))
        for r in recs: REC.setdefault(r["id"], dict(r, queries=[]))["queries"].append(q)
    except Exception as ex:
        LOG.append(dict(q=q, ok=False, err=str(ex)))
    time.sleep(3.2)
json.dump(dict(date=str(datetime.date.today()), log=LOG, records=REC), open("literature/qml_search2.json", "w"), indent=1)
print(len(REC), [ (l['q'][:40], l.get('total')) for l in LOG])
