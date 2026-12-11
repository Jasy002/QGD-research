**Table 4b. Stage-2 instability diagnostics for QGD-Δ (pre-specified).**

| Diagnostic (Stage-2 protocol §8)       | Quantity                                                                           | QGD-Δ value [95% CI]                     | Reading                                                                       |
|:---------------------------------------|:-----------------------------------------------------------------------------------|:-----------------------------------------|:------------------------------------------------------------------------------|
| D1 hyper-parameter fixing              | SD(fixed modal hp) / SD(validation-loss selection)                                 | 0.91 [0.73, 1.03]                        | fixing the selected hyper-parameters barely reduces between-draw SD           |
| D2 ridge sensitivity (diagnostic only) | range of test certificates over the 6 λ values at the selected m (mean over draws) | 359 (min 305, max 396)                   | certification is very sensitive to the ridge level; never used for selection  |
| D3 calibration-sample size             | within-draw SD (500 CAL-graph bootstraps) vs across-draw SD                        | 53.4 vs 40.3                             | calibration-quantile variance is at least as large as training-draw variance  |
| H6 decision-aligned selection          | SD(PD-CV) / SD(MSE-CV); mean change PD − MSE                                       | 0.64 [0.42, 0.99]; +125.4 [103.9, 146.9] | a property of the selection rule, applied identically to every representation |

Source: results/stage2/stage2_supplementary.json (instability_Q), re-derived from analysis/STAGE2/results/s2_summary.json.
