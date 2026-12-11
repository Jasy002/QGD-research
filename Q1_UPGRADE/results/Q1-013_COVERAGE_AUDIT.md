# Q1-013 - Coverage audit

**Date:** 2026-12-11
**Status:** PASS - all stored graph coverages reproduced exactly; both under-coverage effects quantified.
**Script:** `Q1_UPGRADE/scripts/q1_013_coverage_audit.py`
**Raw output:** `Q1_UPGRADE/results/q1_013_coverage_audit.json`

## Method

Graph coverage = fraction of the 181 formula graphs with no violated edge, recomputed directly from the stored
per-edge `cov` and `inv` arrays (`a2_cert_*.npz`). Clopper-Pearson 95% intervals from the exact Beta distribution.
Stored values read from `main_results.json`.

## Graph coverage (recomputed, Class A)

| Model | Graphs | Graph coverage | Stored | CP 95% | Edge coverage | Valid at 0.95? |
|---|---|---|---|---|---|---|
| B0 | 181 | 0.9337 | 0.9337 | [0.887, 0.965] | 0.9922 | yes |
| Q1 | 181 | 0.9613 | 0.9613 | [0.922, 0.984] | 0.9935 | yes |
| B5MF | 181 | 0.9282 | 0.9282 | [0.880, 0.961] | 0.9909 | yes |
| B5WL | 181 | 0.9613 | 0.9613 | [0.922, 0.984] | 0.9948 | yes |
| B4 | 181 | 0.9061 | 0.9061 | [0.854, **0.944**] | 0.9870 | **NO** |
| B3 | 181 | 0.9558 | 0.9558 | [0.915, 0.981] | 0.9941 | yes |

All six stored values match to 1e-12. B4 is the only model whose CP upper limit falls below the 0.95 target.

## Sensitivity analysis

| Item | Evidence | Consequence | Does the conclusion survive without it? |
|---|---|---|---|
| B4 fingerprint under-coverage | graph coverage 0.906, CP upper 0.944 < 0.95 | The B4 comparison (505 vs Q1 352, Holm p = 2.07e-20) is not valid at nominal coverage; qualify or exclude. | **Yes** - "classical learners certify more" survives via B5WL (523, coverage 0.961) and B3 (615, coverage 0.956). |
| Decision-aligned (PD-CV) mean-field coverage gate | MF PD mean graph coverage **0.9218** < 0.95 (Q PD 0.9464); `validity_gate_recorded = false` | The PD-CV comparison Q (382.9) vs MF (377.95) is invalid; the 20/20-above-B0 statement for Q holds but is not attributable to QGD-Delta. | **No** - the decision-aligned comparison must be dropped or reported as invalid. |
| Q1 frozen graph coverage | 0.9613, CP [0.922, 0.984] | Q1 coverage is consistent with the 0.95 target; the certification layer is valid on this split. | n/a |

## Verdict

- Graph coverage: **Class A** for all six models, exact match with the stored values.
- The manuscript's current framing (B4 caveat, PD-CV invalidity) is corroborated.
- The PD-CV row is a genuine finding: decision-aligned selection raises MF above its coverage gate, so no
  quantum-attribution claim can rest on it.

## Limits

- Coverage recomputed from stored per-edge `cov`; the upstream residual/scale-model derivation is not re-run
  (see Q1-017).
- The PD-CV mean-field coverage (0.9218) is a stored Stage-2 value (Class C): per-draw graph coverage is not
  bundled in the repository.
