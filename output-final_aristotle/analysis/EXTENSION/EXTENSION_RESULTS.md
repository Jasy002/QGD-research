# EXTENSION_RESULTS

Generated numbers: `results/ext_results.json` (SHA-256 `ab367dae…9573bf`, identical in two runs), the CSV files in
`results/`, and the tables in `EXTENSION_TABLES.md` (auto-generated). Protocol: `EXTENSION_PROTOCOL.md` (§7 lists
deviations D0–D3). **All evaluation sets were already used for the baseline in earlier stages, so these results are
non-confirmatory re-analyses.**

## 0. Gates (all passed)

* The frozen Stage-1 consistency gate passed, and the frozen X3 result was reproduced (14/16 graphs,
  `q_GM` = 7.7015, 11 certificates).
* `q_GM` and `B` equal Stage 1.
* The X2 P1 graph reproduces the S2 per-edge record.
* The X2 all-pairs baseline reproduces S2: 180 certificates, 2 reversed vs W1-F12.

## 1. Main table (graph coverage x/n; certificates / wrong)

| method | QM9T | X1A | X2G (W1-F12) | X3A | X2ALL (post hoc, W1-F12) |
|---|---|---|---|---|---|
| 2B | 180/181; 42/0 | 40/40; 1/0 | 1/1; 0/0 | 16/16; 1/0 | 0/1; 384/0 |
| **A (frozen)** | 169/181; 287/2 | 38/40; 4/0 | 0/1; 1/0 | 14/16; 11/0 | 0/1; 180/2 |
| BF (frozen comparator) | 174/181; 185/0 | 37/40; 7/0 | 0/1; 0/0 | 13/16; 11/0 | 1/1; 0/0 |
| B_w | 173/181; 233/0 | 40/40; **0**/0 | 1/1; **0**/0 | 16/16; **0**/0 | 1/1; 0/0 |
| B_tv | 178/181; 153/0 | 38/40; 3/0 | 0/1; 0/0 | 14/16; 10/0 | 0/1; 125/2 |
| C_comp | 174/181; 243/0 | 39/40; 1/0 | 1/1; 0/0 | 15/16; 7/0 | 1/1; 0/0 |
| **C_size** | 176/181; 190/0 | 40/40; **0**/0 | 0/1; 0/0 | 16/16; **0**/0 | 0/1; 125/2 |
| D_ref | 181/181; **0**/0 | 40/40; 0/0 | 1/1; 0/0 | 16/16; 0/0 | 1/1; 0/0 |
| D_emp (uncalibrated) | 172/181; 234/0 | 38/40; 3/0 | 0/1; 1/0 | 14/16; 11/0 | 0/1; 167/2 |
| E_flag | 171/181; 274/0 | 38/40; 4/0 | 0/1; 1/0 | 14/16; 10/0 | 0/1; 229/**4** |
| E_sigma | 177/181; 166/0 | 38/40; 3/0 | 0/1; 0/0 | 14/16; 10/0 | 0/1; 127/2 |
| E_support | 171/181; 253/2 | 40/40; **0**/0 | 1/1; 0/0 | 16/16; **0**/0 | 1/1; 0/0 |
| F_bf (≡ BF) | 174/181; 185/0 | 37/40; 7/0 | 0/1; 0/0 | 13/16; 11/0 | 1/1; 0/0 |
| F_adapt (invalid) | —; 481/**5** | —; 11/0 | —; 3/0 | —; 19/0 | —; 59/0 |
| G (B_w ∧ C_comp ∧ E_flag) | 179/181; 150/0 | 40/40; 0/0 | 1/1; 0/0 | 16/16; 0/0 | 1/1; 0/0 |

Bold marks the decisive entries (vacuity, or extra wrong certificates).

## 2. Pre-registered verdicts (mechanical; `results/ext_results.json → verdicts`)

| component | valid | no harm | benefit | survives |
|---|---|---|---|---|
| B_w | yes | yes | no (vacuous externally) | **no** |
| B_tv | yes | yes | no (X3A coverage stays 0.875) | **no** |
| C_comp | yes | yes | no (min class coverage 0.833 < A's 0.857 + 0.02) | **no** |
| **C_size** | yes | yes | **yes** (min class coverage 0.857 → 0.929; certificates 190 ≥ 0.5 × 287) | **yes** |
| D_ref | yes | yes | no (no finite reference bound) | **no** |
| D_emp | no (uncalibrated) | yes | — | **no** |
| E_flag | yes | yes | no (no fewer wrong certificates on X2G ∪ X3A, no coverage gain) | **no** |
| E_sigma | yes | yes | no | **no** |
| E_support | yes | yes | no (0 external certificates) | **no** |
| F_bf | yes | yes | no (≡ BF, fewer certificates than A on QM9T) | **no** |
| F_adapt | no (proved invalid) | no (5 vs 2 wrong on QM9T) | — | **no** |

**One component survives (C_size), so the combined framework G is not retained.**

## 3. What the surviving component actually does (hostile reading)

* C_size is **Mondrian max-score calibration by heavy-atom band** {≤7, 8, 9}, with 33 / 38 / 72 CAL graphs and
  thresholds 8.94 / 10.37 / 9.69 (A: 7.70).
* Its guarantee is group-wise (per band), by the frozen graph-max theorem applied within each band (T2c).
* **QM9T size-band coverage:** A gives 0.929 / 0.925 / 0.944 and C_size gives 0.964 / 0.981 / 0.972
  (supplementary Table 3, deviation D2).
* **QM9T composition-class minimum coverage:** 0.857 → 0.929.
* **Cost:** 287 → 190 certificates (−34 %) and 493 → 319 molecules avoided (−35 %).
* **The survival criterion is also met by the frozen Bonferroni comparator** (min class coverage 0.929 with 185
  certificates). C_size's specific added capability is the *formal size-band-conditional guarantee*, not a better
  efficiency–coverage trade-off than a uniformly more conservative threshold.
* **Outside the calibrated size range it abstains by construction**: 0 certificates on X1A and X3A, where all
  molecules have > 9 heavy atoms. This makes the out-of-support limitation explicit instead of hiding it, at the cost
  of the 15 externally correct certificates of A.
* On X2ALL (8 heavy atoms, in band) it keeps the two wrong certificates (strained-ring pairs). Conditional
  validity by size does not protect against a chemistry absent from calibration.

## 4. Negative findings that the audit establishes

1. Weighted (covariate-shift) conformal is vacuous on both large-molecule sets because support overlap fails
   (classifier accuracy 1.000).
2. TV-robust calibration (ρ = 0.025) does not restore X3 coverage.
3. Composition-class Mondrian calibration **lowers** coverage in the CHO class (0.833, 35/42 graphs). With 24 CAL
   graphs the class threshold is 4.34 against 7.70. This is the variance cost of small calibration groups
   (P(true coverage < 0.85) = 0.020 for `n_g = 24`), or evidence of non-exchangeability within the class. The
   data cannot tell which.
4. The chemically motivated risk flag (3/4-membered ring) receives a **narrower** calibrated threshold (5.21 vs
   10.37 for unflagged): in QM9, after σ-normalisation, small-ring edges are *not* high-risk. On X2ALL, E_flag
   **doubles** the wrong certificates (4 vs 2). A calibrated risk score cannot anticipate a failure regime (strained
   cages, benzocyclopropenes) that is absent from the calibration population.
5. A reference-aware calibrated bound is impossible with 15 higher-level pairs.
6. Within-graph dependence is negligible (ICC 0.056–0.063), so graph structure gives no valid bound meaningfully
   tighter than Bonferroni.
7. The decision-aware re-allocation that would save the most (F_adapt) is invalid and produced more wrong
   certificates. The valid decision-aware policy equals the frozen rule.
