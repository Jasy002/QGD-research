# FINAL_RESULTS — frozen Certification Graph on the final external benchmark X3 (PAF64)

**Setup:**
* the frozen Stage-1 GFN2-xTB calibration on QM9, unchanged: bond correction, σ̂ model, q_GM from 143 QM9 CAL
  graphs, B;
* the frozen P1 graph rule with S2 thresholds (X3-A);
* α = 0.05;
* reference: G4(MP2).

Every number below is in `FINAL_TABLES.md` (section given), generated from `results/final.json` (sha256
`a6416b77…44b2`, identical in both runs) and the CSVs in `results/`.

## 1. Primary metrics (X3-A, GM = maximum-score graph calibration; FINAL_TABLES §F2)

| metric | value | 95 % interval |
|---|---|---|
| A. graph-level simultaneous coverage | 14/16 = 0.875 | CP [0.617, 0.984] |
| B. edge-level coverage | 69/72 = 0.958 | graph-cluster bootstrap [0.887, 1.000] |
| C. graphs tested | 16 | – |
| D. edges tested | 72 | – |
| E. certified edges | 11 | – |
| F. newly certified vs 2B | 10 (13.9 % of edges) | – |
| G. false certificates | 0 | – |
| H. false-certification rate | 0/11 = 0.000 | CP [0.000, 0.285] |
| – graphs with ≥ 1 wrong certificate | 0/16 | CP [0.000, 0.206] |
| I. median d/(2B) | 0.328 | bootstrap [0.310, 0.347] |
| J. mean d/(2B) | 0.320 | – |
| K. expensive evaluations avoided vs 2B | 13 of 106 (12.3 %) | – |
| – avoided vs uniform refinement | 15 of 108 (13.9 %) | – |
| L. gross saving vs 2B / vs uniform | 0.123 / 0.139 | – |
| M. X3 overhead (xTB, descriptors, fingerprints, graphs, features, certification) | 12.08 s = 0.020 reference-evaluation lower-bound units | run 2: 12.08 s |
| M′. one-time calibration cost | 36,801 reference evaluations (2,191 QM9 CAL-graph + 34,610 QM9 TRAIN molecules) | – |
| N. net utility vs 2B | +12.98 evaluations (+12.2 %) **if calibration data are free**; negative for < ≈2,831 X3-sized deployments if calibration is charged | FINAL_TABLES §F9–F10 |

8 of 72 edges have a GFN2-xTB order that disagrees with G4(MP2). None of them was certified by any method
(FINAL_TABLES §F6).

## 2. Secondary graph sets (FINAL_TABLES §F3)
* **X3-P** (literal S1 thresholds): 10 graphs; GM covers 8 (0.800, CP [0.444, 0.975]); 8 certified; 0 wrong.
* **X3-4** (energy-adaptive P4 graphs, protocol-matched P4 calibration): 16/16 graphs covered; 1 certified;
  0 wrong. With the mismatched P1 calibration: 0.875, 4 certified, 0 wrong.
* **X3-ALL** (all 722 within-formula pairs; the graph rule differs from calibration, so descriptive only): GM
  covers 11/16 graphs and edge coverage is 0.863; 127 certified, **0 wrong**. PE and CL each have 3 wrong
  certificates on X3-ALL.
* **Pooled X1-A ∪ X3-A** (descriptive; X1 was seen in S2): GM 52/56 = 0.929 (CP [0.827, 0.980]), edge coverage
  0.967, 15 certified, 0 wrong.

## 3. Pre-registered decision (FINAL_TABLES §F15; Lean `DRQR.Final.final_status_observed`)
* **Hold:** X-A, X-E, X-C, X-D, X-G, X-S, X-U and X-B. K1 is false (external coverage does not fail materially).
* **Fail:**
  * X-P (power 0.211, 16 graphs);
  * X-H (inherited from S2: 2 of 184 higher-reference checks reversed);
  * X-2 (inherited).
* **Status B: research established only as a narrow conditional method.**

## 4. Failures (FINAL_TABLES §F6; `FINAL_CHEMICAL_ROBUSTNESS.md`)
* GM missed coverage on 3 edges in 2 graphs (C22H12, C22F12). In all 3, the partner isomers have non-benzenoid
  π systems.
* The corrected GFN2-xTB differential error was 9.8–12.0 kcal/mol, above d = 3.7–5.1.
* On every failing edge the approximate order was **correct**: GFN2-xTB under-estimated the magnitude of a large
  gap. So the bound failed without producing a wrong certificate.

## 5. Deviations from FINAL_PROTOCOL.md
1. `final_prep.py` was amended after the first logged run (commit "fetch X1 xls …"). The S2 raw `.xls` is
   git-ignored, so a clean clone could not run the software gate. The script now downloads the same file and
   checks its sha256. This does not affect any result.
2. The PAH C12H8/C14H10 exclusion was pre-registered and applied (4 molecules).
3. The minimum-n search for power ≥ 0.8 returns 169 graphs, not the "≈ 180" quoted in S2. The exact binomial
   power is not monotone in n; both numbers are reported. The pre-registered target of 180 is unchanged.
4. Net-utility figures depend on wall-clock time and differ between runs in the 5th significant digit. They are
   stored outside the hashed JSON (`results/final_timing*.json`, `final_utility_sensitivity*.csv`).
5. No other deviation. No threshold, rule, calibration or data subset was changed after results were seen.
