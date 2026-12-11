# Stage 1 — Final methodology validation of the Certification Graph (adversarial audit)

Paradigm (frozen): *Calibrated Certification Graphs for decision-relevant molecular energy comparison.*
Protocol: `S1_PROTOCOL.md` (committed before any Stage-1 statistic). Tables: `S1_TABLES.md` (T1–T14, generated).
Scripts: `scripts/`. Results: `results/`. Lean: `RequestProject/S1Theory.lean`, `S1Rule.lean`, `S1Data.lean`,
`S1Decision.lean`. E0 and E1 were not modified and not rerun.

Units: kcal/mol. α = 0.05. "Graph coverage" = fraction of TEST graphs in which **every** edge satisfies
`s_e ≤ d_e`. CP = Clopper–Pearson 95 % interval over graphs.

---

## A. EXECUTIVE VERDICT

**Pre-registered status: SURVIVES** (all three layers PASS; Lean `DRQR.S1.s1_status_observed`). Final
question: **YES — ESTABLISHED UNDER CLEARLY STATED ASSUMPTIONS**. The assumptions carry most of the weight
and are listed in AC. The claim that survives is narrower than "safe certification of molecular energy
comparisons".

What was established, on MultiXC-QM9 vs G4(MP2), for formulas never seen in fitting or calibration:

* **Graph-level validity.** Calibrating the *maximum* normalized edge score of each formula graph gives graph
  coverage 0.934 / 0.945 / 0.967 / 0.923 (GFN2-xTB / PBE/SZ / PBE/DZP / B3LYP/TZP) on 181 TEST graphs. Every CP
  interval contains 0.95. Per-edge calibration gives 0.65–0.75 on the same graphs (T1).
* **Safety.** 0–2 of 181 graphs contain a wrong certificate (CP upper ≤ 0.039). Over 1,534 edges, 0–2 certified
  edges are wrong.
* **Tightness.** Median `d^graph/(2B)` is 0.31 / 0.44 / 0.54 / 0.41. Simultaneity costs a factor
  `q_GM/q_PE` = 1.6–2.0 over the per-edge bound.
* **New decisions.** 17.1 %, 14.1 % and 22.9 % of TEST edges are certified only by the graph bound at
  GFN2-xTB, PBE/DZP and B3LYP/TZP, with 2, 0 and 0 wrong. PBE/SZ gives only 2.3 %.

What the audit found against the method (none is hidden by the verdict):

1. **Validity here is guaranteed by the design, not discovered.** Formulas were randomly split into
   calibration and test sets, so the conformal theorem makes coverage ≥ 1 − α *in expectation* by
   construction. The 200-split mean (0.950–0.952) confirms only this. The real empirical content is
   tightness and gain, the out-of-population tests, and the spread across splits: the 5 % quantile of
   coverage over splits is 0.907–0.913.
2. **The mechanism is not what fixed E1.** Bonferroni on the same formula-disjoint graphs is also valid
   (0.934–0.961) and nearly as tight (median R 0.39–0.56 vs 0.31–0.54). What removed E1's graph failure is
   **calibrating on formula units drawn like the test units**. Graph-max adds a modest tightness gain (2–21 % in
   median R) and an exact finite-sample theorem that matches the implementation.
3. **Reference resolution.** Validity is relative to G4(MP2). Requiring the bounds to hold with a
   1 kcal/mol reference margin drops graph coverage to 0.85–0.94 (B3LYP/TZP 0.851). Validity against exact
   energies is **not established**. Decisions that remain certified with the margin (`Δ̂ > d + 1`) are
   2.2–16.6 % of edges, but they are sound only if the unverified assumption `|e_i − e_j| ≤ 1` holds.
4. **Chemical generalization is partial.** At PBE/SZ the aromatic holdout gives 0.667. The 14 hydrocarbon (CH)
   graphs undercover at every level (0.71–0.86, post hoc). Every subgroup test is underpowered (28–102 graphs).
5. **Domain.** All evidence is from QM9 (≤ 9 heavy atoms, C/H/N/O/F, one conformer per molecule, ≤ 10-edge graphs).
   Nothing here supports drug-sized molecules.
6. **Novelty.** Split-conformal calibration of a maximum score over exchangeable groups is an established
   statistical construction (section Y). The contribution is only the application and the empirical result.

## B. FROZEN E0/E1 FINDINGS

Taken as fixed and not re-analysed:
* **E0:** CONDITIONAL PASS.
* **E1:** decision REFORMULATE; central answer PARTIALLY.
  * Pairwise normalized split-conformal coverage 0.959 / 0.944 / 0.953 (GFN2-xTB / PBE/SZ / B3LYP/TZP), and
    0.918 at PBE/DZP.
  * Formula-disjoint coverage 0.83–0.92; aromatic LOFO 0.82; unrelated-pair control 0.888.
  * Selection: 5.7–17.8 % of certified bounds violated.
  * Graphs: 49–65 % had a violated edge under per-edge α; Bonferroni gave 7.5–14.5 %, with new certifications
    reduced to 1–9 %.
  * DFT-level bounds ≈ 1.5 kcal/mol, comparable to the G4(MP2) uncertainty.
  * GMTKN55 was secondary (effective n 65–180).

E1's graphs (anchors sampled from the E0 test half, calibrated on scaffold-group-disjoint CAL pairs) are **not**
the Stage-1 graphs. Stage-1 numbers are therefore not a rerun of E1 and cannot change E1.

## C. STAGE-1 TARGET

Graph-level safe certification: for an unseen formula graph `G`,
`P(∀ e ∈ G: |b_i − b_j| ≤ d_e^graph) ≥ 1 − α`. It should hold on formula-disjoint graphs, keep graph-level
false certification low, survive adaptive selection, stay tighter than `2B`, give new valid certifications,
generalize across families, resist the composition artifact and remain meaningful at the reference resolution.

## D. SIMULTANEOUS CALIBRATION DEFINITION

As pre-registered (`S1_PROTOCOL.md` §1–§4):
* **Target.** `b'_i` = approximate minus G4(MP2) atomization energy, after the bond-additive correction (atom,
  bond-type and ring counts, least squares on TRAIN molecules). `s_e = |b'_i − b'_j|`.
* **Scale.** `σ̂_e = exp(θᵀφ_e)` from the E1 structural features, fitted on TRAIN edges. Score `r_e = s_e/σ̂_e`.
* **Graph.** One per formula: up to 10 seeded anchors, each joined to its most Morgan-similar isomer (P1).
  Duplicates removed; ≥ 2 edges.
* **Graph score.** `R_G = max_{e∈G} r_e`.
* **Multiplier.** `q_GM` = the ⌈(n+1)(1−α)⌉-th smallest of the n calibration `R_G` (n = 143, rank 137).
* **Bound.** `d_e^graph = σ̂_e · q_GM`.
* **Certification.** Certify `sign(δ) = sign(δ̂)` iff `Δ̂_e > d_e^graph`, using the corrected *approximate* gap.
* **Guarantee** (`graph_max_simultaneous_coverage`): `P(∀e ∈ G_test: s_e ≤ d_e) ≥ k/(n+1) = 137/144 = 0.951`.
  It requires exchangeable graph units and `σ̂` and the correction fitted on independent data.
* **Comparators** (T1):
  * M0 `2B` (B = conformal 1−α/2 quantile of `|b'|` over CAL molecules);
  * M0sim `2B_G` (graph-level absolute envelope);
  * PE, per-edge conformal (the E1 method);
  * CL, one edge per CAL graph;
  * BF, Bonferroni α/M_G.

## E. EXCHANGEABILITY UNIT

* **Unit = molecular formula.** In QM9 all isomers of a formula share composition, and P1/P2 edges never cross
  formulas. Formula graphs are therefore disjoint in molecules: 0 molecules appear in two P1 graphs (T9).
* **Why edges are not the unit.** Edges within a graph share molecules (up to 6 participations; 9.9 % of TEST
  molecules sit in ≥ 2 edges) and a formula-level offset. Edges are therefore **not** exchangeable across
  graphs, and the edge count (1,534) is **not** the sample size.
* **How exchangeability is obtained.** A fixed SHA-256 hash of the formula assigns every QM9 formula to
  TRAIN / CAL / TEST. It never looks at an outcome, so CAL and TEST formulas form a random partition of the
  non-TRAIN formulas. This gives *design-based* exchangeability of the n + 1 graph units, which is what the
  theorem uses.
* **Consequence.** The inferential population is **the QM9 formula population under this graph rule**. For
  formulas from other chemistry (drug-like, larger, charged, other elements) exchangeability is an assumption
  that nothing here tests.
* **Families and scaffolds.** Families (element class) and generic scaffolds are shared between CAL and TEST
  formulas under split B. Families are therefore not disjoint in split B; that is tested separately (C, D
  holdouts).

## F. DATA AND SPLIT AUDIT

* **Formulas.** TRAIN / CAL / TEST have 127 / 219 / 271 formulas and 34,610 / 52,532 / 45,913 molecules.
  P1 graphs: 88 / 143 / 181. TEST has 1,534 P1 edges.
* **A. Formula-shared** (secondary; halves of the same formulas): graph coverage 0.943–0.962, 256 CAL /
  261 TEST graphs.
* **B. Formula-disjoint** (primary): graph coverage 0.923–0.967 (T1, T3).
* **C. Family-disjoint** (leave-one-element-class-out; correction, `σ̂` and calibration refitted without the class):
  * CHN 0.973–1.000; CHNO 0.900–0.983; CHO 0.881–1.000; F 0.929–1.000.
  * CH has 14 graphs, which is ineligible (< 20).
* **D. Aromatic holdout** (fitted and calibrated on non-aromatic molecules only; tested on graphs of aromatic
  molecules of TEST formulas): 0.873 / **0.667** / 0.912 / 1.000.
* **E. Controls.**
  * P2 random isomers: graph coverage 0.923–0.945.
  * P3 unrelated pairs: 0.928 / 0.983 / 0.950 / **0.873** (B3LYP/TZP).
* **Scaffold-group-disjoint subset** (edges whose molecules' generic scaffold group never occurs in TRAIN/CAL):
  81 graphs, 0.926–1.000.
* **Status of the data.** Not pristine. QM9 was inspected in E0 and E1, and the graph-max idea was prompted by
  E1's graph failure (protocol §0). Every Stage-1 number is a pre-registered **post-E1 re-analysis**.

## G. LEAKAGE AUDIT

Automated assertions, all passing (`results/s1_qm9_final.json` → `leakage`, and per evaluation):
* formulas disjoint across TRAIN / CAL / TEST;
* features on the allowed list (no `b`, `s`, reference, `δ̂`, `Ê`);
* edges within one portion; isomer edges within one formula;
* split-A halves disjoint in molecules; aromatic graphs all-aromatic;
* CAL and TEST graph ids disjoint in every evaluation;
* `σ̂` fitted on TRAIN edges only;
* **certification decisions unchanged when the reference gaps are randomly permuted**: the decision uses
  only `δ̂`.

Other checks:
* **No test reference error enters** `σ̂`, the corrections, `q`, the graph definition, the formula grouping or
  any threshold.
* **Thresholds and hyperparameters** (α, cap 10, minimum 5 isomers, features, correction form) were fixed in
  the protocol before the final run. They were not tuned on TEST (dev mode dropped TEST formulas).
* **The adaptive graphs (P4)** are built from the corrected *approximate* energies, which are
  deployment-available.
* **Residual non-leakage concern:** the correction *form* and the feature list were chosen after E0/E1 looked at
  QM9. No critical leakage was found.

## H. DISTRIBUTION-SHIFT AUDIT

CAL vs TEST P1 graphs (T8):
* **Edge features.** Standardized mean differences are all |SMD| ≤ 0.13 (largest: heavy atoms −0.13).
* **Families and sizes.** Family TV distance 0.110. Mean heavy atoms 8.81 vs 8.73; median edges per graph 9 vs 9;
  median formula size 38 vs 33.
* **Element-class share.** CHNO 0.385 vs 0.331; CHO 0.168 vs 0.232.
* **Error scale.** Median `|b'|` is similar in CAL and TEST (T8). Mean reference AE 1936 vs 1945
  (descriptive only).

This shift is the sampling variability of a random formula partition, not a systematic shift: exchangeability
holds by design. The **deliberate** shifts are the holdouts:
* aromatic: 0.667–1.000;
* element class: 0.881–1.000.

No valid method is claimed for shifts beyond these. Weighted conformal or other shift corrections were
not applied (not pre-registered).

## I. DEPENDENCE AUDIT

* Within a graph, edges share molecules (max participation 6) and a formula offset. The method treats the
  graph as the unit, so this dependence is absorbed into `R_G`.
* Between P1 graphs: no shared molecules, no shared formulas.
* Shared families and scaffolds between graphs are covered by the design-based argument (random assignment of
  formulas), not by independence.
* **Uncertainty is reported over graphs** (CP with n = 181), not over edges. Edge-level CIs use a cluster
  bootstrap over graphs.
* **P3 exception:** partners are drawn from other TEST formulas, so 96 molecules appear in ≥ 2 P3 graphs (T9).
  P3 units are mildly dependent, which weakens the design argument for the P3 control only.

## J. GRAPH-LEVEL COVERAGE

| level | TEST graphs | graph coverage [CP] | edge coverage | per-edge (PE) graph coverage | Bonferroni graph coverage |
|---|---|---|---|---|---|
| GFN2-xTB | 181 | 0.934 [0.887, 0.965] | 0.992 | 0.713 | 0.961 |
| PBE/SZ | 181 | 0.945 [0.901, 0.973] | 0.993 | 0.746 | 0.945 |
| PBE/DZP | 181 | 0.967 [0.929, 0.988] | 0.995 | 0.740 | 0.956 |
| B3LYP/TZP | 181 | 0.923 [0.874, 0.957] | 0.987 | 0.652 | 0.934 |

* **Effective number of independent units:** 181 graphs, not 1,534 edges.
* **Family composition of TEST graphs:** CH 7.7 %, CHN 20.4 %, CHNO 33.1 %, CHO 23.2 %, F 15.5 %.
* **Coverage given the calibration set** is random. Its 5 % Beta quantile is 0.919, and the 200 re-partitions
  give 5 %–95 % ranges of 0.907–0.988 (T3). A single deployment calibrated on about 143 formulas can therefore
  realistically sit at about 0.91.
* S1-A (point ≥ 0.92 and CP upper ≥ 0.95) holds at 4/4 levels, B3LYP/TZP at the margin.

## K. GRAPH-LEVEL FALSE CERTIFICATION

Graph-max, P1, TEST (T1):

| level | graphs | graphs with ≥ 1 violated certified edge | graphs with ≥ 1 wrong certificate [CP upper] | certified edges | violated certified edges | wrong certified edges | edge-level FCR |
|---|---|---|---|---|---|---|---|
| GFN2-xTB | 181 | 11 | 2 (0.011) [0.039] | 287 | 11 | 2 | 0.007 |
| PBE/SZ | 181 | 5 | 0 [0.020] | 41 | 6 | 0 | 0 |
| PBE/DZP | 181 | 6 | 0 [0.020] | 679 | 8 | 0 | 0 |
| B3LYP/TZP | 181 | 14 | 0 [0.020] | 830 | 20 | 0 | 0 |

* A violated certified edge (`s > d` but `Δ̂ > d`) usually still has the correct sign. Hence 5–14 graphs have a
  violated certified edge, but only 0–2 have a wrong certificate.
* `graph_false_certification_le` bounds the latter by `1 − k/N` ≈ 0.049.
* By comparison, per-edge calibration gives 1–8 graphs with a wrong certificate and 21–56 graphs with a
  violated certified edge.

## L. ADAPTIVE SELECTION AUDIT

* **In-graph selection is safe by theorem.** `graph_max_selection_safe`: any data-dependent sub-family of the
  test graph's edges, including "the certified edges", chosen after seeing `δ̂`, is covered with the same
  probability. The reason is that the guarantee is simultaneous over the whole pre-specified edge set. This is
  exactly what `selection_breaks_coverage` (E1) showed per-edge calibration lacks.
* **Empirically,** among certified edges the violation rate is 11/287, 6/41, 8/679 and 20/830, i.e. 1.2–14.6 %.
  The graph-level violation stays within α, which is the property the theorem guarantees.
* **Adaptive graph construction** (P4: each anchor joined to its nearest competitor in *approximate* energy, the
  decision-relevant near-ties; T4):
  * **Protocol-matched** (P4 calibration graphs): 0.950 / 0.961 / 0.978 / 0.983. **Valid.**
  * **Protocol mismatch** (multiplier calibrated on P1 similarity graphs, deployed on P4 graphs):
    **0.906** / 0.967 / 0.945 / 0.961.
* **Deployment restriction.** The edge-selection rule may depend on approximate energies. It must, however, be
  a fixed rule applied identically to calibration and deployment graphs, with `q` recalibrated per rule.
  Selecting *which graphs* to report after seeing results is not covered.
* **Weak test.** P4 edges are near-ties (median `Δ̂` ≈ 0.25–0.29) and yield few certifications (6–69 certified
  edges), so the adaptive test is weak on false certification.

## M. TIGHTNESS

`R_e = d_e/(2B)` on TEST P1 edges (T1, T7):

| level | method | median | q25 | q75 | q90 | q95 | frac < 1 |
|---|---|---|---|---|---|---|---|
| GFN2-xTB | PE | 0.153 | — | 0.292 | 0.529 | — | 0.972 |
| GFN2-xTB | BF | 0.387 | — | 0.759 | 1.299 | — | 0.791 |
| GFN2-xTB | **GM** | **0.306** | 0.280 | 0.585 | 1.059 | 1.263 | 0.874 |
| PBE/SZ | PE | 0.269 | — | 0.499 | 0.817 | — | 0.926 |
| PBE/SZ | BF | 0.450 | — | 0.850 | 1.375 | — | 0.796 |
| PBE/SZ | **GM** | **0.438** | 0.342 | 0.813 | 1.330 | 2.050 | 0.818 |
| PBE/DZP | PE | 0.310 | — | 0.396 | 0.547 | — | 0.974 |
| PBE/DZP | BF | 0.555 | — | 0.717 | 0.967 | — | 0.908 |
| PBE/DZP | **GM** | **0.542** | 0.484 | 0.693 | 0.957 | 1.317 | 0.917 |
| B3LYP/TZP | PE | 0.213 | — | 0.313 | 0.399 | — | 0.997 |
| B3LYP/TZP | BF | 0.493 | — | 0.717 | 0.894 | — | 0.937 |
| B3LYP/TZP | **GM** | **0.405** | 0.349 | 0.593 | 0.756 | 0.893 | 0.969 |

* **Against the graph-level independent envelope `2B_G`**, the fair simultaneous comparator, the median ratio is
  0.21 / 0.24 / 0.30 / 0.32.
* **Upper tail.** 13–18 % of edges at GFN2-xTB and PBE/SZ have `d^graph ≥ 2B`, so the graph bound is **worse**
  than independence there. Structurally dissimilar "most-similar" isomers get a large `σ̂`.
* **Using `min(d^graph, 2B)`** would need a joint guarantee (a union of two events, at most 2α). It was not
  pre-registered and is not claimed.
* **By family** (T7): median R ranges 0.27–0.95. The largest are F|ring at PBE/SZ (0.945, 5 graphs) and CHO|ring
  (0.67).
* **Conclusion:** `d^graph ≈ 2B` does **not** hold for most pairs (median 0.31–0.54). S1-D holds at 4/4 levels.

## N. TIGHTNESS–VALIDITY TRADEOFF

| method | graph validity | median R | new certifications |
|---|---|---|---|
| per-edge α (E1 method) | **fails** (0.65–0.75) | 0.15–0.31 | 8–39 % |
| cluster-subsampled per-edge | fails (0.59–0.81) | 0.18–0.29 | 7–41 % |
| Bonferroni α/M | valid (0.934–0.961) | 0.39–0.56 | 2.3–17.1 % |
| **graph-max** | valid (0.923–0.967) | **0.31–0.54** | **2.3–22.9 %** |
| 2B / 2B_G | valid (0.99–1.00), extremely conservative | 1 / 1.25–1.82 | 0 by definition |

* **The price of graph-level validity** is a multiplier 1.6–2.0 on the per-edge bound (`q_GM/q_PE`, T2). It
  loses 42–72 % of per-edge new certifications and all their unsafety.
* **Graph-max vs Bonferroni.** Graph-max beats Bonferroni in median tightness at all 4 levels (by 0.012–0.088)
  and in new certifications at 3 levels. The margin is small at graph size ≤ 10.
* **Graph size.** The advantage of max-calibration grows with graph size and with positive dependence among
  edge scores. Graphs here are small, so the practical gain over Bonferroni is modest.

## O. CERTIFICATION GAIN

TEST P1 edges (1,534), deployment-available `Δ̂` only:

| level | independent `Δ̂ > 2B` | graph `Δ̂ > d^graph` | graph-only `d^graph < Δ̂ ≤ 2B` (correct / wrong) | unresolved `Δ̂ ≤ d^graph` |
|---|---|---|---|---|
| GFN2-xTB | 42 (2.7 %) | 287 | 263 (17.1 %) (261 / 2) | 1,247 |
| PBE/SZ | 11 (0.7 %) | 41 | 36 (2.3 %) (36 / 0) | 1,493 |
| PBE/DZP | 485 (31.5 %) | 679 | 217 (14.1 %) (217 / 0) | 855 |
| B3LYP/TZP | 485 (31.6 %) | 830 | 352 (22.9 %) (352 / 0) | 704 |

* S1-E (≥ 5 % graph-only, wrong ≤ 5 %) holds at 3/4 levels and **fails at PBE/SZ**. There `2B` is 56 and `d`
  is 25 kcal/mol; SZ-basis errors are too large for any useful decision.
* The median reference gap of certified pairs is 11–23 kcal/mol (T12 notes). Certification works on clearly
  separated pairs; near-ties stay unresolved, as they should.

## P. CHEMICAL ROBUSTNESS

* **Holdouts** (T3):
  * element class: minimum 0.952 / 0.900 / 0.933 / 0.881;
  * aromatic: 0.873 / **0.667** / 0.912 / 1.000;
  * scaffold-group-disjoint subset: 0.926–1.000.
  * S1-F holds at 3/4 levels and fails at PBE/SZ.
* **Adversarial search** (T11).
  * High-similarity edges (Tanimoto ≥ 0.7) are rare in TEST: only 31. Of these, 1 / 4 / 0 / 2 are violated.
  * **High-similarity counterexamples found:**
    * a bicyclic diamine positional pair, C6H12N2, Tanimoto 0.91, `s/d` = 1.38 at PBE/SZ;
    * two C8H10 cage hydrocarbons with Tanimoto **1.00** (fingerprint-degenerate), `s/d` = 1.37 at PBE/SZ;
    * a C7H8O2 oxabicyclic pair, Tanimoto 0.58, `s/d` = 1.63 at B3LYP/TZP.
  * **Systematic low-similarity failure class:** isomers of conjugated **polyynes / oligo-ynes** (C9H4, C8H4O,
    C8H6). A skipped-conjugation isomer vs a fully conjugated one reaches `s/d` = 3.13 at B3LYP/TZP and 1.68
    at PBE/DZP. This is consistent with the known delocalization error of approximate functionals for
    conjugated π systems, which the structural features do not capture.
  * These are real adversarial counterexamples in the tested domain. They are rare enough that graph coverage
    stays near nominal.
* **Post-hoc subgroups** (T12, not pre-registered):
  * **CH hydrocarbons (14 graphs): 0.857 / 0.786 / 0.857 / 0.714.** This is conditional undercoverage in a small
    family.
  * Small formulas (< 50 isomers): 0.911–0.950.
  * Marginal validity does **not** imply per-family validity.

## Q. COMPOSITION-ARTIFACT AUDIT

T5 compares the three corrections and the controls:
* **Raw errors.** `B` = 165–679, median R = 0.007–0.028. This is the E0 artifact (`raw_ratio_artifact`): atom-count
  offsets cancel exactly between isomers.
* **Composition-only correction (atom counts).** The same `s` and `d` for isomers, but an honest `B` of 6.5–40.
  Median `d^graph/(2B_atoms)` = **0.18 / 0.31 / 0.42 / 0.23**.
* **Bond-corrected (primary).** `B` = 4.9–28.1, median R = 0.31–0.54.
* **Matched-composition / isomeric control.** All P1/P2 edges are isomers. Median `d^graph`(P1)/median
  `d^graph`(P2), both same-formula and calibrated identically, is **0.35 / 0.56 / 0.63 / 0.54**.
* **Unrelated pairs** (P3, different formulas) get median R 0.89–1.01, i.e. no gain.
* **Every correction** is linear, chemically motivated (atom and bond additivity), fitted on TRAIN only, fixed
  in the protocol, and applied identically to CAL and TEST.
* **Verdict:** the graph-level advantage survives artifact control (S1-H at 4/4 levels). Almost all of the
  apparent reduction relative to raw `2B` is the composition artifact (raw `B` 165–679 → atom-corrected 6.5–40).
  Against the composition-corrected `2B` the graph bound is still 0.18–0.42 at the median, and similarity gives a
  factor of about 1.6–2.9 over random isomers.

## R. REFERENCE-UNCERTAINTY AUDIT

1. **Evidence.**
   * QM9-G4(MP2) (Kim, Park, Choi 2019) is a composite method.
   * The E0 report cites about 1 kcal/mol typical deviation from experiment for atomization energies (the
     G4(MP2) validation by its authors). That is a statistic over diverse molecules versus experiment. It is
     **not** an isomer-difference error.
   * No higher-level reference for QM9 isomer differences is available in this project. The isomer-difference
     error of G4(MP2) is therefore **unmeasured**.
2. **Structure of the G4(MP2) error** `e_i = E^ref_i − E^exact_i`:
   * **(a) Composition-systematic parts cancel exactly between isomers:** the higher-level correction is linear
     in the numbers of α/β valence electrons, which are equal for isomers. This is the same algebra as
     `isomer_diff_eq`.
   * **(b) Convention parts nearly cancel.** Measured post hoc: the ZPE scaling convention (0.9854 vs unscaled)
     shifts each molecule by a median 1.36 kcal/mol but each TEST edge by only a median 0.004 (max 0.063)
     kcal/mol (T6 note).
   * **(c) Structure-dependent method error remains and may be partly correlated between similar isomers:**
     basis extrapolation, MP2-based additivity, B3LYP geometries, a single conformer. It is method-dependent
     and systematic, not random noise.
3. **Propagation.** The certification target against exact energies is
   `s* = |(b_i − b_j) + (e_i − e_j)|`. Hence `s − |Δe| ≤ s* ≤ s + |Δe|`. This is exact and needs no additive-variance
   assumption. It follows that:
   * the reference-level event `s ≤ d − u`, together with `|Δe| ≤ u`, implies `s* ≤ d`;
   * certifying with the enlarged gap `Δ̂ > d + u` is sound against the exact order whenever `s ≤ d` and
     `|Δe| ≤ u` (`certify_sound_with_reference_margin`);
   * without the margin a reference-valid certificate can be wrong (`reference_margin_needed`).
4. **Practical floor.** With `u = 1` kcal/mol:
   * **graph coverage of `s ≤ d − u`: 0.906 / 0.939 / 0.890 / 0.851**; with `u = 2`: 0.890 / 0.912 / 0.762 / 0.580;
   * median `d^graph` is 3.9 (B3LYP/TZP), 5.4 (PBE/DZP), 10.6 (GFN2-xTB) and 24.6 (PBE/SZ) kcal/mol.
   * Stage-1 bounds are 2.6–16× the ~1.5 kcal/mol E1 per-edge scale, so the reference floor matters less for them
     than for E1's per-edge bounds.
   * Even so, **graph validity against exact energies is not established** at the DFT levels.
5. **Do the claims exceed the reference resolution?**
   * For the **decisions**, only 0–0.8 % of graph-only certificates concern pairs with `|δ_ref| < 1`.
   * Robust graph-only certificates `d + 1 < Δ̂ ≤ 2B` remain for 14.7 / 2.2 / 9.3 / 16.6 % of edges (S1-I, 4/4).
   * These robust certificates are sound against exact energies **only under the unverified assumption
     `|e_i − e_j| ≤ 1` for the certified pairs**.
   * **Unresolved:** a measured bound on G4(MP2) isomer-difference errors.

## S. STATISTICAL POWER

The unit count is n = 181 TEST graphs, using the exact one-sided binomial test of H0 coverage ≥ 0.95 (T10):
* power 0.812 when the true coverage is 0.90, so 95 % vs 90 % is **distinguishable (barely)**;
* power 0.998 at 0.85;
* power 0.287 at 0.93, so 95 % vs 93 % is **NOT ESTABLISHED**.

Subgroup tests are underpowered: LOEO has 28–60 graphs, aromatic 102, CH 14, P4 181. With n = 42, even
coverage 0.85 cannot be told apart reliably from 0.95. Every per-family "pass" is therefore weak evidence,
and the per-family failures (CH, aromatic PBE/SZ) are **not** statistically confirmed either.

## T. FORMAL VERIFICATION

Each theorem below is proved in Lean with no `sorry` and only the axioms propext, Classical.choice and
Quot.sound. "Match" says whether the Stage-1 implementation satisfies the hypotheses.

| theorem | exact statement (assumptions ⇒ conclusion) | status | match to Stage 1 |
|---|---|---|---|
| `split_conformal_edge_coverage` (E1) | exchangeable law of N real scores, threshold with ≥ k calibration scores below it ⇒ `k ≤ N·P(test ≤ threshold)` | proved, **CONDITIONAL** on exchangeability | per-edge scores are **not** exchangeable across formula graphs; not used for Stage-1 claims |
| `coverage_fails_without_exchangeability` (E1) | for every k ≤ N−1 some non-exchangeable law gives coverage 0 | proved | explains E1 G2 and the P4-mismatch drop |
| `wrong_cert_prob_le`, `conditional_fcr_le` (E1) | wrong certificate ⇒ edge violated; `P(wrong) ≤ P(violation)`; conditional FCR ≤ `P(violation)/P(cert)` | proved, unconditional algebra | used; motivates reporting graph-level rather than conditional rates |
| `selection_breaks_coverage` (E1) | marginal coverage (N−1)/N compatible with all certified edges violated | proved (existence) | per-edge methods empirically: 21–56 graphs with violated certified edges |
| `bonferroni_graph` (E1) | each of M edges fails w.p. ≤ α/M ⇒ union ≤ α | proved, **CONDITIONAL** on per-edge validity | per-edge validity rests on edge exchangeability, which fails; BF is empirically valid here but not by this theorem |
| `gap_certified_acyclic` (E1) | direct gap certificates with d ≥ 0 never form a directed cycle | proved, unconditional | holds for Stage-1 certificates |
| **`graph_max_simultaneous_coverage`** (new) | exchangeable law of N graph data, measurable graph score dominating every edge score, threshold with ≥ k calibration graph scores below it ⇒ `k ≤ N·P(∀ e ∈ test graph: r_e ≤ threshold)` | proved, **CONDITIONAL** on graph exchangeability | see V |
| **`graph_max_selection_safe`** (new) | same, for any data-dependent sub-family of the test graph's edges | proved, CONDITIONAL | in-graph selection (certified edges) |
| **`graph_false_certification_le`** (new) | same assumptions, `r = |b|/σ`, `d = σ·threshold` ⇒ `N·P(∃ wrong certified edge) ≤ N − k` | proved, CONDITIONAL | 0–2/181 observed vs bound 7/144 ≈ 0.049 |
| **`certify_sound_with_reference_margin`, `reference_margin_needed`** (new) | edge valid vs reference and `|Δe| ≤ u` and gap > d + u ⇒ exact order; without margin a counterexample exists | proved | section R |
| `s1_status_observed`, `s1_layers_observed`, `s1_criteria_all_levels`, `s1_gain_fails_PBE_SZ`, `s1_generalization_fails_PBE_SZ`, `s1Status_nontrivial` | the pre-registered rule applied to the recorded numbers | proved by kernel evaluation | checks the decision, **not** the statistics |

No theorem is translated into an unconditional empirical claim. Every conformal statement is conditional on
exchangeability of its units.

## U. NEW THEOREM REQUIREMENTS

* **Required and now proved:** formula-cluster (graph-unit) simultaneous calibration, together with its
  selection-safety and false-certification corollaries. The exact statement is in T.
* **Still unproved theoretical requirements,** labelled as such:
  1. **Training-conditional (PAC) guarantee.** A bound on `P_CAL(coverage given CAL < 1 − α − ε)`. The standard
     Beta argument is quoted (0.919 at the 5 % level) but not formalized.
  2. **Graph-size heterogeneity.** A guarantee when deployment graphs are larger than calibration graphs.
     Currently none: `q` must be recalibrated for the deployment graph size and rule.
  3. **Chain certificates.** Stage-4 negative-chain certificates compose edges. Under simultaneous coverage every
     chain inside one graph is sound (`valid_edges_chain_sound` applies on the coverage event). Chains
     **across** graphs need a joint guarantee over several units (a union bound over units, or a multi-unit
     calibration). This is not formalized.
  4. **Hybrid `min(d^graph, 2B)`**: needs a two-event bound. Not formalized.

## V. IMPLEMENTATION–THEORY CONSISTENCY

| theorem hypothesis | implementation | satisfied? |
|---|---|---|
| exchangeable graph data (N = n+1) | hash-random formula partition, identical graph rule (seeded anchors per formula) in CAL and TEST | **yes, design-based**, for the QM9 formula population only |
| graph score measurable and computed from one graph | `R_G = max r_e`, `σ̂` and correction fitted on formula-disjoint TRAIN | yes |
| `R` dominates every edge score | max over the graph's edges | yes (equality) |
| threshold with ≥ k calibration scores below it | `conf_quantile`: k-th smallest, k = ⌈(n+1)(1−α)⌉ = 137 of 143 | yes |
| ties | strict `<` in `Covered`, `≤` threshold; continuous scores | yes (conservative) |
| certified edges ⊆ graph edges (selection) | certification only on the test graph's edges | yes |
| exchangeability for LOEO / aromatic / P4-mismatch | calibration and test populations differ by design | **no**; these are shift tests, not theorem applications |
| exchangeability vs deployment chemistry | untested | **assumption** |

## W. REPRODUCIBILITY AUDIT

* **Frozen and recorded** in `results/s1_qm9_final.json`:
  * data SHA-256 of `qm9_molecules.csv`;
  * formula → portion rule (`sha256("20260928|S1|"+formula)[0] mod 8`) and anchor seeds (`sha256(seed|S1G|formula|pop)`);
  * seed 20260928; α = 0.05; cap 10; minimum 5 isomers;
  * the quantile rank definition; correction column lists; feature list;
  * software: Python 3.11.14, numpy 2.4.6, pandas 3.0.6, scipy 1.17.1, RDKit 2026.03.6; float64.
* **Molecule and graph ids:** the per-edge TEST records, `results/s1_qm9_final_edges.csv.gz`, are regenerated by
  the script (`*.gz` is git-ignored).
* **Rerun:** two final runs gave the identical SHA-256 `4af1013a…` (`results/run_log.txt`; S1-J holds).
* **Clean environment:** requires the E0 data file `analysis/E0/data/qm9_molecules.csv` (present). Rebuilding
  it from the raw MultiXC / QM9-G4(MP2) downloads needs E0 `prep_qm9.py`.
* **Commands:**

  ```
  cd analysis/S1
  python3 scripts/s1_qm9.py --final
  python3 scripts/s1_gmtkn55.py
  python3 scripts/s1_posthoc.py
  python3 scripts/export_lean_s1.py
  python3 scripts/make_s1_tables.py
  lake build
  ```

* **Deviations from the protocol:**
  1. The GMTKN55 graph is "up to 10 random same-subset pairs" (the protocol said only "E1's P1 pairs").
  2. Post-hoc analyses (T12, the ZPE convention) were added and are labelled as such.
  3. The GMTKN55 leave-one-subset-out coverage turned out to be a rank identity (≈ 53/55) and is reported as
     uninformative.

  None of these touches a decision-bearing number.

## X. QUANTUM ROLE

**Ancillary / compatible, not essential.** Nothing in Stage 1 uses a quantum computation. All levels are
classical (GFN2-xTB, DFT), and all theorems are estimator-agnostic.
* A quantum estimator could be one more "level" with its own calibrated graph. Its shot noise would enter
  through the Stage-4 finite-shot widening.
* No quantum advantage is claimed or implied. The Certification-Graph validity established here is independent
  of quantum computing.

## Y. DEEP PRIOR-ART FALSIFICATION

See `literature/s1_search_log.md`, `literature/s1_titles.txt`, `literature/s1_results.json`.

**What was searched.**
* **Main search:** 56 queries (`literature/s1_search.py`), each sent to arXiv, Crossref, Europe PMC (which
  covers PubMed), OpenAlex and Semantic Scholar. The queries covered simultaneous, joint, group, cluster,
  hierarchical, graph, selective and pairwise conformal prediction; ranking certification; correlated and
  relative energy errors; error cancellation; reference uncertainty; networks of pairwise differences; and
  adaptive certification.
* **Supplementary search:** 10 targeted queries (`literature/s1_search_supp.py`).
* **Coverage achieved.**
  * arXiv and Crossref answered every query: 299 + 560 records in the main search.
  * Europe PMC answered 34 queries (257 records) and OpenAlex 31 (248 records).
  * Semantic Scholar was rate-limited and answered only 4 queries.
  * About 1,050 distinct titles were retrieved. Titles were screened, and about 25 abstracts were read. **No
    full texts were read.**
* **Not searched:** Google Scholar, Scopus, Web of Science (no open API), and venue proceedings beyond what
  Crossref indexes.
* **This search is broader than E1's, but it is not exhaustive.**

Mechanism-level comparison (classification of overlap with the Stage-1 mechanism):

| work (retrieved) | mechanism | overlap |
|---|---|---|
| Diquigiovanni, Fontana, Vantini, "The importance of being a band" (arXiv 2102.06746) and "Conformal prediction bands for multivariate functional data" (J. Multivariate Anal. 2022, arXiv 2106.01792) | split conformal with a **sup of scale-modulated residuals** over components, giving finite-sample simultaneous bands | **EXACT** for "max of normalized scores → simultaneous coverage" |
| "Scaling-score conformal prediction for multi-target regression" (arXiv 2609.17091) | lists max-aggregation as a standard joint-coverage construction | **EXACT** (confirms max-score joint calibration is standard) |
| Dunn, Wasserman, Ramdas, "Distribution-free prediction sets for two-layer hierarchical models" (arXiv 1809.07441, JASA 2022); Lee, Barber, Willett, "Distribution-free inference with hierarchical data" (ACM J. Data Sci. 2026); "Generalized hierarchical conformal prediction" (arXiv 2608.15500) | conformal inference for a **new, unseen group** under group-level (hierarchical) exchangeability | **SUBSTANTIAL**: exactly the exchangeability unit used here (a formula = a group) |
| Messoudi, Destercke, Rousseau, copula-based conformal multi-target regression (arXiv 2101.12002, Pattern Recognit. 2021); "Conformal prediction for hierarchical data" (arXiv 2411.13479) | joint (simultaneous) conformal regions for multivariate outputs | **PARTIAL** |
| Benjamini & Yekutieli (JASA 2005); Bao et al., selective conformal FCR (arXiv 2301.00584); Gazin et al., FCR-controlled informative sets (arXiv 2403.12295, JRSSB 2025); selection from hierarchical data with conformal e-values (arXiv 2501.02514) | coverage after data-dependent selection | **SUBSTANTIAL** for the selection problem; the simultaneous-inference route to selection safety is the classical post-selection principle (e.g. Berk et al., Ann. Stat. 2013) |
| conformal GNN / link prediction (arXiv 2305.14535, 2306.14693); "Conformal prediction regions for populations of graphs" (J. Complex Networks 2026, title only) | conformal inference on graph-structured data | **CONCEPTUAL / INCIDENTAL**: graphs as data, not graphs of certified comparisons |
| Xu, "Optimal measurement network of pairwise differences" (arXiv 1906.08599) and its binding-free-energy application (arXiv 2107.04726); Polomoshnov, "What cycle closure can and cannot see in a relative binding free energy network" (2026, title only) | networks of computed **pairwise energy differences**, covariance-optimal allocation, cycle-closure diagnostics | **SUBSTANTIAL** for the graph-of-differences + allocation idea (Stage-4 planner); **PARTIAL** for Stage 1 (variance-based, no distribution-free bias bound, no order certification) |
| Simm & Reiher, "Systematic error estimation for chemical reaction energies" (JCTC 2016, arXiv 1603.08557); Proppe & Reiher, KiNetX (arXiv 1803.09346) | Bayesian / ensemble error estimates for reaction (difference) energies propagated through networks | **PARTIAL**: correlated difference errors, but model-based rather than calibrated, and no graph-level guarantee |
| Hehre et al. isodesmic schemes; connectivity-based error cancellation; "Unconventional error cancellation…" (arXiv 2303.05318) | physics of systematic error cancellation between related species | **CONCEPTUAL** |
| CoDrug (arXiv 2310.12033); conformal molecular properties under label shift (arXiv 2608.17678); class-conditional conformal in virtual screening (arXiv 2607.06605) | conformal intervals for per-molecule properties / classes | **PARTIAL** (per-molecule target; the latter documents the same "marginal ≠ subgroup" failure seen for CH here) |
| rank intervals for leaderboards (arXiv 2606.08679); transductive conformal full ranking (arXiv 2501.11384); rank verification (arXiv 1610.03944) | uncertainty for rankings | **CONCEPTUAL** |
| critical benchmarking of G4(MP2) (arXiv 2007.06436) | per-molecule G4(MP2) accuracy on formation enthalpies | reference-uncertainty context only |

**Assessment.**
* **The statistical mechanism of Stage 1 is contained in the literature.** Split conformal on group-level
  exchangeable units (SUBSTANTIAL) with a max-of-normalized-scores nonconformity (EXACT) gives simultaneous
  coverage. The route to selection safety is classical. **K15 triggers for the mechanism.**
* **What was not found** in the retrieved record is the specific combination:
  * a calibrated bound on the **differential error of two approximate-level molecular energies relative to a
    reference**;
  * with the **molecular formula as the exchangeable unit**;
  * calibrated **simultaneously over a graph of comparisons**;
  * used to **certify energy orderings** with a proven graph-level false-certification bound.
* **This is a combination/application contribution.** Its one technical property absent from each ingredient
  alone is selection-safe order certification that exploits error cancellation between similar molecules with
  a finite-sample guarantee for unseen formulas. Stage 1 shows that this property is attainable and useful on
  QM9. **"First" or "novel method" claims are not supported.**

## Z. CLAIM REGISTER

| Claim | Evidence | Evidence level | Status | Limitation |
|---|---|---|---|---|
| Graph-max calibration gives simultaneous graph coverage ≥ 1 − α for exchangeable graph units | `graph_max_simultaneous_coverage` | VERIFIED (formal) | proved, conditional | exchangeability assumed |
| Any in-graph selection (e.g. certified edges) keeps the guarantee | `graph_max_selection_safe` | VERIFIED (formal) | proved, conditional | graph rule must be fixed |
| On unseen QM9 formulas, graph coverage is ≈ nominal | T1/J: 0.923–0.967, CP ∋ 0.95, 4/4 levels | EMPIRICAL ONLY | SUPPORTED | expected by design; single split, 5 % split quantile about 0.91 |
| Per-edge calibration is not graph-safe | T1: 0.59–0.81 | EMPIRICAL ONLY | SUPPORTED (confirms E1) | — |
| Graph-level false certification is controlled | K: 0–2/181 graphs | PARTIALLY VERIFIED (theorem + data) | SUPPORTED | relative to G4(MP2) |
| Simultaneous bound stays well below 2B | M: median R 0.31–0.54 | EMPIRICAL ONLY | SUPPORTED | 13–18 % of edges have R ≥ 1 at GFN2-xTB / PBE/SZ |
| Useful new certifications survive | O: 14–23 % at 3 levels, ≤ 2 wrong | EMPIRICAL ONLY | SUPPORTED | 2.3 % at PBE/SZ |
| Graph-max is materially better than Bonferroni | N: 0.01–0.09 lower median R | EMPIRICAL ONLY | PARTIALLY; small effect at graph size ≤ 10 | — |
| Graph-max caused the recovery from E1's graph failure | BF also valid on the Stage-1 split | — | CONTRADICTED; the formula-unit calibration design did | — |
| Advantage is not a composition artifact | Q: P1/P2 0.35–0.63; vs atom-only 2B 0.18–0.42 | EMPIRICAL ONLY | SUPPORTED | correction form chosen after E0 |
| Generalizes across element classes | C: min 0.881–0.952 | EMPIRICAL ONLY | PARTIALLY | 28–60 graphs per class; CH not testable |
| Generalizes to aromatic chemistry from non-aromatic calibration | D: 0.667–1.000 | EMPIRICAL ONLY | PARTIALLY; fails at PBE/SZ | underpowered |
| Adaptive (energy-dependent) graph construction is safe | L: matched 0.950–0.983; mismatch down to 0.906 | EMPIRICAL ONLY | SUPPORTED only with protocol-matched recalibration | few certifications |
| Bounds are valid against exact energies | R: 1 kcal margin gives 0.85–0.94 | — | UNSUPPORTED (not established) | no isomer-level reference error data |
| Robust decisions with margin u = 1 | `certify_sound_with_reference_margin`; 2.2–16.6 % of edges | PARTIALLY VERIFIED | HYPOTHESIS-dependent | requires `|Δe| ≤ 1` |
| Transfer beyond QM9 (drug-like molecules) | none | — | HYPOTHESIS | untested |
| Statistical mechanism is novel | Y | — | CONTRADICTED | established construction |
| Application to differential molecular energies with formula-unit calibration and graph certification is new | Y | — | HYPOTHESIS (no exact match retrieved) | search not exhaustive |
| Quantum computing is essential | X | — | UNSUPPORTED | — |

## AA. KILL-SWITCH TABLE

| id | kill switch | test | outcome |
|---|---|---|---|
| K1 | graph coverage fails | J | **not triggered** (0.923–0.967) |
| K2 | formula-disjoint coverage fails | J (split B is formula-disjoint) | **not triggered** |
| K3 | family/scaffold generalization fails | P, T3 | **partially triggered**: aromatic PBE/SZ 0.667; CH 0.71–0.86 (post hoc); scaffold subset fine |
| K4 | adaptive selection breaks safety | L | **not triggered** for in-graph selection and matched adaptive graphs; **partially** for mismatched protocol (0.906) |
| K5 | simultaneous calibration destroys tightness | M | **not triggered** (median 0.31–0.54); tail R ≥ 1 for 13–18 % at two levels |
| K6 | new certifications disappear | O | **not triggered** at 3 levels; **triggered at PBE/SZ** (2.3 %) |
| K7 | false graph certification too high | K | **not triggered** (≤ 2/181) |
| K8 | composition explains the signal | Q | **not triggered** |
| K9 | reference uncertainty dominates | R | **partially triggered**: validity vs exact energies not established; decisions robust only under an assumption |
| K10 | exchangeability indefensible | E | **not triggered** within the QM9 formula population (design-based); **untested** beyond it |
| K11 | theorem does not match implementation | V | **not triggered** for split B; holdouts are outside the theorem, by design |
| K12 | severe shift invalidates the guarantee | H | **not triggered** for split B; deliberate shifts mostly tolerated |
| K13 | adversarial chemical cases | P | **partially triggered**: polyyne isomers, fingerprint-degenerate cages (rare) |
| K14 | effective sample size inadequate | S | **partially triggered**: adequate for 0.95 vs 0.90 only; subgroups underpowered |
| K15 | prior art contains the mechanism | Y | **triggered for the statistical mechanism**; not triggered for the application-level combination on the retrieved record |

## AB. THREE-LAYER DECISION

Pre-registered rule (`S1Rule.lean`, Python twin `results/s1_decision.json`):

* **LAYER 1 — STATISTICAL VALIDITY: PASS.** S1-A 4/4, S1-F 3/4, S1-P 4/4.
  * *Auditor's qualification:* validity on split B is design-guaranteed. The informative shift tests pass on a
    majority but are underpowered.
* **LAYER 2 — CERTIFICATION SAFETY: PASS.** S1-C 4/4, S1-G 4/4.
  * *Qualification:* safety is relative to G4(MP2). Adaptive safety needs protocol-matched recalibration.
* **LAYER 3 — SCIENTIFIC UTILITY: PASS.** S1-D 4/4, S1-E 3/4, S1-H 4/4, S1-I 4/4.
  * *Qualification:* utility is absent at PBE/SZ. Reference-robust decisions depend on an unverified reference
    assumption.

## AC. OVERALL STAGE-1 STATUS

**SURVIVES** (pre-registered mapping; `s1_status_observed`). The surviving claim, with every assumption stated:

> For molecules drawn like QM9 formulas (C/H/N/O/F, ≤ 9 heavy atoms), a graph-max split-conformal multiplier
> calibrated on formula-disjoint formula graphs gives Certification-Graph edges with the following properties:
> * relative to G4(MP2), all edges of a new formula graph (≤ 10 edges, built by the same fixed rule) hold
>   simultaneously with probability ≥ 0.95 marginally over the calibration draw;
> * at most 2 of 181 test graphs contained a wrong certificate;
> * the edges are 0.31–0.54 × 2B at the median;
> * they certify 14–23 % additional pairs at GFN2-xTB, PBE/DZP and B3LYP/TZP.
>
> The following are **not** established:
> * validity against exact energies;
> * validity for other chemistry;
> * validity for larger graphs without recalibration;
> * utility at PBE/SZ;
> * novelty of the statistical mechanism.

Chain in section 37:
* observed error structure → calibrated pairwise bounds: **holds** (E1);
* pairwise → simultaneous graph validity: **holds in-population** (Stage 1, by theorem + design);
* → safe certification: **holds relative to the reference**;
* → useful new decisions: **holds at 3/4 levels**.

The arrow "safe relative to the reference → safe relative to physical truth" is **not** justified by any
evidence here.

**Final scientific question (§35): YES — ESTABLISHED UNDER CLEARLY STATED ASSUMPTIONS.** The assumptions are
the ones in the boxed claim above. Without them, the answer would be PARTIALLY.

## AD. EXACTLY ONE NEXT ACTION

Enter the integrated final research stage. Pre-register it and run it once. It covers:
* the complete certification algorithm: graph-max edges per level, Stage-4 chain certificates within graphs,
  and a reference margin `u`;
* controlled baselines (2B, 2B_G, per-edge, Bonferroni) and ablations (no similarity scale, no correction, no
  max-calibration);
* computational utility (refinement calls saved at fixed decision safety);
* reproducibility, a final novelty audit and a final claim audit.

All of it is evaluated on a molecular dataset **not previously inspected in this project and outside QM9's
size range**, with a higher-level reference for a subset of isomer pairs, so that transfer and the
reference-margin assumption are tested rather than assumed.
