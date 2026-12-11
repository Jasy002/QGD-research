# 06 — Statistics audit

This audit flags problems and does not silently fix them. The only new computation is the exact enumeration of the
pre-registered sign-flip test (`scripts/exact_signflip_check.py`). It reads the committed certificate vectors and changes
no existing file.

## 1. Item-by-item audit

| Item | What was done | Matches the experimental unit? | Issue | Action in the paper |
|---|---|---|---|---|
| Unit of analysis | formula graph (181 TEST graphs); per-graph certificate-count differences | **Yes.** Pairs within a graph share molecules and are dependent; the graph is the exchangeable unit of the conformal guarantee | A naive pair-level McNemar (Q1 vs B0: p = 1.9 × 10⁻⁸) ignores the clustering | Never report pair-level tests |
| Paired vs unpaired | paired (same graphs, same edges for every model) | Yes | — | State "paired, graph-level" |
| Permutation test | two-sided sign-flip of the per-graph differences, 10⁴ permutations (recorded); 10⁶ (Stage 1); **exact enumeration** (this blueprint) | Yes, conditional on the fitted models and the calibration draw | Null hypothesis: per-graph differences are symmetric about 0 | Report the exact value; state the conditionality |
| Holm adjustment | over {B0, B3, B4, B5-MF, B5-WL} at the primary level | Yes (pre-specified family) | With 10⁴ permutations all four extreme comparisons tie at the floor, so Holm gives 5 × 9.999 × 10⁻⁵ = 0.0005 for each. With exact p-values B0 ranks fourth (multiplier 2) | Footnote the version difference (§2) |
| Exact p provenance | the brief cites ≈ 4.4 × 10⁻⁶ but no project file recorded it | — | Recomputed: raw 2.195 × 10⁻⁶, Holm 4.391 × 10⁻⁶. Matches the brief | Cite `BP/results/exact_signflip_check.json` |
| Bootstrap CI | graph-cluster percentile bootstrap (181 graphs) | Yes for TEST-graph sampling | Ignores training-draw, hyper-parameter and calibration variability; upper limit is Monte-Carlo dependent (92 vs 91) | Label it "conditional"; give the multi-draw results next to it |
| Independence assumptions | sign-flip assumes independent graphs given the models | Plausible (formula-disjoint, hash split) | Graphs share TRAIN-fitted models; this is inherent to the conditional design | State it |
| Multiple comparisons, frozen | Holm over 5 | Yes | The secondary levels used separate Holm families; exploratory analyses (T, n, grid, blocks, U0, re-splits) are unadjusted | Label exploratory analyses; no p-value from them in the abstract or conclusions |
| Multiple comparisons, Stage 2 | Wilcoxon over 20 draws; Holm over 8 contrasts per arm; separate families for low data (6) and strata (15) | Yes for the draw unit | The 20 draws **overlap** (8,000 of 34,610) and share **one** CAL/TEST split, so inference is conditional on the TRAIN pool and on that split. Within-draw calibration SD (53.4) ≥ across-draw SD (40.3) | Disclose as Stage 2 limitations 1 and 7 |
| Equivalence | TOST margin ±15 pre-specified in Stage 2 | Yes | Not met (CIs too wide; paired SD 65–76; about 72–99 draws needed) | Report as "inconclusive", not "equivalent" |
| Non-significance as evidence of absence | the abstract's "showing … not attributable" rested on p = 0.62 | — | **Flagged.** A superiority test cannot show equivalence | Rewrite (C07) |
| Coverage-matched comparison | certificate counts compared at different realised coverages (MF 0.928, Q1 0.961, B4 0.906) | Partially | Higher counts at lower coverage are not equal-coverage wins (ND24, U0, B4, and MF under PD) | Show coverage next to every count; validity gate in Stage 2 |
| Clopper–Pearson coverage | per-graph indicator over 181 graphs | Yes | The guarantee is marginal; a single realisation can fall below 0.95 (B4) | Report the CP intervals |
| Formula-group clustering | handled by the graph unit and formula-disjoint split | Yes | The TEST formulas were reused by earlier classical stages of the programme | Disclose |
| 0 vs 2 wrong | — | — | Exact binomial p = 0.5; no inferential weight | Never present as reliability evidence |
| Seven-draw Stage 1 statistic | mean ± SD over 7 | descriptive | Small n; frozen draw included | Descriptive only; the 20-draw analysis is the main robustness evidence |
| Re-split analysis (200) | frozen models, re-split CAL/TEST | descriptive | Models are fixed, so this captures calibration and test variability only | Descriptive |
| Selection on TEST | none in the primary or Stage 2 analyses; the λ-profile is diagnostic only | — | Selecting T = 2, U = 0 or the D2 grid for a headline would be test-set optimisation | Forbidden |

## 2. p-value provenance (Q1 vs B0)

| Version | Method | Raw p | Holm p | Status |
|---|---|---|---|---|
| Submitted abstract | sign-flip, 10⁴ Monte-Carlo permutations | ≤ 9.999 × 10⁻⁵ (floor) | **0.0005** (floor × 5) | historical; a bound, not an estimate |
| Stage 1 | sign-flip, 10⁶ Monte-Carlo permutations | ≤ 1.0 × 10⁻⁶ (floor) | ≤ 5.0 × 10⁻⁶ (floor × 5) | verified bound |
| Stage 1 | Wilcoxon signed-rank on per-graph differences | 3.3 × 10⁻⁶ | — | alternative test |
| This blueprint | sign-flip, **exact enumeration** (all 2¹⁸¹ sign patterns via convolution) | 2.20 × 10⁻⁶ | **4.39 × 10⁻⁶** | exact; recommended for the paper |

Recommended manuscript wording: *"p < 0.001 (two-sided graph-level sign-flip test, exact enumeration, Holm-adjusted
p = 4.4 × 10⁻⁶; the abstract's p = 0.0005 is the resolution limit of the 10,000-permutation version). All p-values and
intervals are conditional on the frozen training subsample and calibration split."*

## 3. Flags (questionable; not fixed here)

* **S-F1.** The headline CI and p-value describe one realisation of a highly variable pipeline. The frozen draw lies
  above the whole 20-draw MSE-arm distribution (maximum 315).
* **S-F2.** The Stage 2 multi-draw inference uses a single CAL/TEST split, and the calibration variance dominates.
* **S-F3.** Comparisons at unequal realised coverage.
* **S-F4.** Protocol timestamps are not verifiable (K9). This weakens the "pre-specified" labels but not the numbers.
* **S-F5.** The early-stopping split of B3 is not formula-grouped. This affects only B3's own fit and cannot leak TEST
  data.
