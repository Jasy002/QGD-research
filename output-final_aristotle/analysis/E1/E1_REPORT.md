# E1 — Calibrated certification-graph edge validation (adversarial audit)

Files: `E1_PROTOCOL.md` (pre-registration, git commit `69f3180`, made before any E1 statistic existed),
`E1_TABLES.md` (all tables, generated from `results/*.json` by `scripts/make_e1_tables.py`), `results/` (raw outputs,
`run_log.txt`, `e1_decision.json`), `scripts/` (whole pipeline). Lean: `RequestProject/E1Rule.lean`, `E1Data.lean`,
`E1Decision.lean` (the pre-registered rule applied to the recorded numbers) and `RequestProject/E1Theory.lean`
(the guarantees and counterexamples used below). "T*n*" refers to tables in `E1_TABLES.md`. Energies in kcal/mol.
Evidence levels E0–E8 follow the brief (E0 = formal proof … E8 = speculation).

---

## A. EXECUTIVE VERDICT

**REFORMULATE.** The pre-registered rule, kernel-checked in Lean (`e1_decision_observed`), gives REFORMULATE.
Validity, tightness, gain, pairwise safety and artifact resistance hold on a majority of levels. **Generalization
(E1-F) and graph-level validity (E1-H) fail.**

What survives, on held-out QM9 molecules:
* Pairs are an anchor and its most fingerprint-similar isomer, and the formula must already be present in calibration.
* A normalized split-conformal bound gives coverage 0.944–0.959 at three of four primary levels.
* It is 6–9× tighter than `2B` (median `d/2B` = 0.11–0.18).
* It certifies 20–41 % of pairs that `2B` cannot certify, with 0.2–1.2 % wrong certificates.

What fails:
* **Coverage at PBE/DZP:** 0.918, CI [0.905, 0.930].
* **Coverage on formulas absent from calibration:** 0.83–0.92.
* **Graph-wide safety:**
  * With per-edge α, 49–65 % of formula graphs contain a violated edge.
  * With Bonferroni, 7.5–14.5 % still do (above 5 %), and the gain shrinks to 1–9 %.
* **Coverage conditional on certification:** 5.7–17.8 % of certified edges are violated. This is not controlled at α.

The guarantee proved in Lean is marginal, per pair, and requires exchangeable calibration and test pairs. The
chemically meaningful split violates that requirement, as the undercoverage of random-pair controls at PBE/SZ shows
(0.888).

The Certification Graph as a complete framework is **NOT ESTABLISHED**. A narrower per-pair, within-population
claim survives.

## B. WHAT E0 ACTUALLY ESTABLISHED

* **E0 level (formal):** `e0_verdict_observed` shows that the pre-registered E0 rule, applied to the stored numbers,
  gives CONDITIONAL PASS. MultiXC-QM9 supports S1–S8; GMTKN55 fails via condition (c). E0 is untouched by E1.
* **E3/E4 (empirical):** for QM9 isomers, similarity predicts a smaller differential bias (R_iso 0.17–0.33).
  Plain q95 edges held on 93–96 % of test pairs.
* **Not established by E0:**
  * a guarantee;
  * any claim against the raw `2B` (`raw_ratio_artifact`, E0);
  * certification by a deployable quantity.

  The E0 decision-impact table decided certification with the **reference gap** `|E_i^ref − E_k^ref|`. That
  quantity is unavailable at deployment, so the table is leakage for decision purposes (section G). E1 certifies
  with the approximate gap `Δ̂`.

## C. E1 SCIENTIFIC TARGET

Can a pairwise bound `d_ij` be built from deployment-available information such that each of the following holds?
1. It has valid held-out coverage `P(s_ij ≤ d_ij) ≥ 1 − α`.
2. It stays safe when used for certification, including after selection and over a whole graph.
3. It is materially tighter than `2B`.
4. It yields additional correct certifications.

Scope follows the E0 narrowing: the same computational level, and same-formula (isomer) pairs as the primary edge type.

## D. EXACT DEFINITIONS

* `b_i = Ê_i − E_i^ref`.
  * QM9: approximate minus G4(MP2) electronic atomization energy, AE positive, E0 convention.
  * GMTKN55: published deviation.
* **Composition correction (pre-registered).**
  * `f(x_i) = Σ_t c_t n_t(i)`, where `n_t` counts C, H, N, O and F atoms, the four bond types and rings.
  * `c` is fitted by least squares on TRAIN molecules only.
  * The corrected estimate `Ê'_i = Ê_i − f(x_i)` needs structure only, so it is deployable.
  * The corrected error is `b'_i = b_i − f(x_i)`.
* **Pair quantities.** `s_ij = |b'_i − b'_j|`, `δ̂_ij = Ê'_i − Ê'_j`, `Δ̂_ij = |δ̂_ij|`, and the reference difference `δ_ij = E^ref_i − E^ref_j`.
* **Sign convention.** Certify `sign(δ) = sign(δ̂)` iff `Δ̂ > D`. The certificate is correct iff the signs agree and `δ ≠ 0`.
  * `certify_sound` (E0) proves soundness when `s ≤ D`.
  * `wrong_cert_violates_edge` (E1) proves that a wrong certificate forces `s > D`.
* **Independent baseline.** `B` is the conformal `(1 − α/2)` quantile of `|b'|` over CAL molecules, so `2B` has pair coverage ≥ 1 − α by a union bound. `R_ij = d_ij/(2B)`.
* **New certification:** `d_ij < Δ̂_ij ≤ 2B`.

## E. DATA AND SPLIT AUDIT

* **QM9 portions (T1).**
  * TRAIN has 25,256 molecules and CAL has 32,129. Both come from the E0 calibration half, split by E0 scaffold group with the E1 hash.
  * TEST is the E0 test half: 75,670 molecules.
* **Pairs.**
  * TEST: 9,600 P1, 9,997 P2 (random isomer) and 10,000 P3 (unrelated) pairs.
  * CAL: 5,644 P1 pairs.
  * G2 (formula-disjoint): 2,130 P1 pairs over 98 formulas.
  * U (molecules never in an E0 pair file): 2,241 P1 pairs.
* **GMTKN55.** TRAIN/CAL/TEST have 361/384/759 reactions and 2,069/2,129/8,598 same-subset pairs. There are 55 subset clusters.

Split outcomes (T6), for P1 pairs with method M2:

| split | what is separated | coverage (GFN2-xTB / PBE/SZ / PBE/DZP / B3LYP/TZP) |
|---|---|---|
| A random pair split (G3) | nothing (baseline) | 0.947 / 0.951 / 0.947 / 0.946 |
| B molecule-disjoint and C scaffold-group-disjoint (G1, primary) | molecules and generic scaffolds (acyclic molecules by formula) | 0.959 / 0.944 / 0.918 / 0.953 |
| D family-disjoint | **formula-disjoint (G2):** 0.915 / 0.876 / 0.832 / 0.888; **LOFO (element × ring class):** minimum 0.913 / 0.852 / 0.824 / 0.894 | — |
| E similarity-stratified | Tanimoto bins [0, .35) / [.35, .55) / [.55, 1] (T7) | low-similarity bin 0.902–0.928; high-similarity bin 0.884–0.963 |

LOFO is only partly family-disjoint: `σ̂` was trained on TRAIN including the held-out family, as pre-registered.
96 % of TEST P1 pairs have a formula that also occurs in TRAIN ∪ CAL (T12). G1 is therefore not a "new chemistry" test.

## F. DEPENDENCE / EXCHANGEABILITY AUDIT

* **Unit.** Pairs are built per anchor.
  * P1 and P2 pairs are confined to one formula, so formulas are disjoint clusters.
  * The largest molecule participation is 4 pairs. 4.8 % of TEST P1 molecules appear in ≥ 2 pairs (T1).
  * There are 308 TEST formula clusters; the median cluster has 7 pairs and the 95th percentile 170.
* **Effective sample size.**
  * The cluster-bootstrap design effect puts the effective n of TEST P1 coverage at 1,868–4,158 (not 9,600).
  * For G2 it is about 200. For GMTKN55 it is 65–180 across the 55 subsets.
* **Required by `conformal_coverage` / `split_conformal_edge_coverage`.** The joint law of the N = n + 1 scores must be
  invariant under all permutations: pair-level exchangeability of calibration and test pairs.
  * **This holds by construction only for G3** (random pair split). There coverage is 0.946–0.951, matching the
    theorem at all four levels.
  * **It does not hold for G1.** The calibration and test halves are different scaffold groups, with a different family mix:
    * CHNO|aromatic is 6.2 % of CAL anchors but 18.2 % of TEST anchors; family TV distance 0.167.
    * The same-scaffold flag has standardized mean difference −0.43.
    * The unrelated-pair control P3 undercovers at PBE/SZ (0.888 [0.877, 0.897]), MP2 (0.922) and CCSD(T) (0.916).
    * Such control pairs carry no similarity structure, so this undercoverage is a split/shift effect, not a
      similarity effect.
* **Ties.** Handled conservatively in theory and code (strict `<` in `Covered`, `≤` in the threshold).
* **Finite-sample rank.** `k = ⌈(n+1)(1−α)⌉`, the k-th smallest of n calibration scores. This is exactly the
  `split_conformal_edge_coverage` form with `N = n + 1`.
* **Conclusion.** Exchangeability is **not defensible** for the chemically meaningful splits. The finite-sample theorem
  does not apply to G1 or G2 (kill switch K8 partly triggered).

## G. LEAKAGE AUDIT

* **Automated assertions (E1-B): all pass.**
  * TRAIN, CAL and TEST groups are disjoint.
  * TEST equals the E0 test half.
  * Every fitted quantity comes from the E0 calibration half.
  * Pairs lie within one portion.
  * The `σ̂` features are structural only (section 5 of the protocol).
* **Excluded.** `Δ̂` is not a feature of `d`, and neither is E0's `scale_logratio` column, which uses reference values.
* **Allowed.** The composition model uses reference energies of TRAIN molecules: legitimate training.
* **Leakage found in earlier work.** The E0 decision-impact analysis used the reference gap. E1 replaces it.
* **Residual concern: prior inspection.** The TEST half had already been inspected by E0 for other statistics.
  * The U subset, whose molecules never appear in any E0 pair, gives the same coverage (0.921–0.959).
  * No E1 statistic had been computed on TEST before the single final run (section W).

## H. DISTRIBUTION-SHIFT AUDIT

Shift between CAL and TEST exists in the family mix (TV 0.167), aromatic share, similarity profile (Tanimoto SMD
+0.34) and formula coverage (T12). The heavy-atom mean does not shift (8.79 vs 8.80). Consequences:
* **PBE/DZP undercoverage (0.918)** concentrates in aromatic families (LOFO CHNO|aromatic 0.824, CHN|aromatic 0.881).
* **Formula-disjoint coverage** drops to 0.83–0.92. The absolute envelope `B` also degrades there: its molecule
  coverage in G2 is 0.73–0.94. So the composition-corrected error model itself shifts.

Weighted (covariate-shift) conformal [Tibshirani et al., arXiv 1904.06019; Barber et al., Ann. Stat. 2023] or
cluster/hierarchical conformal [Dunn, Wasserman & Ramdas, JASA 2022] would be the appropriate frameworks. **None was
applied, because none was pre-registered.** Choosing one now after seeing results is prohibited. Validity under shift
is **NOT ESTABLISHED**.

## I. CALIBRATION METHODS

| method | formula | score | calibration | guarantee claimed |
|---|---|---|---|---|
| M0 independent | `2B`, `B` = ⌈(n+1)(1−α/2)⌉-th smallest `|b'|` over CAL molecules | `|b'_i|` | CAL molecules | pair coverage ≥ 1−α under molecule exchangeability (union bound) |
| M1 plain percentile | `d` = linear-interpolated 0.95 quantile of CAL `s` | `s` | CAL pairs of the same type | none (empirical) |
| M2 normalized split-conformal (proposed) | `d_ij = σ̂(x_ij)·q̂`; `σ̂ = exp(θᵀφ)`, θ by OLS of `log(s+0.1)` on TRAIN pairs; `q̂` = ⌈(n+1)(1−α)⌉-th smallest `r = s/σ̂` on CAL | `r = s/σ̂(x)` | CAL pairs of the same type | **marginal** `P(s ≤ d) ≥ 1−α` if CAL and TEST pairs are exchangeable (`split_conformal_edge_coverage`, `normalized_edge_iff`) |
| M3 Mondrian (secondary) | M2 with `q̂` per Tanimoto bin | same | per bin | bin-marginal, same assumption |

α = 0.05. M2 is **not** conditional conformal; no conditional validity is claimed.

## J. HELD-OUT COVERAGE

P1 pairs, M2 method (T2). Nominal coverage 0.95; n = 9,600 TEST pairs (effective n 1,868–4,158) in 308 formula clusters.

| level | Ĉ | cluster 95 % CI | Clopper–Pearson (iid) |
|---|---|---|---|
| GFN2-xTB | 0.959 | [0.953, 0.965] | [0.955, 0.963] |
| PBE/SZ | 0.944 | [0.933, 0.953] | [0.939, 0.948] |
| PBE/DZP | **0.918** | **[0.905, 0.930]** | [0.912, 0.923] |
| B3LYP/TZP | 0.953 | [0.946, 0.960] | [0.949, 0.957] |
| MP2 (secondary) | 0.952 | [0.944, 0.959] | [0.948, 0.957] |
| CCSD(T) (secondary) | 0.965 | [0.960, 0.970] | [0.961, 0.969] |

E1-A holds on 3 of 4 levels (`e1_validity_levels`). The PBE/DZP failure is statistically clear: the whole CI lies
below 0.95. M1 (plain q95) covers 0.911 at PBE/DZP and 0.929 at B3LYP/TZP. Both are below nominal, which shows
why an uncorrected percentile is not a guarantee.

## K. COVERAGE UNCERTAINTY

* **Clopper–Pearson** assumes iid pairs and understates the width by a factor of about 1.5–2.3 (square root of the design effect). The cluster-bootstrap CI is the one to use.
* **Cluster-bootstrap lower bounds:** 0.953 / 0.933 / 0.905 / 0.946.
  * At PBE/SZ the lower bound (0.933) is below 0.95. The "≥ 0.95" guarantee is therefore empirically established
    only at GFN2-xTB and B3LYP/TZP. At PBE/SZ it is merely not rejected.
* **GMTKN55 cluster CIs** are wide, e.g. [0.894, 0.980] for PBE-D3(BJ), with effective n ≈ 65–180. That coverage is
  **underpowered** evidence (section M, power).

## L. EDGE TIGHTNESS

P1 pairs, M2 method (T5). Fractions are descriptive.

| level | median `R` | mean | q75 | q95 | frac `R` < 0.5 |
|---|---|---|---|---|---|
| GFN2-xTB | 0.134 | 0.237 | 0.224 | 0.524 | 0.927 |
| PBE/SZ | 0.113 | 0.287 | 0.385 | 0.600 | 0.937 |
| PBE/DZP | 0.175 | 0.259 | 0.320 | 0.535 | 0.947 |
| B3LYP/TZP | 0.150 | 0.272 | 0.379 | 0.496 | 0.954 |

* **Same method, other pair types (T3).**
  * Random-isomer P2 pairs: median `R` = 0.49–0.60.
  * Unrelated P3 pairs: 0.56–0.64.
  * The unrelated controls do **not** receive unjustifiably small bounds (section 27 of the brief).
* **Similarity bins (T7):** the median `R` is smallest in the middle-similarity bin, not monotone in Tanimoto.
* **Families:** median `R` ranges from 0.10 (aromatic) to 0.36 (ring).

## M. TIGHTNESS–COVERAGE TRADEOFF

α grid 0.01 / 0.02 / 0.05 / 0.10 / 0.20, P1 pairs, M2 method (T10). This analysis is descriptive, and the primary
α = 0.05 was fixed in advance.

* **Coverage** tracks 1 − α closely at GFN2-xTB, PBE/SZ and B3LYP/TZP. At PBE/DZP it runs 0.5–4.6 points below nominal
  at every α (e.g. 0.854 at α = 0.10).
* **Median `R`** varies only weakly with α (0.22 → 0.15 at PBE/DZP). The tightness comes mostly from `σ̂`, not from the quantile.
* **New certifications** stay at 34–43 % across α for the two DFT levels. PBE/SZ is the α-sensitive level: 5.8 % at α = 0.01, 27 % at α = 0.10.
* **FCR** stays ≤ 0.028 even at α = 0.20.
* **Pareto view:** safety is cheap and tightness saturates. The binding constraint is coverage under shift, not the
  choice of α.
* **Power** at the TEST effective n (T11): power ≥ 0.975 to reject coverage 0.95 in favour of 0.93, and ≈ 1 for
  0.90 or 0.85. QM9 E1 is **not underpowered**. GMTKN55 and G2 (effective n ≈ 100–200) are weakly powered.

## N. CERTIFICATION GAIN

P1 pairs, M2 method (T2). Counts are TEST pairs with `d < Δ̂ ≤ 2B`, using the approximate gap only.

| level | `2B` certifies | edge certifies | new (count) | share of TEST P1 |
|---|---|---|---|---|
| GFN2-xTB | 3.0 % | 38.3 % | 3,409 | 35.5 % |
| PBE/SZ | 0.5 % | 20.8 % | 1,950 | 20.3 % |
| PBE/DZP | 30.4 % | 71.6 % | 3,971 | 41.4 % |
| B3LYP/TZP | 30.1 % | 71.2 % | 3,950 | 41.1 % |

M1 gives 14.8–35.6 %.

* **Random-isomer pairs (P2):** 11–25 % new.
* **Unrelated pairs (P3):** 0.8–6 % new.
* **Formula-disjoint split (G2):** 21–52 % new, but coverage there is invalid (section E).

The gain lies almost entirely in close-isomer comparisons.

## O. WRONG-CERTIFICATION AUDIT

P1 pairs, M2 method (T2, T8).

| level | certified | wrong | FCR | cluster upper | wrong among new |
|---|---|---|---|---|---|
| GFN2-xTB | 3,679 | 22 | 0.006 | 0.009 | 0.006 |
| PBE/SZ | 1,997 | 24 | 0.012 | 0.018 | 0.012 |
| PBE/DZP | 6,876 | 11 | 0.0016 | 0.003 | 0.003 |
| B3LYP/TZP | 6,835 | 12 | 0.0018 | 0.003 | 0.003 |

`2B` has zero wrong certificates at all levels. Random-isomer pairs at PBE/SZ reach FCR 0.043 (cluster upper 0.059).

**Why the FCR is small even where coverage fails.** A wrong certificate needs `s > Δ̂ > d`, not only `s > d`.
`wrong_cert_prob_le` proves that the unconditional wrong-certificate probability is at most the miscoverage.
Observed values are 0.001–0.003 per pair, far below it. This favourable margin is an empirical property of the
chemistry: gaps are usually much larger than errors. **It is not guaranteed.** `selection_breaks_coverage` shows it
can fail completely.

## P. ADAPTIVE EDGE-SELECTION AUDIT

Pipeline: calibration (CAL) → edge construction (`σ̂` from structure only) → selection (certify iff `Δ̂ > d`) →
decision.

Selection is by the approximate gap, which correlates with the error. Conditional on being certified, the edge is
violated in 6.8 % / 17.8 % / 10.7 % / 5.7 % of pairs, against 2.1–2.4 % for uncertified pairs (T8). The marginal
guarantee therefore does **not** transfer to the selected set.

What is proved (E1Theory):
* `wrong_cert_prob_le`: `P(wrong) ≤ P(miscover) ≤ α`, unconditional.
* `conditional_fcr_le`: `P(wrong | certified) ≤ α / P(certified)`. At PBE/SZ, `P(certified)` = 0.21, so this bound
  is 0.24 — useless.
* `selection_breaks_coverage`: marginal coverage `(N−1)/N` is compatible with 100 % wrong certificates among the
  certified pairs.

A selection-conditional (FCR) guarantee would need a selective method, e.g. BY-type FCR adjustment [Benjamini &
Yekutieli, JASA 2005] or selective conformal inference (arXiv 2301.00584). **Not established** (K9 triggered for
coverage; not for FCR, empirically).

## Q. GRAPH-WIDE VALIDITY

* **What `all_edges_hold_prob` (E0) is.** It is a **union bound**, with no independence assumption: `P(some edge
  fails) ≤ M·α`.
* **Bonferroni corollary.** `bonferroni_graph` (E1) gives graph-wide failure ≤ α when each edge is calibrated at
  α/M. Its validity rests on the per-edge guarantee, i.e. on exchangeability.
* **Empirical test.** The graphs are the 255 TEST formula graphs of P1 edges, with a median of 10 edges (T9).

| level | per-edge α: graphs with a violated edge | per-edge: graphs with a wrong certificate | Bonferroni: graphs with a violated edge [CI] | Bonferroni new |
|---|---|---|---|---|
| GFN2-xTB | 0.486 | 0.075 | 0.075 [0.043, 0.110] | 8.7 % |
| PBE/SZ | 0.596 | 0.071 | 0.145 [0.106, 0.192] | 1.2 % |
| PBE/DZP | 0.651 | 0.039 | 0.122 [0.082, 0.161] | 7.1 % |
| B3LYP/TZP | 0.541 | 0.043 | 0.106 [0.071, 0.149] | 6.3 % |

* Bonferroni exceeds the nominal 5 % at every level. This is the per-edge undercoverage compounded over each graph.
* Bonferroni removes 75–94 % of the new certifications.
* With Bonferroni, wrong certificates occur in 0–1.2 % of graphs.

E1-H fails at **every** level (`e1_graph_fails_every_level`, K10).

## R. CYCLE / TRANSITIVITY AUDIT

* **Direct gap certificates.** `gap_certified_acyclic` proves that the relation "certify `i` above `j` iff
  `y_i − y_j > d_ij`, with `d ≥ 0`" never contains a directed cycle, **whether or not the edges are valid**. The
  reason is that it is contained in the strict order of the approximate energies. Empirically, 0 of 255 graphs had
  a cycle, under both per-edge and Bonferroni calibration.
* **Contradiction with the truth** is possible when edges fail: 4–7.5 % of graphs contain a certified order that
  contradicts the reference.
* **Valid edges.** `valid_edges_chain_sound` shows that if every edge used holds, every certified chain agrees with
  the true order.
* **Stage-4 path certificates** (`certified_iff_negative_chain`) compose several edges. Their probabilistic
  validity therefore requires all edges on the chain to hold, which is again a union bound.
* **Stage-4 alarm.** When edges are violated, `data_refute_model` gives an alarm only if a negative cycle appears. A
  violated edge that stays consistent with the data misleads silently (`violated_edge_misleads`, E0). The
  probability of each case is not quantified.

## S. COMPOSITION-ARTIFACT AUDIT

T4 compares raw and corrected quantities.
* **Raw** biases give `B` = 132–681 and median `R` = 0.003–0.007. This is the E0 artifact (`raw_ratio_artifact`),
  because atom-count terms cancel exactly between isomers (`isomer_diff_eq`, `linear_correction_isomer_invariant`).
* **After the pre-registered bond-additive correction**, `B` = 5.0–29.7 and median `R` = 0.11–0.18 (K5 not triggered).
* **Similarity beyond composition matching (E1-G):** median `d`(P1) / median `d`(P2), where both are same-formula
  and calibrated identically, is 0.23–0.29.

Caveats:
* **Form chosen after E0.** The correction form was chosen after E0 saw composition-linear biases. It was fixed before
  E1, but it is not independent of the data.
* **Part of the gain is baseline slack.** About 40 % of the reduction relative to `2B` is not due to similarity at
  all. The pairwise calibration of unrelated pairs (P3) already reaches `R` ≈ 0.6, because the worst-case bound
  `|b_i − b_j| ≤ 2B` is loose for any pair.

## T. ADVERSARIAL CHEMICAL TEST

Selection: TEST P1 pairs with Tanimoto ≥ 0.55 and `d` below the median `d`, about 520 per level (T13). Violation
rates: 4.6 % (GFN2-xTB), 2.5 % (PBE/SZ), **7.7 % (PBE/DZP)**, 0.8 % (B3LYP/TZP). Recurrent chemically plausible
failure classes, found by search and not constructed:

1. **Fingerprint-degenerate isomers.** Morgan Tanimoto = 1.0, but the ring topology differs (bridged/fused
   polycyclic ketones, epoxides, amines). The fingerprint collision makes `σ̂` small while `s` reaches 3.0–4.2
   (s/d up to 2.4 at PBE/DZP).
2. **Tautomer-like and positional isomers of heteroaromatics.** For example a seven-membered imino/hydroxy
   heteroaromatic positional-isomer pair (SMILES in T13): s/d = 3.3 at PBE/DZP, 2.0 at PBE/SZ and B3LYP/TZP.
3. **Strained oxa-polycycle positional isomers** at GFN2-xTB: s ≈ 8.4 vs d ≈ 4.2.
4. **F/methyl position swaps** on heteroaromatic rings: s/d 1.7–1.9.

These failures are real but not systematic (K14 not triggered). **No universal safety is implied.**

## U. REFERENCE-LEVEL UNCERTAINTY

G4(MP2) is a class-B composite; the E0 report states about 1 kcal/mol typical error for AE (E7 assertion). The
target `s = |b_i − b_j|` is the differential error **relative to G4(MP2)**, not to exact energies.

If the G4(MP2) differential error is `u`, the true differential error lies within `s ± u`. Only a bound `d − u`
certifies against it.
* **Coverage with a 1 kcal/mol margin** (T11): 0.925 (GFN2-xTB), 0.925 (PBE/SZ), **0.675 (PBE/DZP), 0.697 (B3LYP/TZP)**.
  At DFT levels the median `d` is 1.5–1.75 kcal/mol, the size of the reference uncertainty. The DFT-level edges are
  **not resolvable against the reference** (K11 partly triggered).
* **Certificates:** only 0.7–2.4 % of new certificates concern pairs with `|δ_ref| < 1`, so the certified orders
  themselves are mostly well above the reference resolution.

Numerical and convergence equivalence of the reference calculations is inherited from QM9-G4(MP2) and was not audited.

## V. BASELINE FAIRNESS

Both `2B` and `d` share:
* the same corrected energies;
* the same level and reference;
* the same CAL data;
* the same target 1 − α.

`2B` uses the per-molecule level α/2, which the union bound requires. It is conservative: pair coverage is 0.999–1.000.
* **Why it is not an artificially weak baseline.** It is the tightest bound obtainable from absolute bounds alone
  (`indep_diff_sharp`).
* **Why it is still a loose comparator.** Directly calibrating differences of *unrelated* pairs (P3) already gives
  `R` ≈ 0.56–0.64.
* **The fair similarity comparison** is therefore P1 against P2/P3 under the same method: `d` is 3.5–4.3× smaller
  for P1 than for P2. The ratio against `2B` overstates the similarity contribution.

## W. STATISTICAL STOPPING AUDIT

Timeline (git and `results/run_log.txt`):
1. Protocol committed (`69f3180`, 06:57:30 UTC).
2. Pipeline developed in `--dev` mode. Dev mode drops the E0 test half before anything else and uses a pseudo-test carved from CAL.
3. A single final run of each script (07:06:15 / 07:06:21).
4. One identical rerun for the pre-registered reproducibility check (07:07:03 / 07:07:09), with byte-identical JSON hashes.

After the final run:
* No model variant, α, seed, threshold or feature was changed.
* Two final evaluations were made in total; both are logged.

Deviations:
1. **Split hash.** The group hash was changed from CRC32 to SHA-256 before the final run, because dev mode showed
   CRC32 gave a badly unbalanced second split. The protocol said only "hash".
2. **Extra descriptive variant.** An extra variant M1c (rank-corrected constant) is reported descriptively.
3. **G3 uses TEST pairs in calibration by design.** It is a baseline only.
4. **Rounding.** JSON numbers are rounded to 10 significant digits. The Lean data equal the JSON values.
5. **Prior inspection.** The TEST half had been inspected by E0 (section G).

## X. FORMAL VERIFICATION AUDIT

All listed theorems build without `sorry` and use only `propext`, `Classical.choice` and `Quot.sound`.

| theorem | what is proved | what is not | assumptions met in E1? |
|---|---|---|---|
| `conformal_coverage` (E0) | exchangeable score vector ⇒ `P(covered at rank k) ≥ k/N` | conditional coverage; coverage under shift or dependence without exchangeability | only in G3; **not in G1/G2** |
| `card_covered_ge` (E0) | deterministic: ≥ k of N indices covered | — | yes (pure combinatorics) |
| `covered_le_threshold` (E0) | covered ⇒ score ≤ any threshold exceeded by ≥ k scores | — | yes |
| `split_conformal_edge_coverage` (E1) | implementation form: `P(v_test ≤ D(v)) ≥ k/N` for the k-th calibration order statistic | as above | same as `conformal_coverage` |
| `coverage_fails_without_exchangeability` (E1) | exchangeability is load-bearing: coverage can be 0 | — | explains the G1/G2 failures |
| `all_edges_hold_prob` (E0) | union bound `≤ M·α` (no independence) | simultaneous coverage without adjustment | per-edge α unmet (G1 PBE/DZP) |
| `bonferroni_graph` (E1) | per-edge α/M ⇒ graph failure ≤ α | holds only if per-edge guarantees hold | empirically violated (7.5–14.5 %) |
| `certify_sound` (E0) | `s ≤ D` ∧ gap > D ⇒ correct order | probabilistic safety | yes, deterministically |
| `indep_cannot_certify` (E0) | absolute bounds cannot certify a gap ≤ 2B | — | yes |
| `edge_certifies_beyond_indep` (E0) | `d < gap ≤ 2B`: edge certifies, 2B cannot | that `d` holds | conditional on coverage |
| `violated_edge_misleads` (E0) | violated edges can certify the wrong order | frequency | observed: 11–24 wrong per level |
| `wrong_cert_violates_edge`, `wrong_cert_prob_le`, `conditional_fcr_le` (E1) | wrong ⇒ violation; `P(wrong) ≤ P(miscover)`; conditional bound `α/P(cert)` | selection-conditional control | yes |
| `selection_breaks_coverage` (E1) | marginal ⇏ selection-conditional | — | observed: 5.7–17.8 % |
| `gap_certified_acyclic`, `valid_edges_chain_sound` (E1) | no certified cycles; valid edges ⇒ sound chains | — | yes (0 cycles observed) |
| `e1_decision_observed` (E1) | pre-registered rule on recorded numbers = REFORMULATE | the statistics themselves | — |

## Y. IMPLEMENTATION–THEORY MATRIX

| formal object | implementation object | correspondence | empirical check |
|---|---|---|---|
| score vector `v : Fin N → ℝ`, `N = n+1` | CAL scores `r = s/σ̂` plus one TEST score | exact | — |
| `k`, threshold `D` with ≥ k calibration scores ≤ D | `conf_rank = ⌈(n+1)(1−α)⌉`, `k`-th smallest (`e1_common.conf_quantile`) | exact | G3 coverage 0.946–0.951 |
| `normalized_edge_iff` | `d = σ̂·q̂` with `σ̂ = exp(·) > 0` | exact | — |
| exchangeability hypothesis `hexch` | CAL/TEST = different scaffold groups; pairs clustered by formula | **NOT SATISFIED** | P3 control undercoverage; G2 0.83–0.92 |
| union bound / Bonferroni | per-formula-graph α/M_g recalibration | exact | 7.5–14.5 % > 5 % |
| M1 plain percentile | `np.quantile(s_cal, 0.95)` | no theorem (not rank-corrected) | labelled empirical |

**Verdict.** There is no mismatch between code and theorem statement (K12 not triggered). The theorem's hypothesis
is unmet for the primary split, so the formal guarantee does not cover the reported G1/G2 numbers.

## Z. REPRODUCIBILITY AUDIT

Recorded in `results/*.json`:
* **Data:** SHA-256 hashes of the input data files.
* **Software:** Python 3.11.14, numpy 2.4.6, pandas 3.0.6, RDKit 2026.03.6. Scipy 1.17.1 was used for the CIs.
* **Randomness and splits:** seed 20260928; the split rule is a SHA-256 group hash.
* **Settings:** exact feature lists, α, the rank definition and the correction definition.

Two final runs gave identical output hashes (E1-I holds).

Per-pair TEST records (pair IDs, `s`, `d`, `Δ̂`, `δ`) are regenerated as `results/e1_qm9_final_pairs.csv.gz`. They are
not committed, because `*.gz` is git-ignored.

**Not reproducible from a clean environment without the E0 raw downloads:** MultiXC and QM9-G4(MP2) (see E0
`prep_qm9.py`). The stored `qm9_molecules.csv` is the regeneration entry point.

To rerun: `cd analysis/E1; PYTHONPATH=scripts python3 scripts/e1_qm9.py --final; … e1_gmtkn55.py --final;
python3 scripts/e1_decide.py; python3 scripts/export_lean_e1.py; python3 scripts/make_e1_tables.py`.

## AA. LITERATURE FALSIFICATION

The search covered 18 queries on arXiv and Crossref (`literature/e1_search.py`, `e1_titles.txt`), plus Crossref
title verification (`e1_verify.py`). Only titles and abstracts were read, and only records actually retrieved are cited.

| prior work (retrieved) | mechanism | overlap with E1 edge |
|---|---|---|
| Norinder, Carlsson, Boyer, Eklund, JCIM 2014 (conformal prediction in predictive modelling); CoDrug (NeurIPS 2023, conformal drug property under covariate shift); arXiv 2608.17678 (conformal molecular properties under label shift) | conformal intervals for molecular properties | **SUBSTANTIAL** (same statistical machinery, per-molecule target) |
| split/normalized conformal; Barber, Candès, Ramdas, Tibshirani, Ann. Stat. 2023 (beyond exchangeability); Tibshirani et al., arXiv 1904.06019 (covariate shift) | calibration mechanism and its shift extensions | **EXACT** for the calibration step: the E1 edge is standard normalized split-conformal applied to a pairwise target |
| Dunn, Wasserman, Ramdas, JASA 2022 (two-layer hierarchical models) | cluster-exchangeable conformal | **PARTIAL** (the tool that fits the formula-cluster dependence) |
| Benjamini & Yekutieli, JASA 2005 (FCR); arXiv 2301.00584 (selective conformal, FCR); "Confidence on the focal", JRSSB 2025 | selection-conditional coverage | **SUBSTANTIAL** for the selection problem of section P |
| arXiv 2606.15217 (conformal candidate certification, offline MBO) | per-candidate one-sided conformal certificates | **PARTIAL** (certification, but not pairwise differential) |
| Pernot & Savin, arXiv 2003.00987 (ranking probability matrix) | probabilistic ranking of methods | **CONCEPTUAL** |
| Hehre, Ditchfield, Radom, Pople, JACS 1970 (bond separation / isodesmic); connectivity-based hierarchy error cancellation (JPCA, doi 10.1021/acs.jpca.7b12202); arXiv 2504.14961 | systematic error cancellation between related species | **CONCEPTUAL** (the physics of cancellation is long established) |

No retrieved record combines all of the following:
* a calibrated **pairwise differential-error** bound of an approximate level against a reference;
* use of that bound to certify pairwise orders;
* a graph of such edges.

Each ingredient has EXACT or SUBSTANTIAL precedent. Novelty can lie only in the combination and application, not in
the statistical mechanism. K15 is not triggered, but the search was limited (no full texts, Scholar or Scopus).

## AB. CLAIM REGISTER

| claim | mathematical basis | Lean evidence | empirical evidence | level | status |
|---|---|---|---|---|---|
| Pre-registered E1 rule gives REFORMULATE | rule §8–9 | `e1_decision_observed`, `e1_criteria` | results JSON | E0 (on recorded numbers) | VERIFIED |
| Split-conformal pairwise edge has marginal coverage ≥ 1−α under exchangeability | rank argument | `split_conformal_edge_coverage`, `conformal_coverage` | G3 0.946–0.951 | E0 + E3 | VERIFIED (conditional on exchangeability) |
| Held-out coverage on molecule/scaffold-disjoint QM9 isomer pairs | — | — | 3/4 levels ≈ nominal; PBE/DZP 0.918 | E3 | PARTIALLY VERIFIED |
| Coverage under formula/family shift | — | `coverage_fails_without_exchangeability` (why it can fail) | G2 0.83–0.92, LOFO min 0.82 | E3 | CONTRADICTED |
| Edges much tighter than `2B` for isomer NN pairs | — | `indep_diff_sharp` (baseline is sharp) | median R 0.11–0.18 | E3 | EMPIRICAL ONLY |
| Tightness due to similarity beyond composition | isomer invariance | `isomer_diff_eq` | P1/P2 = 0.23–0.29 | E3 | EMPIRICAL ONLY |
| Additional correct certifications | — | `edge_certifies_beyond_indep` | 20–41 % new, FCR ≤ 0.012 | E3 | EMPIRICAL ONLY |
| Unconditional wrong-certificate rate ≤ α | wrong ⇒ violation | `wrong_cert_prob_le` | 0.001–0.003 | E0 + E3 | VERIFIED (under per-edge validity) |
| Coverage given certification controlled | — | `selection_breaks_coverage` (counterexample) | 5.7–17.8 % | E0 + E3 | CONTRADICTED |
| Graph-wide validity with per-edge or Bonferroni calibration | union bound | `all_edges_hold_prob`, `bonferroni_graph` | 49–65 % / 7.5–14.5 % violated graphs | E3 | CONTRADICTED (empirically) |
| No contradictory certified cycles | order embedding | `gap_certified_acyclic` | 0/255 | E0 + E3 | VERIFIED |
| Effect generalizes to GMTKN55 | — | `e1_gmtkn55_secondary` | passes thresholds; n_eff 65–180; tightness largely scale-driven (P3 R 0.27–0.41); LOSO min 0.33 | E3 (weak) | PARTIALLY VERIFIED |
| DFT-level edges resolvable against reference | — | — | 1 kcal margin coverage 0.68–0.70 | E3 | UNSUPPORTED |
| Quantum-algorithm error has the same structure | — | — | none | E8 | HYPOTHESIS |
| Quantum advantage | — | — | — | — | UNSUPPORTED (not claimed) |

## AC. KILL-SWITCH TABLE

| # | kill switch | status | evidence |
|---|---|---|---|
| K1 | held-out coverage fails | **PARTLY** (1 of 4 levels) | PBE/DZP 0.918 [0.905, 0.930] |
| K2 | works only under random split | **TRIGGERED (partly)** | G3 ≈ 0.95 at all levels; G1 fails at PBE/DZP; G2 fails at 3/4 |
| K3 | fails under family/scaffold separation | **TRIGGERED** | G2 0.83–0.92; LOFO CHNO\|aromatic 0.82–0.85 |
| K4 | unacceptable false certifications | not triggered | FCR ≤ 0.012 (P1) |
| K5 | tightness disappears after correction | not triggered | median R 0.11–0.18 corrected |
| K6 | `d ≈ 2B` for most pairs | not triggered | frac R < 0.5 ≥ 0.93 |
| K7 | no meaningful new certifications | not triggered pairwise; **nearly triggered at graph level** | Bonferroni new 1.2 % at PBE/SZ |
| K8 | exchangeability indefensible | **TRIGGERED** | CAL/TEST shift; P3 control undercoverage |
| K9 | adaptive selection invalidates coverage | **TRIGGERED** (coverage); not for FCR | 5.7–17.8 % miscoverage among certified |
| K10 | graph-wide validity not established | **TRIGGERED** | Bonferroni 7.5–14.5 % > 5 % |
| K11 | reference uncertainty invalidates the error definition | **PARTLY** (DFT levels) | margin-1 coverage 0.68–0.70 |
| K12 | implementation ≠ theorem | not triggered (hypothesis unmet, statement matches) | section Y |
| K13 | dataset-specific | not triggered formally | GMTKN55 passes secondary thresholds, weakly powered |
| K14 | systematic adversarial failures | not triggered | 0.8–7.7 % violations in high-similarity/small-d set |
| K15 | substantially equivalent prior work | not triggered (mechanism EXACT, combination not found) | section AA |

## AD. THREE-LAYER VALIDITY DECISION

1. **Statistical validity: CONDITIONAL.**
   * Marginal per-pair coverage holds within the calibration chemical population at 3 of 4 levels.
   * It fails at PBE/DZP and under formula/family shift.
   * The theorem applies only under exchangeability, which the chemical split violates.
2. **Certification safety: CONDITIONAL.**
   * Per-pair false-certification rates are low (≤ 1.2 %), and `P(wrong) ≤ α` is proved.
   * Selection-conditional coverage is not controlled.
   * Graph-wide safety **fails** even with Bonferroni.
3. **Scientific utility: CONDITIONAL.**
   * Large per-pair gain: 20–41 % new certifications.
   * Under a graph-valid (Bonferroni) calibration it shrinks to 1–9 %, and the guarantee still fails.

## AE. FINAL E1 DECISION

**REFORMULATE**

The narrower claim that survives:

> At a fixed approximate level (GFN2-xTB, PBE/SZ, B3LYP/TZP; not PBE/DZP), for closed-shell CHONF molecules with
> ≤ 9 heavy atoms (QM9), for pairs of an anchor and its most Morgan-similar **isomer** whose formula occurs in the
> calibration population, a normalized split-conformal pairwise bound on the composition-corrected differential
> error relative to G4(MP2) has about nominal **marginal, per-pair** held-out coverage. It is 6–9× tighter than
> `2B`, and it certifies 20–41 % of pairs that absolute bounds cannot certify, with ≤ 1.2 % wrong certificates.
> It is **not** a graph-wide, selection-conditional, or shift-robust guarantee.

## AF. EXACTLY ONE NEXT ACTION

Pre-register and run a **formula-cluster simultaneous calibration**:
* treat each formula graph as the exchangeable unit;
* calibrate the conformal quantile of the per-graph maximum normalized edge score;
* evaluate held out on the formula-disjoint split.

This single test decides whether graph-wide validity (E1-H) and generalization (E1-F), the two failed essential
criteria, can be recovered at a useful tightness.

---

## CENTRAL FINAL QUESTION

> Does the current evidence establish a practically useful, statistically valid, held-out pairwise error bound `d_ij`
> that is reliably tighter than `2B`, remains safe under the actual certification procedure, generalizes beyond the
> calibration chemical population, and produces additional correct certification decisions?

### PARTIALLY — ONLY A NARROWER CLAIM IS ESTABLISHED

Tighter than `2B` and more correct certifications: yes, per pair, within population. Statistically valid: marginally,
at 3 of 4 levels, conditional on an exchangeability assumption that the data contradict under shift. Safe under the
actual graph procedure: no. Generalizes beyond the calibration chemical population: no.

No quantum advantage, necessity or superiority follows from any E1 result. E1 used only classical approximate levels.
