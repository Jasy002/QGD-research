# Theorem map: paper statements ↔ Lean declarations

All declarations are in namespace `DRQR`, in `RequestProject/`. Build them with `lake build`. Every
listed theorem compiles without `sorry` and depends only on `propext`, `Classical.choice` and
`Quot.sound`. The numbers `#k` refer to the table in `STAGE3.md`, Section A.

| Paper statement | Lean declaration(s) | File | Hypotheses to state in the paper |
|---|---|---|---|
| #1 Decision relevance: a candidate can change the decision ⇔ it is ambiguous | `canFlip_iff_ambiguous` | DecisionRelevance | well-formed box evidence |
| #2 Certificate soundness | `certainIn_sound`, `certainOut_sound`, `label_sound` | DecisionRelevance, AdaptiveDRQR | μ in the box |
| #3 Certified stopping | `decision_certified` | DecisionRelevance | μ in the box |
| #4 Exact worst-case certification condition | `worstCaseCertified_iff_threshold`, `worstCaseCertified_iff_pairwise` | CertificationComplexity | Uᵢ > 0, k ≤ n |
| #5 Bias-floor converse (first rejected candidate), error ≥ ½ | `bias_limited_indistinguishable`, `bias_limited_error_ge_half` | CertificationComplexity | law depends only on the biased means |
| #6 Bias-floor converse, any pair, multi-level | `bias_limited_pair_indistinguishable`, `bias_limited_indistinguishable_multilevel` | Stage3 | law depends only on the table of biased means; no cross-level structure |
| #7 δ-correct procedures below the floor | `bias_limited_joint_certify_le`, `bias_limited_certify_prob_le` | Stage3 | δ-correctness on all admissible instances |
| #8 Sufficiency above the floor | `exists_certifying_margin` | CertificationComplexity | b ≥ 0, no boundary tie |
| #9 Instance-level feasibility (worst case ≠ instance) | `limit_ambiguous_indistinguishable`, `favourable_bias_certifies_below_threshold` | Stage3 | b ≥ 0 |
| #10 Equal bias: gap > 4b | `equal_bias_threshold` | Stage3 | — |
| #11 Three-state time-uniform guarantee | `certified_labels_anytime`, `tsum_candidate_round_le` | AdaptiveDRQR | per-(candidate, round) coverage events with risk δ/(n(s+1)(s+2)) |
| #13 Boundary ties never certified | `boundary_tie_always_ambiguous` | AuditFindings | — |
| #14 Running intersection valid and nested | `consistent_inter`, `inter_refines_left` | AdaptiveDRQR | — |
| #15 Geometric overhead γ²/(γ−1), factor 4 at γ = 2, 16/3 at γ = 4 | `geometric_budget_total`, `overhead_factor_ge_four`, `overhead_factor_at_two`, `overhead_factor_at_four` | AdaptiveDRQR | γ > 1, B₀ > 0 |
| #16 Halving the total error can target below the floor | `halving_target_below_floor` | AdaptiveDRQR | — |
| #17 Round lemma and per-box assembly | `round_certifies_in`, `round_certifies_out`, `stale_certainOut_separated`, `stale_certainIn_separated`, `box_certifies_insider`, `box_certifies_outsider` | AdaptiveDRQR, Stage3 | no knife-edge (rejected side) |
| #18 Per-candidate cost B₀ + 4Φ (abstract run model) | `DRQRRun`, `DRQRRun.run_invariant`, `spend_le_of_refined_only_if`, `drqr_cost_per_insider`, `drqr_cost_per_outsider`, `four_width_lt_of_budget`, `exists_threshold_for_outsider`, `drqr_cost_insider_level`, `drqr_cost_outsider_level` | Stage3Assembly | homogeneous ladder (synchronised widths), good event, no knife-edge. The pseudocode ↔ run-model correspondence is by inspection. |
| Fidelity choice by budget | `budget_suffices`, `halfWidth_mono_kappa` | AdaptiveDRQR, Stage3Assembly | admissible level |
| #19 Oracle-comparison radius steps | `drqr_radius_vs_oracle`, `midpoint_radius_vs_threshold`, `midpoint_dist_ge_half` | AdaptiveDRQR, Stage3, CertificationComplexity | g > 4b, b ≥ 0 |
| #23 Fidelity–shot crossover | `crossover_iff` | AdaptiveDRQR | continuous shots |
| #24 Binding-energy error; shared protein cancels | `binding_error_le`, `binding_error_tight`, `inTopK_add_const`, `binding_rank_protein_invariant` | AdaptiveDRQR, Stage3 | — |
| #31 ε-stopping sandwich; size uncontrolled | `eps_stop_sandwich`, `eps_stop_can_select_all` | AuditFindings | — |
| #32 σ-threshold rule cannot select the relevant set | see `DraftCorrections.lean` | DraftCorrections | — |
| Shot requirements, bias floor per interval | `bias_floor`, `level_cannot_resolve`, `resolves_iff_minShots`, `minShots_unbounded_near_floor` | FidelityLadder, AuditFindings | s > 0, κ > 0 |
| Box evidence limits | `ambiguous_not_canFlip_joint`, `illformed_box_contradictory_certificates`, `width_shrink_not_refinement` | AuditFindings | — |

## CQN (`RequestProject/AdvantageEligibility.lean`, namespace `DRQR`)

Calibrated Quantum Necessity Stage 1 (Aim 1; `../CALIBRATED_QUANTUM_NECESSITY/PROTOCOL.md`).
Definitions: `AdvantageEligible`, `AdvantageSurely`, `AdvantagePossibly` (predicates on
`(g, gh, bhat, bS, best)`) and `AdvantageEligibleSet`/`AdvantageSurelySet`/`AdvantagePossiblySet`.

| Paper statement | Lean declaration(s) | Hypotheses |
|---|---|---|
| Identification band `A*_lo ⊆ A* ⊆ A*_hi` (H1/P2) | `advantage_eligibility_band`, `advantage_eligibility_band_set` | `\|gh − g\| ≤ best` (per decision) |
| Band sharpness (both inclusions strict; tight at `best = 0`) | `advantage_band_sharp_low`, `advantage_band_sharp_high`, `advantage_band_tight_zero_best` | concrete real witnesses |
| Monotonicity in both floors (H3/P3) | `advantage_eligibility_mono`, `advantage_eligibility_mono_set` | — |
| Floor-ordering necessity + emptiness (P7) | `advantage_requires_floor_order`, `advantage_empty_of_floor_order` | — |
| Ladder nesting (P3, sequence form) + existential floor order | `advantage_eligibility_ladder_nesting`, `advantage_eligibility_ladder_nesting_le`, `advantage_exists_floor_order_of_nonempty` | pointwise ladder monotonicity |
| SES stop-rule necessity (step 4 of proposal §6.4) | `ses_stop_requires_exceeding_floor`, `ses_stop_never_fires_at_floor` | `\|gh − gq\| ≤ w` (shot radius) |
| SES↔DRQR reduction: pair decision = top-1 ambiguity on `Fin 2` box | `ses_pair_ambiguous_iff`, `ses_pair_not_ambiguous_iff` | box `B : Box 2`, `k = 1`, candidate `0` |
| Variational bound for subspace (sampled) energies | `subspace_rayleigh_ge` | `μ` lower-bounds all Rayleigh quotients; `x ≠ 0` |
| P1 bias floor (reused, not re-proved) | `QDB.sign_determined_iff` (`QDecisionBand.lean`), `level_cannot_resolve` (`FidelityLadder.lean`) | `0 ≤ b`; shots `s ≥ 0` resp. |
| P4 conformal/Mondrian coverage (reused) | `DRQR.Ext.mondrian_marginal` (`ExtensionTheory.lean`); graph-max coverage in Stage 1 section above (`S1Theory.lean`) | exchangeability / group validity (A2/A4) |
| P5 adaptive cost law + no constant factor (reused) | `DRQR.Stage5.drqrs_cost_whp`, `drqrs_cost_whp_single` (`Stage5Cost.lean`); B.7 unbounded ratio (`Stage5.lean`) | homogeneous ladder, good event, no knife-edge |
| P6 shift impossibility + Bonferroni tightness (reused) | `DRQR.E1.coverage_fails_without_exchangeability` (`E1Theory.lean`), `DRQR.Ext.bonferroni_tight` (`ExtensionTheory.lean`) | `k + 1 ≤ N` resp. `m ≤ n` |

Build evidence: GitHub Actions workflow `.github/workflows/cqn-lean.yml`
(target module + axiom audit; full-corpus job). Reused by statement (not
re-proved here): `QDB.sign_determined_iff`, `QDB.stop_rule_sound`
(`QDecisionBand.lean`), `level_cannot_resolve` (`FidelityLadder.lean`).

**Not formalised (assumptions or hand arguments):** calibration/exchangeability
validity of the floors (A2/A4 — empirical, Gate G2); the reward-table argument
(Stage 5, unchanged).

**Not formalised (stated in the paper as assumptions or hand arguments):**
* the reward-table argument itself, i.e. that adaptive sampling has the same law as reading from a
  table of batches drawn in advance. Stage 5 works directly in the reward-table model.
* polynomial size of the NP-hardness gadget (Stage 4).

Formalised in Stage 5 (previously hand arguments): the coverage of each confidence interval, the
pseudocode ↔ run-model correspondence, the B.7 multi-level counterexample (box level and
algorithm level), and the 1/ρ² shot conversion with integer rounding in the single-level oracle
ratio. See the next section.

## Stage 5 (`RequestProject/Stage5.lean`, `RequestProject/Stage5Algorithm.lean`, `RequestProject/Stage5Cost.lean`, namespace `DRQR.Stage5`)

Model: round-`s` shots for candidate `i` are `μᵢ + βᵢₛ + Zᵢₛⱼ`, with `|βᵢₛ| ≤ bᵢₛ` and the
`Zᵢₛⱼ` (`j = 0, 1, …`) independent and sub-Gaussian with variance proxy `cᵢₛ > 0`
(Mathlib's `HasSubgaussianMGF`).

| Statement | Lean declaration(s) | Hypotheses |
|---|---|---|
| Deviation bound `P(|ȳ − μ| > b + r) ≤ 2 exp(−N r²/(2c))` | `shot_mean_deviation_le` | independence, sub-Gaussian noise, `|β| ≤ b`, `r ≥ 0`, `N > 0` |
| Coverage lemma: `ȳ ± (b + √(2c log(2/δ)/N))` covers `μ` with probability `≥ 1 − δ` | `shot_interval_coverage` | as above, `c > 0`, `0 < δ ≤ 1` |
| Whole box valid with probability `≥ 1 − ∑ δᵢ` | `box_valid_prob` | per-candidate assumptions |
| End-to-end anytime soundness from shots (risk `d/(n(s+1)(s+2))` per round) | `anytime_soundness_from_shots`, `runningBox_contains`, `anytime_soundness_runningBox` | reward-table model, `0 < d ≤ 1` |
| Good event: all (candidate, round) intervals cover, with probability `≥ 1 − d` | `coverage_all_prob` | as above |
| DRQR-S as a recursion on boxes; certified candidates are frozen (computation stops) | `drqrsBox`, `drqrsBox_frozen` | — |
| Pseudocode ↔ run model: on the good event DRQR-S is a `DRQRRun` | `drqrsBox_valid`, `drqrsRun` | every round interval covers `μ` |
| DRQR-S driven by shot means is a `DRQRRun` with probability `≥ 1 − d` | `drqrs_run_whp`, `homRadius` | homogeneous ladder (bias, `c`, `N` depend only on the round) |
| Shot conversion `s√(κ/N) ≤ ρ ⇔ N ≥ κs²/ρ²`; inverse-square scaling | `stat_radius_le_iff`, `contShots_scale` | `s, κ ≥ 0`, `ρ, N > 0` |
| Single-level shot ratio 16 (DRQR target radius vs oracle threshold radius) | `single_level_shot_ratio` | `b ≥ 0`, `4b < g`, feasible threshold `t`, candidate outside `(a, c)` |
| Single-level `C_DRQR ≤ 64 R*_wc + n(B₀ + 4c)` with integer rounding | `single_level_candidate_cost`, `single_level_total_cost` | `γ = 2` doubling while below `c⌈N_D⌉` |
| B.7 box lemma: a far candidate is never certified in at a biased level | `far_candidate_not_certified`, `b7_instance_not_certified` | valid half-widths `≥ b`, adversarial admissible biases |
| B.7 for the algorithm: a far candidate stays ambiguous, and keeps being refined, in every biased round | `b7_far_candidate_stays_ambiguous`, `drqrsBox_contains`, `drqrsBox_refined_of_ambiguous`, `floor_of_stat_coverage` | round intervals contain the biased mean's floor interval; `i` is truly selected |
| B.7 cost-ratio arithmetic: `F A₂/(F A₁ + A₂) ≥ F/2` once `A₂ ≥ F A₁`; unbounded | `b7_ratio_ge_half_F`, `b7_ratio_unbounded` | — |
| Horizon versions of the Stage-3 cost bounds (schedule hypotheses only for paid rounds `s < T`, and only once the level is affordable) | `spend_le_of_refined_only_if_horizon`, `drqr_cost_insider_level_horizon`, `drqr_cost_outsider_level_horizon`, `le_levelCost` | as in Stage 3 |
| Round half-width of DRQR-S = `halfWidth (lev s) κₛ Nₛ` with `κₛ = 2 log(2n(s+1)(s+2)/d)` | `homRadius_eq_halfWidth`, `kappaRound`, `kappaRound_pos`, `kappaRound_mono` | `0 < n`, `0 < d ≤ 1` |
| **DRQR-S cost bound (STAGE2 Thm 5.1) with probability `≥ 1 − d`, on a fidelity ladder:** each insider costs `≤ B₀ + 4·levelCost(ℓ, κ_T, gap/2)` for every admissible ladder level `ℓ`; likewise each outsider without a knife-edge tie | `drqrs_cost_whp`, `drqrsSpend`, `drqrsLadderBox`; single-level case `drqrs_cost_whp_single` | synchronised level schedule `lev`, arg-min rule `hbest` over affordable levels, `B₀ 2^s ≥ (lev s).c`, sub-Gaussian shots with proxy `(lev s).s²`, bias `≤ (lev s).b` |

## Stage 4 (`RequestProject/Stage4.lean`, namespace `DRQR.Stage4`)

Model: `y i m = μ i + b i m`, with `|b i m| ≤ B m` and same-level differential bounds
`|b i m − b k m| ≤ d m i k`. Biases at different levels are unrelated. See `STAGE4.md`, Sections W and X.

| Statement | Lean declaration(s) | Hypotheses |
|---|---|---|
| Chain (shortest-path) certificates are sound | `chain_bound`, `chain_certifies`, `certificate_sound` | admissible instance reproducing the data |
| The constraint encoding is exact | `consOf_sound`, `consOf_complete` | symmetric `d` (for completeness) |
| LP duality for difference constraints (no finiteness needed) | `exists_potential_of_no_negative_chain` | feasible system |
| **T1** Identifiability ⇔ negative certification distance | `certified_iff_negative_chain` | symmetric `d`; data consistent with the model |
| **T1c** A negative cycle refutes the bias model | `negative_cycle_refutes`, `data_refute_model` | — |
| Finite shots: widened ladder `(B + r_max, d + r_i + r_k)` | `widen_admissible` | coverage `|ε| ≤ r` |
| **T2** Pair converse at one level (`y_i − y_j ≤ min(d, 2B)` ⇒ reversal) | `pair_reversal` | `i ≠ j`, `d m i i, d m j j ≥ 0` |
| **T1b** Separation from the absolute (DRQR) floor | `cancellation_beats_absolute_floor` | explicit instance |
| **T1a** Bridging across levels, and necessity of the bridge | `bridge_certifies`, `bridge_necessary` | explicit instance |
| **T3a** The needed level is a pair quantity | `level_need_is_pairwise` | explicit instance |
| **T3** NP-hardness of minimum-cost certification planning (reduction from HITTING SET) | `gadD_symm`, `gadD_triangle`, `gadget_certified_iff`, `gadget_plan_cost_ge`, `gadget_plan_of_hitting_set` | polynomial size of the gadget: by hand |

## E1 (`RequestProject/E1Theory.lean`, `E1Rule.lean`, `E1Data.lean`, `E1Decision.lean`, namespace `DRQR.E1`)

See `analysis/E1/E1_REPORT.md`, sections P–R, X and Y.

| Statement | Lean declaration(s) | Hypotheses |
|---|---|---|
| Split-conformal edge coverage in implementation form (k-th calibration order statistic) | `split_conformal_edge_coverage` | exchangeable score vector, `k ≤ N` |
| Normalized score ↔ edge `s ≤ σ̂·q̂` | `normalized_edge_iff` | `σ̂ > 0` |
| Exchangeability is necessary (coverage can be 0) | `coverage_fails_without_exchangeability` | `k + 1 ≤ N` |
| Wrong certificate ⇒ edge violation; `P(wrong) ≤ P(miscover)`; conditional FCR ≤ `P(miscover)/P(cert)` | `wrong_cert_violates_edge`, `wrong_cert_prob_le`, `conditional_fcr_le` | — |
| Marginal coverage does not survive selection | `selection_breaks_coverage` | `N ≥ 1` |
| Bonferroni graph bound | `bonferroni_graph` | per-edge failure ≤ α/|E| |
| Direct gap certificates are acyclic; valid edges make certified chains sound | `gap_certified_acyclic`, `valid_edges_chain_sound` | `d ≥ 0` / every used edge holds |
| Pre-registered E1 rule on the recorded numbers gives REFORMULATE; per-criterion outcomes; rule non-degenerate | `e1_decision_observed`, `e1_criteria`, `e1_validity_levels`, `e1_graph_fails_every_level`, `e1_generalization_levels`, `e1_gmtkn55_secondary`, `e1Decision_nontrivial` | recorded statistics (not re-verified in Lean) |

## Stage 1 (`RequestProject/S1Theory.lean`, `S1Rule.lean`, `S1Data.lean`, `S1Decision.lean`, namespace `DRQR.S1`)

See `analysis/S1/S1_REPORT.md`, sections T–V.

| Statement | Lean declaration(s) | Hypotheses |
|---|---|---|
| Rank-`k` coverage of the test graph score has probability `≥ k/N` | `graph_score_covered` (with `graphScores_exchangeable`, `measurableSet_covered`) | exchangeable law of `N` graph data, measurable graph score, `k ≤ N` |
| Graph-max simultaneous coverage: all edges of the test graph covered with probability `≥ k/N` | `graph_max_simultaneous_coverage` | as above, graph score dominates every edge score, threshold with ≥ k calibration graph scores below it |
| Any data-dependent sub-family of the test graph's edges keeps the guarantee | `graph_max_selection_safe` | as above, selection inside the graph |
| Graph-level false certification `N·P(∃ wrong certified edge) ≤ N − k` | `graph_false_certification_le` | as above, `r = |b|/σ`, `σ > 0`, `d = σ·threshold` |
| Certification against exact energies with reference margin `u`; without it a counterexample exists | `certify_sound_with_reference_margin`, `reference_margin_needed` | edge valid vs reference, `|Δe| ≤ u` / `d ≥ 0`, `u > 0` |
| Pre-registered Stage-1 rule on the recorded numbers gives SURVIVES; layer and per-criterion outcomes; rule non-degenerate | `s1_status_observed`, `s1_layers_observed`, `s1_criteria_all_levels`, `s1_gain_fails_PBE_SZ`, `s1_generalization_fails_PBE_SZ`, `s1Status_nontrivial` | recorded statistics (not re-verified in Lean) |
