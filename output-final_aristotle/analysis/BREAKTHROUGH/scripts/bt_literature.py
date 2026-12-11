"""Breakthrough mission: broad bottleneck scan + adversarial prior-art search.

Literature search only (no experiments, no model runs, no existing file touched). Sources: arXiv API
(all-field AND search, relevance-sorted) and OpenAlex (full-text search, reconstructed abstracts).
Google Scholar, Scopus, Web of Science and patent databases have no open API and were NOT searched.
Output: ../results/bt_literature.json   Run from analysis/BREAKTHROUGH/scripts: python3 bt_literature.py
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime, sys

Q = {
 # ---- K1 lead: decision-level quantum necessity / quantum-decidable band
 "K1a_decision_level_utility": [
   "quantum computing chemistry utility estimation application", "fault-tolerant quantum computing catalyst discovery feasibility",
   "quantum advantage chemistry which molecules need quantum computer", "quantum utility chemistry classical hardness instances",
   "resource estimation quantum chemistry relative energies precision", "chemical accuracy requirement quantum phase estimation energy differences",
   "quantum computing drug discovery resource estimate decision", "value of information quantum computation chemistry",
   "quantum computer screening transition metal complexes classical methods reliability",
   "precision requirement quantum algorithm chemistry decision"],
 "K1b_active_space_floor": [
   "active space truncation error quantum computing chemistry", "dynamic correlation correction quantum phase estimation",
   "perturbation theory reference wavefunction quantum computer NEVPT2", "basis set incompleteness quantum computing chemistry accuracy",
   "uncertainty quantification active space selection", "active space error estimate spin state energetics",
   "quantum computing active space size relative energy convergence", "systematic error bound complete active space energy differences"],
 "K1c_qpe_decisions": [
   "phase estimation energy gap sign", "quantum phase estimation decision problem energy threshold",
   "guided local Hamiltonian problem quantum chemistry", "dequantization quantum chemistry precision guiding state",
   "ground state energy estimation early fault tolerant quantum computer certification", "phase estimation overlap initial state cost chemistry",
   "initial state preparation quantum chemistry overlap", "energy difference phase estimation spin states quantum computer"],
 "K1d_classical_certify_hardness": [
   "reliability classical methods spin state energetics uncertainty", "P450 classical quantum computers reliably assessing electronic structure",
   "error bars DMRG extrapolation spin gap", "auxiliary field quantum Monte Carlo spin state transition metal benchmark",
   "evaluating evidence exponential quantum advantage ground state chemistry", "classical simulation FeMoco chemical accuracy",
   "conformal prediction quantum chemistry error", "calibrated uncertainty coupled cluster error prediction"],
 # ---- broad bottleneck scan for the candidate pool
 "K2_certified_bounds": ["lower bound ground state energy molecules semidefinite", "certified energy ordering lower upper bounds quantum computer"],
 "K3_active_space_selection_quantum": ["orbital entanglement active space selection quantum computer", "quantum information active space selection automated"],
 "K5_reaction_selectivity_quantum": ["reaction barrier quantum phase estimation selectivity", "transition state quantum computer catalysis resource"],
 "K6_excited_ordering_quantum": ["excited state ordering quantum phase estimation photochemistry", "multiple eigenstates phase estimation excited states chemistry"],
 "K7_overlap_prediction": ["predicting overlap trial state ground state quantum chemistry", "orthogonality catastrophe quantum phase estimation molecules"],
 "K8_rare_sampling": ["quantum walk sampling molecular conformations speedup", "quantum Markov chain Monte Carlo molecular"],
 "K14_verification": ["verifying quantum chemistry results beyond classical", "verifiable quantum advantage chemistry energy"],
 "K15_embedding_floor": ["quantum embedding error quantum computer solver DMET", "embedding uncertainty quantum computing chemistry"],
 "K16_multifidelity_allocation": ["multi-fidelity allocation quantum classical computation chemistry", "adaptive allocation quantum computer resources molecules screening"],
}
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "bt-literature-audit (mailto:none@example.org)"}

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

out, log = {}, []
for grp, qs in Q.items():
    for q in qs:
        rec, note = {"group": grp}, []
        try:
            sq = " AND ".join("all:" + w for w in q.split())
            root = ET.fromstring(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
                dict(search_query=sq, start=0, max_results=12, sortBy="relevance"))))
            tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
            rec["arxiv_total"] = int(tot.text) if tot is not None else None
            rec["arxiv"] = [dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                                 year=e.find(ATOM + "published").text[:4], abstract=" ".join(e.find(ATOM + "summary").text.split()))
                            for e in root.findall(ATOM + "entry")]
            note.append(f"arxiv={len(rec['arxiv'])}/{rec['arxiv_total']}")
        except Exception as ex:
            note.append(f"arxiv_error:{type(ex).__name__}")
        time.sleep(3.2)
        try:
            x = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(dict(search=q, per_page=12))))
            rec["openalex_total"] = x["meta"]["count"]
            rec["openalex"] = [dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                                    venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                                    cited=w.get("cited_by_count"), abstract=oa_abstract(w.get("abstract_inverted_index")))
                               for w in x["results"]]
            note.append(f"openalex={len(rec['openalex'])}/{rec['openalex_total']}")
        except Exception as ex:
            note.append(f"openalex_error:{type(ex).__name__}")
        out[q] = rec
        log.append(f"[{grp}] {q}: " + ", ".join(note)); print(log[-1], flush=True)

json.dump(dict(date=datetime.datetime.utcnow().isoformat(), log=log, records=out),
          open("../results/bt_literature.json", "w"), indent=1)
