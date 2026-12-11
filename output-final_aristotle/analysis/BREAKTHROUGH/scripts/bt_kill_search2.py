"""Breakthrough mission: third-round kill searches on the narrowest claim. Literature search only.
Output: ../results/bt_kill_search2.json
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime
ARX = [
 'abs:"ground spin state" AND abs:consensus AND abs:functionals',
 'abs:"spin state" AND abs:"machine learning" AND abs:"multireference" AND abs:"ground state"',
 'abs:"phase estimation" AND abs:"stopping"',
 'abs:"phase estimation" AND abs:"hypothesis testing" AND abs:energy',
 'abs:"phase estimation" AND abs:"energy differences" AND abs:"spin"',
 'abs:"quantum computer" AND abs:"spin-state" AND abs:"resource"',
 'abs:"quantum computing" AND abs:"high-throughput" AND abs:"phase estimation"',
 'abs:"quantum advantage" AND abs:"decision"  AND abs:chemistry',
 'abs:"chemical accuracy" AND abs:"misleading"',
 'abs:"chemical accuracy" AND abs:"relative energies" AND abs:"quantum computers" AND abs:target',
 'abs:"quantum" AND abs:"triage" AND abs:molecules',
 'abs:"active space" AND abs:"uncertainty" AND abs:"spin state"',
 'abs:"quantum phase estimation" AND abs:"active space" AND abs:"basis set" AND abs:"error budget"',
 'abs:"error budget" AND abs:"quantum chemistry" AND abs:"fault-tolerant"',
 'abs:"guided local Hamiltonian" AND abs:chemistry',
 'abs:"energy distribution" AND abs:"phase estimation" AND abs:"classical estimates"',
]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "bt-kill-search (mailto:none@example.org)"}
def get(url, tries=3, wait=8):
    err = None
    for t in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as ex: err = ex; time.sleep(wait * (t + 1))
    raise err
out = {}
for q in ARX:
    try:
        root = ET.fromstring(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            dict(search_query=q, start=0, max_results=25, sortBy="relevance"))))
        tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
        out[q] = dict(total=int(tot.text) if tot is not None else None, hits=[
            dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                 year=e.find(ATOM + "published").text[:4], abstract=" ".join(e.find(ATOM + "summary").text.split()))
            for e in root.findall(ATOM + "entry")])
        print(out[q]["total"], q, flush=True)
    except Exception as ex:
        out[q] = dict(error=str(ex)); print("ERR", q, flush=True)
    time.sleep(3.5)
json.dump(dict(date=datetime.datetime.utcnow().isoformat(), records=out), open("../results/bt_kill_search2.json", "w"), indent=1)
