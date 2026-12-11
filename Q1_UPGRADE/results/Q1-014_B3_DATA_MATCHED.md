# Q1-014 - Data-matched gradient-boosting baseline

**Date:** 2026-12-12
**Status:** DONE - B3 re-run on the same 8,000-molecule training subsample as the kernel models.
**Script:** `Q1_UPGRADE/scripts/q1_014_b3_data_matched.py`
**Raw output:** `Q1_UPGRADE/results/q1_014_b3_data_matched.json`, predictions in `preds_B3_sub8k.npz`

## Method

`analysis/QML/scripts/qml_main.py::run_b3` was replicated verbatim (same `HistGradientBoostingRegressor`
settings: 600 iterations, lr 0.1, 63 leaves, early stopping on 10%, seed QSEED; same RDKit descriptor +
Morgan-count features; same per-level fits and cross-fitted edge predictions), with the only change being
`trainm = sub` (the 8,000-molecule subsample, seed 20260929) instead of all 34,610 TRAIN molecules. The
unchanged frozen B0 decision layer then counted certificates. Nothing in `analysis/` was modified.

**Validation:** the same evaluation path with `g = 0` reproduces the stored frozen B0 exactly -
**287 certificates, 2 wrong, graph coverage 0.9337** - so the pipeline used here is the frozen one.

## Results (GFN2-xTB, frozen TES T split)

| Model | Training molecules | Certified | Wrong | Graph coverage |
|---|---|---|---|---|
| B0 | - | 287 | 2 | 0.934 |
| QGD-Δ (Q1) | 8,000 | 352 | 0 | 0.961 |
| Mean-field | 8,000 | 358 | 0 | 0.928 |
| WL kernel | 8,000 | 523 | 0 | 0.961 |
| Fingerprint kernel | 8,000 | 505 | 1 | 0.906 |
| **Gradient boosting, data-matched (new)** | **8,000** | **501** | **0** | **0.956** |
| Gradient boosting, full (stored) | 34,610 | 615 | 0 | 0.956 |

## Interpretation

- At an equal training budget the gradient-boosting advantage shrinks from +263 to **+149** certificates
  over QGD-Δ, but remains large: **501 vs 352**.
- Data-matched B3 (501) is slightly *below* the data-matched, valid WL kernel (523). The stored 615 partly
  reflects its 4.3x larger training set.
- The paper's conclusion "classical learners certified more pairs" is unchanged and now survives full
  data-matching; the 4.3x caveat can be replaced by this matched number if the authors choose to add it.

## Not done

- The new number is not yet in the manuscript: it is a new result and must go through the evidence
  registry before it can be printed (the consistency audit rejects unregistered numbers). Author decision.
