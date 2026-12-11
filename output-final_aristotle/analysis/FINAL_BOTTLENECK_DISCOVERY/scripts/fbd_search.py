"""FINAL BOTTLENECK DISCOVERY - literature search (search only; no experiments, no existing file touched).

Sources queried programmatically: arXiv API (relevance-sorted, all-field), OpenAlex (works search),
Crossref (works query). Semantic Scholar returned HTTP 429 (rate-limited) at test time and is attempted
once per query with graceful failure. Google Scholar, Scopus, Web of Science, IEEE Xplore, ACM DL and
patent databases have no open API reachable from this environment and were NOT searched programmatically.
Output: ../results/fbd_search.json  (run from scripts/: python3 fbd_search.py)
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime, sys

# query families: B = bottleneck / classical failure, Q = quantum mechanism, P = prior art (exact problem + quantum)
Q = {
 "A_drug_discovery": {"B": ["quantum computing drug discovery critical assessment realistic", "drug design quantum computers perspective limitations"],
                      "P": ["quantum computing drug discovery pipeline end-to-end"]},
 "B_property_prediction": {"B": ["machine learning interatomic potentials failure multireference open shell", "molecular property prediction data scarcity strongly correlated"]},
 "C_protein_ligand": {"B": ["protein ligand interaction energy quantum mechanical accuracy error benchmark", "covalent inhibitor QM/MM reaction barrier accuracy"],
                      "P": ["quantum computer protein ligand binding energy simulation"]},
 "D_docking": {"B": ["molecular docking scoring function failure pose prediction limitations"],
               "P": ["quantum annealing molecular docking", "quantum computing molecular docking"]},
 "E_binding_free_energy": {"B": ["alchemical free energy perturbation error sources sampling force field", "binding free energy prediction accuracy limitations"],
                           "P": ["quantum algorithm free energy estimation molecular", "quantum computing binding free energy"]},
 "F_reaction_prediction": {"B": ["reaction outcome prediction failure electronic structure selectivity"], "P": ["quantum computer reaction selectivity prediction"]},
 "G_pathway_selection": {"B": ["automated reaction network exploration combinatorial explosion"], "P": ["quantum computing reaction network exploration"]},
 "H_transition_state": {"B": ["transition state search failure multireference barrier height error"], "P": ["transition state quantum computer energy barrier"]},
 "I_strong_correlation": {"B": ["evaluating evidence exponential quantum advantage ground state quantum chemistry", "classical simulation strongly correlated molecules DMRG limits"],
                          "Q": ["quantum phase estimation strongly correlated molecule resource estimate"]},
 "J_transition_metal": {"B": ["transition metal catalysis DFT failure multireference benchmark"], "P": ["FeMoco quantum computer resource estimate"]},
 "K_spin_state": {"B": ["spin state energetics benchmark uncertainty transition metal complexes"], "P": ["spin state ordering quantum computer"]},
 "L_photochemistry": {"B": ["prediction challenge cyclobutanone photodissociation ultrafast", "photochemistry simulation electronic structure method dependence nonadiabatic"],
                      "P": ["photochemistry quantum computer simulation"]},
 "M_nonadiabatic_dynamics": {"B": ["multilayer MCTDH limitations anharmonic many states", "tensor network quantum dynamics entanglement growth long time vibronic", "surface hopping accuracy failure decoherence benchmark exact"],
                             "Q": ["quantum algorithm vibronic dynamics resource estimation", "nonadiabatic molecular quantum dynamics quantum computer", "analog quantum simulation vibronic coupling bosonic modes"]},
 "N_conical_intersections": {"B": ["conical intersection geometric phase dynamics simulation challenge"], "P": ["quantum simulation conical intersection trapped ions", "conical intersection quantum computer"]},
 "O_excited_states": {"B": ["excited state methods failure double excitation charge transfer benchmark"], "P": ["excited states quantum phase estimation molecules", "excited state quantum algorithm photochemistry resource"]},
 "P_charge_transfer": {"B": ["hierarchical equations of motion limitation large systems low temperature", "charge transfer dynamics open quantum system exact simulation cost"],
                       "Q": ["quantum algorithm open quantum system dynamics energy transfer", "quantum simulation electron transfer dynamics"]},
 "Q_proton_electron_transfer": {"B": ["proton coupled electron transfer nuclear quantum effects simulation challenges"], "P": ["proton transfer tunneling quantum computer simulation"]},
 "R_catalysis": {"B": ["computational catalysis accuracy limitations DFT error activity prediction"], "P": ["quantum computing catalysis resource estimation fault tolerant"]},
 "S_enzyme": {"B": ["enzyme reaction mechanism QM/MM accuracy limitations multireference"], "P": ["cytochrome P450 quantum computer"]},
 "T_molecular_dynamics": {"B": ["rare event sampling molecular dynamics timescale bottleneck"], "P": ["quantum algorithm molecular dynamics speedup", "quantum walk Markov chain Monte Carlo molecular sampling"]},
 "U_free_energy": {"B": ["free energy calculation convergence sampling error"], "Q": ["quantum amplitude estimation Monte Carlo chemistry thermodynamics", "focus beyond quadratic speedups error corrected quantum advantage"]},
 "V_solvation": {"B": ["implicit solvation model failure explicit solvent accuracy"], "P": ["quantum computing solvation model"]},
 "W_electronic_structure": {"B": ["ground state energy estimation classical heuristics hardness chemistry"], "Q": ["quantum phase estimation initial state overlap orthogonality catastrophe"]},
 "X_multireference": {"B": ["multireference perturbation theory intruder state active space limitation"], "P": ["multireference quantum computer dynamic correlation"]},
 "Y_materials_interfaces": {"B": ["surface adsorption energy DFT error strongly correlated oxide"], "P": ["quantum embedding periodic system quantum computer"]},
 "Z_molecular_optimization": {"B": ["molecular design combinatorial optimization chemical space"], "P": ["quantum optimization molecular design", "quantum generative model molecule design"]},
 # spectroscopy / spin dynamics (surfaced during screening)
 "SP_NMR_spin_dynamics": {"B": ["polynomially scaling spin dynamics simulation state space restriction", "NMR spectrum simulation strongly coupled spin systems exponential"],
                          "P": ["NMR spectroscopy quantum simulation digital", "nuclear spin echoes molecular geometry quantum computer", "zero field NMR quantum simulation"]},
 "SP_vibrational_spectra": {"P": ["anharmonic vibrational spectra quantum computer", "vibrational structure quantum algorithm"]},
 "SP_xray_spectroscopy": {"P": ["X-ray absorption spectroscopy quantum computer simulation"]},
 "SP_dynamics_hardness": {"B": ["classical simulability chemical quantum dynamics advantage", "real-time quantum dynamics quantum advantage chemistry"],
                          "P": ["quantum advantage chemical dynamics trapped ion condensed phase"]},
 # kill searches aimed at the final surviving / near-surviving candidates
 "KILL_vibronic_branching": {"P": ["quantum simulation nonadiabatic branching ratio quantum yield", "singlet fission quantum algorithm", "vibronic model Hamiltonian quantum simulation linear vibronic coupling",
                                   "internal conversion rate quantum computer", "intersystem crossing quantum simulation qubits"]},
 "KILL_model_error_dynamics": {"B": ["vibronic coupling model parameterization error electronic structure dynamics sensitivity", "linear vibronic coupling model accuracy validity"]},
}
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "fbd-literature-audit (mailto:none@example.org)"}

def get(url, tries=3, wait=6):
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

def arxiv(q, n=15):
    terms = " AND ".join("all:" + w for w in q.split())
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": terms, "max_results": n, "sortBy": "relevance"})
    root = ET.fromstring(get(url)); out = []
    for e in root.findall(ATOM + "entry"):
        out.append({"src": "arXiv", "id": e.find(ATOM + "id").text.split("/abs/")[-1], "title": " ".join(e.find(ATOM + "title").text.split()),
                    "year": e.find(ATOM + "published").text[:4], "abstract": " ".join(e.find(ATOM + "summary").text.split())[:1500]})
    time.sleep(3.2); return out

def openalex(q, n=15):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": n, "mailto": "none@example.org"})
    d = json.loads(get(url)); out = []
    for w in d.get("results", []):
        out.append({"src": "OpenAlex", "id": w.get("doi") or w.get("id"), "title": w.get("title"), "year": w.get("publication_year"),
                    "cited_by": w.get("cited_by_count"), "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                    "abstract": oa_abstract(w.get("abstract_inverted_index"))[:1500]})
    return out, d.get("meta", {}).get("count")

def crossref(q, n=10):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query": q, "rows": n, "select": "DOI,title,issued,container-title,is-referenced-by-count"})
    d = json.loads(get(url)); out = []
    for w in d["message"]["items"]:
        out.append({"src": "Crossref", "id": w.get("DOI"), "title": (w.get("title") or [""])[0], "year": ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                    "venue": (w.get("container-title") or [""])[0], "cited_by": w.get("is-referenced-by-count")})
    return out, d["message"].get("total-results")

def s2(q, n=10):
    url = "https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode({"query": q, "limit": n, "fields": "title,year,externalIds,citationCount"})
    d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()); time.sleep(1.5)
    return [{"src": "S2", "id": (p.get("externalIds") or {}).get("ArXiv") or (p.get("externalIds") or {}).get("DOI"), "title": p["title"], "year": p.get("year"), "cited_by": p.get("citationCount")} for p in d.get("data", [])]

res = {"date_utc": datetime.datetime.utcnow().isoformat(), "queries": []}
for area, fams in Q.items():
    for fam, qs in fams.items():
        for q in qs:
            rec = {"area": area, "family": fam, "query": q, "errors": []}
            for name, fn in (("arxiv", arxiv), ("openalex", openalex), ("crossref", crossref), ("s2", s2)):
                try:
                    r = fn(q)
                    if isinstance(r, tuple): rec[name], rec[name + "_total"] = r
                    else: rec[name] = r
                except Exception as ex:
                    rec[name] = []; rec["errors"].append(f"{name}: {ex}")
            res["queries"].append(rec); print(area, fam, q, {k: len(rec.get(k, [])) for k in ("arxiv", "openalex", "crossref", "s2")}, rec["errors"], flush=True)
json.dump(res, open("../results/fbd_search.json", "w"), indent=1)
print("done")
