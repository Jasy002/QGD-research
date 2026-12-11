# FINAL_BASELINE_COMPARISON — already-defined baselines, run without modification

Sources: `results/final.json` → `x3A_metrics`, `gm_vs_bf`, `utility`; FINAL_TABLES §F2, §F3, §F7, §F8. All five
methods use the same frozen QM9 calibration data, α, candidate edges and deployment information.

## 1. X3-A (16 graphs, 72 edges)
| method | graph coverage [CP] | edge coverage | certified | new vs 2B | wrong | median d/2B | expensive evaluations |
|---|---|---|---|---|---|---|---|
| 1. independent 2B | 1.000 [0.794, 1.000] | 1.000 | 1 | 0 | 0 | 1.000 | 106 |
| 2. pairwise conformal (PE) | 0.750 [0.476, 0.927] | 0.903 | 21 | 20 | 0 | 0.164 | 81 |
| 3. one edge per graph (CL) | 0.812 [0.544, 0.960] | 0.931 | 17 | 16 | 0 | 0.197 | 86 |
| 4. Bonferroni graph correction (BF) | 0.812 [0.544, 0.960] | 0.944 | 11 | 10 | 0 | 0.326 | 93 |
| 5. maximum-score graph calibration (GM) | 0.875 [0.617, 0.984] | 0.958 | 11 | 10 | 0 | 0.328 | 93 |

The per-method computational cost (overhead) is the same apart from the quantile computation, which is below
0.03 s for any method. Expensive evaluations are listed above.

## 2. Descriptive differences (not conclusions)
* Ordering by bound width: PE < CL < BF ≈ GM < 2B. Graph coverage runs roughly in the opposite order: wider bounds
  cover more.
* No method produced a false certificate on X3-A.
* On the descriptive dense set X3-ALL, PE and CL each produced 3 wrong certificates, and BF, GM and 2B produced
  none (FINAL_TABLES §F3).
* All CP intervals overlap. With n = 16, **no difference in coverage between methods is statistically
  resolvable** (FINAL_STATISTICS §3).
* No winner is declared.

## 3. Maximum-score (GM) vs Bonferroni (BF) — the unresolved issue
| evidence | GM | BF | source |
|---|---|---|---|
| X3-A certified edges | 11 | 11 (the same 11 edges; 0 edges certified by only one method) | §F7 |
| X3-A wrong certificates | 0 | 0 | §F7 |
| X3-A median d (kcal/mol) | 11.330 | 11.275 | §F7 |
| X3-A edges where the bound is tighter | 26 | 25 | §F7 |
| X3-A graph coverage | 0.875 | 0.812 | §F7 |
| X3-P certified / coverage | 8 / 0.800 | 8 / 0.800 | §F3 |
| X1-A (frozen S2) certified / wrong | 4 / 0 | 7 / 0 | §F7 |
| QM9 TEST GFN2-xTB (frozen S2) certified; median d/2B | 287; 0.306 | 185; 0.387 | §F7 |
| QM9 TEST PBE/SZ; PBE/DZP; B3LYP/TZP certified (frozen S2) | 41; 679; 830 | 41; 666; 736 | §F7 |
| computational overhead | one quantile | one quantile per graph size | negligible for both |

**Pre-registered rule (FINAL_PROTOCOL §11): meaningful GM advantage on X3-A = NO.**
* GM does not certify more edges than BF (11 = 11).
* Its median bound is not tighter (11.33 vs 11.27 kcal/mol).

**Stated explicitly:**
* On the final external benchmark, Bonferroni is **equal** to maximum-score calibration in certification rate and
  false certification. It is marginally tighter in median bound.
* On the Stage-2 external benchmark X1, Bonferroni certified **more** (7 vs 4).
* Maximum-score calibration certified more only on the internal QM9 test split, and there only at GFN2-xTB and
  B3LYP/TZP; it was near-equal at PBE/SZ and PBE/DZP.

**Consequence:** any claim that the maximum-score mechanism is practically superior to Bonferroni is **removed**.
The defensible statement is metric-specific. For example: "on the QM9 test formulas at GFN2-xTB, the
maximum-score bound certified 287 pairs vs 185 for Bonferroni; on two external benchmarks it certified the same
or fewer pairs."
