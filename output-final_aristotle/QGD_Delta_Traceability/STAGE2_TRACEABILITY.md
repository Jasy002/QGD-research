# QGD-Δ — Stage-2 traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** The three Stage-2
> analyses that were missing from the package registries (former gap G-18) — instability diagnostics (Table 4b),
> low-data regime (Table 6c) and molecular strata (Table 6d) — and finite-shot setup C (FS2; former gap G-03) are now
> registered as E15, E16, E17 and E14 in `QGD_Delta_Reproducibility/config/experiment_registry.yaml` and
> `docs/EXPERIMENT_REGISTRY.md`, with their seeds in `config/seeds.yaml` (`stage2_lowdata_subsets`,
> `stage2_calibration_bootstrap`). The entries cite existing protocol sections, scripts and recorded result files
> only. No Stage-2 number, seed or result file was changed.

Source: 160 per-draw files `analysis/STAGE2/results/main/dNN_<rep>.json` (20 draws × 8 representations;
each draw also has a `.npz` with per-edge certificates). They were produced by `analysis/STAGE2/scripts/s2_main.py`,
which calls `s2_run.py::run_one`. They are summarised by `analysis/STAGE2/scripts/s2_analysis.py` →
`analysis/STAGE2/results/s2_summary.json` and re-derived by the package script
`QGD_Delta_Reproducibility/scripts/reproduce_stage2.py` → `results/stage2/stage2_summary.json`. Supplementary
quantities (setup C, low-data, strata, instability) come from `scripts/extract_stage2_supplementary.py` →
`results/stage2/stage2_supplementary.json`.

**Common procedure (all rows).**

* Training draws: `s2_common.draw_subsample` draws 8,000 TRAIN molecules without replacement with
  `default_rng([20261001, 1, j])`. The seed is recorded in every per-draw file as `draw_seed`; all 160 files match:
  **True**. Recorded `n_train`: [8000].
* Validation procedure: 5-fold formula-grouped CV (`qml_common` folds) on the common extended grid m ∈ {2⁻⁶,…,2¹},
  λ ∈ {10⁻⁵,…,1} (`analysis/STAGE2/scripts/s2_krr.py:15`, `analysis/STAGE2/scripts/s2_krr.py:16`). Both criteria come from the
  same fold fits (`analysis/STAGE2/scripts/s2_krr.py:44`). The grid point is selected by `analysis/STAGE2/scripts/s2_krr.py:80`.
* Criterion A, validation-loss selection (MSE-CV): molecule-level squared error on held-out formula folds — the frozen
  criterion and the primary arm.
* Criterion B, decision-aligned selection (PD-CV): squared error of the pair-residual differences on the TRAIN P1
  isomer edges whose formula is held out — the secondary arm. **PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC
  EVIDENCE.** The criterion is applied identically to every representation. This file does not reinterpret it.
* Certification: frozen CAL/TEST split, same decision layer (`analysis/STAGE2/scripts/s2_common.py:95`).
* Aggregation: mean ± SD (sample SD, ddof = 1), range and number of draws above B0 = 287 over the 20 draws.
  Paired contrasts use draw-bootstrap CIs (`analysis/STAGE2/scripts/s2_analysis.py:30`), Wilcoxon tests
  (`analysis/STAGE2/scripts/s2_analysis.py:36`), Holm adjustment (`analysis/STAGE2/scripts/s2_analysis.py:23`) and the decision rule
  (`analysis/STAGE2/scripts/s2_analysis.py:52`).
* Experiment definition: `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md` §7–§11; package registry E7_stage2_20_draws
  (whose `original_scripts` entry lists `s2_run.py`; the driver is `s2_main.py` — MINOR, not changed in the repair; the
  new E14 entry lists both `s2_main.py` and `s2_run.py`).

## A + B. Table 4 rows (validation-loss and decision-aligned selection kept separate)

The table lists each criterion as a separate row. The audit recounts mean, SD and range directly from the 20 per-draw
files.


| Representation | Selection criterion | Draws | Seeds | Training size | Package value (stage2_summary.json) | Recount from per-draw files | Status |
|---|---|---|---|---|---|---|---|
| Q | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 257.5 ± 40.3 (173–315); above B0 5/20; coverage 0.959 | recount 257.50 ± 40.31 (173–315): agrees | VERIFIED |
| Q | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 382.9 ± 25.8 (329–423); above B0 20/20; coverage 0.946 | recount 382.90 ± 25.80 (329–423): agrees | VERIFIED |
| MF | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 275.3 ± 75.4 (159–408); above B0 9/20; coverage 0.943 | recount 275.30 ± 75.39 (159–408): agrees | VERIFIED |
| MF | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 377.9 ± 58.6 (244–450); above B0 19/20; coverage 0.922 | recount 377.95 ± 58.65 (244–450): agrees | VERIFIED |
| U0 | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 437.8 ± 21.5 (395–471); above B0 20/20; coverage 0.904 | recount 437.75 ± 21.49 (395–471): agrees | VERIFIED |
| U0 | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 429.1 ± 24.4 (382–470); above B0 20/20; coverage 0.905 | recount 429.10 ± 24.39 (382–470): agrees | VERIFIED |
| ND24 | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 494.6 ± 46.2 (328–537); above B0 20/20; coverage 0.882 | recount 494.65 ± 46.17 (328–537): agrees | VERIFIED |
| ND24 | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 480.4 ± 30.5 (429–523); above B0 20/20; coverage 0.907 | recount 480.35 ± 30.46 (429–523): agrees | VERIFIED |
| C11 | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 324.6 ± 23.9 (257–352); above B0 18/20; coverage 0.940 | recount 324.60 ± 23.89 (257–352): agrees | VERIFIED |
| C11 | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 328.1 ± 17.1 (293–352); above B0 20/20; coverage 0.939 | recount 328.15 ± 17.08 (293–352): agrees | VERIFIED |
| C11+Q | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 344.9 ± 81.9 (94–479); above B0 17/20; coverage 0.951 | recount 344.95 ± 81.94 (94–479): agrees | VERIFIED |
| C11+Q | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 403.4 ± 57.8 (296–506); above B0 20/20; coverage 0.950 | recount 403.45 ± 57.84 (296–506): agrees | VERIFIED |
| C11+MF | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 400.9 ± 91.2 (219–517); above B0 17/20; coverage 0.945 | recount 400.95 ± 91.21 (219–517): agrees | VERIFIED |
| C11+MF | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 418.8 ± 59.2 (294–517); above B0 20/20; coverage 0.951 | recount 418.80 ± 59.17 (294–517): agrees | VERIFIED |
| C11+U0 | validation-loss (MSE-CV; primary) | 20 | [20261001, 1, j], j = 0…19 | 8000 | 465.3 ± 37.2 (370–523); above B0 20/20; coverage 0.932 | recount 465.30 ± 37.23 (370–523): agrees | VERIFIED |
| C11+U0 | decision-aligned (PD-CV; secondary) — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | 20 | [20261001, 1, j], j = 0…19 | 8000 | 457.4 ± 40.5 (364–520); above B0 20/20; coverage 0.936 | recount 457.35 ± 40.54 (364–520): agrees | VERIFIED |

### A. Validation-loss selection — traced manuscript statements

| ID | Section | Printed | Evidence (package → key) | Table/Figure | Status |
|---|---|---|---|---|---|
| S01 | Abstract | 257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.{mean,sd,n_above_B0} | Table 4; Figure 4 | VERIFIED |
| S03 | §5 | QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.{mean,sd,min,max,n_above_B0} | Table 4; Figure 4 | VERIFIED |
| S04 | §5 | MF certified 275.3 ± 75.4 | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.MF.MSE.{mean,sd} | Table 4; Figure 4 | VERIFIED |
| S08 | §5 | (-17.8 under validation-loss and +4.95 under decision-aligned selection) | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.P5.mean | — | VERIFIED |
| S09 | §5 | (Q - U0: -180.25 and -46.2; C11 ⊕ Q - C11 ⊕ U0: -120.35 and -53.9) | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.{P6,P3}.mean | — | VERIFIED |
| S10 | §5 | QGD-Δ certified fewer pairs than C11 (-67.10); under decision-aligned selection it certified more (+54.75) | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.P4.mean | — | VERIFIED |
| S11 | §5 | returned status E | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → recorded_status.status | Table 4 (notes) | VERIFIED |
| S12 | §5 | 95% of draws (0% under validation-loss selection) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → grid_edge_rate_Q.{PD,MSE} | Table 4 (notes) | VERIFIED |
| S15 | §5 | the frozen count of 352 lies above the whole Stage-2 range | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.max vs models.Q1.n_cert | Figure 4 | VERIFIED |

S08–S10 report contrasts under both criteria. They are listed here because the validation-loss contrast is the primary family; their decision-aligned halves are pipeline-selection results.

### B. Decision-aligned selection — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE

| ID | Section | Printed | Evidence (package → key) | Table/Figure | Status |
|---|---|---|---|---|---|
| S02 | Abstract | 382.9 ± 25.8 under a decision-aligned selection rule | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.PD.{mean,sd} | Table 4; Figure 4 | VERIFIED — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE |
| S05 | §5 | QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9]) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.PD.{mean,sd,min,max,n_above_B0}; stage2_supplementary.json instability_Q.H6_sd_pd_over_sd_mse | Table 4; Table 4b; Figure 4 | VERIFIED — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE |
| S06 | §5 | 377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.MF.PD.{mean,sd,mean_graph_coverage,validity_gate_recorded} | Table 4; Figure 4 | VERIFIED — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE |
| S07 | §5 | (403.4 ± 57.8 and 418.8 ± 59.2) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.{C11+Q,C11+MF}.PD.{mean,sd} | Table 4 | VERIFIED — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE |

## Instability diagnostics (Table 4b; pre-specified, Stage-2 protocol §8)

| Diagnostic | Value (stage2_supplementary.json → instability_Q) | Draws / resamples | Procedure (code) | Status |
|---|---|---|---|---|
| D1 hyper-parameter fixing | ratio 0.91 [0.73, 1.03] | 20 feasible draws | `analysis/STAGE2/scripts/s2_fixhp.py` → `s2_fixhp.json` | VERIFIED (S13) |

Registry: `config/experiment_registry.yaml` → E15_stage2_instability_diagnostics (Stage-2 protocol §8); D3 bootstrap seed
`default_rng([20261001, 4, j])` (`s2_analysis.py`), now listed in `config/seeds.yaml` → stage2_calibration_bootstrap.

| D2 ridge sensitivity (diagnostic only) | mean range 359 (min 305, max 396) | 20 draws; 6 λ values | `lambda_profile_DIAGNOSTIC_ONLY` field of the per-draw files | VERIFIED; '6 λ' typed in `generate_manuscript_supplement.py` (= len(GRID_L) = 6) |
| D3 calibration-sample size | within SD 53.4 vs across SD 40.3 | 500 CAL-graph bootstraps per draw (typed in the table text; the bootstrap count is set in `s2_analysis.py`) | `analysis/STAGE2/scripts/s2_analysis.py:43` | VERIFIED |
| H6 decision-aligned selection | SD ratio 0.64; mean change +125.4 | 20 draws | per-draw MSE vs PD arms | VERIFIED — PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE |

## Low-data regime and molecular strata (pre-specified Stage-2 experiments)

Registry: `config/experiment_registry.yaml` → E16_stage2_low_data (protocol §7.7; subset seed in `config/seeds.yaml` →
stage2_lowdata_subsets) and E17_stage2_molecular_strata (protocol §7.8); rows E16 and E17 of `docs/EXPERIMENT_REGISTRY.md`.

* Low-data (Table 6c): 480 JSON files
  `analysis/STAGE2/results/lowdata/nN_dNN_<rep>.json` (3 sizes × 20 nested subsets × 8 representations; subsets from
  `analysis/STAGE2/scripts/s2_common.py:34` with seed `[20261001, 2, j]`; driver `analysis/STAGE2/scripts/s2_lowdata.py`).
  Both criteria are reported separately. Claims: R10: VERIFIED; R11: VERIFIED; R12: VERIFIED. Protocol note (deviations log, §15):
  bitwise reproduction of the low-data files requires the same BLAS thread count.
* Strata (Table 6d): per-edge certificates in `main/dNN_<rep>.npz`, validation-loss arm, 5 element strata, Holm over 15
  tests (`analysis/STAGE2/scripts/s2_analysis.py:210`). Claim: R13: VERIFIED.

## Seven Stage-1 training redraws (not Stage 2)

S14 (§5; Table 6 panel B) reports seven post-hoc Stage-1 redraws on the frozen grid (`a5b_subsample_seeds.py` →
`a5c_subsample_summary.json`). They are a separate experiment (package registry E5) and are **not** pooled with the 20
Stage-2 draws. Status: S14: VERIFIED.

## Narrative-file discrepancy (not a result conflict)

`analysis/STAGE2/STAGE2_RESULTS.md` quotes the setup-B value as 19.1 ± 7.8 and 15.2%. The raw records give
19.15 = 383/20 and 58/383 = 15.1%. The manuscript uses the raw-count values. See `TRACEABILITY_CONFLICTS.md`, N-1.
