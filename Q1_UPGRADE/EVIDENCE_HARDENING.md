# Evidence hardening - Phase 1 detail

Goal: move every headline number from "stored-output verified" to "independently reproduced", and make the
package reproducible from a clean checkout. Evidence references are repository documents.

## 1. Certification rule recomputation (Q1-010)

- **Gap:** `FINAL_EVIDENCE_VERDICT.md` section 4 - the per-edge `cert` indicator is stored; only the sums were
  rechecked. The certification *rule* (`cert` from `dhat`, `bound`, threshold) was never recomputed.
- **Action:** load `analysis/STAGE1_AUDIT/results/a2_cert_*.npz`, recompute `cert = |dhat| > bound` (and the wrong
  indicator against the reference gap), compare elementwise with the stored fields, record the exact-match count.
- **Done when:** 1,534/1,534 edges match for every model, or every mismatch is explained and the manuscript
  updated.

## 2. Nested draw x split sensitivity (Q1-011)

- **Gap:** the +65 result and its p-value are conditional on one training subsample and one CAL/TEST split. The
  calibration bootstrap gives +93 [-25, 244] with frac_le_0 = 0.1405, which includes zero.
- **Action:** repeat the exact sign-flip test under a nested resampling of training draws x CAL/TEST splits
  (pre-specify the number of replicates), report the distribution of the Q1-B0 difference and p-values.
- **Done when:** the manuscript reports both the conditional [39, 92] CI and the unconditional interval, with an
  explicit statement of what each measures.

## 3. Mean-field equivalence framing (Q1-012)

- **Gap:** Q1-MF = -6, exact p = 0.6224. No equivalence margin exists anywhere in the project, so "no
  statistically discernible difference" is the only defensible wording - equivalence cannot be claimed.
- **Action:** either pre-specify a smallest effect of interest (e.g., in certified pairs) and run a TOST-style
  equivalence test, or lock the non-equivalence wording and remove any residual equivalence phrasing.
- **Done when:** one of the two is committed and consistent across abstract, results and discussion.

## 4. Coverage audit (Q1-013)

- **Gap:** B4 fingerprint kernel graph coverage 0.906 (< 0.95 nominal, CP upper limit 0.944); decision-aligned
  mean-field coverage 0.9218 invalidates that comparison; QGD-Delta coverage 0.961.
- **Action:** sensitivity table showing how conclusions change when under-covered rows are excluded.

## 5. Data-matched baseline (Q1-014)

- **Gap:** gradient boosting used 34,610 training molecules vs 8,000 for the kernel models (4.33x).
- **Action:** re-run at 8,000 molecules if the pipeline allows, otherwise state the asymmetry in every place the
  615 number appears.

## 6. Self-contained package (Q1-015)

- **Gap:** `QGD_DELTA_REPRODUCIBLE_V2` has empty `data/`, `tests/`, `outputs/logs/`; scripts hard-code
  `C:\tmp\...`; per-edge CSV and `a2_cert_*.npz` are not included; no README/run guide at the root
  (`SUBMISSION_READINESS_CHECKLIST.md` section 5).
- **Action:** relative paths, bundle the per-edge observations, add tests and logs, write a run guide, and verify
  on a clean checkout (a fresh clone of this repo is the natural starting point).
- **Done when:** `python scripts/reproduce_all.py` exits 0 from a clean clone and regenerates the headline table.

## 7. Archive DOI and data availability (Q1-016)

- **Action:** archive the final package on Zenodo; write the data-availability statement covering QM9 and
  MultiXC-QM9 licensing (public sources, not redistributed), with the DOI in the manuscript.

## 8. Full pipeline re-execution (Q1-017)

- **Gap:** upstream reference data (QM9 / G4(MP2)) is not bundled; the full pipeline has not been re-executed end
  to end in the audited sessions.
- **Action:** if data access permits, re-run from raw inputs and commit the log; otherwise record the limitation
  explicitly in the manuscript (already partly done in section 10).
