"""Stage-4 literature search through the OpenAlex API (indexes journal, conference, preprint and
repository records from Crossref, PubMed, arXiv, IEEE, ACM, Springer, Elsevier, ACS, APS, AIP, Wiley,
PMLR/NeurIPS proceedings, theses and more). Writes openalex_results.json and openalex_search_log.md.

Usage:  python3 openalex_search.py            (re-runs every query; results are date-dependent)
"""
import json, time, urllib.parse, urllib.request, sys

QUERIES = {
 # A. decision theory / certified ranking
 "certified_ranking_uncertainty": "certified ranking under uncertainty interval scores top-k",
 "necessary_possible_topk": "necessary and possible top-k uncertain scores",
 "robust_ordinal_regression_necessary": "necessary and possible preference relations robust ordinal regression",
 "partial_identification_ranking": "partial identification ranking inference ranks",
 "inference_on_ranks": "confidence sets for ranks inference on ranks",
 "decision_focused_uq": "decision-focused uncertainty quantification",
 # B. sequential
 "topk_identification_bandit": "top-k arm identification fixed confidence",
 "misspecified_bai": "misspecified best arm identification bias",
 "partially_identifiable_bai": "partially identifiable best arm identification contamination",
 "biased_bandit_all_sources": "best arm identification biased feedback no unbiased source",
 "correlated_arms_bai": "best arm identification correlated arms common random numbers",
 "crn_ranking_selection": "common random numbers ranking and selection procedure",
 "pairwise_topk_active": "active ranking from pairwise comparisons top-k",
 "dueling_bandit_topk": "dueling bandits top-k identification",
 "difference_bandit_relative": "bandit relative feedback differences of arms identification",
 # C. multi-fidelity
 "mf_bai": "multi-fidelity best arm identification",
 "mf_biased_all_levels": "multi-fidelity no exact fidelity biased highest fidelity",
 "mf_correlated_error": "multi-fidelity correlated systematic error ranking",
 "mf_ranking_selection": "multi-fidelity ranking and selection simulation",
 "mf_active_learning_chem": "multi-fidelity active learning molecules quantum chemistry",
 "mf_bo_molecules": "multi-fidelity Bayesian optimization molecular discovery",
 "mf_cost_aware_screening": "cost-aware multi-fidelity virtual screening",
 # D. bias identification
 "systematic_error_cancellation_ranking": "systematic error cancellation relative energies ranking",
 "error_cancellation_dft_similar": "error cancellation similar molecules density functional relative",
 "bias_aware_confidence_interval": "bias-aware confidence intervals minimax linear estimator",
 "optimal_recovery_linear_functional": "optimal recovery linear functional worst-case bias",
 "lipschitz_bias_identification": "Lipschitz bias partial identification bounds",
 "difference_constraints_shortest_path_bounds": "difference constraints shortest path interval bounds inference",
 # E. quantum
 "shot_allocation_decision": "shot allocation quantum measurement decision",
 "decision_aware_qem": "decision-aware quantum error mitigation",
 "zne_shot_allocation": "zero-noise extrapolation shot allocation optimal",
 "richardson_extrapolation_qem_optimization": "Richardson extrapolation quantum error mitigation optimization nodes",
 "qem_correlated_errors_relative": "quantum error mitigation relative energies error cancellation",
 "vqe_energy_differences": "variational quantum eigensolver energy differences correlated sampling",
 "quantum_bandit_measurement": "bandit algorithm quantum measurement allocation",
 "quantum_resource_estimation_chem": "quantum resource estimation drug discovery binding energy",
 "quantum_chem_screening_pipeline": "quantum computing pipeline drug discovery screening molecules",
 # F. quantum chemistry
 "cbs_extrapolation_uncertainty": "complete basis set extrapolation uncertainty",
 "active_space_selection_automatic": "automatic active space selection error",
 "method_selection_qc": "quantum chemistry method selection error estimation",
 "uncertainty_qc_calibration": "uncertainty quantification quantum chemistry prediction calibration error",
 # G. molecular
 "rbfe_network_design": "optimal design perturbation graph relative binding free energy",
 "diffnet_pairwise": "optimal measurement network of pairwise differences",
 "cycle_closure_fep": "cycle closure correction free energy perturbation",
 "active_learning_fep": "active learning relative binding free energy lead optimization",
 "fep_error_perturbation_size": "free energy perturbation error perturbation size heavy atoms",
 "ligand_ranking_uncertainty": "ligand ranking uncertainty binding affinity prediction",
 "htvs_optimal_decision": "optimal decision making high-throughput virtual screening pipeline",
 "adaptive_screening_certification": "adaptive screening certification molecules confidence",
 # H. multi-objective
 "pareto_bandit_identification": "Pareto front identification bandit fixed confidence",
 "pareto_uncertain_dominance": "robust Pareto dominance uncertain objectives certification",
 "multiobjective_molecular_uncertainty": "multi-objective molecular optimization uncertainty Pareto",
 # VOI
 "knowledge_gradient_ranking": "knowledge gradient ranking and selection",
 "voi_multi_fidelity": "value of information multi-fidelity selection",
 "decision_focused_active_learning": "decision-focused active learning",
 # stage-4 specific kill queries
 "kill_certification_error_cancellation": "certification decision error cancellation shared bias multi-fidelity",
 "kill_bias_shortest_path_graph": "worst-case bias graph shortest path relative measurements",
 "kill_bounded_lipschitz_bias": "bounded Lipschitz systematic error ranking guarantee",
 "kill_topk_differential_bias": "top-k selection differential bias paired comparisons",
 "kill_mf_coupled_fidelity_assignment": "fidelity assignment coupled candidates comparison cost NP-hard",
 "kill_relative_ranking_quantum": "relative ranking quantum computer molecules correlated noise",
 "kill_kantorovich_bias": "Kantorovich Rubinstein duality worst-case bias estimator",
 "kill_bias_variance_flow": "electrical flow shortest path estimator bias variance graph",
 "kill_ranking_calibration_error_structure": "ranking molecules with approximate methods systematic error correlation",
}

FIELDS = "id,doi,title,publication_year,primary_location,authorships,abstract_inverted_index,cited_by_count,type"

def abstract(inv):
    if not inv:
        return ""
    pos = []
    for w, idx in inv.items():
        for i in idx:
            pos.append((i, w))
    return " ".join(w for _, w in sorted(pos))

def run(q, per_page=15):
    url = ("https://api.openalex.org/works?filter=title_and_abstract.search:" + urllib.parse.quote(q) +
           f"&per-page={per_page}&select={FIELDS}&mailto=research@example.org")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)
    out = []
    for w in d.get("results", []):
        loc = w.get("primary_location") or {}
        src = (loc.get("source") or {}) if loc else {}
        out.append(dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                        venue=src.get("display_name"), type=w.get("type"),
                        authors=[a["author"]["display_name"] for a in (w.get("authorships") or [])][:6],
                        cited=w.get("cited_by_count"), abstract=abstract(w.get("abstract_inverted_index"))))
    return d.get("meta", {}).get("count", -1), out

if __name__ == "__main__":
    allres, log = {}, ["# OpenAlex search log (Stage 4)", "",
                       f"Run date: {time.strftime('%Y-%m-%d')}. Filter title_and_abstract.search (all words must match title/abstract), relevance-ranked, top 15 records per query.", "",
                       "| key | query | total hits | retrieved |", "|---|---|---|---|"]
    for key, q in QUERIES.items():
        total, hits = -1, []
        for attempt in range(3):
            try:
                total, hits = run(q); break
            except Exception as e:
                print(key, e, file=sys.stderr); time.sleep(5)
        for h in hits:
            allres.setdefault(h["id"], dict(h, queries=[]))["queries"].append(key)
        log.append(f"| {key} | `{q}` | {total} | {len(hits)} |")
        time.sleep(0.5)
    json.dump(allres, open("openalex_results.json", "w"), indent=1)
    log.append(f"\nUnique records retrieved: {len(allres)}\n")
    open("openalex_search_log.md", "w").write("\n".join(log))
    print(len(allres))
