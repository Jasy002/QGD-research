# FINAL CLAIM LEDGER (authoritative) — FROZEN

**Status: FROZEN on 2026-09-28** (Phase 7). From this point the manuscript (`MANUSCRIPT.md`), tables
(`MS_TABLES.md`), figures (`figures/`) and supplementary plan may use **only** the claims below. If any wording
elsewhere conflicts with this ledger, **the ledger wins**.

Source abbreviations (all frozen, hashes verified in `REPRODUCIBILITY_CHECKLIST.md`):
* `S1` = `analysis/S1/results/s1_qm9_final.json` (sha256 `4af1013a…`), tables in `analysis/S1/S1_TABLES.md`, report `analysis/S1/S1_REPORT.md`;
* `S2` = `analysis/S2/results/s2_final.json` (`9c27a315…`), report `analysis/S2/S2_REPORT.md`;
* `F` = `analysis/FINAL/results/final.json` (`a6416b77…`), fact sheet `analysis/FINAL/FINAL_ABSTRACT_FACT_SHEET.md`;
* `E` = `analysis/EXTENSION/results/ext_results.json` (`ab367dae…`) and `ext_group_metrics.csv`;
* `L` = Lean 4 files in `RequestProject/` (build: no `sorry`, standard axioms only; `results/lean_axiom_audit_*.txt`);
* `T` = `analysis/MANUSCRIPT/MS_TABLES.md` (generated from S1/S2/F/E by `scripts/make_ms_figures_tables.py`;
  every value logged with its JSON path in `results/ms_numbers.json`).

Terminology fixed by this ledger:
* **edge** = a pair of isomers (same molecular formula) connected by the fixed P1 similarity rule;
* **formula graph** = the ≤ 10 edges built for one molecular formula; the exchangeable unit;
* **covered** = |δ̂_e − δ_e| ≤ d_e; **graph covered** = all edges of the graph covered;
* **certified** = |δ̂_e| > d_e; **wrong certificate** = certified edge whose predicted order disagrees with the stated
  reference (G4(MP2) unless W1-F12 is stated);
* **2B** = sum of two independent per-molecule conformal bounds (baseline); **BF** = Bonferroni; **GM** = graph-max.

---

### C1 — Conditional graph-level guarantee (theory)
* **CLAIM.** If the calibration formula graphs and a new formula graph are exchangeable, the scale model and
  corrections are fitted on independent data, and the same graph rule is used, then with probability at least
  k/N all edges of the new graph are covered simultaneously (k = ⌈(n+1)(1−α)⌉, N = n+1; with n = 143, α = 0.05:
  k/N = 137/144 ≈ 0.951). Consequently the probability that the graph contains any wrong certificate is at most
  1 − k/N; the bound holds for any data-dependent selection of edges inside the graph, and the full
  certify-or-fall-back pipeline returns the reference order on every edge with non-zero reference gap with the same
  probability.
* **STATUS.** CONDITIONALLY ESTABLISHED (formal).
* **EVIDENCE.** L: `DRQR.S1.graph_max_simultaneous_coverage`, `graph_max_selection_safe`,
  `graph_false_certification_le`, `DRQR.S2.pipeline_correct_prob` (axioms: propext, Classical.choice, Quot.sound).
  k, n: S1 `levels/*/bond/P1/rank_GM`, `n_cal_graphs`.
* **DATASET / POPULATION.** Abstract; instantiated for QM9 formula graphs (C, H, N, O, F; ≤ 9 heavy atoms).
* **ASSUMPTIONS.** Exchangeability of formula graphs; measurable graph score computed from one graph; σ̂ and
  corrections fitted on TRAIN only; identical graph-construction rule; edge selection uses no test reference value.
* **LIMITATIONS.** Marginal over the calibration draw (not calibration-conditional); gives no group-wise and no
  shift guarantee; Lean verifies the abstract argument, not that the Python code implements it; standard
  split-conformal reasoning, not a new theorem.
* **SAFE SENTENCE.** "Under exchangeability of formula graphs, the graph-max threshold guarantees that all edges of
  a new graph are covered simultaneously with probability at least 137/144; this is the standard split-conformal
  argument applied to graph-level maxima, and we machine-checked it in Lean 4."
* **FORBIDDEN.** "guaranteed correct ordering", "distribution-free under shift", "new conformal theorem",
  "exact-energy guarantee", "calibration-conditional guarantee".

### C2 — Internal graph-level validity on QM9
* **CLAIM.** On 181 held-out QM9 formula graphs (1,534 edges), graph-max graph coverage was 0.923–0.967 across four
  approximate levels (GFN2-xTB 0.934 [0.887, 0.965]; PBE/SZ 0.945 [0.901, 0.973]; PBE/DZP 0.967 [0.929, 0.988];
  B3LYP/TZP 0.923 [0.874, 0.957]); at most 2 of 181 graphs contained a wrong certificate (GFN2-xTB: 2, CP upper
  0.039; other levels 0). Over 200 formula re-splits (GFN2-xTB) mean coverage was 0.950 (5–95 %: 0.907–0.981).
* **STATUS.** ESTABLISHED (internal, in-distribution by design).
* **EVIDENCE.** S1 `levels/{level}/bond/P1/GM/graph_coverage`, `graphs_any_wrong_cert`, `repeated_splits`; T Table 2–3.
* **DATASET / POPULATION.** QM9 with G4(MP2) reference; formula-disjoint hash split (TRAIN 127 / CAL 219 / TEST
  271 formulas).
* **ASSUMPTIONS.** As C1 (satisfied by design through the random formula split).
* **LIMITATIONS.** Validity on a random formula split is largely guaranteed by construction, so this is a
  consistency check rather than independent evidence; QM9 had been inspected in earlier stages (post-E1
  re-analysis); four levels share the same test graphs (not independent replications); single-split estimates vary
  (calibration-conditional 5 % quantile 0.919).
* **SAFE SENTENCE.** "Within QM9, graph-level coverage on held-out formulas was 0.923–0.967 across four approximate
  levels, consistent with the nominal 0.95 given calibration-conditional variability."
* **FORBIDDEN.** "validated across chemical space", "coverage ≥ 0.95 at every level", "independent confirmation".

### C3 — Per-edge calibration is not graph-safe; simultaneous calibration is what restores graph validity
* **CLAIM.** On the same QM9 TEST graphs, per-edge split-conformal bounds gave graph coverage 0.652–0.746 and
  cluster-subsampled per-edge bounds 0.591–0.807, whereas simultaneous methods (Bonferroni 0.934–0.961, graph-max
  0.923–0.967) restored graph-level coverage. Calibrating on random pseudo-graphs that ignore the formula gave
  graph coverage 0.94–0.965, so the formula grouping inside the calibration statistic is not shown to be the source
  of validity; the formula-disjoint design and simultaneous calibration are.
* **STATUS.** ESTABLISHED (internal).
* **EVIDENCE.** S1 T1 (`levels/*/bond/P1/{PE,CL,BF,GM}/graph_coverage`); S2 report §Q (pseudo-graph ablation); T Table 2.
* **POPULATION.** QM9 TEST formula graphs.
* **ASSUMPTIONS.** None beyond the design.
* **LIMITATIONS.** Pseudo-graph result is a Stage-2 ablation on QM9 only.
* **SAFE SENTENCE.** "Per-edge calibration left 25–35 % of formula graphs with at least one violated bound; any
  simultaneous calibration restored graph-level coverage."
* **FORBIDDEN.** "graph structure is essential for validity", "formula clustering causes the gain".

### C4 — Tightness and additional certifications on QM9 (relative to 2B)
* **CLAIM.** On QM9 TEST, median d/(2B) for graph-max was 0.31–0.54; graph-max newly certified 17.1 % (GFN2-xTB),
  14.1 % (PBE/DZP) and 22.9 % (B3LYP/TZP) of the 1,534 pairs beyond 2B with 2, 0 and 0 wrong certificates, but only
  2.3 % at PBE/SZ.
* **STATUS.** CONDITIONALLY ESTABLISHED (in-distribution; similarity-graph edges only).
* **EVIDENCE.** S1 `levels/*/bond/P1/GM/{R/median, n_new, frac_new, n_wrong}`; T Table 3.
* **POPULATION.** QM9 P1 similarity edges.
* **ASSUMPTIONS.** As C1; bond-count composition correction fitted on TRAIN.
* **LIMITATIONS.** Tightness is a property of similar-isomer edges: on all 946 C8H8 pairs the median d/(2B) was 1.534
  (looser than 2B). The raw (uncorrected) 2B is inflated by composition; ratios are reported against the
  bond-corrected 2B.
* **SAFE SENTENCE.** "For similarity-selected isomer pairs in QM9, the calibrated differential bound was a median
  0.31–0.54 of the independent 2B bound, adding certifications for 14–23 % of pairs at three of four levels."
* **FORBIDDEN.** "tighter than per-molecule bounds in general", "for arbitrary isomer pairs".

### C5 — Expensive-evaluation reduction is conditional on calibration-cost accounting
* **CLAIM.** Relative to 2B, graph-max required 16.1 % (GFN2-xTB), 17.2 % (PBE/DZP), 31.1 % (B3LYP/TZP) and 1.8 %
  (PBE/SZ) fewer reference evaluations on QM9 TEST, 3.2 % on X1 and 12.3 % on X3 (gross). The calibration used
  36,801 existing reference evaluations (34,610 TRAIN + 2,191 CAL-graph molecules) that are not charged in these
  figures; if charged, break-even on X3-sized batches needs about 2,831 deployments.
* **STATUS.** CONDITIONALLY ESTABLISHED (accounting-dependent).
* **EVIDENCE.** S2 `utility/QM9TEST_*/GM/saving_vs_2B`, `utility/X1A/GM/saving_vs_2B`; F `utility/X3A/GM/gross_saving_vs_2B`,
  `calibration_cost_reference_evaluations`; FINAL_UTILITY; T Tables 3–4.
* **POPULATION.** QM9 TEST, X1, X3.
* **ASSUMPTIONS.** Accounting unit = reference evaluations of molecules on unresolved edges; calibration data free.
* **LIMITATIONS.** Bonferroni saved 9.3 %, 1.8 %, 15.8 %, 21.9 % (QM9), 6.5 % (X1), 12.3 % (X3); wall-clock cost
  not measured for G4(MP2) itself.
* **SAFE SENTENCE.** "Counting only deployment-time reference evaluations, the filter avoided 2–31 % of evaluations
  relative to 2B; this saving is net-positive only if the existing QM9 calibration data are treated as free."
* **FORBIDDEN.** "guaranteed cost saving", "reduces cost by up to 31 %" without the accounting caveat.

### C6 — No demonstrated advantage over Bonferroni
* **CLAIM.** Graph-max issued more certificates than Bonferroni at three of four QM9 levels (287 vs 185 at GFN2-xTB,
  with 2 vs 0 wrong; 679 vs 666; 830 vs 736) and the same number at PBE/SZ (41); Bonferroni certified more on X1
  (7 vs 4) and the same on X3 (11 vs 11). Within-graph dependence of normalised scores is weak (ICC 0.056–0.063),
  which limits any gain from exploiting graph structure.
* **STATUS.** NEGATIVE RESULT (superiority not established).
* **EVIDENCE.** S1 T1; F `gm_vs_bf`; E `dependence`; T Tables 3–4.
* **POPULATION.** QM9 TEST, X1, X3.
* **LIMITATIONS.** Single split; differences not tested for significance.
* **SAFE SENTENCE.** "Bonferroni over the edges of each graph is a competitive alternative; the graph-max
  calibration was not shown to be superior."
* **FORBIDDEN.** "superior to Bonferroni", "exploits graph dependence".

### C7 — External set X1 (PDS 10–14 heavy atoms): safety not contradicted, utility small
* **CLAIM.** With the frozen QM9 calibration (GFN2-xTB), 38/40 X1 formula graphs were covered (0.95, CP [0.831,
  0.994]); edge coverage 0.975; 4 certificates, 0 wrong; 3 new certifications beyond 2B (3.8 %, below the
  pre-registered 5 % usefulness threshold).
* **STATUS.** EXPLORATORY (external, underpowered: power 0.371 for 0.95 vs 0.90).
* **EVIDENCE.** S2 `external_methods/X1A/GM/*`, `power/X1A`; T Table 4.
* **POPULATION.** 191 named organic molecules, 10–14 heavy atoms, G4(MP2) reference.
* **ASSUMPTIONS.** None formally (exchangeability with QM9 not satisfied; the result is empirical only).
* **LIMITATIONS.** Small graphs (median 2 edges); single approximate level.
* **SAFE SENTENCE.** "On 40 external formula graphs of larger molecules, no certificate contradicted G4(MP2), but
  few pairs were certified and the test was underpowered."
* **FORBIDDEN.** "externally validated", "generalises to larger molecules".

### C8 — External set X3 (PAF64): limited, underpowered, strong shift
* **CLAIM.** On PAF64 (124 molecules, 16 formula graphs, 72 edges; 16–35 heavy atoms; median NN Tanimoto to QM9
  CAL 0.211), graph coverage was 14/16 = 0.875 (CP [0.617, 0.984]), edge coverage 0.958; 11 certified edges (10
  beyond 2B), 0 wrong; median d/(2B) 0.328. The 3 uncovered edges were high-energy non-benzenoid C22 isomers, and the
  predicted order was still correct on all of them. The pre-registered target of ≥ 180 external graphs was not met;
  power to distinguish 0.95 from 0.90 was 0.211 (p = 0.189 for H0: coverage ≥ 0.95).
* **STATUS.** EXPLORATORY (limited and underpowered external validation).
* **EVIDENCE.** F `x3A_metrics/GM/*`, `power`, `x3A_failures`, `shift`; T Table 4.
* **POPULATION.** Polycyclic aromatic hydrocarbons and perfluorinated analogues, G4(MP2).
* **ASSUMPTIONS.** Source values are vibrationless isomerisation energies (assumed; FINAL_DATA_AUDIT §1).
* **LIMITATIONS.** 16 graphs; strong shift; no higher-level reference; Bonferroni gave the same 11 certificates.
  X3 graphs are smaller than QM9 CAL graphs (mean 4.50 vs 8.37 edges; F `shift`, FINAL_DISTRIBUTION_SHIFT), so graph
  coverage is not directly comparable. *(Limitation-only amendment A1, logged in REVISION_LOG.md; it weakens, never strengthens.)*
* **SAFE SENTENCE.** "On a small, strongly shifted external benchmark (16 graphs), none of the 11 certificates
  contradicted G4(MP2), but graph coverage (0.875) cannot be distinguished from either 0.95 or 0.90."
* **FORBIDDEN.** "broad external validation", "robust to distribution shift", "valid for PAHs".

### C9 — Adversarial higher-level test (C8H8 vs W1-F12) exposes a failure boundary
* **CLAIM.** Applied (post hoc, outside the calibrated graph rule) to all 946 pairs of 44 distinct C8H8 isomers
  with W1-F12 reference, graph-max had edge coverage 0.866 and 2 of 180 certificates were wrong; both involved
  strained cage / benzocyclopropene structures where the GFN2-xTB differential error (24.8 and 35.3 kcal/mol)
  exceeded the bound (16.4 and 12.7). The independent 2B bound certified 384 pairs with 0 wrong on this set.
* **STATUS.** NEGATIVE RESULT.
* **EVIDENCE.** S2 `external_methods/X2ALL/{GM,M0}`, S2 report §F; T Table 4.
* **POPULATION.** C8H8 isomers (8 heavy atoms, chemically far from QM9: median NN Tanimoto 0.333).
* **LIMITATIONS.** One all-pairs graph, not a coverage sample; W1-F12 itself is not exact.
  The data release contains 44 distinct isomers (946 = 44·43/2 pairs); the source publication reports statistics for
  45 isomers (S2 report, X2 data description). *(Terminology clarification A3, logged in REVISION_LOG.md.)*
* **SAFE SENTENCE.** "Strained cages and benzocyclopropenes, absent from calibration, produced wrong certificates;
  on this set the calibrated bound was dominated by the independent bound."
* **FORBIDDEN.** omission of this result; "reference-independent correctness".

### C10 — Certificates are relative to G4(MP2), not to exact energies
* **CLAIM.** All certificates refer to the G4(MP2) order. The 95th-percentile G4(MP2)–W1-F12 disagreement on
  isomer differences was 1.686 kcal/mol (median 0.753, max 1.826; 15 C8H8 pairs, 0 order flips). Requiring a
  1 kcal/mol reference margin lowered QM9 graph coverage to 0.851–0.939. No calibrated reference-error bound can be
  obtained from 15 pairs at any level α < 1/16. Descriptively, G4(MP2) and experimental ΔHf(298 K) orders disagreed on
  13 of 77 X1 pairs (thermal terms and unreported experimental uncertainties).
* **STATUS.** NOT ESTABLISHED (exact-energy / higher-level validity); reference-relative interpretation ESTABLISHED.
* **EVIDENCE.** F `reference/s2_frozen_G4MP2_vs_W1F12`; S1 `GM/reference_margin/1.0/graph_coverage_margin`; L
  `DRQR.Ext.fifteen_pairs_insufficient`, `DRQR.S1.certify_sound_with_reference_margin`, `reference_margin_needed`;
  S2 report §F.
* **SAFE SENTENCE.** "The certificates guarantee agreement with G4(MP2), not with exact energies."
* **FORBIDDEN.** "exact energy ordering", "physically correct ordering", "reference-independent".

### C11 — Chemical failure boundaries inside QM9
* **CLAIM.** Graph-level validity is marginal, not group-wise: the aromatic holdout gave 0.667 (68/102) at PBE/SZ
  (0.873–1.000 at the other levels); the 14 hydrocarbon graphs gave 0.714–0.857 (post hoc); conjugated triple-bond
  isomers were an adversarial failure class. A counting example (Lean) shows marginal coverage 0.95 compatible with
  0.5 coverage in a 10 % subgroup.
* **STATUS.** NEGATIVE RESULT (failure characterisation).
* **EVIDENCE.** S1 `levels/*/aromatic/Darom/graph_coverage`, S1 report §P; L `DRQR.Ext.marginal_not_groupwise`,
  `mondrian_marginal`.
* **LIMITATIONS.** Subgroup tests are underpowered. The adversarial class consists of conjugated polyyne isomers
  (e.g. C9H4, C8H4O, C8H6; S1 report §P). *(Clarification A2, logged in REVISION_LOG.md.)*
* **SAFE SENTENCE.** "Coverage was not uniform across chemical families; aromatic and hydrocarbon subsets
  under-covered."
* **FORBIDDEN.** "uniformly valid across chemical families".

### C12 — Size-band calibration (exploratory refinement)
* **CLAIM.** Mondrian graph-max calibration by heavy-atom band (≤ 7, 8, 9) raised QM9 TEST per-band graph coverage
  from 0.925–0.944 (frozen graph-max) to 0.964–0.981, with 190 instead of 287 certificates (0 vs 2 wrong). It
  abstains by construction outside the calibrated size range (0 certificates on X1 and X3) and keeps the 2 wrong
  C8H8 certificates. Bonferroni (185 certificates) reached comparable per-band coverage (0.943–0.972); the specific
  added property of size-band calibration is a formal band-conditional guarantee, not a better
  coverage–certification trade-off.
* **STATUS.** EXPLORATORY (non-confirmatory re-analysis of previously used sets).
* **EVIDENCE.** E `ext_group_metrics.csv` (sizeband), `metrics`, `verdicts/C_size`; L (per-band validity follows from
  C1 applied within each band; no per-band Lean instantiation); T Table 5a.
* **POPULATION.** QM9 TEST (bands of 56 / 53 / 72 graphs).
* **ASSUMPTIONS.** Exchangeability within each band.
* **LIMITATIONS.** Does not address distribution shift; small bands (CP intervals ±0.05–0.09).
* **SAFE SENTENCE.** "An exploratory size-band calibration improved per-band coverage in QM9 at the cost of about
  one third of the certificates and makes the out-of-range abstention explicit; it does not solve shift."
* **FORBIDDEN.** "solves distribution shift", "improves on Bonferroni", "confirmatory".

### C13 — Rejected extensions (negative results)
* **CLAIM.** Nine further components failed their pre-registered rules: density-ratio weighting (vacuous: no support
  overlap, classifier accuracy 1.000), TV-shift bound (X3 coverage stays 0.875), composition-class calibration (CHO
  coverage 0.833), reference-uncertainty bound (no finite bound from 15 pairs), failure flags (4 vs 2 wrong
  certificates on C8H8), alternative risk scores (no gain), cost-aware budget split (identical to Bonferroni),
  adaptive budget allocation (5 vs 2 wrong on QM9; invalid), graph-wide risk (ICC ≈ 0.06; no gain over
  Bonferroni); the combined framework was not retained.
* **STATUS.** NEGATIVE RESULT.
* **EVIDENCE.** E `verdicts`, `metrics`, `dependence`; EXTENSION_RESULTS §2–4; T Table 5b.
* **SAFE SENTENCE.** "None of the shift-, reference- or risk-aware extensions we tried improved validity or utility."
* **FORBIDDEN.** omission; presenting any rejected component as part of the method.

### C14 — Formal limits of what can be guaranteed (supporting theory)
* **CLAIM.** (i) No certification rule that certifies anything has a distribution-free guarantee under unrestricted
  shift (Dirac construction). (ii) Shift guarantees require an assumption linking calibration and deployment laws
  (coupling, TV or density-ratio bound). (iii) Allocating the error budget after seeing the data can invalidate the
  family-wise level (finite counterexample: 76/400 vs nominal 40/400). (iv) Model and reference failure
  probabilities add under arbitrary dependence, and the sum is attainable.
* **STATUS.** CONDITIONALLY ESTABLISHED (formal; elementary).
* **EVIDENCE.** L `DRQR.Ext.arbitrary_shift_impossible`, `shift_coupling_bound`, `shift_coupling_coverage`,
  `density_ratio_transfer`, `adaptive_allocation_invalid`, `reference_composition`, `composition_tight`;
  16 theorems in `ExtensionTheory.lean`.
* **LIMITATIONS.** Elementary facts closely related to known results (e.g., limits of conditional coverage,
  robust/weighted conformal); (iii) is a worked counterexample, not a general theorem.
* **SAFE SENTENCE.** "We formalise elementary limits that explain the negative results: no guarantee survives
  unrestricted shift, and post-hoc budget allocation can break validity."
* **FORBIDDEN.** "new impossibility theorem", "novel statistical theory".

### C15 — No quantum component or advantage
* **CLAIM.** The method and all experiments are classical; no quantum computation was performed. The expensive
  refinement in the experiments is G4(MP2). Applicability to quantum-computed refinements is untested.
* **STATUS.** NOT ESTABLISHED (any quantum relevance beyond motivation).
* **EVIDENCE.** Absence of any quantum experiment in S1/S2/F/E; FINAL_ABSTRACT_FACT_SHEET §13.
* **SAFE SENTENCE.** "The expensive reference could in principle be any costly method, including quantum
  algorithms, but this was not tested."
* **FORBIDDEN.** "quantum advantage", "quantum-enhanced", "enables quantum drug discovery".

---

## Frozen headline (to be used verbatim or weakened, never strengthened)
"A classical, calibration-based filter certifies isomer energy orderings relative to G4(MP2) for similar-isomer
pairs; under formula-level exchangeability it guarantees, with probability at least 0.95, that no certificate in a
new formula graph is wrong. Inside QM9 it met this level and avoided 2–31 % of reference evaluations relative to an
independent-bound baseline; on two small, strongly shifted external sets no certificate contradicted G4(MP2), but
the evidence is underpowered, strained-cage chemistry produced wrong certificates, and no advantage over Bonferroni
was shown."
