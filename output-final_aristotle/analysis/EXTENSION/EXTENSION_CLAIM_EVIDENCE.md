# EXTENSION_CLAIM_EVIDENCE

Every claim the extension stage may make, with its evidence and strength. Claims not listed here must not be made.

| # | claim (allowed wording) | evidence | statistical strength | formal strength | status |
|---|---|---|---|---|---|
| 1 | Under formula-graph i.i.d. sampling within heavy-atom bands {≤7, 8, 9}, size-band Mondrian calibration gives, for each band, probability ≥ 0.95 that all edges of a new graph of that band are covered. | frozen graph-max theorem applied per band; `mondrian_marginal` | — (theorem) | Lean (frozen theorem + new marginal lemma) | **allowed** |
| 2 | On QM9T (seen data), size-band calibration raised band-wise graph coverage from 0.925–0.944 to 0.964–0.981 and certified 190 instead of 287 pairs. | `EXTENSION_TABLES.md` Tables 1, 3 | band n = 53–72 graphs; non-confirmatory | — | **allowed** (with "non-confirmatory") |
| 3 | No certification rule is valid under arbitrary distribution shift. | `arbitrary_shift_impossible` | — | Lean | **allowed** |
| 4 | Widening the bound by `σ̂ε` is valid at level `1 − α − ρ` under a Lévy–Prokhorov-type coupling `(ε, ρ)`; `ε`, `ρ` are not estimable from calibration data. | `shift_coupling_coverage`; Aolaritei et al. 2025 | — | Lean | **allowed** (attributed) |
| 5 | Weighted (covariate-shift) conformal calibration abstains on all X1/X3 graphs because calibration and deployment supports do not overlap. | `info.B_w` (classifier accuracy 1.000; 0 % finite thresholds) | descriptive | — | **allowed** |
| 6 | Model-plus-reference error bounds compose only by adding failure probabilities; calibrating both at α can fail at 2α. | `reference_composition`, `composition_tight` | — | Lean | **allowed** |
| 7 | With 15 G4(MP2)/W1-F12 pairs no calibrated reference-error bound exists at α < 1/16. | `fifteen_pairs_insufficient` | — | Lean | **allowed** |
| 8 | Within formula graphs the normalised edge errors are nearly independent (ICC 0.056–0.063); graph structure gave no valid bound meaningfully tighter than Bonferroni on these data. | Table 5; `bonferroni_tight` | 143 / 181 graphs | Lean (tightness) + empirical | **allowed** |
| 9 | Given the calibrated bound, certifying every resolvable pair minimises reference calculations among policies that stay within the guarantee. | `certify_all_resolvable_min_evaluations` | — | Lean | **allowed** (never as "optimal" without the qualifier) |
| 10 | Re-allocating the risk budget after seeing approximate gaps can break the family-wise guarantee. | `adaptive_allocation_invalid`; F_adapt 5 vs 2 wrong on QM9T | — | Lean + empirical | **allowed** |
| 11 | A calibrated small-ring risk flag did not reduce, and on the X2 all-pairs set increased, wrong certificates (4 vs 2). | Table 1-X2ALL (post hoc, deviation D1) | 946 pairs, one formula; post hoc | — | **allowed** (with "post hoc") |
| 12 | Any extension provides shift robustness, reference-aware validity, failure-aware abstention or cost-optimal certification. | — | — | — | **prohibited** (contradicted) |
| 13 | The extension yields a new conformal theorem / new statistical method / new framework. | novelty audit: category E | — | — | **prohibited** |
| 14 | Any Part XXIII kill-switch phrase ("universally valid", "exact molecular energy", "reference-independent", "quantum advantage", "quantum-enhanced", "first", "best", "optimal" (unqualified), "superior", "outperforms", "general chemical-space validity", "guaranteed computational savings", "broadly validated", "distribution-free under arbitrary shift", "new conformal theorem") or a euphemism for one of them | — | — | — | **prohibited** |
