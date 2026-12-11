# EXTENSION_PROTOCOL — pre-registered before any extension result was computed

Version EXT-1.0. Machine-readable twin: `config/ext_config.json`. This file was committed to git **before**
`scripts/ext_main.py` was run for the first time (see `EXTENSION_REPRODUCIBILITY.md` for the commit order).

## 0. What is frozen and what is new

* Frozen and **not modified**: E0, E1, Stage 1, Stage 2, FINAL — data, thresholds, calibration, graph rule, decision
  rule, recorded results, Lean theorems. The extension script only *reads* frozen files and *executes* the frozen
  Stage-1/FINAL code in memory (the same way `FINAL/scripts/final_main.py` executes Stage 1). It writes only into
  `analysis/EXTENSION/`.
* A consistency gate must pass before anything else: the in-memory re-execution must reproduce the frozen
  `q_GM`, `B`, graph coverage and certificate counts of Stage 1 (asserted by the frozen FINAL code) and the frozen
  X3 result (graph coverage 14/16, `q_GM` = 7.7015). If the gate fails, the run stops.
* **Honest status of the evaluation data.** Every evaluation set (QM9 TEST graphs, X1, X2, X3) has already been
  used to evaluate the *baseline* in earlier stages; the baseline outcomes, including the location of its failures
  (strained cages / benzocyclopropenes in X2; high-energy non-benzenoid C22 isomers in X3), are known. No untouched
  test set exists. All extension results are therefore **non-confirmatory re-analyses** of seen data. Components
  whose design could have been influenced by the known failures are marked as such (E_flag, below).

## 1. Baseline (A)

Frozen Certification Graph, GFN2-xTB, bond-corrected errors, normalised score `r_e = s_e / σ̂_e`, max-score
(graph-max) split-conformal threshold `q_GM` over the 143 QM9 CAL P1 graphs at `α = 0.05`, edge bound
`d_e = σ̂_e q_GM`, certify iff `|δ̂_e| > d_e`. Bonferroni (BF) and the independent bound 2B are reported as the frozen
comparators.

## 2. Components (one at a time)

| id | component | construction (all use only calibration data + deployment covariates; never deployment reference values) |
|---|---|---|
| B_w | shift awareness, weighted | graph-level weighted conformal (Tibshirani et al. 2019). Density ratio from an L2 logistic classifier CAL-graphs vs deployment-graphs on the pre-listed graph covariates (config). Test-graph threshold = weighted `(1−α)` quantile of CAL graph scores with a point mass at `+∞` carrying the test graph's weight. |
| B_tv | shift awareness, robust | TV-ball robust calibration: threshold at level `α − ρ`, `ρ = 0.025` (valid for every deployment law within TV `ρ` of the calibration law, by `DRQR.S2.coverage_transfer`; `ρ` itself is an assumption, not an estimate). |
| C_comp | conditional calibration | Mondrian max-score by composition class of the formula graph (CH, CHN, CHO, CHNO, F); `α` per group; infinite threshold if the class has fewer than 19 CAL graphs. |
| C_size | conditional calibration | Mondrian by heavy-atom count band {≤7, 8, 9}; graphs of any other size have no calibration group → abstain. |
| D_ref | reference uncertainty | target = W1-F12 (target B). Bound `σ̂ q_GM(α/2) + u(α/2)`, `u` = conformal quantile of the 15 `|δ_G4 − δ_W1|` pairs. By `DRQR.Ext.fifteen_pairs_insufficient` `u = +∞`; the zero-certificate outcome is known analytically in advance and is reported as such. |
| D_emp | reference sensitivity | `u = 1.686` kcal/mol (S2 empirical 95th percentile) added to the frozen bound. **Uncalibrated sensitivity only**; never presented as a guarantee. |
| E_flag | failure-aware | Mondrian over edge groups {small-ring flagged, unflagged}, each group's graph-max calibrated at `α/2`; union bound gives graph level `α`. **The flag is chemically standard but was chosen with knowledge of the X2 failures → its X2 result is not confirmatory.** |
| E_sigma | failure-aware (calibration-only risk score) | as E_flag but groups = {σ̂_e above / below the median σ̂ of CAL edges}. Not informed by any failure. |
| E_support | applicability domain | hard abstention outside the calibration support (heavy atoms > 9, or composition class with < 19 CAL graphs). |
| F_bf | decision-aware, valid | cost-weighted Bonferroni with weights fixed from reference costs before seeing data. Within a formula graph all molecules have the same size, so weights are equal and F_bf ≡ BF. |
| F_adapt | decision-aware, invalid | greedy allocation of `α` to the edges with the smallest conformal p-values of `|δ̂_e|/σ̂_e`. Invalid by `DRQR.Ext.adaptive_allocation_invalid`; run only as an adversarial demonstration. |
| G | combined | certify iff certified by B_w, C_comp and E_flag simultaneously (each at `α`; the intersection is valid whenever any one of them is). |

## 3. Evaluation sets

QM9T (frozen S1 mainTEST P1 graphs, G4(MP2)), X1A (frozen, G4(MP2)), X2G (frozen S2 X2 P1 graph, **W1-F12**
reference — correctness is judged against W1-F12, target B), X3A (frozen FINAL X3 graphs, G4(MP2)).

## 4. Metrics (all computed automatically, per method × set)

graph coverage (all edges `s_e ≤ d_e`) with Clopper–Pearson 95 % CI; edge coverage; number of certificates;
number of wrong certificates; graphs with ≥1 wrong certificate; certified fraction; certificates beyond 2B;
median `d/(2B)`; molecules sent to the reference (endpoints of uncertified edges) and the fraction avoided, also
relative to 2B; extra reference calculations needed for calibration (calibration cost); net utility = molecules
avoided − extra calibration reference calculations (unit: reference calculations; the level of the extra
calculations is stated); group coverage by composition class and by small-ring flag; shift robustness = the
QM9T → X1A/X3A change of each metric.

Graph-wide dependence (G5), computed on QM9 CAL (calibration data only) and QM9T: per-edge exceedance rate of
`q_GM`, effective multiplicity `m_eff = (graph miss rate)/(edge miss rate)` versus the mean graph size, within-graph
intraclass correlation of `log r`, and the Bonferroni/max-score threshold ratio per graph size.

Adversarial slices (config `slices`) for A and every component: edge coverage, certificates, wrong certificates.
No slice is dropped whatever its size; empty slices are reported as empty.

## 5. Pre-registered survival rules (applied mechanically in `results/ext_results.json → verdicts`)

A component **survives** only if all of the following hold:

1. **Validity**: its guarantee follows from a proved statement with explicit assumptions (Lean or a cited theorem);
   F_adapt and D_emp fail this by construction.
2. **No harm**: on every evaluation set it produces no more wrong certificates than A.
3. **Measurable benefit** (component specific):
   * B_w / B_tv: on X3A graph coverage ≥ 0.95 **and** at least one certificate on X1A ∪ X3A (non-vacuity).
   * C_comp / C_size: on QM9T the minimum graph coverage over groups with ≥ 10 test graphs is ≥ 0.02 higher than
     A's, with a relative loss of certificates ≤ 50 %.
   * D_ref: a finite calibrated reference bound exists and at least one certificate on X2G.
   * E_flag / E_sigma: on X2G ∪ X3A wrong certificates strictly decrease **or** edge coverage increases by ≥ 0.02,
     with a relative loss of certificates on QM9T ≤ 25 %. (E_flag's X2G result is non-confirmatory.)
   * E_support: at least one certificate on X1A ∪ X3A.
   * F_bf: more certificates than A on every set (otherwise it adds nothing beyond the frozen BF comparator).
4. **Novelty is not a survival criterion**; it is assessed separately (`EXTENSION_NOVELTY_AUDIT.md`).

The combined framework G is retained only if at least two components survive. If no component survives, the final
decision is A (NO SCIENTIFIC EXTENSION SURVIVES) for the empirical extensions; the formal impossibility /
tightness results are reported as analysis, not as a method.

## 6. Reproducibility

Seeds fixed (`20260928`, inherited). Two complete runs of `scripts/ext_main.py` from a clean state; SHA-256 of
`results/ext_results.json` and all CSVs must match. Software versions are recorded in the results file.
Tables (`scripts/make_ext_tables.py`) and figures are generated automatically from the results files.

## 7. Deviations recorded after the first run (appended; §§0–6 above are unchanged since commit `d3645bf`)

* **D0 (bug fixes, no effect on any number).** (a) The consistency gate compared `B` with the Stage-1 JSON value at
  absolute tolerance `1e-9`, but that JSON stores 9 decimals; the gate now uses the frozen FINAL relative tolerance
  `close()` (the values agree to 8·10⁻¹⁰). (b) Column access `E.set` replaced by `E["set"]`. (c) Imports now run
  with `PYTHONDONTWRITEBYTECODE=1` so that no byte-code file inside the frozen `E1/` directory is rewritten.
* **D1 (post-hoc adversarial set).** The pre-registered X2 set is the frozen X2 P1 graph (9 edges), on which the
  baseline has no wrong certificate. The known S2 failures live in the X2 all-pairs set (946 distinct-isomer pairs). It was added
  **after** the first run as `X2ALL`, reported in every table, and **never used in the survival verdicts**. A gate
  checks that the baseline reproduces the frozen S2 X2 all-pairs count (180 certificates, 2 reversed vs W1-F12).
* **D2 (supplementary grouping).** Group coverage by heavy-atom size band (the grouping of C_size) was added to the
  group tables after the first run. It does not enter any verdict.
* **D3 (clarification of §5.3, fixed in code before the first run).** "Minimum graph coverage over groups" is
  computed over the composition classes for both C_comp and C_size. The size-band minimum is reported
  supplementarily (D2).
* No method, parameter, group definition, threshold or survival rule was changed after the first run.
