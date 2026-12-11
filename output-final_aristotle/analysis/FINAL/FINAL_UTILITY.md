# FINAL_UTILITY — complete cost accounting on X3

Sources: `results/final.json` → `utility`, `calibration_cost_reference_evaluations`, `reference_cost_lower_bound_s`;
`results/final_timing.json` (run 1), `results/final_timing_run2.json` (run 2);
`results/final_utility_sensitivity.csv`; FINAL_TABLES §F8–F10.

**Unit:** one expensive evaluation = one G4(MP2)-level calculation on one molecule. Its wall-clock is not
measured here. The pre-registered **lower bound** is the S2 measurement of the PySCF CCSD(T)/6-31G(d) step alone
for one X1 molecule (1-decene, 10 heavy atoms): 607.2 s. X3 molecules are larger (16–35 heavy atoms), so the true
cost per evaluation is higher. Using the lower bound over-states overhead relative to savings, which is
conservative for net savings.

## 1. Cost components
| # | component | X3 value | notes |
|---|---|---|---|
| 1 | calibration cost (one-time) | 36,801 reference evaluations = 2,191 QM9 CAL-graph molecules + 34,610 QM9 TRAIN molecules (correction/σ̂ fit) | zero marginal cost **only** because the QM9 G4(MP2) data are public; stated as an assumption |
| 2 | graph construction | 0.0068 s | run 2: 0.0069 s |
| 3 | approximate energies (GFN2-xTB + descriptors, 124 molecules) | 12.00 s | recorded at prep; the same file feeds both runs |
| – | fingerprints, features, calibrate + certify | 0.012 + 0.031 + 0.029 s | – |
| 6 | total external-test overhead | 12.08 s = **0.0199** reference-evaluation units | run 2: 12.08 s, 0.0199 |
| 4 | bridge/reference evaluations still needed (GM) | 93 molecules | 2B: 106; uniform refinement: 108 |
| 5 | expensive evaluations avoided (GM) | 13 vs 2B; 15 vs uniform | – |
| 7 | total (GM, excluding calibration) | 93 + 0.0199 units | – |

## 2. Gross and net savings (X3-A)
| comparison | gross saving | net saving, calibration free | net saving, calibration charged once |
|---|---|---|---|
| GM vs 2B | 13/106 = **12.3 %** | 12.98 evaluations = **12.2 %** | 12.98 − 36,801 = **−36,788** evaluations |
| GM vs uniform refinement | 15/108 = 13.9 % | 13.9 % | negative |

**Break-even vs 2B with calibration charged:** 36,801 / 13 ≈ 2,831 deployments of X3's size (16 graphs,
124 molecules each).

## 3. Sensitivity (FINAL_TABLES §F10)
* **Calibration cost.** Counted as 0, the net saving vs 2B is +12.2 % at every reference-cost multiplier.
  Counted and amortized over 1, 10, 100 or 1000 deployments, it is −347, −34.6, −3.35 and −0.225 (fractions of
  N(2B)), all negative.
* **Expensive-evaluation cost** (×1, ×10, ×100 the lower bound): the overhead falls from 0.020 to 0.0002 units.
  It is negligible in every case, so net ≈ gross when calibration is free.
* **Graph density.** On X3-ALL (722 pairs, descriptive), GM avoids 4 of 122 evaluations vs 2B (3.3 %). On dense
  graphs the bound is looser, so fewer molecules are freed.
* **Certification rate.** In the idealized curve, net saving vs uniform ≈ certified fraction − 0.00018. Any
  certification rate above 0.02 % repays the per-deployment overhead; it never repays the calibration unless
  that is free.

## 4. Conclusion on computational utility
* **Positive net utility holds only under the stated assumption that the QM9 G4(MP2) calibration data cost
  nothing** (they are public and precomputed). Under that assumption, GM reduces expensive evaluations by 12.3 %
  vs 2B on X3. Frozen S2 values for comparison: QM9 TEST 16.1 %, 17.2 % and 31.1 % at GFN2-xTB, PBE/DZP and
  B3LYP/TZP, but 1.8 % at PBE/SZ; X1-A 3.2 % (`S2/results/s2_final.json` → `utility`).
* If calibration had to be computed, the method gives negative net utility for any realistic deployment volume
  below ~2,800 X3-sized batches.
* "Guaranteed computational savings" is **not supported**.
* The savings compare two classical filters (GM vs 2B) and uniform G4(MP2) refinement. **No quantum computation
  was run or costed.**
