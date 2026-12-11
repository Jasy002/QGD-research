# Stage 1 source reconciliation (forensic only)

**Scope.** This is a source-level reconciliation of Stage 1 evidence that already exists. No experiment was run, re-run or
re-tuned to produce this document, and no Stage 1 file was modified. The recorded files are treated as authoritative.

**Searched.** Every file under:
* `analysis/STAGE1_AUDIT/`: reports, scripts, `results/*.json`, `results/*.npz` file names, and the
  `rerun1/` and `rerun2/` logs and JSONs;
* `analysis/QML/`: the original recorded pipeline, `results/qml_results.json`, scripts and reports;
* `analysis/MANUSCRIPT/`.

The search looked for each disputed value, both as a whole word in text and as any numeric leaf of any JSON file, and for
the phrases "no-dynamics", "24-number", "24 numbers" and "24-dim". The full git history was also searched with a pickaxe
search for `"n_cert": 291`, `"n_cert": 232`, `"n_cert": 253`, "no-dynamics" and "24-number".

**Timing note (transparency).** Your instruction not to start Stage 2 before this reconciliation arrived **after** the
Stage 2 experiments had already been run. They were run under the interim policy announced in the question: keep both sets
of numbers exactly as recorded, flag the difference, and do not use the 392 as the Stage 2 no-dynamics control. No Stage 2
experiment, gate or decision used the brief's 392 or the brief's six-draw list as an input (see §3). This reconciliation
therefore does not change any Stage 2 number or the Stage 2 status. It only fixes the provenance labels that the Stage 2
documents attach to these two Stage 1 claims.

---

## 1. Discrepancy 1: the "no-dynamics 24-number classical representation = 392 certificates"

### Competing values

| Claimed / recorded quantity | Value | Where | What it actually is |
|---|---|---|---|
| Brief, Stage 1 finding 10: "no-dynamics 24-number classical representation" | 392 | Stage 2 brief only | no matching run in any file (see below) |
| Only occurrence of the integer 392 in any Stage 1 or recorded-pipeline result file | 392 | `analysis/QML/results/qml_results.json` → `models/B5WL_gridx/GFN2-xTB/GM/cert_beyond_2B_frozen` (the same value appears in `STAGE1_AUDIT/results/rerun1/` and `rerun2/qml_results.json`) | **Not** a certificate count and **not** a no-dynamics model. It is a secondary field of the exploratory extended-grid **Weisfeiler–Lehman graph kernel** (B5-WL, `_gridx`). It counts certificates on pairs with \|Δ\| ≤ 2·B_frozen. That model's certificate count is `n_cert = 434`. The field is computed in `analysis/QML/scripts/qml_eval.py`, line 51 |
| Closest genuine Stage 1 classical no-dynamics control | 353 (2 wrong, coverage 0.934) | `STAGE1_AUDIT/results/a5_failure_first.json` → `COMP_descriptor_rbf`; script `a5_failure_first.py` (COMP block) | RBF-KRR on **11** composition/bond-count descriptors: nC, nH, nN, nO, nF, b1, b2, b3, ba, rings, heavy |
| Stage 1 interaction-off control | 418 (1 wrong, coverage 0.928) | `a5_failure_first.json` → `Q1_U0_noninteracting`; features `STAGE1_AUDIT/features_U0.npz` | the QGD map with U = 0, i.e. single-spin dynamics. It has **time evolution**, so it is not a no-dynamics control |

### Provenance and configuration

* No Stage 1 script builds a 24-dimensional descriptor. No results file has a model whose `n_cert` is 392. Neither
  "no-dynamics" nor "24-number" appears anywhere in the git history before the Stage 2 protocol commit (a3cd077), and
  there it appears only as quotations of the brief.
* So no implementation, configuration or descriptor list for a "24-number, 392" run can be recovered from the project.

### Resolution and final status

**392 (no-dynamics 24-number representation): UNVERIFIED. It is not used as evidence.**

The only 392 in the recorded files is an unrelated secondary field of the WL-kernel model. It is **not** identified with
the brief's claim, because it differs in model, dimension and quantity. The files cannot tell whether the brief's 392 came
from a run outside this project or from a transcription error, so no cause is asserted.

Stage 2's ND24 control is an independently pre-registered no-dynamics descriptor (protocol §5, `s2_common.nd24`). It has
never been claimed to be the 392 representation.

---

## 2. Discrepancy 2: the training-draw values

### Recorded draws (authoritative)

All seven are Q1 (QGD-Δ) fits. They share one configuration:
* the fixed TRAIN pool `train_idx`;
* an 8,000-molecule TRAIN subsample;
* re-tuning on the pre-registered RBF grid;
* the frozen CAL/TEST split and the independent Stage 1 decision layer;
* GFN2-xTB → G4(MP2) target and 1,534 test pairs.

Only the TRAIN subsample seed differs. Subsample seed j is drawn with
`np.random.default_rng(20260929 + 100 + j).choice(train_idx, 8000, replace=False)`, as in `a5_failure_first.py` (line 98)
and `a5b_subsample_seeds.py` (line 15).

| Draw ID | Recorded Q1 certificates (wrong) | Source file → key | Seed / configuration | Selected (γ, λ) | Status |
|---|---|---|---|---|---|
| frozen | 352 (0) | `analysis/QML/results/qml_results.json` → `models/Q1`; re-fit in `STAGE1_AUDIT/results/a5_failure_first.json` → `Q1_retuned` (feature max \|diff\| vs stored 2e-10) | frozen subsample, `SEED = 20260929` | (0.25, 0.01) | **VERIFIED**, the recorded primary result |
| audit seed 1 | 335 (0) | `a5_failure_first.json` → `Q1_seed1` | rng seed 20261030 | (0.25, 0.01) | **VERIFIED (recorded)** |
| audit seed 2 | 272 (5) | `a5_failure_first.json` → `Q1_seed2` | rng seed 20261031 | (0.25, 0.001) | **VERIFIED (recorded)** |
| audit seed 3 | 233 (2) | `a5b_subsample_seeds.json` → `seed3/Q1` | rng seed 20261032 | (0.25, 0.001) | **VERIFIED (recorded)** |
| audit seed 4 | 136 (1) | `a5b_subsample_seeds.json` → `seed4/Q1` | rng seed 20261033 | (0.25, 0.001) | **VERIFIED (recorded)** |
| audit seed 5 | 257 (0) | `a5b_subsample_seeds.json` → `seed5/Q1` | rng seed 20261034 | (0.25, 0.001) | **VERIFIED (recorded)** |
| audit seed 6 | 252 (1) | `a5b_subsample_seeds.json` → `seed6/Q1` | rng seed 20261035 | (0.25, 0.001) | **VERIFIED (recorded)** |

The summary is in `STAGE1_AUDIT/results/a5c_subsample_summary.json`: n = 7, mean 262.4, SD 71.1, range 136–352, 2 of 7
draws above B0 = 287.

### The brief's six values traced

| Brief value | Found in the recorded files as a Q1 training-draw result? | Every recorded occurrence of the integer in the Stage 1 or recorded-pipeline trees | Status |
|---|---|---|---|
| 352 | **yes**: the frozen draw | as above | **VERIFIED** (the same value as the frozen draw) |
| 291 | no | none in `STAGE1_AUDIT/` or `QML/`. Elsewhere it occurs only as unrelated counts in other studies (`analysis/S1/results/s1_qm9_final.json`, `n_new`) and in literature metadata | **UNVERIFIED** |
| 277 | no | `STAGE1_AUDIT/results/rerun2/qml_results.json` → `models/Q1_shots1000/.../n_cert`, together with `rerun2/qml_secondary_tests.json` and `rerun2/run2.log` line 162. This is the **1,000-shot finite-shot** Q1 result of from-scratch rerun 2, **not** a training draw. It has the same frozen TRAIN subsample, and its sampling noise is not reproducible because of the `hash()` seeding | **UNVERIFIED as a training draw.** It matches a *different* recorded quantity |
| 232 | no | none in `STAGE1_AUDIT/` or `QML/`. It occurs only as unrelated counts in the separate S1 study (`s1_qm9_final.json`) | **UNVERIFIED** |
| 347 | no | `analysis/QML/results/qml_results.json` (also in rerun1 and rerun2) → `models/B4_n500/PBE/SZ/PE/n_cert`. This is the **fingerprint baseline** trained on 500 molecules for a **different target** (PBE/SZ), **not** QGD-Δ | **UNVERIFIED as a training draw.** It matches a *different* recorded quantity |
| 253 | no | none in `STAGE1_AUDIT/` or `QML/`. It occurs only in unrelated files: `analysis/EXTENSION/results/ext_results.json`, the `MANUSCRIPT/MS_TABLES.md` E-support column, and literature metadata | **UNVERIFIED** |

### Cause classification

| Candidate cause | Supported by the files? |
|---|---|
| (a) multiple experiment batches | **No evidence.** There is exactly one Stage 1 batch of training-draw experiments (seeds 1–2 in `a5`, seeds 3–6 in `a5b`), and no second batch or log exists, including in git history |
| (b) reporting / transcription error | **Consistent with the files, but not provable from them.** One of the six values equals the frozen draw. Two equal *other* recorded quantities (a finite-shot rerun and a fingerprint baseline). Three are absent |
| (c) different configurations | cannot be assessed, because no configuration for the brief's values exists in the project |
| (d) different datasets / splits | cannot be assessed, for the same reason |
| (e) other documented cause | none is documented |

### Resolution and final status

* **The repository's seven-draw set (352, 335, 272, 233, 136, 257, 252) is VERIFIED.** Every value traces to a recorded
  output, a fixed seed and a configuration.
* **The brief's six-draw set (352, 291, 277, 232, 347, 253) is UNRESOLVED/UNVERIFIED as a set.** 352 is verified. 277 and
  347 exist only as *different* quantities. 291, 232 and 253 cannot be traced. The brief's set is preserved verbatim in the
  Stage 2 protocol (frozen list, item 8) and is **not** used as evidence.
* Neither set was chosen on favourability. Both sets lead to the same qualitative Stage 1 conclusion, namely large
  training-draw variability with the frozen 352 at or near the top: the brief's list has mean 292, SD 49; the recorded set
  has mean 262, SD 71.

---

## 3. Effect on Stage 2 (no re-analysis performed)

* **The Stage 2 no-dynamics control (ND24)** was defined and pre-registered independently in protocol §5. It was never
  calibrated against, compared with or tuned towards 392.
* **The Stage 2 training-draw analysis** uses its own 20 pre-specified draws (seeds stored in `results/main/`). Neither
  Stage 1 list enters any statistic, gate, contrast or the Stage 2 status.
* **The Stage 2 documents** (`STAGE2_RESULTS.md`, `STAGE2_DECISION.md`) previously referred to "Stage-1 finding 10
  (no-dynamics 392)" as a Stage 1 result. Those references now point to this file and label 392 **UNVERIFIED**.
* **The Stage 2 final status (E)** is unaffected.

## 4. Final status summary

| Item | Final status |
|---|---|
| No-dynamics 24-number representation = 392 | **UNVERIFIED**: not traceable to any recorded run and not used as evidence |
| Which 24 descriptors | **Not recoverable** from the project |
| Seven recorded training draws (352, 335, 272, 233, 136, 257, 252) | **VERIFIED** (sources and seeds above) |
| Brief's six draws (352, 291, 277, 232, 347, 253) | **UNRESOLVED**: 352 verified; 277 and 347 match different quantities; 291, 232 and 253 untraceable. Preserved, not used as evidence |
