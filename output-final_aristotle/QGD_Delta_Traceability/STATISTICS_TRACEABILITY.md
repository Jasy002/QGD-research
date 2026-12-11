# QGD-Δ — Statistics traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Every statistic of the primary analysis is traced as STATISTIC → SCRIPT → FUNCTION → INPUT → OUTPUT →
MANUSCRIPT LOCATION. As an arithmetic read-back (no new experiment, no resampling), the audit re-enumerated the exact
sign-flip null distribution and the Holm adjustment from the committed per-edge certificate table
`results/main_results/test_edge_certificates.csv`, using the same dynamic-programming enumeration as
`src/statistics.py::exact_signflip`.

| Statistic | Script | Function | Input | Output (value read at generation) | Manuscript |
|---|---|---|---|---|---|
| 95% CI of QGD-Δ − B0 (graph-cluster percentile bootstrap, 10⁴ resamples, seed 20260929 + 99) | `scripts/reproduce_main_result.py` (orig. `analysis/QML/scripts/qml_eval.py`) | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61` | per-graph certificate differences (181 graphs) | `results/statistics/main_tests.json` → tests.GFN2-xTB.B0.ci95 = [39.0, 92.0] (original `qml_results.json`: [39.0, 92.0]) | Abstract, §4.1, Table 2 notes, Figure 3 |
| Raw statistical test (historical Monte-Carlo sign-flip, 10⁴ sign vectors, add-one) | same | same | same | p_perm = 9.999e-05 = 1/10,001 (the floor) | §3.14 |
| Exact sign-flip calculation | `scripts/reproduce_main_result.py`; `scripts/exact_signflip_check.py` | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:20` | frozen-layer certificates (main_tests) / independent-layer `a2_cert_*.npz` (exact_signflip) | raw p = 2.195e-06 (main_tests) = 2.195e-06 (exact_signflip) | §3.14, §4.1 (F05), Table 2 notes |
| Permutation count | same | same | m = graphs with d_g ≠ 0 | exact: all 2^90 sign patterns (m = 90); historical: 10,000 random sign vectors | §3.14 |
| Holm correction | same | `QGD_Delta_Reproducibility/src/statistics.py:53`; `analysis/QML/scripts/qml_eval.py:73` | the five raw p-values {B0, B3, B4, B5MF, B5WL} | running-max step-down; family from `config/main_config.yaml` → statistics.holm_family | §3.14 |
| Exact Holm-adjusted p (QGD-Δ − B0) | same | same | same | 4.391e-06 (main_tests) = 4.391e-06 (exact_signflip) = 4.391e-06 (blueprint copy) | Abstract (F04), §4.1 (F05), Table 2, Table 6, Figure 3 |
| Historical permutation-floor p | `analysis/QML/scripts/qml_eval.py` (historical) | `analysis/QML/scripts/qml_eval.py:61` + `analysis/QML/scripts/qml_eval.py:73` | 10⁴ MC p-values | Holm p = 0.0005 (`qml_results.json`); floor 0.0005000; reported 0.0005 | §3.14, §4.1 (F06), Table 2 notes, Table 6 |
| Stage-1 high-resolution record | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` | — (module-level blocks) | same certificate vectors | 10⁶ sign flips: p ≤ 1e-06 (floor); 10⁵ bootstrap CI [39.0, 91.0] | not quoted as a primary value |
| Descriptive exact binomial p (0 vs 2 incorrect) | `a3_statistics.py` | — | incorrect-certificate counts | 0.5 | §3.14 (F12) |
| Clopper–Pearson graph coverage | `scripts/reproduce_main_result.py` | `analysis/E1/scripts/e1_common.py:28` | covered graphs / 181 | e.g. QGD-Δ [0.9219427654606738, 0.9843119815522545] | §3.11, Tables 2–3 |

## Arithmetic read-back of the exact tests (all five comparators)


| Comparator | raw p (main_tests.json) | raw p (exact_signflip.json) | raw p (blueprint json) | raw p re-enumerated from the certificate table | Holm p (main_tests.json) | Holm p recomputed | Result |
|---|---|---|---|---|---|---|---|
| B0 | 2.195e-06 | 2.195e-06 | 2.195e-06 | 2.195e-06 (m = 90 graphs, 2^90 sign patterns) | 4.391e-06 | 4.391e-06 | agree |
| B3 | 6.095e-36 | 6.095e-36 | 6.095e-36 | 6.095e-36 (m = 137 graphs, 2^137 sign patterns) | 3.048e-35 | 3.048e-35 | agree |
| B4 | 6.915e-21 | 6.915e-21 | 6.915e-21 | 6.915e-21 (m = 118 graphs, 2^118 sign patterns) | 2.075e-20 | 2.075e-20 | agree |
| B5MF | 0.6224 | 0.6224 | 0.6224 | 0.6224 (m = 61 graphs, 2^61 sign patterns) | 0.6224 | 0.6224 | agree |
| B5WL | 3.15e-24 | 3.15e-24 | 3.15e-24 | 3.15e-24 (m = 118 graphs, 2^118 sign patterns) | 1.26e-23 | 1.26e-23 | agree |


## Why the historical and exact values differ (provenance)

The two values come from the same statistic, Σ_g d_g over the 181 graphs, and the same data; they differ only in how the
null distribution is evaluated.

* Historical: 10⁴ random sign vectors with the add-one estimate (qml_eval.py). The smallest attainable raw p is
  1/10,001 = 9.999e-05. Four of the five comparators sat at this floor, so Holm's running maximum gives
  5 × 1/10,001 = 0.0005 → printed 0.0005. This is an upper bound set by the
  simulation resolution, not an estimate.
* Exact: full enumeration of the 2^m sign patterns (m = 90 non-zero graphs for B0) gives raw p = 2.2e-06 and Holm p =
  4.39e-06. The manuscript reports the exact values as primary and labels the historical one.
* CI: [39, 92] (10⁴ bootstrap resamples; `qml_eval.py`, package `main_tests.json`) versus [39, 91] (10⁵ resamples;
  `a3_statistics.json`). This is a resampling-resolution difference; the manuscript uses the frozen-procedure value.
  Not a conflict.
* QGD-Δ − MF: exact p 0.6224 versus the Stage-1 10⁶-flip estimate 0.6221. The difference is
  within Monte-Carlo error (see Part B of `PAPER_TO_CODE_TRACEABILITY.md`, REG-033).
