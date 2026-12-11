"""Breakthrough mission: adversarial ("kill") searches for the lead candidate, plus forward citations.

arXiv API with phrase/field queries (abs:, ti:) and OpenAlex full-text search; OpenAlex `cites:` filter for
forward citations of the closest works. Literature search only.
Output: ../results/bt_kill_search.json   Run from analysis/BREAKTHROUGH/scripts: python3 bt_kill_search.py
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime

ARX = [
 'abs:"chemical accuracy" AND abs:"phase estimation" AND abs:decision',
 'abs:"quantum utility" AND abs:chemistry AND abs:"classical hardness"',
 'abs:utility AND abs:"resource estimation" AND abs:"quantum chemistry"',
 'abs:"quantum advantage" AND abs:"active space" AND abs:"dynamic correlation"',
 'abs:"phase estimation" AND abs:"energy difference" AND abs:adaptive',
 'abs:"phase estimation" AND abs:"spin crossover"',
 'abs:"phase estimation" AND abs:"spin gap"',
 'abs:"value of information" AND abs:quantum AND abs:chemistry',
 'abs:"quantum computer" AND abs:"relative energies" AND abs:"active space" AND abs:convergence',
 'abs:"classically hard" AND abs:molecules AND abs:benchmark AND abs:"quantum computers"',
 'abs:"quantum advantage" AND abs:"chemical space" AND abs:multireference',
 'abs:"error cancellation" AND abs:"phase estimation"',
 'abs:"precision" AND abs:"phase estimation" AND abs:"relative energy" AND abs:"chemical accuracy"',
 'abs:"quantum resource" AND abs:uncertainty AND abs:"active space"',
 'abs:"which molecules" AND abs:"quantum computer"',
 'abs:"quantum-classical boundary" AND abs:chemistry',
 'abs:"classical-quantum" AND abs:"advantage boundary"',
 'abs:"quantum computing" AND abs:"spin-state energetics"',
 'abs:"fault-tolerant" AND abs:"transition metal" AND abs:"spin states" AND abs:"phase estimation"',
 'abs:"quantum benchmarking" AND abs:chemistry AND abs:utility',
 'abs:"application instances" AND abs:"quantum chemistry" AND abs:hardness',
 'abs:"tailored coupled cluster" AND abs:quantum AND abs:"active space"',
 'abs:"NEVPT2" AND abs:"quantum phase estimation"',
 'abs:"conformal" AND abs:"multireference"',
 'abs:"decision" AND abs:"quantum chemistry" AND abs:"uncertainty quantification"',
 'abs:"sign" AND abs:"energy gap" AND abs:"quantum algorithm" AND abs:certify',
 'abs:"hardness" AND abs:"spin state" AND abs:"quantum computer"',
 'abs:"quantum computing" AND abs:"drug discovery" AND abs:"resource estimates"',
]
OAQ = [
 "decision-relevant precision quantum chemistry quantum computer", "how many chemical problems require quantum computers classical hardness census",
 "quantum computing utility chemistry classical hardness quantum resource requirements economic utility",
 "active space limitation quantum phase estimation relative energies convergence dynamic correlation",
 "chemical accuracy not sufficient relative energy decision quantum computing",
 "uncertainty aware quantum resource estimation chemistry",
 "classical quantum advantage boundary spin gap DMRG NEVPT2 phase estimation",
 "sample-based quantum diagonalization relative energies active space convergence",
 "benchmark set strongly correlated molecules classical hardness quantum algorithms instances",
 "selective quantum refinement molecules screening quantum phase estimation",
]
SEEDS = {
 "catalyst_feasibility_FTQC": "Feasibility of accelerating homogeneous catalyst discovery with fault-tolerant quantum computers",
 "P450_classical_quantum": "Reliably assessing the electronic structure of cytochrome P450 on today's classical computers and tomorrow's quantum computers",
 "evidence_exponential_advantage": "Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry",
 "initial_state_prep": "Initial state preparation for quantum chemistry on quantum computers",
 "SSE17": "Performance of quantum chemistry methods for a benchmark set of spin-state energetics derived from experimental data",
}
KEY = ["decision", "utility", "hardness", "boundary", "screen", "certif", "rank", "order", "uncertain", "active space",
       "spin", "relative", "benchmark", "which", "advantage", "error", "stop", "adaptive", "allocation"]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "bt-kill-search (mailto:none@example.org)"}

def get(url, tries=3, wait=8):
    err = None
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as ex:
            err = ex; time.sleep(wait * (t + 1))
    raise err

def oa_abstract(inv):
    if not inv: return ""
    return " ".join(w for _, w in sorted((p, w) for w, ps in inv.items() for p in ps))

out = {"arxiv": {}, "openalex": {}, "forward": {}}
for q in ARX:
    try:
        root = ET.fromstring(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            dict(search_query=q, start=0, max_results=25, sortBy="relevance"))))
        tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
        out["arxiv"][q] = dict(total=int(tot.text) if tot is not None else None, hits=[
            dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                 year=e.find(ATOM + "published").text[:4], abstract=" ".join(e.find(ATOM + "summary").text.split()))
            for e in root.findall(ATOM + "entry")])
        print("arxiv", out["arxiv"][q]["total"], q, flush=True)
    except Exception as ex:
        out["arxiv"][q] = dict(error=f"{type(ex).__name__}: {ex}"); print("arxiv ERR", q, flush=True)
    time.sleep(3.5)
for q in OAQ:
    try:
        x = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(dict(search=q, per_page=20))))
        out["openalex"][q] = dict(total=x["meta"]["count"], hits=[dict(id=w["id"], doi=w.get("doi"), title=w.get("title"),
            year=w.get("publication_year"), cited=w.get("cited_by_count"), abstract=oa_abstract(w.get("abstract_inverted_index")))
            for w in x["results"]])
        print("openalex", out["openalex"][q]["total"], q, flush=True)
    except Exception as ex:
        out["openalex"][q] = dict(error=f"{type(ex).__name__}: {ex}")
    time.sleep(1.5)
for key, title in SEEDS.items():
    rec = {"seed_title": title}
    try:
        w = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": title, "per_page": 3})))["results"][0]
        rec.update(seed_id=w["id"], seed_found_title=w.get("title"), seed_cited=w.get("cited_by_count"))
        wid = w["id"].split("/")[-1]; cites = []
        for page in (1, 2, 3):
            y = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": f"cites:{wid}", "per_page": 100, "page": page})))
            cites += [dict(id=c["id"], title=c.get("title"), year=c.get("publication_year"), doi=c.get("doi"),
                           abstract=oa_abstract(c.get("abstract_inverted_index"))) for c in y["results"]]
            time.sleep(1.5)
            if len(y["results"]) < 100: break
        rec["n_citing_retrieved"] = len(cites)
        rec["keyword_hits"] = [c for c in cites if c["title"] and any(k in c["title"].lower() for k in KEY)]
    except Exception as ex:
        rec["error"] = f"{type(ex).__name__}: {ex}"
    out["forward"][key] = rec
    print("forward", key, rec.get("seed_found_title"), rec.get("n_citing_retrieved"), len(rec.get("keyword_hits", [])), flush=True)
out["date"] = datetime.datetime.utcnow().isoformat()
json.dump(out, open("../results/bt_kill_search.json", "w"), indent=1)
