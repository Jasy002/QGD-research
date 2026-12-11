# Q1-010 - Certification-rule recomputation

**Date:** 2026-12-11
**Status:** PASS - 0 mismatches across 12 stored observation files (18,408 edge records)
**Script:** `Q1_UPGRADE/scripts/q1_010_recompute_cert.py`
**Raw output:** `Q1_UPGRADE/results/q1_010_cert_recompute.json`

## Why this task existed

`FINAL_EVIDENCE_VERDICT.md` (section 4) and `SUBMISSION_READINESS_CHECKLIST.md` (item 1.9) recorded the one
remaining Class-A gap: the per-edge certificate indicators (`cert`, `wrong`, `cov`) are stored in the `.npz`
files, and earlier audits only re-summed them - the certification *rule* itself was never recomputed from
`dhat`, `bound` and the reference gap.

## Method

Rule taken verbatim from `QGD_Delta_Reproducibility/src/certification.py`:

```
cert  = |dhat| > bound
wrong = cert & ~((sign(dhat) == sign(dref)) & (dref != 0))
cov   = s <= bound
```

For every `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` file, the script loads `dhat`, `dref`, `bound`, `s`
and the stored indicators, recomputes the three indicators elementwise, and compares them exactly.

## Results

| Model | Edges | cert stored / recomputed | cert mism | wrong stored / recomputed | wrong mism | cov stored / recomputed | cov mism | main_results n_cert / n_wrong |
|---|---|---|---|---|---|---|---|---|
| B0 | 1534 | 287 / 287 | 0 | 2 / 2 | 0 | 0.992177 / 0.992177 | 0 | 287 / 2 |
| B3 | 1534 | 615 / 615 | 0 | 0 / 0 | 0 | 0.994133 / 0.994133 | 0 | 615 / 0 |
| B4 | 1534 | 505 / 505 | 0 | 1 / 1 | 0 | 0.986962 / 0.986962 | 0 | 505 / 1 |
| B5MF | 1534 | 358 / 358 | 0 | 0 / 0 | 0 | 0.990874 / 0.990874 | 0 | 358 / 0 |
| B5WL | 1534 | 523 / 523 | 0 | 0 / 0 | 0 | 0.994785 / 0.994785 | 0 | 523 / 0 |
| CTRL_randfeat | 1534 | 208 / 208 | 0 | 2 / 2 | 0 | 0.993481 / 0.993481 | 0 | 208 / 2 |
| CTRL_shuffled | 1534 | 200 / 200 | 0 | 3 / 3 | 0 | 0.992829 / 0.992829 | 0 | 200 / 3 |
| Q1 | 1534 | 352 / 352 | 0 | 0 / 0 | 0 | 0.993481 / 0.993481 | 0 | 352 / 0 |
| Q1_analog | 1534 | 307 / 307 | 0 | 0 / 0 | 0 | 0.988918 / 0.988918 | 0 | - |
| Q1_shots100 | 1534 | 228 / 228 | 0 | 1 / 1 | 0 | 0.988266 / 0.988266 | 0 | - |
| Q1_shots1000 | 1534 | 246 / 246 | 0 | 1 / 1 | 0 | 0.998044 / 0.998044 | 0 | - |
| Q1_shots10000 | 1534 | 321 / 321 | 0 | 1 / 1 | 0 | 0.992177 / 0.992177 | 0 | - |

**Total: 12 files, cert mismatches 0, wrong mismatches 0, cov mismatches 0.**

## Verdict

- The stored certificate indicators are exactly the certification rule applied to the stored per-edge inputs.
  The 287 / 352 / 358 / 523 / 505 / 615 counts and the 2 / 0 / 0 / 0 / 1 / 0 wrong counts are now Class A
  (recomputed from inputs), not merely stored-value checks.
- Item 1.9 of `SUBMISSION_READINESS_CHECKLIST.md` ("Certification rule recomputed from dhat/bound/threshold")
  can move from **NOT DONE** to **PASS**.

## Limits (what this does not establish)

- It verifies the indicator derivation from the stored per-edge arrays. It does not re-derive the conformal
  quantile `q` or the scale model `sigma` from raw features - that needs the upstream pipeline (see Q1-017).
- It does not verify `dhat` or `dref` themselves against the reference calculations.
- Observation: `Q1_shots1000.npz` stores 246 certificates. This is a stored value for the equal-shot observation
  set; it is not automatically the "historical unseeded single draw 246" discussed in the manuscript, and the
  two must not be conflated without checking the producing script.
