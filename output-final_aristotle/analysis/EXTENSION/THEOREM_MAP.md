# THEOREM_MAP (extension stage)

Theorem → mathematical definition → Lean theorem → Python implementation → experiment → empirical evidence →
limitation. Lean names are in `RequestProject/ExtensionTheory.lean` (namespace `DRQR.Ext`) unless marked frozen.
Python refers to `analysis/EXTENSION/scripts/ext_main.py`.

| theorem | mathematical definition | Lean | Python | experiment | evidence | limitation |
|---|---|---|---|---|---|---|
| T1a arbitrary-shift impossibility | ∀ rule certifying some `x₀`, ∃ Q with P_Q(wrong) = 1 | `arbitrary_shift_impossible` | — | X3A / X1A behaviour of A and B_w | X3A graph coverage 0.875 (frozen); B_w vacuous | trivial; motivates assumptions only |
| T1b LP-coupling shift allowance | `μ(R^Q > q+ε) ≤ α + ρ` | `shift_coupling_bound`, `shift_coupling_coverage` | not implemented (ε, ρ not estimable) | — | — | parameters unidentifiable |
| T1c density ratio / TV transfer | `Q ≤ wP ⇒ Q(A) ≤ wα`; TV: `≥ k/N − δ` | `density_ratio_transfer`; frozen `DRQR.S2.coverage_transfer` | `B_w` (`logistic_l2`, `weighted_q`), `B_tv` (`q_tv`) | B_w, B_tv on all sets | B_w: 0 % finite thresholds on X1A/X3A (accuracy 1.000); B_tv: X3A coverage 0.875 | support overlap fails; ρ assumed |
| T2a Mondrian ⇒ marginal | group miss ≤ α·P(g) ⇒ marginal ≤ α | `mondrian_marginal` | `mondrian_graph`, `mondrian_edge` | C_comp, C_size, E_flag, E_sigma | C_size band coverage 0.964–0.981 on QM9T | needs within-group exchangeability |
| T2b marginal ⇏ group | 0.95 marginal with 0.5 in a 10 % family | `marginal_not_groupwise` | group tables (`GRP`) | group coverage of A | A: CH class 0.857 on QM9T | — |
| T2c per-group validity | graph-max coverage within group | frozen `DRQR.S1.graph_max_simultaneous_coverage` | `mondrian_graph` | C_size | as above | no Lean instantiation per band |
| T2d small-group impossibility | `(n+1)α < 1 ⇒ rank > n` | `conformal_rank_exceeds` | `conf_quantile` returns ∞ | C_comp CH class (n = 8) | CH threshold ∞; C_comp abstains on CH | — |
| T3a reference composition | `P(|t| > a+b) ≤ P(|m| > a) + P(|ρ| > b)` | `reference_composition` | `D_ref` bound `σ̂ q(α/2) + u(α/2)` | D_ref | 0 certificates (u = ∞) | needs target-level data |
| T3b composition tightness | 1/20 + 1/20 attained | `composition_tight` | — | — | — | — |
| T3c target-sign certification | a, b bounds and `|δ̂| > a+b` ⇒ target sign | `certified_sign_vs_target`; frozen `certify_sound_with_reference_margin` | `D_emp` (u = 1.686, uncalibrated) | D_emp on X2G / X2ALL | X2ALL 167 certs, 2 wrong | not a guarantee |
| T3d 15-pair infeasibility | `α < 1/16 ⇒ 15 < ⌈16(1−α)⌉` | `fifteen_pairs_insufficient` | `INFO["D_ref"]` (rank needed 16) | D_ref | u_calibrated = ∞ | — |
| T4a Bonferroni tightness | m events of prob 1/n with union m/n | `bonferroni_tight`; frozen `DRQR.E1.bonferroni_graph` | `dependence()` | G5 dependence analysis | ICC 0.056 / 0.063; m_eff 7.17 vs 8.37, 8.48 vs 8.48 | data-specific |
| T5a certify-all optimal (valid class) | `C ⊆ R ⇒ evals(E∖R) ⊆ evals(E∖C)`; wrong(C) ⊆ wrong(R) | `certify_all_resolvable_min_evaluations`, `wrong_subset_of_certified_subset`, `sdiff_resolvable_eq_unresolved` | `metrics()` (molecules avoided) | all methods | no valid extension avoids more molecules than A on QM9T | optimality only within the valid class |
| T5b adaptive allocation invalid | 76/400 > 40/400 | `adaptive_allocation_invalid` | `F_adapt` | F_adapt on all sets | QM9T: 5 vs 2 wrong | counterexample uses zero reference gaps |
| T5c / T6 complexity | knapsack; clique on regular graphs | not formalised (prose) | `F_bf` (≡ BF) | F_bf | identical to BF | prose proof only |
