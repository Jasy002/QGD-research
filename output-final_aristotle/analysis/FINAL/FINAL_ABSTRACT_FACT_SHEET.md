# FINAL_ABSTRACT_FACT_SHEET — verified facts only (not an abstract)

Every number below gives its source. The abbreviations are:
* `F` = `analysis/FINAL/results/final.json` (sha256 identical in both clean runs; `results/run_log.txt`);
* `T` = `analysis/FINAL/results/final_timing.json`;
* `S1` = `analysis/S1/results/s1_qm9_final.json` (frozen);
* `S2` = `analysis/S2/results/s2_final.json` (frozen).

Paths use `/`, for example `F:x3A_metrics/GM/n_cert`. `scripts/check_fact_sheet.py` re-reads every tagged number
from these files and checks that it appears verbatim here (`python3 analysis/FINAL/scripts/check_fact_sheet.py`).

## 1. Problem
Deciding which member of a pair of isomers is lower in energy normally needs an expensive reference calculation
for both molecules. The question is which pairwise orderings can be decided safely from a cheap approximate
calculation, so that the expensive calculation is spent only where the decision is still open.

## 2. Gap
Per-molecule error bars ignore the cancellation of errors between isomers. Unions of independent per-molecule
bounds (2B) are valid but loose. No retrieved work calibrates differential isomer errors jointly over a formula
graph to give simultaneous order certificates (FINAL_NOVELTY_AUDIT; title-level screening, not a proof of absence).

## 3. Method (classical)
* An approximate energy (GFN2-xTB; three DFT levels on QM9 only) is corrected by a composition/bond term fitted on
  QM9.
* Each within-formula edge gets a structure-dependent scale σ̂_e.
* One multiplier q_GM is set as a conformal quantile of the maximum normalized error per calibration formula
  graph.
* An edge is CERTIFIED if |δ̂_e| > σ̂_e·q_GM, and UNRESOLVED otherwise. Molecules on unresolved edges go to the
  reference calculation.

## 4. Formal guarantee (Lean 4, no `sorry`, standard axioms only; FINAL_LEAN_AUDIT)
If calibration and test formula graphs are exchangeable, then with probability at least 1 − α (α = 0.05) all
edges of a new graph are covered, and so every certificate on that graph agrees in order with the reference. This
holds for any edge selection that uses no test reference information. The theorems formalize the standard
split-conformal argument and are **not** a new conformal theorem.

## 5. Calibration assumptions
* Exchangeability of formula graphs between the QM9 calibration set and deployment.
* The frozen graph-construction rule.
* The reference is G4(MP2), and certificates are relative to it.
* The external source values are vibrationless isomerization energies (assumed; FINAL_DATA_AUDIT §1).
* Calibration uses 36801 existing reference evaluations (F:calibration_cost_reference_evaluations/total).

## 6. Datasets
* QM9 (≤ 9 heavy atoms, C/H/N/O/F): 181 test formula graphs (S1:levels/GFN2-xTB/bond/P1/GM/graph_coverage/n).
* X1 = PDS(10-14), Stage 2: 40 formula graphs (S2:external_methods/X1A/GM/graph_coverage/n).
* X3 = PAF64 (figshare 10.6084/m9.figshare.28147052; G4(MP2); polycyclic aromatic H and F isomers): 124
  molecules used after 4 overlap exclusions, forming 16 formula graphs (F:x3A_metrics/GM/n_graphs) with 72 edges
  (F:x3A_metrics/GM/n_edges). Heavy atoms 16–35 (F:shift/heavy_range_x3).

## 7. External validation
* **The pre-registered requirement of ≥ 180 external formula graphs was NOT met.** Only 16 new graphs
  (X3-A) were obtainable (FINAL_PROTOCOL §0.2), and the power criterion is **failed**.
* Power to reject H0 (coverage ≥ 0.95) when true coverage is 0.90: 0.211 (F:power/power_at_090); p = 0.189
  (F:power/p_value); minimum detectable deviation 0.199 (F:power/min_detectable_deviation). For power 0.8 at
  true coverage 0.90, 169 graphs would be required (F:power/n_graphs_required_for_power08_at_090).
* Distribution shift class: C, strong (F:shift/classification). Median nearest-neighbour Tanimoto to QM9 CAL is
  0.211 (F:shift/nn_tanimoto_x3_to_qm9cal/median).

## 8. Main numerical results
**QM9 test, GM (Stage 1, frozen):**

| level | graph coverage | newly certified vs 2B (fraction of pairs) | wrong certificates |
|---|---|---|---|
| B3LYP/TZP | 0.923 | 0.229 | 0 |
| GFN2-xTB | 0.934 | 0.171 | 2 |
| PBE/DZP | 0.967 | 0.141 | 0 |
| PBE/SZ | 0.945 | 0.023 | 0 |

(S1:levels/{level}/bond/P1/GM/{graph_coverage/est, frac_new, n_wrong})

**X1-A, GFN2-xTB (Stage 2, frozen):** graph coverage 0.95 (S2:external_methods/X1A/GM/graph_coverage/est); edge
coverage 0.975 (S2:external_methods/X1A/GM/edge_coverage/est); 4 certificates with 0 wrong.

**X3-A, GFN2-xTB (final stage):**
* graph coverage 0.875 (14/16), exact CP 95 % [0.617, 0.984] (F:x3A_metrics/GM/graph_coverage_cp);
* edge coverage 0.958, bootstrap 95 % [0.887, 1.0] (F:x3A_metrics/GM/edge_coverage_boot95);
* 11 certified edges, 10 of them newly certified relative to 2B;
* 0 wrong certificates; false-certification rate 0.0, CP 95 % upper limit 0.285 (F:x3A_metrics/GM/fcr_cp);
* median d/(2B) 0.328 and mean 0.320 (F:x3A_metrics/GM/median_R, mean_R).
* The 3 uncovered edges (bound exceeded) all fall in C22H12/C22F12, involve high-energy non-benzenoid isomers, and
  all kept the correct order (F:x3A_failures; `results/final_failures.csv`).
* **Bonferroni vs max-score on X3-A:** BF also gives 11 certificates (F:gm_vs_bf/n_cert_BF), with median d 11.27 (BF)
  vs 11.33 (GM) kcal/mol. No meaningful GM advantage (F:gm_vs_bf/meaningful_GM_advantage = false). On X1-A, BF gave
  7 certificates and GM gave 4 (F:gm_vs_bf/s2_frozen/X1A).

## 9. Computational utility
* **X3-A, gross:** 93 expensive evaluations for GM vs 106 for 2B and 108 for uniform evaluation
  (F:utility/X3A); that is 12.3 % fewer than 2B.
* **Overhead (graph construction, GFN2-xTB and descriptors, calibration lookup):** 12.08 s, which is 0.0199
  reference-evaluation units at the lower-bound reference cost (T:x3_total_overhead_s,
  overhead_in_reference_units).
* **Net:** net saving vs 2B is 12.2 % (T:net_saving_vs_2B), **only under the assumption that the public QM9
  calibration data cost nothing.** If the 36801 calibration evaluations are charged, break-even needs about
  2831 deployments of X3's size (36801 / 13; FINAL_UTILITY).
* **Other data sets (GM vs 2B, fewer evaluations):** X1-A 3.2 % (S2:utility/X1A/GM/saving_vs_2B); QM9 test
  B3LYP/TZP 31.1 %, GFN2-xTB 16.1 %, PBE/DZP 17.2 %, PBE/SZ 1.8 % (S2:utility/QM9TEST_*/GM/saving_vs_2B).

## 10. Reference limitations
* Certification is relative to G4(MP2) only.
* On X3 there is no higher-level reference. This is NOT EXECUTED because no data were found.
* Frozen S2 audit, 15 C8H8 pairs (G4(MP2) vs W1-F12): differential disagreement median 0.753, q95 1.686, maximum
  1.826 kcal/mol, with 0 order flips (F:reference/s2_frozen_G4MP2_vs_W1F12).
* The reference uncertainty is not added to the certification radius.

## 11. Chemical limitations
* Documented failure classes:
  * strained small-ring cages and benzocyclopropenes: 2 certificates wrong vs W1-F12 in S2 X2, where edge coverage
    was 0.866 (F:decision_input/x2EdgeCov);
  * high-energy non-benzenoid PAH/PAF isomers: bound exceeded on X3 with no wrong order.
* Tested elements are C/H/N/O/F only. The external approximate level is GFN2-xTB only; DFT levels were not
  recomputed externally (NOT EXECUTED).

## 12. Novelty classification
**D: a new application / methodological adaptation.** Established simultaneous (max-score) split-conformal
calibration is applied to differential isomer-energy errors on formula graphs to give order certificates. No
"first" claim (FINAL_NOVELTY_AUDIT).

## 13. Quantum role
None. The method and all experiments are classical. No quantum computation was performed, and no quantum-advantage
claim is made. In the original motivation, the expensive reference would be the resource to be allocated; here
that reference is G4(MP2).

## 14. Exact defensible conclusion
Final status **B: RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD** (F:status_before_rerun_check;
`RequestProject/FinalDecision.lean`).
* The method is a classical filter that certifies isomer orderings relative to G4(MP2).
* Graph-level validity is guaranteed formally under exchangeability.
* The guarantee is supported empirically on QM9.
* On two small external sets (X1, X3) no certificate contradicted G4(MP2), but the evidence is underpowered: 16
  new graphs against the required 180.
* Net computational savings are conditional on free calibration data.
