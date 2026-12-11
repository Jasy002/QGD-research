"""Stage-4 targeted arXiv batch (kill queries for the Stage-4 candidates). Writes arxiv_results_stage4.json
and appends to arxiv_search_log.md."""
import json, time, urllib.parse, urllib.request, re

QUERIES = {
 "s4_decision_kernels": 'ti:"decision kernels" AND abs:"error mitigation"',
 "s4_shared_bias_ranking": 'abs:"shared bias" AND (abs:ranking OR abs:"top-k" OR abs:selection)',
 "s4_common_mode_ranking": 'abs:"common-mode" AND (abs:ranking OR abs:selection) AND abs:error',
 "s4_correlated_bias_bandit": 'abs:bandit AND abs:"correlated" AND abs:bias AND abs:identification',
 "s4_relative_systematic_error_certify": 'abs:"systematic error" AND abs:ranking AND (abs:certif* OR abs:guarantee)',
 "s4_cycle_closure": 'abs:"cycle closure"',
 "s4_hodgerank_bias": 'abs:HodgeRank AND abs:bias',
 "s4_difference_constraints_confidence": 'abs:"difference constraints" AND (abs:confidence OR abs:uncertainty OR abs:inference)',
 "s4_bias_aware_ranking": 'abs:"bias-aware" AND (abs:ranking OR abs:selection OR abs:"confidence interval")',
 "s4_mf_error_cancellation": 'abs:"multi-fidelity" AND abs:"error cancellation"',
 "s4_delta_learning_ranking": 'abs:"delta-learning" AND abs:ranking',
 "s4_misspecified_lipschitz_bandit": 'abs:misspecified AND abs:Lipschitz AND abs:bandit',
 "s4_mf_bandit_correlated_fidelities": 'abs:"multi-fidelity" AND abs:bandit AND abs:correlat*',
 "s4_quantum_energy_differences_mitigation": 'abs:quantum AND abs:"energy differences" AND abs:"error mitigation"',
 "s4_quantum_relative_energies_noise": 'abs:"relative energies" AND abs:"quantum computer" AND abs:noise',
 "s4_quantum_free_energy_pairwise": 'abs:"quantum computer" AND abs:"free energy" AND abs:ligand',
 "s4_partial_identification_ranking": 'abs:"partial identification" AND abs:rank*',
 "s4_possible_winners_uncertain_scores": 'abs:"necessary winner" OR abs:"possible winners" AND abs:uncertain',
 "s4_shortest_path_identified_set": 'abs:"identified set" AND abs:"shortest path"',
 "s4_active_learning_fep_topk": 'abs:"active learning" AND abs:"free energy" AND abs:"top"',
 "s4_active_space_ranking": 'abs:"active space" AND abs:quantum AND abs:ranking',
 "s4_error_mitigation_ranking_molecules": 'abs:"error mitigation" AND abs:ranking AND abs:molecul*',
 "s4_vqe_ligand_binding_ranking": 'abs:VQE AND abs:binding AND (abs:ranking OR abs:screening)',
 "s4_certified_ranking": 'ti:certified AND ti:ranking',
 "s4_worst_case_bias_linear_estimator_graph": 'abs:"worst-case bias" AND abs:graph',
 "s4_bounded_lipschitz_bias": 'abs:"bounded Lipschitz" AND abs:bias AND abs:estimat*',
 "s4_mf_ground_truth_unavailable": 'abs:"multi-fidelity" AND abs:"no ground truth"',
 "s4_rbfe_network_bias": 'abs:"perturbation network" AND abs:bias',
 "s4_rbfe_uncertainty_ranking": 'abs:"relative binding free energy" AND abs:ranking AND abs:uncertainty',
 "s4_pareto_bandit_fixed_confidence": 'abs:"Pareto set identification" OR (abs:Pareto AND abs:"fixed confidence" AND abs:bandit)',
 "s4_pareto_biased": 'abs:Pareto AND abs:bandit AND abs:bias',
 "s4_mf_knowledge_gradient_chem": 'abs:"knowledge gradient" AND abs:fidelity',
 "s4_bandit_pairwise_differences_cost": 'abs:bandit AND abs:"pairwise differences" AND abs:cost',
 "s4_transfer_bias_similarity": 'abs:"systematic error" AND abs:similarity AND abs:molecul*',
 "s4_zne_decision": 'abs:"zero-noise extrapolation" AND (abs:decision OR abs:ranking OR abs:selection)',
 "s4_quantum_screening_certify": 'abs:quantum AND abs:screening AND abs:certif*',
}

def run(q, n=25):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": n, "sortBy": "relevance"})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (DRQR stage4 audit)"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode()
    total = int(re.search(r"<opensearch:totalResults[^>]*>(\d+)<", xml).group(1))
    out = []
    for e in xml.split("<entry>")[1:]:
        g = lambda tag: (re.search(f"<{tag}>(.*?)</{tag}>", e, re.S) or [None, ""])[1].strip()
        out.append(dict(id=g("id").split("/abs/")[-1], title=" ".join(g("title").split()),
                        published=g("published")[:10], abstract=" ".join(g("summary").split()),
                        authors=re.findall(r"<name>(.*?)</name>", e)[:6]))
    return total, out

if __name__ == "__main__":
    allres, log = {}, ["\n## Stage-4 batch (" + time.strftime('%Y-%m-%d') + ")\n",
                       "| key | query | total hits | retrieved |", "|---|---|---|---|"]
    for key, q in QUERIES.items():
        total, hits = -1, []
        for attempt in range(3):
            try:
                total, hits = run(q); break
            except Exception:
                time.sleep(10)
        for h in hits:
            allres.setdefault(h["id"], dict(h, queries=[]))["queries"].append(key)
        log.append(f"| {key} | `{q}` | {total} | {len(hits)} |")
        time.sleep(3.5)
    json.dump(allres, open("arxiv_results_stage4.json", "w"), indent=1)
    open("arxiv_search_log.md", "a").write("\n".join(log) + f"\n\nUnique papers retrieved (Stage-4 batch): {len(allres)}\n")
    print(len(allres))
