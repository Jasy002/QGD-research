# arXiv search log (Stage-3 P0)

| key | query | total hits | retrieved |
|---|---|---|---|
| topk_identification | `abs:"top-k" AND abs:"arm identification"` | 8 | 8 |
| topm_identification | `abs:"top-m" AND abs:identification AND abs:bandit` | 8 | 8 |
| subset_selection_pac | `abs:"subset selection" AND abs:"fixed confidence"` | 0 | 0 |
| lucb | `abs:LUCB` | 17 | 17 |
| successive_elimination_topk | `abs:"successive elimination" AND abs:"top"` | 3 | 3 |
| fixed_confidence_bai | `abs:"fixed confidence" AND abs:"best arm identification"` | 68 | 40 |
| thresholding_bandit | `abs:"thresholding bandit"` | 18 | 18 |
| combinatorial_pure_exploration | `abs:"combinatorial pure exploration"` | 21 | 21 |
| bai_abstention | `abs:"best arm" AND abs:abstention` | 1 | 1 |
| bai_misspecified_biased | `abs:"best arm identification" AND (abs:misspecified OR abs:biased)` | 6 | 6 |
| bai_corruption | `abs:"best arm identification" AND abs:corrupt*` | 2 | 2 |
| mf_bai | `abs:"multi-fidelity" AND abs:"best arm"` | 5 | 5 |
| mf_bandit | `abs:"multi-fidelity" AND abs:bandit` | 13 | 13 |
| mf_pure_exploration | `abs:"multi-fidelity" AND abs:"pure exploration"` | 1 | 1 |
| multifidelity_bandit_nohyphen | `abs:multifidelity AND abs:bandit` | 1 | 1 |
| mf_topk | `abs:"multi-fidelity" AND (abs:"top-k" OR abs:ranking OR abs:screening) AND abs:bandit` | 1 | 1 |
| mf_biased_lowfidelity | `abs:"multi-fidelity" AND abs:bias AND abs:"identification"` | 3 | 3 |
| mf_certified | `abs:"multi-fidelity" AND abs:certified` | 3 | 3 |
| biased_arms_identification | `abs:"biased" AND abs:"arm identification"` | 4 | 4 |
| systematic_bias_bandit | `abs:"systematic bias" AND abs:bandit` | 1 | 1 |
| adaptive_precision_allocation | `abs:"adaptive" AND abs:"precision allocation"` | 14 | 14 |
| decision_aware_sampling | `abs:"decision-aware" AND abs:sampling` | 13 | 13 |
| ranking_selection_multifidelity | `abs:"ranking and selection" AND abs:fidelity` | 3 | 3 |
| ranking_selection_bias | `abs:"ranking and selection" AND abs:bias` | 5 | 5 |
| ocba_topm | `abs:"optimal computing budget allocation" AND abs:"top"` | 2 | 2 |
| adaptive_shot_allocation | `abs:"shot allocation" AND abs:quantum` | 21 | 21 |
| adaptive_measurement_vqe | `abs:adaptive AND abs:measurement AND abs:"variational quantum eigensolver" AND abs:shots` | 14 | 14 |
| quantum_bandit_bai | `abs:quantum AND abs:"best-arm"` | 7 | 7 |
| quantum_best_arm_nohyphen | `abs:quantum AND abs:"best arm identification"` | 4 | 4 |
| quantum_measurement_budget_chem | `abs:"measurement budget" AND abs:"quantum chemistry"` | 2 | 2 |
| quantum_decision_error_mitigation | `abs:"error mitigation" AND (abs:decision OR abs:ranking OR abs:"top-k")` | 24 | 24 |
| quantum_expectation_finite_shots_ranking | `abs:quantum AND abs:"finite shots" AND (abs:ranking OR abs:selection)` | 31 | 31 |
| quantum_multifidelity | `abs:quantum AND abs:"multi-fidelity"` | 17 | 17 |
| quantum_resource_estimation_screening | `abs:quantum AND abs:screening AND abs:"resource"` | 32 | 32 |
| quantum_drug_screening | `abs:quantum AND abs:"drug discovery" AND abs:screening` | 13 | 13 |
| molecular_ranking_uncertainty | `abs:molecular AND abs:ranking AND abs:uncertainty AND abs:adaptive` | 2 | 2 |
| virtual_screening_bandit | `abs:"virtual screening" AND abs:bandit` | 2 | 2 |
| multifidelity_molecular_screening | `abs:"multi-fidelity" AND abs:molecul* AND abs:screening` | 4 | 4 |
| topk_noisy_quantum | `abs:"top-k" AND abs:quantum AND abs:noisy` | 1 | 1 |

Unique papers retrieved: 323

## Second batch

| key | query | total hits | retrieved |
|---|---|---|---|
| misspecified_bandit_bai | `abs:misspecified AND abs:"arm identification"` | 2 | 2 |
| partial_identification_bandit | `abs:"partial identification" AND abs:bandit` | 0 | 0 |
| robust_bai_bias_bound | `abs:"arm identification" AND abs:"bias bound"` | 1 | 1 |
| bai_unbounded_bias_offline | `abs:"arm identification" AND abs:offline AND abs:bias` | 1 | 1 |
| biased_proxy_identification | `abs:proxy AND abs:biased AND abs:"arm identification"` | 1 | 1 |
| lucbpp | `abs:"LUCB++"` | 17 | 17 |
| simulator_top_k | `abs:simulator AND abs:"top-k" AND abs:bandit` | 3 | 3 |
| anytime_topk | `abs:anytime AND abs:"top-k" AND abs:identification` | 0 | 0 |
| confidence_sequence_topk | `abs:"confidence sequences" AND (abs:"top-k" OR abs:"best arm")` | 5 | 5 |
| topk_abstain | `abs:"top-k" AND (abs:abstain OR abs:abstention OR abs:unresolved)` | 9 | 9 |
| multifidelity_no_exact | `abs:"multi-fidelity" AND abs:"ground truth" AND abs:bandit` | 0 | 0 |
| multifidelity_biased_all | `abs:"multi-fidelity" AND abs:"biased" AND abs:"best"` | 4 | 4 |
| mf_ranking_selection | `abs:"multi-fidelity" AND abs:"ranking and selection"` | 1 | 1 |
| mf_bias_floor | `abs:fidelity AND abs:"bias floor"` | 0 | 0 |
| quantum_topk_selection | `abs:quantum AND abs:"top-k" AND (abs:shots OR abs:measurement)` | 6 | 6 |
| quantum_ranking_shots | `abs:quantum AND abs:ranking AND abs:shots` | 58 | 40 |
| quantum_measurement_bandit_chem | `abs:bandit AND abs:"quantum chemistry"` | 1 | 1 |
| quantum_sequential_testing_shots | `abs:quantum AND abs:"sequential" AND abs:"shot" AND abs:"stopping"` | 1 | 1 |
| vqe_candidate_screening_shots | `abs:"variational quantum eigensolver" AND abs:screening` | 13 | 13 |
| error_mitigation_bias_finite_shot | `abs:"error mitigation" AND abs:bias AND abs:"finite-shot"` | 3 | 3 |
| zne_bias_variance | `abs:"zero-noise extrapolation" AND abs:bias AND abs:variance` | 7 | 7 |
| ligand_ranking_uncertainty_fep | `abs:"free energy" AND abs:ranking AND abs:"active learning"` | 2 | 2 |
| adaptive_fidelity_screening_bandit | `abs:fidelity AND abs:screening AND abs:"arm"` | 2 | 2 |
| racing_bias | `abs:racing AND abs:bias AND abs:selection` | 60 | 40 |
| indifference_zone_bias | `abs:"indifference-zone" AND abs:bias` | 1 | 1 |
| multi_fidelity_thresholding | `abs:"multi-fidelity" AND abs:threshold AND abs:classification AND abs:active` | 0 | 0 |

Unique papers retrieved (batch 2): 152

## Stage-4 batch (2026-09-27)

| key | query | total hits | retrieved |
|---|---|---|---|
| s4_decision_kernels | `ti:"decision kernels" AND abs:"error mitigation"` | 1 | 1 |
| s4_shared_bias_ranking | `abs:"shared bias" AND (abs:ranking OR abs:"top-k" OR abs:selection)` | 2 | 2 |
| s4_common_mode_ranking | `abs:"common-mode" AND (abs:ranking OR abs:selection) AND abs:error` | 4 | 4 |
| s4_correlated_bias_bandit | `abs:bandit AND abs:"correlated" AND abs:bias AND abs:identification` | 0 | 0 |
| s4_relative_systematic_error_certify | `abs:"systematic error" AND abs:ranking AND (abs:certif* OR abs:guarantee)` | 3 | 3 |
| s4_cycle_closure | `abs:"cycle closure"` | 16 | 16 |
| s4_hodgerank_bias | `abs:HodgeRank AND abs:bias` | 2 | 2 |
| s4_difference_constraints_confidence | `abs:"difference constraints" AND (abs:confidence OR abs:uncertainty OR abs:inference)` | 42 | 25 |
| s4_bias_aware_ranking | `abs:"bias-aware" AND (abs:ranking OR abs:selection OR abs:"confidence interval")` | 39 | 25 |
| s4_mf_error_cancellation | `abs:"multi-fidelity" AND abs:"error cancellation"` | 0 | 0 |
| s4_delta_learning_ranking | `abs:"delta-learning" AND abs:ranking` | 6 | 6 |
| s4_misspecified_lipschitz_bandit | `abs:misspecified AND abs:Lipschitz AND abs:bandit` | 1 | 1 |
| s4_mf_bandit_correlated_fidelities | `abs:"multi-fidelity" AND abs:bandit AND abs:correlat*` | 0 | 0 |
| s4_quantum_energy_differences_mitigation | `abs:quantum AND abs:"energy differences" AND abs:"error mitigation"` | 3 | 3 |
| s4_quantum_relative_energies_noise | `abs:"relative energies" AND abs:"quantum computer" AND abs:noise` | 1 | 1 |
| s4_quantum_free_energy_pairwise | `abs:"quantum computer" AND abs:"free energy" AND abs:ligand` | 2 | 2 |
| s4_partial_identification_ranking | `abs:"partial identification" AND abs:rank*` | 11 | 11 |
| s4_possible_winners_uncertain_scores | `abs:"necessary winner" OR abs:"possible winners" AND abs:uncertain` | 9 | 9 |
| s4_shortest_path_identified_set | `abs:"identified set" AND abs:"shortest path"` | 1 | 1 |
| s4_active_learning_fep_topk | `abs:"active learning" AND abs:"free energy" AND abs:"top"` | 1 | 1 |
| s4_active_space_ranking | `abs:"active space" AND abs:quantum AND abs:ranking` | 10 | 10 |
| s4_error_mitigation_ranking_molecules | `abs:"error mitigation" AND abs:ranking AND abs:molecul*` | 3 | 3 |
| s4_vqe_ligand_binding_ranking | `abs:VQE AND abs:binding AND (abs:ranking OR abs:screening)` | 4 | 4 |
| s4_certified_ranking | `ti:certified AND ti:ranking` | 12 | 12 |
| s4_worst_case_bias_linear_estimator_graph | `abs:"worst-case bias" AND abs:graph` | 1 | 1 |
| s4_bounded_lipschitz_bias | `abs:"bounded Lipschitz" AND abs:bias AND abs:estimat*` | 0 | 0 |
| s4_mf_ground_truth_unavailable | `abs:"multi-fidelity" AND abs:"no ground truth"` | 4 | 4 |
| s4_rbfe_network_bias | `abs:"perturbation network" AND abs:bias` | 2 | 2 |
| s4_rbfe_uncertainty_ranking | `abs:"relative binding free energy" AND abs:ranking AND abs:uncertainty` | 0 | 0 |
| s4_pareto_bandit_fixed_confidence | `abs:"Pareto set identification" OR (abs:Pareto AND abs:"fixed confidence" AND abs:bandit)` | 13 | 13 |
| s4_pareto_biased | `abs:Pareto AND abs:bandit AND abs:bias` | 0 | 0 |
| s4_mf_knowledge_gradient_chem | `abs:"knowledge gradient" AND abs:fidelity` | 4 | 4 |
| s4_bandit_pairwise_differences_cost | `abs:bandit AND abs:"pairwise differences" AND abs:cost` | 0 | 0 |
| s4_transfer_bias_similarity | `abs:"systematic error" AND abs:similarity AND abs:molecul*` | 14 | 14 |
| s4_zne_decision | `abs:"zero-noise extrapolation" AND (abs:decision OR abs:ranking OR abs:selection)` | 14 | 14 |
| s4_quantum_screening_certify | `abs:quantum AND abs:screening AND abs:certif*` | 10 | 10 |

Unique papers retrieved (Stage-4 batch): 204

## Stage-4 batch b (2026-09-27)

| key | query | total hits | retrieved |
|---|---|---|---|
| s4b_shortest_path_free_energy | `abs:"shortest path" AND abs:"free energy" AND abs:ligand` | 0 | 0 |
| s4b_lipschitz_bias_multifidelity | `abs:Lipschitz AND abs:bias AND abs:"multi-fidelity"` | 0 | 0 |
| s4b_error_cancellation_decision | `abs:"error cancellation" AND (abs:decision OR abs:selection OR abs:screening)` | 30 | 25 |
| s4b_rbfe_certify | `abs:"relative binding free energy" AND (abs:certif* OR abs:guarantee OR abs:bound)` | 1 | 1 |
| s4b_rbfe_active_learning | `abs:"relative binding free energy" AND abs:"active learning"` | 1 | 1 |
| s4b_mf_anchor_bridge | `abs:"multi-fidelity" AND (abs:anchor OR abs:bridge) AND abs:bias` | 0 | 0 |
| s4b_batch_effect_ranking_bandit | `abs:"batch effect" AND (abs:bandit OR abs:"adaptive design") AND abs:rank*` | 0 | 0 |
| s4b_pairwise_bias_bound_ranking | `abs:ranking AND abs:"pairwise" AND abs:"systematic" AND abs:bias AND abs:bound` | 2 | 2 |
| s4b_difference_constraints_measurement | `abs:"system of difference constraints" AND abs:measurement` | 0 | 0 |
| s4b_delta_ml_uncertainty | `abs:"Delta-machine learning" OR (abs:"delta-learning" AND abs:uncertainty AND abs:quantum)` | 2 | 2 |
| s4b_quantum_drift_calibration_batch | `abs:quantum AND abs:drift AND abs:calibration AND abs:"relative" AND abs:energ*` | 2 | 2 |
| s4b_multi_fidelity_correlated_bias_theory | `abs:"multi-fidelity" AND abs:"identifiab*"` | 0 | 0 |
| s4b_topk_bias_differential | `abs:"top-k" AND abs:bias AND (abs:difference OR abs:relative) AND abs:identification` | 0 | 0 |
| s4b_certified_rbfe_network_design | `abs:"perturbation" AND abs:network AND abs:design AND abs:"free energy" AND abs:optimal` | 0 | 0 |

Unique papers retrieved (Stage-4 batch b): 33
