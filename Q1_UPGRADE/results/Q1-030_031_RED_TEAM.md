# Q1-030 / Q1-031 - Red-team review and statistical line-by-line

**Date:** 2026-12-11
**Reviewer role:** hostile Q1 referee (Quantum Machine Intelligence as the primary venue).
**Material:** the full canonical manuscript `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (sections 1-13,
tables 1-7 incl. 4b/5c/6c/6d, figures 1-5, supplementary outline), cross-checked against the stored result files
and the Q1_UPGRADE recomputations.

## Verdict

**No rejection-level scientific error found.** The paper is unusually honest about its own weaknesses, and
every headline number I checked matches its stored evidence. The reject risk comes from **novelty framing** and
**venue compliance**, not from incorrect claims.

| Severity | Count |
|---|---|
| R - rejection-level risk | 4 |
| M - major, must fix before submission | 9 |
| m - minor | 5 |

---

## R - rejection-level risks

| ID | Issue | Where | Evidence | Proposed fix |
|---|---|---|---|---|
| R-1 | **Thin novelty.** The contribution is an evaluation template + a negative result; the paper itself says the components are known (§2 Positioning). Matched-control criticism of QML already exists (Huang 2021, Bowles 2024). | §1-2 | "QGD-Δ combines known components... contribution limited to the evaluation design" | Sharpen the generalizable lesson: decision-level endpoint + unchanged certification layer + matched controls, with the concrete outcome. Consider a benchmark/methods venue where negative results are valued. |
| R-2 | **Headline is conditional on one draw and one split.** The frozen draw (352) lies above the whole Stage-2 range (173-315). The +65 is the most favourable draw. | Abstract, §4.1, §5, L12 | Stage-2 MSE-CV 257.5 ± 40.3, 5/20 above B0; Q1-011 joint approximation: ~50% of replicates ≤ 0 | Report the joint draw×split sensitivity in the manuscript (currently only in Q1_UPGRADE), and keep the heavy qualification (already present). |
| R-3 | **Venue compliance.** Numeric citations vs QMI's name-year style; 12/30 references from 2021-2026; no repository DOI; no licence; author placeholders. | Whole document | Q1_UPGRADE/VENUE_STRATEGY.md | Q1-020/023/026/027. A desk rejection before review is the most likely rejection mode. |
| R-4 | **No quantum-specific positive result.** Mean-field matches QGD-Δ; interaction-off and classical baselines exceed it. | §4.2-4.3, §8 | MF 358 vs 352 (p = 0.62); U0 418; WL 523; GB 615 | Only the honest framing can address this; the paper already does it (§8 item 7). |

## M - major issues

| ID | Issue | Where | Evidence | Proposed fix |
|---|---|---|---|---|
| M-1 | No nested draw × split inference. | L12, §3.14 | Acknowledged; joint approximation in `Q1-011_JOINT_SENSITIVITY.md` | Add the sensitivity paragraph or run nested resampling (Q1-017). |
| M-2 | **Equivalence-margin inconsistency.** §3.14 states an equivalence margin δ = 15 certificates for the Stage-2 contrasts, while `FINAL_EVIDENCE_VERDICT.md` §5 says "no prespecified equivalence margin is defined anywhere in the project documentation". The frozen mean-field comparison indeed has no margin. | §3.14 vs verdict §5 | Both documents in the repo | Correct the verdict wording and the Q1-012 memo: no margin exists for the *frozen* Q1−MF comparison; a δ = 15 margin exists for Stage-2 contrasts only. Decide whether δ = 15 is justified and report TOST for Stage-2 explicitly. |
| M-3 | External sets are underpowered: X1 3 vs 4 certificates; X2 is one graph. | §7.2, Table 6 | Stored x1/x2 results | Keep as limitations; do not interpret. Already labelled "too few for a conclusion". |
| M-4 | Median bound rose (10.56 → 11.49 kcal/mol) while certificates rose - not explained. | §4.1 | main_results | One sentence: the Δ-correction increases \|d̂\| by more than the bound (which scales with σ_e). |
| M-5 | Multiple analyses on the same TEST set; test reuse from earlier project stages. | L12, §3.14 | Disclosed | Add a family-wise overview table (which family, how many tests, how adjusted). |
| M-6 | B4 under-coverage (0.906) and B3 data asymmetry (4.33×). | §4.3, Table 3, Fig 3 | Disclosed with caveats | Keep; ensure no sentence uses those counts without the caveat. Checked: they carry them. |
| M-7 | Package not fully self-contained: a fresh clone stops at `features_ideal.npz`. | §10, §12 | `Q1-015_SELF_CONTAINED_PACKAGE.md` | LFS/release asset for the 3 oversized files, then a clean-clone run. |
| M8 | Author declarations, title, licence, repository DOI missing. | Title page, §12 | SUBMISSION_READINESS_CHECKLIST | Author decisions. |
| M-9 | Four values are read from stored files, not regenerated; 246 and p = 0.0005 are historical. | §10, §5-6 | Disclosed | Accept or regenerate. |

## m - minor issues

| ID | Issue | Fix |
|---|---|---|
| m-1 | 7 references without DOI; 11 metadata-only; Holm (1979) unverifiable. | Q1-023/024 |
| m-2 | Reference recency 40% vs guideline > 50%. | Author decision; venue may differ |
| m-3 | Abstract 247 words - now within QMI's 250, but exactly at the edge for other venues. | Verify per venue |
| m-4 | Table 5 caption says "two separate experimental setups" while setup C appears in Table 5c. | Reword to "setups A and B (C in Table 5c)" |
| m-5 | Font/figure format requirements (EPS/TIFF preferred at QMI). | Check at submission |

---

## Q1-031 - Statistical line-by-line

Every claim checked against the stored result files. Recomputed values from Q1_UPGRADE scripts marked **[re]**.

| Claim (manuscript) | Stored source | Value | Match |
|---|---|---|---|
| B0 287 / 2 wrong | main_results, npz | 287 / 2 | **[re]** exact |
| Q1 352 / 0 wrong | main_results, npz | 352 / 0 | **[re]** exact |
| +65 [39, 92] | main_tests | 65, CI [39, 92] | **[re]** diff exact; CI stored |
| exact p 2.2e-06, Holm 4.39e-06 | exact_signflip | 2.1954587318174498e-06 / 4.3909174636348996e-06 | **[re]** exact |
| MF 358, −6 [−26, 14], p 0.622 | main_tests/exact_signflip | −6, p 0.6224108401708023 | **[re]** exact |
| WL 523, B4 505/1, B3 615 | npz | 523, 505/1, 615 | **[re]** exact |
| Graph coverage 0.934 / 0.961 / 0.928 / 0.961 / 0.906 / 0.956 | main_results | identical | **[re]** exact (Q1-013) |
| Rank 137 of 143; guarantee 137/144; risk 7/144 | main_results | ⌈144×0.95⌉ = 137; 137/144 = 0.9514; 7/144 = 0.0486 | arithmetic correct |
| Stage-2 MSE 257.5 ± 40.3, 5/20 | stage2_summary | 257.5, 40.311, 5 | stored; per-draw mean recomputed = 257.45 |
| Stage-2 PD 382.9 ± 25.8, 20/20; MF PD 377.9 ± 58.6, coverage 0.922 | stage2_summary | 382.9, 25.797, 20; 377.95, 58.65, 0.9218 | stored (Class C) |
| Finite shot A 242.9 ± 26.0; B 19.15 ± 7.8 (15.1%); B10k 39.9 ± 15.4; C 11.6 ± 5.0 (30.2%) / 19.6 ± 9.7 (12.2%) | finite_shot json, stage2_supplementary | identical | **[re]** from per-run arrays (A, B) |
| B3LYP/TZP 830 vs 806 = −24 [−45, −3], Holm p 0.037 | main_tests | −24 | stored; sign/level consistent |
| PBE/SZ +25 [9, 42] p 0.0093; PBE/DZP +52 [30, 74] p 1.4e-05 | main_tests | +25, +52 | stored |
| U0 418 (1 wrong); C11 353 (2 wrong); shuffled 200/3; randfeat 208/2 | a5_failure_first, npz | identical | **[re]** npz controls exact |
| Stage-2 arithmetic: Q−U0 = −180.25; Q−C11 = −67.10; PD Q−MSE = +125.4; C11⊕Q−C11⊕U0 = −120.35 | stage2_summary | −180.3, −67.1, +125.4, −120.4 | consistent with rounding |
| 0 vs 2 wrong: exact binomial p = 0.5 | binomial(2, 2, 0.5) | 0.5 | correct, and given no inferential weight |

**Result:** 0 numerical mismatches. One internal inconsistency: **M-2** (equivalence margin wording).
The full ledger is covered by the evidence registry (132 rows, 0 discrepancies) and the manuscript consistency
audit (73/73).

## Suggested order of attack for the authors

1. M-2 wording fix (5 minutes) - it is the only factual inconsistency found.
2. R-1/R-2 positioning + joint-sensitivity paragraph.
3. M-4 explanation, m-4 caption.
4. R-3 venue compliance (already taskboarded).
