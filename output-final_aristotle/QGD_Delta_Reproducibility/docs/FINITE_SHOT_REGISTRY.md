# Finite-shot registry

**Rule: setups A, B and C answer different questions. Their numbers are never pooled, averaged or plotted as one series.**

All finite-shot features are obtained by multinomial sampling of S shots per evolution time from the exact Born
distribution of the noiseless state vector (8 time points per molecule; `analysis/QML/scripts/qgd.py::sample_probs`).
No hardware noise model is used in any setup. The noiseless reference for the setup-A and setup-B code paths is 352
certificates (0 wrong); setup C is compared with the noiseless result of the same Stage-2 draw. The frozen certification baseline B0 (no Δ-model) certifies 287.

## Setup A — trained AND deployed on shot-estimated features

| Item | Value |
|---|---|
| Question | If the whole pipeline (tuning, training and deployment) only ever sees shot-estimated features, how many pairs are certified? |
| Original script | `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py` (seeded re-implementation of the recorded QML-stage protocol) |
| Recorded output | `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` |
| Package output | `results/finite_shot/finite_shot_setupA.json` (`scripts/reproduce_finite_shot.py`) |
| Shots | 1,000 per time point |
| Seeds | `default_rng([20260929, molecule_index, 7000 + rep, shots])`, rep = 0…9 |
| Molecules re-sampled | the 8,000-molecule training subsample and all certification-edge molecules (`features_noise.npz` index); other molecules keep exact features — they do not enter the certificate counts (audit finding, affects only an auxiliary envelope statistic) |
| Hyper-parameters | fixed at the stored noiseless QGD-Δ selection (γ multiplier 0.25, λ = 0.01), as in the recorded noise stage; the KRR model is refitted on the shot-estimated training features |
| Per-realisation certificates | 252, 248, 224, 196, 220, 281, 225, 257, 256, 270 |
| Per-realisation wrong | 1, 0, 0, 1, 0, 1, 0, 1, 0, 2 |
| **Summary** | **242.9 ± 26.0** (range 196–281; 95 % t-interval [224.3, 261.5]); 6 wrong in total (0.25 % of certificates); **10/10 realisations below B0 (287)** |
| Re-execution check | rep 0 regenerated during the close-out: 252 / 1 (identical) — `results/provenance/reproduce_finite_shot_rerun.log` |

### Historical value (not regenerable)

The historical conference-abstract draft reports **246** certificates for this protocol from a single run whose sampler seed was
`default_rng([20260929, i, hash(mode) % 100000])`. Python's `str` hash is salted per process, so this realisation cannot
be regenerated. The stored features do reproduce 246 (`analysis/QML/data/preds_Q1_shots1000.npz`). 246 lies inside the
seeded setup-A range (196–281). The manuscript reports 242.9 ± 26.0 as the reproducible estimate and mentions 246 only as
the historical value.

## Setup B — trained on EXACT features, deployed on shot-estimated features

| Item | Value |
|---|---|
| Question | If the recorded QGD-Δ model (trained on exact simulated features) is deployed on features estimated from S shots, how many pairs are certified? |
| Original script | `analysis/STAGE2/scripts/s2_shots_fs1.py` (Stage-2 experiment FS1) |
| Recorded output | `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` |
| Package output | `results/finite_shot/finite_shot_setupB.json` |
| Seeds | `default_rng([20261001, 3, shots, rep, molecule_index])` |
| Model | recorded frozen QGD-Δ model and hyper-parameters (no re-tuning) |
| Features used where | Only KRR training (8,000-molecule subsample) uses exact features. Every certification-edge molecule — TRAIN-edge cross-fits (scale model), CAL edges (calibration) and TEST edges (deployment) — receives shot-estimated features of the same realisation (`analysis/STAGE2/scripts/s2_common.py::needed_sets`, `s2_run.py::blocks_for`; Stage-2 protocol §10) |
| 1,000 shots, 20 realisations | certificates 32, 26, 12, 18, 18, 16, 24, 29, 34, 3, 27, 16, 24, 13, 17, 18, 17, 11, 17, 11 |
| **Summary (1,000 shots)** | **19.15 ± 7.8** (range 3–34); 58 wrong of 383 certificates (**15.1 %**); 20/20 below B0 |
| 10,000 shots, 10 realisations | **39.9 ± 15.4** (range 21–74); 24 wrong of 399 (6.0 %); 10/10 below B0 |
| Re-execution check | rep 0 (1,000 shots) regenerated: 32 / 9 (identical) |
| Rounding note | 383/20 = 19.15 exactly; the frozen record states 19.1 (two-decimal value rounded half-to-even). The manuscript writes 19.15 (≈ 19.1). |

## Setup C — each Stage-2 training draw's exact-feature model deployed on shot-estimated features

| Item | Value |
|---|---|
| Question | If each of the 20 Stage-2 training draws' own models (trained on exact features, both selection arms) is deployed on one 1,000-shot realisation, how many pairs are certified? |
| Original script | `analysis/STAGE2/scripts/s2_main.py` → `s2_run.py::run_one` (`shots` argument) (Stage-2 experiment FS2, protocol §10; pre-specified) |
| Recorded output | `analysis/STAGE2/results/main/dNN_Q.json`, `dNN_C11+Q.json` → `arms.<arm>.shots`; aggregate `analysis/STAGE2/results/s2_summary.json` → FS2 |
| Package output | `results/stage2/stage2_supplementary.json` → FS2 (`scripts/extract_stage2_supplementary.py`; re-derived from the recorded per-draw files, no re-fit) |
| Seeds | `default_rng([20261001, 3, 1000, 1000 + j, molecule_index])`, j = 0…19; recorded per draw as `shot_seed` |
| Features used where | as in setup B: only KRR training uses exact features; every certification-edge molecule (TRAIN-edge, CAL, TEST) receives shot-estimated features of the same realisation |
| QGD-Δ, validation-loss selection | **11.6 ± 5.0** (range 3–21); 70 incorrect (30.2 % of pooled certificates); 20/20 below B0 |
| QGD-Δ, decision-aligned selection | **19.6 ± 9.7** (range 5–34); 48 incorrect (12.2 %); 20/20 below B0 |
| C11 ⊕ Q, validation-loss / decision-aligned | 11.7 ± 6.1 (20.2 % incorrect) / 16.8 ± 7.4 (14.6 %); 20/20 below B0 in both arms |
| Manuscript | §3.15, §6; Table 5c; Figure 5c |

Setup C was added to this registry in the documentation-only traceability repair; the values above are copied from the
recorded per-draw files via `stage2_supplementary.json` and were not changed.

## Interpretation allowed in the manuscript

Under finite-shot estimation at 1,000 shots per time point, certification fell below the B0 baseline in every
realisation of both setups: 242.9 ± 26.0 (setup A) and 19.15 ± 7.8 with a 15 % wrong-certificate rate (setup B).
Setup B shows that a model trained on exact features does not transfer to shot-estimated features; setup A shows that
refitting on shot features recovers part of the noiseless performance (242.9 vs 352) but still falls below B0.

A labelled interpretation (Stage-2 engineering diagnosis, not a separate experiment): feature standardisation divides
low-variance features, in particular the P(N = k) block, by small training standard deviations, which amplifies shot
noise in the RBF kernel distance.

## Not used

Recorded single unseeded runs at 100 shots (228), 10,000 shots (321) and with an analog parameter-noise model (307) are
not regenerable (unseeded reruns gave 148/233, 311/332 and 203/262) and are not used in the manuscript.
