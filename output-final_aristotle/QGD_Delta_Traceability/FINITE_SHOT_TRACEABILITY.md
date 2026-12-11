# QGD-Δ — Finite-shot traceability (setups A, B, C kept separate)

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** Manuscript §3.15 was
> corrected (former conflict C-2): in setups B and C only model training uses exact features; calibration and
> deployment both use shot-estimated features of the same realisation. Setup C is now registered in
> `config/experiment_registry.yaml` (E14), `config/seeds.yaml` (finite_shot.setup_C_stage2_draw_models_deployed_on_shots),
> `docs/EXPERIMENT_REGISTRY.md` and `docs/FINITE_SHOT_REGISTRY.md` (former gap G-03). No finite-shot number, seed or
> result file was changed; setups A, B and C remain separate.

Three finite-shot setups are reported. They answer different questions and are kept **completely separate**
here. No number is pooled across setups. The historical value 246 is documented separately at the end. All
values are read from the committed per-realisation records when this file is generated; each summary is recounted
from those records.

Shot sampling for all setups: `analysis/QML/scripts/qgd.py:164` (multinomial counts → empirical distribution;
no readout noise in A/B/C). Reference line B0 = 287 certificates.

## SETUP A — trained AND deployed on shot-estimated features

| Field | Trace |
|---|---|
| Training regime | KRR refitted on 1,000-shot features of the 8,000 training molecules, hyper-parameters fixed at the noiseless selection (m, λ) = (0.25, 0.01) (`analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:25`) |
| Deployment regime | shot features for every certification-edge molecule (13,974 molecules sampled) |
| Shot count | 1,000 per evolution time |
| Seed policy | `default_rng([20260929, i, 7000 + r, 1000])`, i = molecule index, r = 0…9 (`analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:36`); `config/seeds.yaml` → finite_shot.setup_A_trained_and_deployed_on_shots |
| Number of runs | 10 |
| Mean ± SD | 242.9 ± 26.0 (recount 242.9 ± 26.0); range 196–281 |
| Incorrect-certificate rate | 6 of 2,429 = 0.25% (recount 6/2429) |
| Runs below B0 | 10/10 |
| Source result file | `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` → `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` |
| Generation script | `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py` (original); package `scripts/reproduce_finite_shot.py` → `QGD_Delta_Reproducibility/src/finite_shot.py:28` |
| Experiment definition | package registry E8_finite_shot_setup_A (post hoc) |
| Manuscript | §3.15, §6; Table 5 (row A); Figure 5a |
| Traced claims | FS-A1: VERIFIED |

Individual runs (from `a4_finite_shot_repeats.json` → repeats):


| Realisation r | Certified | Incorrect | Graph coverage | Seed vector |
|---|---|---|---|---|
| 0 | 252 | 1 | 0.967 | [20260929, i, 7000, 1000] |
| 1 | 248 | 0 | 0.989 | [20260929, i, 7001, 1000] |
| 2 | 224 | 0 | 0.978 | [20260929, i, 7002, 1000] |
| 3 | 196 | 1 | 0.978 | [20260929, i, 7003, 1000] |
| 4 | 220 | 0 | 0.961 | [20260929, i, 7004, 1000] |
| 5 | 281 | 1 | 0.950 | [20260929, i, 7005, 1000] |
| 6 | 225 | 0 | 0.972 | [20260929, i, 7006, 1000] |
| 7 | 257 | 1 | 0.972 | [20260929, i, 7007, 1000] |
| 8 | 256 | 0 | 0.972 | [20260929, i, 7008, 1000] |
| 9 | 270 | 2 | 0.961 | [20260929, i, 7009, 1000] |


## SETUP B — exactly trained (frozen) model deployed on shot-estimated features

| Field | Trace |
|---|---|
| Training regime | the recorded frozen QGD-Δ model trained on EXACT features (8,000-molecule subsample, seed 20260929; m = 0.25, λ = 0.01) — no retraining |
| Deployment regime | shot features for every edge molecule: TRAIN-edge cross-fits (σ-model), CAL edges (calibration) and TEST edges (`analysis/STAGE2/scripts/s2_common.py:87`, `analysis/STAGE2/scripts/s2_run.py:47`). Only model training uses exact features. Manuscript §3.15 now states this (corrected wording; former conflict C-2) |
| Shot count | 1,000 (20 realisations) and 10,000 (10 realisations) |
| Seed policy | `default_rng([20261001, 3, shots, rep, i])` (`analysis/STAGE2/scripts/s2_common.py:40`); recorded per run in `seed`; all runs match: **True** |
| Number of runs | 20 at 1,000 shots; 10 at 10,000 shots |
| Mean ± SD (1,000 shots) | 19.15 ± 7.8 (recount 19.15 ± 7.81 = 383/20); range 3–34 |
| Incorrect-certificate rate (1,000) | 58/383 = 15.1% |
| Mean ± SD (10,000 shots) | 39.9 ± 15.4; incorrect 24/399 = 6.0% |
| Single 100,000-shot diagnostic | 131 certified (1 incorrect), one realisation, `analysis/STAGE2/results/s2_fs1_engineering_check.json` (claim FS-B3) |
| Noiseless same code path | 352 certificates |
| Source result file | `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` → `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` |
| Generation script | `analysis/STAGE2/scripts/s2_shots_fs1.py` (original); package `scripts/reproduce_finite_shot.py` → `QGD_Delta_Reproducibility/src/finite_shot.py:40` |
| Experiment definition | package registry E9_finite_shot_setup_B (now with an explicit note on which features are exact); Stage-2 protocol §10 (FS1) |
| Manuscript | §3.15, §6; Table 5 (rows B); Figure 5b |
| Traced claims | FS-B1: VERIFIED; FS-B2: VERIFIED; FS-B3: VERIFIED |

Individual runs at 1,000 shots (certified / incorrect): 0: 32/9, 1: 26/2, 2: 12/3, 3: 18/4, 4: 18/3, 5: 16/2, 6: 24/5, 7: 29/3, 8: 34/8, 9: 3/0, 10: 27/1, 11: 16/2, 12: 24/3, 13: 13/5, 14: 17/2, 15: 18/4, 16: 17/1, 17: 11/0, 18: 17/0, 19: 11/1.
Individual runs at 10,000 shots: 0: 37/2, 1: 46/3, 2: 28/1, 3: 35/1, 4: 74/9, 5: 28/2, 6: 48/0, 7: 21/0, 8: 51/2, 9: 31/4.


## SETUP C — each Stage-2 training draw's exactly trained model deployed on shot-estimated features (Stage-2 FS2)

| Field | Trace |
|---|---|
| Training regime | for each training draw j = 0…19, that draw's own model trained on EXACT features, under both selection criteria |
| Deployment regime | one 1,000-shot realisation of the features of every edge molecule (TRAIN-edge, CAL, TEST) per draw (same `blocks_for` mechanism as setup B; only model training uses exact features — manuscript §3.15 now states this, former conflict C-2) |
| Shot count | 1,000 |
| Seed policy | `default_rng([20261001, 3, 1000, 1000 + j, molecule_index]); one realisation per training draw j`; recorded per draw as `shot_seed` in `main/dNN_<rep>.json` (`analysis/STAGE2/scripts/s2_main.py:22`) |
| Number of runs | 20 (one per training draw) per arm and representation |
| Source result file | `analysis/STAGE2/results/main/dNN_Q.json`, `dNN_C11+Q.json` (`arms.<arm>.shots[0]`) → `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS2 |
| Generation script | `analysis/STAGE2/scripts/s2_main.py` → `s2_run.py::run_one` (shots argument) and `analysis/STAGE2/scripts/s2_run.py:36`; package `scripts/extract_stage2_supplementary.py` |
| Experiment definition | Stage-2 protocol §10, FS2 (pre-specified). Registered in the repair: `config/experiment_registry.yaml` → E14_finite_shot_setup_C; `config/seeds.yaml` → finite_shot.setup_C_stage2_draw_models_deployed_on_shots; `docs/EXPERIMENT_REGISTRY.md` row E14; `docs/FINITE_SHOT_REGISTRY.md` section 'Setup C' (former gap G-03, closed) |
| Manuscript | §3.15, §6; Table 5c; Figure 5c |
| Traced claims | FS-C1: VERIFIED; FS-C2: VERIFIED; FS-C3: VERIFIED; FS-C4: VERIFIED |


| Model | Selection | Draws | Noiseless mean (same draws) | Shot mean ± SD (range) | Incorrect (pooled rate) | Below B0 | Seeds match | Recount | Per-draw shot certificates |
|---|---|---|---|---|---|---|---|---|---|
| Q | validation-loss | 20 | 257.5 | 11.6 ± 5.0 (3–21) | 70 (30.2%) | 20/20 | yes | agrees | 6, 14, 11, 12, 10, 21, 9, 9, 21, 9, 19, 12, 13, 3, 12, 8, 11, 17, 4, 11 |
| C11+Q | validation-loss | 20 | 344.9 | 11.7 ± 6.1 (4–26) | 47 (20.2%) | 20/20 | yes | agrees | 9, 11, 14, 6, 26, 6, 19, 6, 8, 4, 9, 6, 7, 12, 19, 11, 7, 19, 15, 19 |
| Q | decision-aligned (pipeline-selection arm) | 20 | 382.9 | 19.6 ± 9.7 (5–34) | 48 (12.2%) | 20/20 | yes | agrees | 9, 20, 14, 11, 32, 33, 11, 14, 32, 5, 10, 17, 29, 8, 17, 34, 17, 31, 19, 29 |
| C11+Q | decision-aligned (pipeline-selection arm) | 20 | 403.4 | 16.8 ± 7.4 (6–35) | 49 (14.6%) | 20/20 | yes | agrees | 9, 17, 16, 9, 26, 20, 17, 20, 29, 7, 10, 6, 35, 16, 19, 14, 22, 11, 14, 19 |


## Abstract statement spanning the three setups

"certification fell below B0 in all three finite-shot setups" (FS-ALL) is checked as three separate facts: setup A
10/10 runs below B0; setup B maximum 34 < 287 at 1,000 shots; setup C
20/20 and 20/20 draws below B0. No pooled number is formed.
Status: FS-ALL: VERIFIED.

## HISTORICAL FINITE-SHOT VALUE: 246

* Value: 246 certificates (1 incorrect), the single unseeded 1,000-shot run of the
  setup-A protocol reported in the historical conference-abstract draft.
* Origin: `analysis/QML/scripts/compute_features.py::f_noise` seeded each molecule with
  `default_rng([QSEED, i, hash(mode) % 100000])` (`analysis/QML/scripts/compute_features.py:27`). Python's `str` hash is
  salted per interpreter (PYTHONHASHSEED), so this feature draw **cannot be regenerated**.
* What is reproducible: with the stored feature draw (`analysis/QML/data/features_noise.npz`) the Stage-1 audit
  reproduces the stored predictions and the 246 certificates (`a4_finite_shot_repeats.json` → reproduce_stored,
  max |Δ prediction| 2.1e-10). The sampling step itself cannot be re-run.
* Status: **HISTORICAL — NON-REGENERABLE** (evidence registry status HISTORICAL). The value lies inside the setup-A range
  196–281 and is not pooled with setup A. This audit made no attempt to recreate it.
* Manuscript: §3.15, §6, Table 5 notes (claim FS-H: VERIFIED).

## Documentation consistency of the finite-shot narratives

| File | Statement | Finding |
|---|---|---|
| `QGD_Delta_Reproducibility/src/finite_shot.py` (docstring) | "TWO DIFFERENT EXPERIMENTAL SETUPS"; "19.1 ± 7.8 … 15 %" | stale: setup C is missing and the rounded values differ from the raw-count values used in the manuscript (19.15; 15.1%) |
| `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py` (docstring) | "The two setups …" | setup C is produced by `extract_stage2_supplementary.py`, not by this script; not stated there |
| `QGD_Delta_Reproducibility/docs/FINITE_SHOT_REGISTRY.md` | setups A, B and C (setup C section added in the repair) | resolved |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py` | Table 5 title "two separate experimental setups" | correct for Table 5 itself; setup C is in Table 5c. The title can mislead a reader of the final manuscript |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py` | writes `fig5_finite_shot.png` (two panels) | **not** the manuscript Figure 5; the manuscript embeds `fig5_finite_shot_three_setups.png` from `generate_manuscript_supplement.py`. The package README (steps 8 and 13) now states this (former gap G-07, closed) |
