"""Stage-4 non-arXiv literature search.

* Crossref REST API (`query.bibliographic`): metadata of journal, proceedings and book records deposited by
  IEEE, ACM, Springer, Elsevier, Wiley, ACS, APS, AIP, RSC, Taylor & Francis, INFORMS, SIAM, IOP, etc.
* Europe PMC REST API: PubMed/PMC plus preprint servers (bioRxiv, ChemRxiv, medRxiv, part of arXiv), with abstracts.

Writes stage4_results.json and stage4_search_log.md. Results are date-dependent; re-running reproduces the
protocol, not necessarily identical hit lists.
"""
import json, time, urllib.parse, urllib.request, sys

UA = {"User-Agent": "DRQR-stage4-literature-audit (mailto:research@example.org)"}

CROSSREF = {
 # A decision theory / certified ranking
 "cr_necessary_possible_topk": "necessary and possible top-k answers uncertain data",
 "cr_robust_ordinal_regression": "robust ordinal regression necessary possible preference relations",
 "cr_inference_on_ranks": "confidence sets for ranks inference on ranks",
 "cr_partial_identification_ranking": "partial identification ranking systematic error bounds",
 "cr_decision_focused_uq": "decision-focused uncertainty quantification",
 # B sequential
 "cr_topk_fixed_confidence": "top-k arm identification fixed confidence",
 "cr_misspecified_bai": "best arm identification misspecified models",
 "cr_contaminated_bai": "best arm identification reward contamination partial identifiability",
 "cr_crn_rs": "common random numbers ranking and selection procedures",
 "cr_active_ranking_pairwise": "active ranking from pairwise comparisons",
 "cr_dueling_topk": "dueling bandits top-k",
 "cr_structured_bai_graph": "best arm identification graph structure similarity",
 "cr_rs_bias": "ranking and selection biased simulation model discrepancy",
 # C multi-fidelity
 "cr_mf_bai": "multi-fidelity best arm identification",
 "cr_mf_rs": "multi-fidelity ranking and selection",
 "cr_mf_bo_molecules": "multi-fidelity Bayesian optimization molecules",
 "cr_mf_active_learning_chem": "multi-fidelity active learning quantum chemistry",
 "cr_mf_screening": "multi-fidelity high-throughput virtual screening",
 "cr_mf_no_ground_truth": "multi-fidelity model without ground truth highest fidelity biased",
 "cr_kennedy_ohagan": "predicting the output from a complex computer code when fast approximations are available",
 # D bias identification
 "cr_error_cancellation_relative": "systematic error cancellation relative energies similar molecules",
 "cr_isodesmic_error_cancellation": "error cancellation isodesmic reactions connectivity-based hierarchy",
 "cr_bias_aware_ci": "simple and honest confidence intervals nonparametric regression",
 "cr_optimal_inference_class": "optimal inference in a class of regression models",
 "cr_donoho_minimax_linear": "statistical estimation and optimal recovery",
 "cr_sensitivity_bounds_bias": "worst-case bias bounds sensitivity analysis linear estimator",
 # E quantum
 "cr_decision_aware_qem": "decision-aware quantum error mitigation downstream decision",
 "cr_shot_allocation": "optimal shot allocation variational quantum eigensolver",
 "cr_zne_richardson_opt": "optimization of Richardson extrapolation for quantum error mitigation",
 "cr_zne_shot": "zero-noise extrapolation shot allocation variance",
 "cr_quantum_bandit_measurement": "bandit quantum measurement allocation",
 "cr_quantum_gambling_vqe": "quantum gambling best-arm strategies generator selection adaptive VQE",
 "cr_correlated_sampling_energy_diff": "correlated sampling energy differences quantum computer",
 "cr_qem_energy_differences": "error mitigation energy differences quantum chemistry cancellation",
 "cr_quantum_drug_pipeline": "hybrid quantum computing pipeline drug discovery",
 "cr_quantum_resource_binding": "quantum computing binding energy resource estimation",
 "cr_quantum_chem_screening": "quantum computer screening molecules ranking",
 # F quantum chemistry
 "cr_cbs_uncertainty": "complete basis set extrapolation uncertainty estimation",
 "cr_active_space_auto": "automated active space selection",
 "cr_qc_error_estimation": "error estimation quantum chemistry method uncertainty",
 "cr_dft_error_ranking": "density functional error ranking reaction energies reliability",
 # G molecular
 "cr_diffnet": "optimal measurement network of pairwise differences",
 "cr_rbfe_design": "optimal designs for pairwise calculation free energy perturbation",
 "cr_himap": "HiMap optimal perturbation graph relative binding free energy",
 "cr_cycle_closure": "cycle closure correction free energy perturbation",
 "cr_fep_benchmark": "accurate and reliable prediction of relative ligand binding potency",
 "cr_fep_max_accuracy": "maximal and current accuracy of rigorous protein-ligand binding free energy calculations",
 "cr_active_learning_fep": "active learning relative binding free energy",
 "cr_fep_error_size": "free energy perturbation error dependence perturbation size",
 "cr_htvs_decision": "optimal decision making high-throughput virtual screening pipelines",
 "cr_multixc_qm9": "MultiXC-QM9 multi-level quantum chemical methods dataset",
 "cr_gmtkn55": "GMTKN55 database general main group thermochemistry kinetics noncovalent",
 # H multi-objective
 "cr_pareto_bai": "Pareto front identification bandit",
 "cr_robust_pareto_uncertain": "Pareto optimality uncertain objectives interval dominance",
 "cr_mo_molecular": "multi-objective molecular optimization Pareto uncertainty",
 # VOI
 "cr_knowledge_gradient": "knowledge-gradient policy sequential information collection",
 "cr_mf_knowledge_gradient": "multi-fidelity knowledge gradient",
 "cr_decision_focused_al": "decision-focused learning active learning",
 # kill queries
 "cr_kill_shared_bias_ranking": "ranking under shared systematic bias paired estimators",
 "cr_kill_cancellation_certify": "certify ranking error cancellation approximate methods",
 "cr_kill_difference_constraints_inference": "difference constraints shortest paths interval inference",
 "cr_kill_bias_graph_measurement": "worst-case error bound network of relative measurements",
 "cr_kill_coupled_fidelity": "fidelity selection coupled comparison candidates",
 "cr_kill_lipschitz_bias_ranking": "Lipschitz systematic error ranking guarantee",
 "cr_kill_bounded_lipschitz_dual": "bounded Lipschitz norm Kantorovich Rubinstein duality flat norm",
 "cr_kill_synchronization_graph": "estimation from pairwise differences graph synchronization bounds",
 "cr_kill_decision_identifiability": "decision identifiability partial identification decision",
}

EPMC = {
 "ep_rbfe_graph_design": '"perturbation graph" AND (optimal OR design) AND "free energy"',
 "ep_cycle_closure": '"cycle closure" AND "free energy"',
 "ep_error_cancellation": '"error cancellation" AND (ranking OR relative) AND (DFT OR "quantum chemistry")',
 "ep_quantum_drug": '"quantum computing" AND "drug discovery" AND (VQE OR "variational quantum")',
 "ep_mf_active_learning": '"multi-fidelity" AND ("active learning" OR "Bayesian optimization") AND molecul*',
 "ep_fep_active_learning": '"active learning" AND ("free energy perturbation" OR "binding free energy")',
 "ep_fep_uncertainty_ranking": '"free energy" AND ranking AND uncertainty AND ligands AND systematic',
 "ep_quantum_ranking_ligands": 'quantum AND ligand AND ranking AND ("error mitigation" OR "noisy")',
 "ep_decision_identifiability": '"decision" AND "partial identification" AND ranking',
}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def crossref(q, rows=12):
    url = ("https://api.crossref.org/works?query.bibliographic=" + urllib.parse.quote(q) +
           f"&rows={rows}&select=title,DOI,issued,container-title,author,type,abstract")
    d = get(url)["message"]
    out = []
    for it in d["items"]:
        yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        out.append(dict(id="doi:" + it["DOI"], doi=it["DOI"], title=(it.get("title") or [""])[0], year=yr,
                        venue=(it.get("container-title") or [""])[0], type=it.get("type"),
                        authors=[(a.get("given", "") + " " + a.get("family", "")).strip()
                                 for a in it.get("author", [])][:6],
                        abstract=it.get("abstract", "")))
    return d.get("total-results", -1), out

def epmc(q, rows=12):
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) +
           f"&format=json&pageSize={rows}&resultType=core")
    d = get(url)
    out = []
    for it in d.get("resultList", {}).get("result", []):
        out.append(dict(id="epmc:" + str(it.get("id")), doi=it.get("doi"), title=it.get("title"),
                        year=it.get("pubYear"), venue=(it.get("journalInfo", {}).get("journal", {}) or {}).get("title")
                        or it.get("bookOrReportDetails", {}).get("publisher", "preprint"),
                        type=it.get("pubType"), authors=(it.get("authorString") or "").split(", ")[:6],
                        abstract=it.get("abstractText", "")))
    return d.get("hitCount", -1), out

if __name__ == "__main__":
    allres = {}
    log = ["# Stage-4 non-arXiv search log", "", f"Run date: {time.strftime('%Y-%m-%d')}.", "",
           "| source | key | query | total hits | retrieved |", "|---|---|---|---|---|"]
    for src, table, fn in (("Crossref", CROSSREF, crossref), ("EuropePMC", EPMC, epmc)):
        for key, q in table.items():
            total, hits = -1, []
            for attempt in range(3):
                try:
                    total, hits = fn(q); break
                except Exception as e:
                    print(key, e, file=sys.stderr); time.sleep(5)
            for h in hits:
                allres.setdefault(h["id"], dict(h, queries=[]))["queries"].append(key)
            log.append(f"| {src} | {key} | `{q}` | {total} | {len(hits)} |")
            time.sleep(1.0)
    json.dump(allres, open("stage4_results.json", "w"), indent=1)
    log.append(f"\nUnique records retrieved: {len(allres)}\n")
    open("stage4_search_log.md", "w").write("\n".join(log))
    print(len(allres))
