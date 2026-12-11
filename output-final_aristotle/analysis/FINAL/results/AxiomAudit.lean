import RequestProject.AdaptiveDRQR
import RequestProject.AuditFindings
import RequestProject.CertificationComplexity
import RequestProject.DecisionRelevance
import RequestProject.DraftCorrections
import RequestProject.E0Data
import RequestProject.E0Decision
import RequestProject.E0Rule
import RequestProject.E0Theory
import RequestProject.E1Data
import RequestProject.E1Decision
import RequestProject.E1Rule
import RequestProject.E1Theory
import RequestProject.FidelityLadder
import RequestProject.FinalData
import RequestProject.FinalDecision
import RequestProject.Guarantee
import RequestProject.Main
import RequestProject.S1Data
import RequestProject.S1Decision
import RequestProject.S1Rule
import RequestProject.S1Theory
import RequestProject.S2Data
import RequestProject.S2Decision
import RequestProject.S2Rule
import RequestProject.S2Theory
import RequestProject.Stage3
import RequestProject.Stage3Assembly
import RequestProject.Stage4

#print axioms DRQR.consistent_inter
#print axioms DRQR.inter_refines_left
#print axioms DRQR.stale_certainOut_separated
#print axioms DRQR.round_certifies_in
#print axioms DRQR.budget_suffices
#print axioms DRQR.crossover_iff
#print axioms DRQR.geometric_budget_total
#print axioms DRQR.overhead_factor_ge_four
#print axioms DRQR.overhead_factor_at_two
#print axioms DRQR.overhead_factor_at_four
#print axioms DRQR.halving_target_below_floor
#print axioms DRQR.drqr_radius_vs_oracle
#print axioms DRQR.label_unresolved_iff
#print axioms DRQR.label_sound
#print axioms DRQR.tsum_candidate_round_le
#print axioms DRQR.certified_labels_anytime
#print axioms DRQR.binding_error_le
#print axioms DRQR.binding_error_tight
#print axioms DRQR.boundary_tie_always_ambiguous
#print axioms DRQR.ambiguous_not_canFlip_joint
#print axioms DRQR.illformed_box_contradictory_certificates
#print axioms DRQR.width_shrink_not_refinement
#print axioms DRQR.halfWidth_antitone_shots
#print axioms DRQR.higher_fidelity_not_narrower
#print axioms DRQR.minShots_unbounded_near_floor
#print axioms DRQR.adaptive_eq_uniform_of_equal_gaps
#print axioms DRQR.false_certification_le_tsum
#print axioms DRQR.false_certification_anytime
#print axioms DRQR.eps_stop_sandwich
#print axioms DRQR.eps_stop_can_select_all
#print axioms DRQR.qubo_to_ising_upper
#print axioms DRQR.consistent_boxOf
#print axioms DRQR.worstCaseCertified_of_threshold
#print axioms DRQR.exists_threshold_sep
#print axioms DRQR.threshold_of_pairwise
#print axioms DRQR.pairwise_of_worstCaseCertified
#print axioms DRQR.worstCaseCertified_iff_pairwise
#print axioms DRQR.worstCaseCertified_iff_threshold
#print axioms DRQR.not_worstCaseCertified_of_bias_floor
#print axioms DRQR.exists_certifying_margin
#print axioms DRQR.bias_limited_indistinguishable
#print axioms DRQR.bias_limited_error_ge_half
#print axioms DRQR.midpoint_dist_ge_half
#print axioms DRQR.certainInTol_zero
#print axioms DRQR.inTopKTol_zero
#print axioms DRQR.certainInTol_sound
#print axioms DRQR.certainIn_sound
#print axioms DRQR.certainOut_sound
#print axioms DRQR.canFlip_iff_ambiguous
#print axioms DRQR.decision_certified
#print axioms DRQR.certainIn_mono
#print axioms DRQR.certainOut_mono
#print axioms DRQR.ambiguous_mono
#print axioms DRQR.no_ambiguous_of_gap
#print axioms DRQR.ranking_stability
#print axioms DRQR.ranking_stability_tight
#print axioms DRQR.figure4_gap_not_sufficient
#print axioms DRQR.qubo_spin_map_sign_flip
#print axioms DRQR.qubo_to_ising
#print axioms DRQR.posterior_variance_can_increase
#print axioms DRQR.expected_posterior_variance_le
#print axioms DRQR.exampleBox_amb0
#print axioms DRQR.exampleBox_amb1
#print axioms DRQR.exampleBox_out2
#print axioms DRQR.uncertainty_threshold_not_decision_relevant
#print axioms DRQR.variance_only_tail_bound_fails
#print axioms DRQR.E0.e0_verdict_observed
#print axioms DRQR.E0.qm9_all_supported
#print axioms DRQR.E0.qm9_not_fails
#print axioms DRQR.E0.gmtkn55_failC
#print axioms DRQR.E0.gmtkn55_not_failA_failB
#print axioms DRQR.E0.gmtkn55_criteria
#print axioms DRQR.E0.gmtkn55_S2_fails_every_level
#print axioms DRQR.E0.gmtkn55_S7_fails_every_level
#print axioms DRQR.E0.qm9_S7_every_level
#print axioms DRQR.E0.qm9_posthoc_all_supported
#print axioms DRQR.E0.e0_verdict_posthoc
#print axioms DRQR.E0.e0Verdict_nontrivial
#print axioms DRQR.E0.indep_diff_le
#print axioms DRQR.E0.indep_diff_sharp
#print axioms DRQR.E0.isomer_diff_eq
#print axioms DRQR.E0.isomer_diff_le
#print axioms DRQR.E0.linear_correction_isomer_invariant
#print axioms DRQR.E0.raw_ratio_artifact
#print axioms DRQR.E0.certify_sound
#print axioms DRQR.E0.indep_cannot_certify
#print axioms DRQR.E0.edge_certifies_beyond_indep
#print axioms DRQR.E0.violated_edge_misleads
#print axioms DRQR.E0.covered_le_threshold
#print axioms DRQR.E0.card_covered_ge
#print axioms DRQR.E0.conformal_coverage
#print axioms DRQR.E0.all_edges_hold_prob
#print axioms DRQR.E1.e1_decision_observed
#print axioms DRQR.E1.e1_criteria
#print axioms DRQR.E1.e1_validity_levels
#print axioms DRQR.E1.e1_graph_fails_every_level
#print axioms DRQR.E1.e1_generalization_levels
#print axioms DRQR.E1.e1_gmtkn55_secondary
#print axioms DRQR.E1.e1Decision_nontrivial
#print axioms DRQR.E1.split_conformal_edge_coverage
#print axioms DRQR.E1.normalized_edge_iff
#print axioms DRQR.E1.coverage_fails_without_exchangeability
#print axioms DRQR.E1.wrong_cert_violates_edge
#print axioms DRQR.E1.wrong_cert_prob_le
#print axioms DRQR.E1.conditional_fcr_le
#print axioms DRQR.E1.selection_breaks_coverage
#print axioms DRQR.E1.bonferroni_graph
#print axioms DRQR.E1.gap_certified_acyclic
#print axioms DRQR.E1.valid_edges_chain_sound
#print axioms DRQR.bias_floor
#print axioms DRQR.level_cannot_resolve
#print axioms DRQR.resolves_iff
#print axioms DRQR.shotThreshold_nonneg
#print axioms DRQR.resolves_iff_minShots
#print axioms DRQR.minShots_antitone
#print axioms DRQR.cheapest_level_optimal
#print axioms DRQR.adaptive_le_uniform
#print axioms DRQR.Final.final_status_observed
#print axioms DRQR.Final.final_central_answer
#print axioms DRQR.Final.final_criteria_hold
#print axioms DRQR.Final.final_criteria_fail
#print axioms DRQR.Final.final_sample_below_target
#print axioms DRQR.Final.final_status_not_C_without_power
#print axioms DRQR.anytime_budget_sum
#print axioms DRQR.anytime_budget_le
#print axioms DRQR.false_certification_le
#print axioms DRQR.S1.s1_status_observed
#print axioms DRQR.S1.s1_layers_observed
#print axioms DRQR.S1.s1_criteria_all_levels
#print axioms DRQR.S1.s1_gain_fails_PBE_SZ
#print axioms DRQR.S1.s1_generalization_fails_PBE_SZ
#print axioms DRQR.S1.s1Status_nontrivial
#print axioms DRQR.S1.measurableSet_covered
#print axioms DRQR.S1.measurable_graphScores
#print axioms DRQR.S1.graphScores_exchangeable
#print axioms DRQR.S1.graph_score_covered
#print axioms DRQR.S1.graph_max_simultaneous_coverage
#print axioms DRQR.S1.graph_max_selection_safe
#print axioms DRQR.S1.graph_false_certification_le
#print axioms DRQR.S1.certify_sound_with_reference_margin
#print axioms DRQR.S1.reference_margin_needed
#print axioms DRQR.S2.s2_status_observed
#print axioms DRQR.S2.s2_central_answer
#print axioms DRQR.S2.s2_criteria_hold
#print axioms DRQR.S2.s2_criteria_fail
#print axioms DRQR.S2.s2Status_nontrivial
#print axioms DRQR.S2.pipeline_edge_correct
#print axioms DRQR.S2.pipeline_all_correct_of_covered
#print axioms DRQR.S2.pipeline_correct_prob
#print axioms DRQR.S2.unresolved_mono
#print axioms DRQR.S2.evaluations_mono
#print axioms DRQR.S2.card_evaluations_mono
#print axioms DRQR.S2.evaluations_not_mono_in_general
#print axioms DRQR.S2.coverage_transfer
#print axioms DRQR.stale_certainIn_separated
#print axioms DRQR.round_certifies_out
#print axioms DRQR.bias_limited_indistinguishable_multilevel
#print axioms DRQR.bias_limited_certify_prob_le
#print axioms DRQR.midpoint_radius_vs_threshold
#print axioms DRQR.equal_bias_threshold
#print axioms DRQR.limit_ambiguous_indistinguishable
#print axioms DRQR.favourable_bias_certifies_below_threshold
#print axioms DRQR.inTopK_of_above
#print axioms DRQR.not_inTopK_of_below
#print axioms DRQR.box_certifies_insider
#print axioms DRQR.box_certifies_outsider
#print axioms DRQR.bias_limited_pair_indistinguishable
#print axioms DRQR.bias_limited_joint_certify_le
#print axioms DRQR.inTopK_add_const
#print axioms DRQR.binding_rank_protein_invariant
#print axioms DRQR.DRQRRun.run_invariant
#print axioms DRQR.DRQRRun.run_insider_certified
#print axioms DRQR.DRQRRun.run_outsider_certified
#print axioms DRQR.spend_le_of_refined_only_if
#print axioms DRQR.drqr_cost_per_insider
#print axioms DRQR.drqr_cost_per_outsider
#print axioms DRQR.halfWidth_mono_kappa
#print axioms DRQR.four_width_lt_of_budget
#print axioms DRQR.exists_threshold_for_outsider
#print axioms DRQR.drqr_cost_insider_level
#print axioms DRQR.drqr_cost_outsider_level
#print axioms DRQR.Stage4.chain_bound
#print axioms DRQR.Stage4.chain_certifies
#print axioms DRQR.Stage4.negative_cycle_refutes
#print axioms DRQR.Stage4.isChain_append
#print axioms DRQR.Stage4.wsum_append
#print axioms DRQR.Stage4.exists_potential_of_no_negative_chain
#print axioms DRQR.Stage4.consOf_sound
#print axioms DRQR.Stage4.consOf_complete
#print axioms DRQR.Stage4.certificate_sound
#print axioms DRQR.Stage4.certified_iff_negative_chain
#print axioms DRQR.Stage4.data_refute_model
#print axioms DRQR.Stage4.widen_admissible
#print axioms DRQR.Stage4.pair_reversal
#print axioms DRQR.Stage4.cancellation_beats_absolute_floor
#print axioms DRQR.Stage4.bridge_certifies
#print axioms DRQR.Stage4.bridge_necessary
#print axioms DRQR.Stage4.level_need_is_pairwise
#print axioms DRQR.Stage4.gadD_bounds
#print axioms DRQR.Stage4.gadD_symm
#print axioms DRQR.Stage4.gadD_triangle
#print axioms DRQR.Stage4.gadget_certified_iff
#print axioms DRQR.Stage4.gadget_plan_cost_ge
#print axioms DRQR.Stage4.gadget_plan_of_hitting_set
