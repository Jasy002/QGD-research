# EXTENSION_FAILURE_ANALYSIS (gaps G7, G8; Part XVII adversarial testing)

Slices were pre-registered in `config/ext_config.json`. None was dropped; empty slices are reported as empty. Full
table: `EXTENSION_TABLES.md` Table 4 and `results/ext_slices.csv`. Cells give certificates / wrong / edge coverage.

## 1. Slice results for the frozen baseline A (and the most relevant alternatives)

| set | slice | edges | A | C_comp | E_flag | E_sigma | F_adapt certs/wrong |
|---|---|---|---|---|---|---|---|
| QM9T | low similarity (T < 0.3) | 216 | 26/0/0.981 | 30/0/0.995 | 34/0/0.986 | 16/0/0.991 | 56/1 |
| QM9T | high similarity (T ≥ 0.7) | 31 | 8/0/0.968 | 4/0/1.000 | 11/0/0.968 | 5/0/1.000 | 12/0 |
| QM9T | strained (3/4-ring) | 516 | 115/0/0.990 | 102/0/0.990 | 175/0/0.981 | 58/0/0.996 | 192/0 |
| QM9T | polycyclic (≥ 3 rings) | 158 | 52/0/0.994 | 49/0/1.000 | 86/0/0.994 | 23/0/1.000 | 94/0 |
| QM9T | unusual π | 405 | 68/0/0.988 | 52/0/0.998 | 68/0/0.990 | 37/0/0.993 | 119/1 |
| QM9T | high-energy isomer | 612 | 139/1/0.987 | 116/0/0.997 | 145/0/0.990 | 83/0/0.995 | 239/1 |
| QM9T | rare family (< 10 % of edges) | 115 | 34/0/0.983 | 0/0/1.000 | 39/0/0.965 | 17/0/0.991 | 47/0 |
| X1A | formula sparsity (1-edge graphs) | 19 | 2/0/0.895 | 0/0/0.947 | 2/0/0.895 | 2/0/0.895 | 3/0 |
| X1A | rare family | 9 | 0/0/0.889 | 0/0/0.889 | 0/0/0.889 | 0/0/0.889 | 0/0 |
| X1A | high similarity | 7 | 1/0/0.857 | 0/0/0.857 | 0/0/0.857 | 0/0/0.857 | 2/0 |
| X3A | large (≥ 20 heavy atoms) | 52 | 10/0/0.942 | 7/0/0.981 | 9/0/0.942 | 9/0/0.942 | 16/0 |
| X3A | polycyclic | 72 | 11/0/0.958 | 7/0/0.986 | 10/0/0.958 | 10/0/0.958 | 19/0 |
| X3A | high-energy isomer | 35 | 6/0/0.943 | 4/0/0.971 | 6/0/0.943 | 6/0/0.943 | 12/0 |
| X2ALL (post hoc) | strained | 670 | 144/2/0.860 | 0/0/1.000 | 213/**4**/0.819 | 111/2/0.934 | — |
| X2ALL (post hoc) | high similarity | 3 | 3/1/0.000 | 0/0/1.000 | 3/1/0.000 | 3/1/0.333 | — |
| X2ALL (post hoc) | unusual π | 715 | 140/0/0.863 | 0/0/1.000 | 177/0/0.848 | 100/0/0.916 | — |

Empty slices: QM9T large / formula-sparse (QM9 graphs have ≥ 3 edges and ≤ 9 heavy atoms); X3A low similarity /
unusual π; X2 large / sparse / rare.

## 2. Where the method fails

* **Strained ring systems outside the calibration regime (X2).** The two wrong certificates (X2-17/X2-18 and
  X2-39/X2-41) have GFN2-xTB differential errors of 24.8 and 35.3 kcal/mol, against bounds of 16.4 and 12.7. Edge
  coverage in the X2 strained slice is 0.860 against 0.990 in QM9T strained edges: the *same flag* behaves
  differently in the two populations.
* **High-energy non-benzenoid polycyclics (X3).** The bound is violated on 3 edges of 2 graphs. No wrong
  certificate occurred. Edge coverage is 0.943 in the high-energy slice.
* **Sparse formulas (X1).** 1-edge graphs have edge coverage 0.895 (19 edges). The sample is tiny.
* **Rare families (X1).** Coverage is 0.889 on 9 edges, again tiny.
* **Data-adaptive allocation (F_adapt)** produces wrong certificates in the low-similarity, unusual-π and
  high-energy QM9T slices, where the frozen rule has 0 or 1.

## 3. Can high-risk regions be identified BEFORE certifying? (G7)

Requirement: any applicability score must be calibrated. Three calibrated / explicit designs were tested.

1. **E_flag** (Mondrian on a chemical strain flag). It is calibrated, but in QM9 the flagged edges have *smaller*
   normalised errors, so they get a narrower threshold (5.21 vs 10.37). It certifies more strained X2 pairs and
   doubles the wrong certificates there. **Failure-aware abstention driven by chemical intuition is contradicted by
   the calibration data.** The flag was chosen with knowledge of the X2 failures, so this negative result is itself
   non-confirmatory. It nonetheless shows that knowing the failure chemistry is not enough.
2. **E_sigma** (Mondrian on the frozen scale model σ̂). It is calibration-only and not informed by any failure. It
   is valid, but the two wrong X2ALL certificates remain (their σ̂ is not extreme). The risk score does not locate
   the failure.
3. **E_support** (hard applicability domain: size and composition class must be covered by calibration). It is
   valid and trivially safe, but it abstains on 100 % of X1, X2 and X3, and so gives up all 15 correct external
   certificates.

**Conclusion for G7.** With the frozen calibration population, no calibrated score tested here identifies the
external failure regimes before certification. The only rule that avoids them abstains on everything outside QM9.
G7 remains open. Closing it needs calibration graphs that *contain* the failure chemistry (strained cages,
non-benzenoid polycyclics). That is a data problem, not a method problem.

## 4. Broad chemical transferability (G8)

No extension improves transferability: every valid extension either leaves external behaviour unchanged or
abstains on it. Transferability is limited by the calibration population (QM9: ≤ 9 heavy atoms, C/H/N/O/F).
**G8 remains open.**
