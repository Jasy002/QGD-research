"""Stage-3 prior-art search (research-question discovery).

Sources: arXiv API (AND of all-field words, relevance-sorted) and OpenAlex (full-text search, with
reconstructed abstracts). Google Scholar, Scopus, Web of Science and patent databases have no open API
and were NOT searched. Output: ../results/s3_literature.json (every query, hit counts, every record).
Run from analysis/STAGE3/scripts:  python3 s3_literature.py
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime

# topic group -> queries (groups A-Q follow the Stage-3 brief; X* are candidate-specific adversarial searches)
Q = {
 "A_quantum_delta_learning": ["quantum kernel delta learning", "quantum machine learning correction semiempirical",
     "quantum machine learning delta learning molecular energy", "variational quantum circuit delta machine learning chemistry"],
 "B_quantum_residual_discrepancy": ["quantum model discrepancy learning", "quantum neural network residual correction physics model",
     "quantum machine learning error correction force field", "hybrid quantum residual learning"],
 "C_quantum_electronic_structure_error": ["quantum machine learning electronic structure error", "quantum computing correction density functional error",
     "quantum machine learning correlation energy prediction", "quantum kernel molecular energy prediction"],
 "D_qgnn_quantum_graph": ["quantum graph neural network molecular", "quantum evolution kernel graph", "quantum walk graph kernel molecules",
     "Rydberg graph kernel molecules", "equivariant quantum graph neural network"],
 "E_complementary_information": ["quantum classical complementary features", "quantum features beyond classical representations molecules",
     "dequantization quantum machine learning", "classical surrogate quantum machine learning model", "quantum reservoir classical simulability"],
 "F_quantum_feature_augmentation": ["quantum feature augmentation classical model", "hybrid quantum classical kernel combination",
     "quantum reservoir computing molecular property", "projected quantum kernel chemistry"],
 "G_decision_aware_qml": ["decision-focused learning quantum", "task-aware quantum machine learning", "quantum machine learning ranking objective",
     "decision-focused learning molecular screening"],
 "H_qml_conformal_uncertainty": ["quantum conformal prediction", "conformal prediction quantum machine learning shots",
     "uncertainty quantification quantum neural network", "quantum machine learning calibration uncertainty shot noise",
     "Bayesian quantum machine learning uncertainty"],
 "I_selective_molecular_computation": ["selective computation molecules uncertainty escalation", "selective prediction molecular property abstention",
     "learning to defer chemistry", "adaptive computation budget virtual screening"],
 "J_multifidelity_quantum_chemistry": ["multi-fidelity machine learning quantum chemistry", "multifidelity Gaussian process molecular energies",
     "multi-level quantum chemistry cost accuracy", "multi-fidelity quantum computing chemistry"],
 "K_isomer_energy_ranking": ["isomer energy ranking machine learning", "conformer energy ranking uncertainty", "isomerization energies machine learning QM9",
     "relative energies ranking semiempirical GFN2-xTB accuracy"],
 "L_excited_states_nonadiabatic": ["quantum computing conical intersection", "quantum machine learning excited states molecules",
     "machine learning nonadiabatic dynamics conical intersections", "variational quantum excited states nonadiabatic coupling"],
 "M_reaction_barriers": ["quantum computing reaction barrier", "machine learning transition state barrier prediction uncertainty",
     "delta learning reaction barrier semiempirical"],
 "N_distribution_shift": ["molecular property prediction distribution shift", "out-of-distribution molecular machine learning benchmark",
     "quantum machine learning generalization distribution shift", "conformal prediction covariate shift molecules"],
 "O_low_data": ["low data molecular property prediction", "quantum machine learning small data advantage", "few-shot molecular property prediction quantum"],
 "P_active_learning_adaptive_fidelity": ["active learning quantum chemistry high fidelity", "adaptive fidelity selection molecular simulation",
     "Bayesian optimization multi-fidelity molecules", "active learning quantum computer chemistry"],
 "Q_drug_discovery_qml_bottlenecks": ["quantum computing drug discovery bottleneck", "quantum computing drug discovery review",
     "quantum computing binding free energy", "quantum computing cytochrome P450 multireference", "quantum advantage chemistry practical"],
 # candidate-specific adversarial searches
 "X1_shot_budget_decision": ["adaptive shot allocation", "shot allocation variational quantum eigensolver", "shot frugal quantum kernel",
     "measurement budget quantum kernel estimation", "exponential concentration quantum kernels shots", "finite shot quantum machine learning inference",
     "shot noise quantum reservoir computing", "adaptive measurement quantum machine learning inference cost"],
 "X2_quantum_oracle_ranking": ["energy differences quantum computer measurement", "quantum phase estimation energy gap ranking",
     "sequential testing quantum measurements stopping", "best arm identification quantum measurement", "quantum computing conformer ranking",
     "quantum computing isomer energies", "correlated sampling energy differences quantum Monte Carlo", "confidence sequence stopping rule measurement"],
 "X3_multireference_escalation": ["machine learning multireference character diagnostic", "strong correlation diagnostic machine learning",
     "which molecules need quantum computer", "quantum computing active space selection strongly correlated molecules",
     "sample-based quantum diagonalization chemistry"],
 "X4_conformal_adaptive": ["conformal prediction adaptive data collection", "conformal prediction noisy features", "conformal prediction measurement error covariates",
     "conformal prediction with missing or noisy inputs", "anytime valid conformal prediction", "conformal prediction active sampling budget"],
 "X5_classical_surrogate_theory": ["Pauli propagation classical simulation", "classical shadows surrogate quantum model", "mean-field classical simulation quantum dynamics features",
     "quantum reservoir computing dequantization"],
 "X6_reference_uncertainty": ["reference data uncertainty benchmark quantum chemistry", "G4(MP2) error multireference", "label noise quantum chemistry reference errors machine learning"],
}
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "S3-audit (mailto:none@example.org)"}


def get(url, tries=3, wait=5):
    err = None
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as ex:
            err = ex
            time.sleep(wait * (t + 1))
    raise err


def oa_abstract(inv):
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


out, log = {}, []
for grp, qs in Q.items():
    for q in qs:
        rec, note = {"group": grp}, []
        try:
            sq = " AND ".join("all:" + w for w in q.replace("(", " ").replace(")", " ").split())
            x = get("http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
                dict(search_query=sq, start=0, max_results=20, sortBy="relevance")))
            root = ET.fromstring(x)
            tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
            rec["arxiv_total"] = int(tot.text) if tot is not None else None
            rec["arxiv"] = [dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                                 year=e.find(ATOM + "published").text[:4],
                                 abstract=" ".join(e.find(ATOM + "summary").text.split()))
                            for e in root.findall(ATOM + "entry")]
            note.append(f"arxiv={len(rec['arxiv'])}/{rec['arxiv_total']}")
        except Exception as ex:
            note.append(f"arxiv_error:{type(ex).__name__}")
        time.sleep(3.5)
        try:
            x = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(dict(search=q, per_page=20))))
            rec["openalex_total"] = x["meta"]["count"]
            rec["openalex"] = [dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                                    venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                                    cited=w.get("cited_by_count"),
                                    abstract=oa_abstract(w.get("abstract_inverted_index"))) for w in x["results"]]
            note.append(f"openalex={len(rec['openalex'])}/{rec['openalex_total']}")
        except Exception as ex:
            note.append(f"openalex_error:{type(ex).__name__}")
        time.sleep(1)
        out[q] = rec
        log.append(f"[{grp}] {q}: " + ", ".join(note))
        print(log[-1], flush=True)

json.dump(dict(date=datetime.datetime.utcnow().isoformat(), log=log, records=out),
          open("../results/s3_literature.json", "w"), indent=1)
