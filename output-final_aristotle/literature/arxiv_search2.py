"""Second, targeted arXiv query batch (Stage-3 P0). Writes arxiv_results2.json and appends to arxiv_search_log.md."""
import json, time
from arxiv_search import run
QUERIES = {
 "misspecified_bandit_bai": 'abs:misspecified AND abs:"arm identification"',
 "partial_identification_bandit": 'abs:"partial identification" AND abs:bandit',
 "robust_bai_bias_bound": 'abs:"arm identification" AND abs:"bias bound"',
 "bai_unbounded_bias_offline": 'abs:"arm identification" AND abs:offline AND abs:bias',
 "biased_proxy_identification": 'abs:proxy AND abs:biased AND abs:"arm identification"',
 "lucbpp": 'abs:"LUCB++"',
 "simulator_top_k": 'abs:simulator AND abs:"top-k" AND abs:bandit',
 "anytime_topk": 'abs:anytime AND abs:"top-k" AND abs:identification',
 "confidence_sequence_topk": 'abs:"confidence sequences" AND (abs:"top-k" OR abs:"best arm")',
 "topk_abstain": 'abs:"top-k" AND (abs:abstain OR abs:abstention OR abs:unresolved)',
 "multifidelity_no_exact": 'abs:"multi-fidelity" AND abs:"ground truth" AND abs:bandit',
 "multifidelity_biased_all": 'abs:"multi-fidelity" AND abs:"biased" AND abs:"best"',
 "mf_ranking_selection": 'abs:"multi-fidelity" AND abs:"ranking and selection"',
 "mf_bias_floor": 'abs:fidelity AND abs:"bias floor"',
 "quantum_topk_selection": 'abs:quantum AND abs:"top-k" AND (abs:shots OR abs:measurement)',
 "quantum_ranking_shots": 'abs:quantum AND abs:ranking AND abs:shots',
 "quantum_measurement_bandit_chem": 'abs:bandit AND abs:"quantum chemistry"',
 "quantum_sequential_testing_shots": 'abs:quantum AND abs:"sequential" AND abs:"shot" AND abs:"stopping"',
 "vqe_candidate_screening_shots": 'abs:"variational quantum eigensolver" AND abs:screening',
 "error_mitigation_bias_finite_shot": 'abs:"error mitigation" AND abs:bias AND abs:"finite-shot"',
 "zne_bias_variance": 'abs:"zero-noise extrapolation" AND abs:bias AND abs:variance',
 "ligand_ranking_uncertainty_fep": 'abs:"free energy" AND abs:ranking AND abs:"active learning"',
 "adaptive_fidelity_screening_bandit": 'abs:fidelity AND abs:screening AND abs:"arm"',
 "racing_bias": 'abs:racing AND abs:bias AND abs:selection',
 "indifference_zone_bias": 'abs:"indifference-zone" AND abs:bias',
 "multi_fidelity_thresholding": 'abs:"multi-fidelity" AND abs:threshold AND abs:classification AND abs:active',
}
if __name__ == "__main__":
    allres, log = {}, ["\n## Second batch\n", "| key | query | total hits | retrieved |", "|---|---|---|---|"]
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
    json.dump(allres, open("arxiv_results2.json", "w"), indent=1)
    open("arxiv_search_log.md", "a").write("\n".join(log) + f"\n\nUnique papers retrieved (batch 2): {len(allres)}\n")
    print(len(allres))
