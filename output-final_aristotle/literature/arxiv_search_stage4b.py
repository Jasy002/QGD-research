"""Stage-4 kill queries for the selected direction (certification graphs). Appends to arxiv_search_log.md
and writes arxiv_results_stage4b.json."""
import json, time
from arxiv_search_stage4 import run
QUERIES = {
 "s4b_shortest_path_free_energy": 'abs:"shortest path" AND abs:"free energy" AND abs:ligand',
 "s4b_lipschitz_bias_multifidelity": 'abs:Lipschitz AND abs:bias AND abs:"multi-fidelity"',
 "s4b_error_cancellation_decision": 'abs:"error cancellation" AND (abs:decision OR abs:selection OR abs:screening)',
 "s4b_rbfe_certify": 'abs:"relative binding free energy" AND (abs:certif* OR abs:guarantee OR abs:bound)',
 "s4b_rbfe_active_learning": 'abs:"relative binding free energy" AND abs:"active learning"',
 "s4b_mf_anchor_bridge": 'abs:"multi-fidelity" AND (abs:anchor OR abs:bridge) AND abs:bias',
 "s4b_batch_effect_ranking_bandit": 'abs:"batch effect" AND (abs:bandit OR abs:"adaptive design") AND abs:rank*',
 "s4b_pairwise_bias_bound_ranking": 'abs:ranking AND abs:"pairwise" AND abs:"systematic" AND abs:bias AND abs:bound',
 "s4b_difference_constraints_measurement": 'abs:"system of difference constraints" AND abs:measurement',
 "s4b_delta_ml_uncertainty": 'abs:"Delta-machine learning" OR (abs:"delta-learning" AND abs:uncertainty AND abs:quantum)',
 "s4b_quantum_drift_calibration_batch": 'abs:quantum AND abs:drift AND abs:calibration AND abs:"relative" AND abs:energ*',
 "s4b_multi_fidelity_correlated_bias_theory": 'abs:"multi-fidelity" AND abs:"identifiab*"',
 "s4b_topk_bias_differential": 'abs:"top-k" AND abs:bias AND (abs:difference OR abs:relative) AND abs:identification',
 "s4b_certified_rbfe_network_design": 'abs:"perturbation" AND abs:network AND abs:design AND abs:"free energy" AND abs:optimal',
}
if __name__ == "__main__":
    allres, log = {}, ["\n## Stage-4 batch b (" + time.strftime('%Y-%m-%d') + ")\n", "| key | query | total hits | retrieved |", "|---|---|---|---|"]
    for key, q in QUERIES.items():
        total, hits = -1, []
        for a in range(3):
            try:
                total, hits = run(q); break
            except Exception:
                time.sleep(10)
        for h in hits:
            allres.setdefault(h["id"], dict(h, queries=[]))["queries"].append(key)
        log.append(f"| {key} | `{q}` | {total} | {len(hits)} |")
        time.sleep(3.5)
    json.dump(allres, open("arxiv_results_stage4b.json", "w"), indent=1)
    open("arxiv_search_log.md", "a").write("\n".join(log) + f"\n\nUnique papers retrieved (Stage-4 batch b): {len(allres)}\n")
    for k, r in allres.items(): print(r['published'][:7], k, '|', r['title'][:95], '|', ','.join(r['queries']))
