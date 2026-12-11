# Experiment registry

Machine-readable version: `config/experiment_registry.yaml`. Seeds: `config/seeds.yaml`.

Status labels
* **PRIMARY** — the frozen evaluation described in the analysis protocol `analysis/QML/QML_PROTOCOL.md`.
* **PRE-SPECIFIED** — design written down in `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md` before the runs,
  according to the document itself. The repository history is a single squashed commit, so the timestamps **cannot be
  independently verified**. These studies are therefore not described as formally pre-registered.
* **POST-HOC** — audit analyses designed after the frozen result was known (Stage-1 audit).
* **DIAGNOSTIC** — consistency checks that do not test a hypothesis.
* **HISTORICAL** — recorded values that cannot be regenerated.

| ID | Experiment | Status | Original code → recorded output | Package script → output | Key numbers |
|---|---|---|---|---|---|
| E1 | Frozen evaluation, GFN2-xTB → electronic G4(MP2), 181 TEST graphs / 1,534 pairs / 2,749 molecules, 143 CAL graphs | PRIMARY | `analysis/S1/scripts/s1_qm9.py`, `analysis/QML/scripts/qml_main.py`, `qml_eval.py` → `analysis/QML/results/qml_results.json` | `reproduce_main_result.py` → `results/main_results/main_results.json` (201/201 checks) | B0 287/2; QGD-Δ 352/0; MF 358/0; WL 523/0; FP 505/1; GB 615/0 |
| E2 | Secondary levels PBE/SZ, PBE/DZP, B3LYP/TZP | PRIMARY (secondary endpoint) | `qml_eval.py` → `qml_results.json` | `reproduce_main_result.py` → `results/statistics/main_tests.json` | Q1−B0: +25, +52, **−24** |
| E3 | Shuffled-label, random-feature, kernel alignment, geometric difference, Q1–MF correlation | PRIMARY (controls) | `qml_eval.py`, kernel audit → `qml_results.json`, `qml_kernel_audit.json` | `reproduce_controls.py` → `results/controls/controls.json` | 200/3; 208/2; r = 0.85 / 0.73 |
| E4 | C11 descriptors, interaction off (U = 0), feature-block ablations | POST-HOC | `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py` → `a5_failure_first.json` | `reproduce_controls.py` | C11 353/2; U0 418/1 |
| E5 | 7 training-subsample redraws (frozen grid, MSE-CV) | POST-HOC | `a5b_subsample_seeds.py`, `a5c_subsample_summary.py` | `reproduce_controls.py` | Q1 352, 335, 272, 233, 136, 257, 252 |
| E6 | 200 CAL/TEST re-splits; calibration bootstrap | POST-HOC | `a3b_resplit.py`, `a3_statistics.py` | `reproduce_controls.py` | Q1 380 ± 37; B0 255 ± 53; MF 338 ± 37 |
| E7 | Stage 2: 20 draws × 8 representations × 2 selection arms | PRE-SPECIFIED | `analysis/STAGE2/scripts/s2_run.py` → `analysis/STAGE2/results/main/`, `s2_summary.json` | `reproduce_stage2.py` → `results/stage2/stage2_summary.json` (59/59 checks; draw 0 re-run identical) | QGD-Δ MSE-CV 257.5 ± 40.3; PD-CV 382.9 ± 25.8; status E |
| E8 | Finite shot, setup A (trained and deployed on shots) | POST-HOC (seeded re-run of the recorded protocol) | `a4_finite_shot_repeats.py` → `a4_finite_shot_repeats.json` | `reproduce_finite_shot.py` → `results/finite_shot/finite_shot_setupA.json` | 242.9 ± 26.0 (10 runs) |
| E9 | Finite shot, setup B (trained exact, deployed on shots) | PRE-SPECIFIED | `analysis/STAGE2/scripts/s2_shots_fs1.py` → `s2_fs1_recorded_model_shots.json` | `reproduce_finite_shot.py` → `results/finite_shot/finite_shot_setupB.json` | 19.15 ± 7.8 (20 runs), 15.1 % wrong |
| E10 | Historical finite-shot single run | HISTORICAL | `analysis/QML/scripts/compute_features.py --noise` → `qml_results.json` | — | 246/1 (not regenerable) |
| E11 | External X1 and X2 | PRIMARY (secondary endpoint) | QML stage → `analysis/QML/results/qml_external.json` | `generate_tables.py` (Table 6b, read-only) | X1: B0 4, Q1 3; X2: B0 180/2, Q1 211/1 |
| E12 | GFN2-xTB level identity (tblite vs MultiXC) | DIAGNOSTIC | classical S2 stage (`analysis/S2/S2_PROTOCOL.md` §2; no script recorded the value) | `trace_xtb_level_check.py` → `results/provenance/xtb_level_check.json` | median 0.0016 kcal/mol, RMS 0.021, 34,593 molecules |
| E13 | Exact sign-flip p-values and Holm adjustment | POST-HOC recomputation | — | `exact_signflip_check.py` → `results/statistics/exact_signflip.json` | raw 2.2 × 10⁻⁶; Holm 4.39 × 10⁻⁶ |
| E14 | Finite shot, setup C (Stage-2 FS2): each Stage-2 draw's exact-feature model deployed on one 1,000-shot realisation; Q and C11 ⊕ Q, both selection arms | PRE-SPECIFIED (Stage-2 protocol §10) | `analysis/STAGE2/scripts/s2_main.py` → `s2_run.py::run_one` (shots) → `analysis/STAGE2/results/main/dNN_Q.json`, `dNN_C11+Q.json` (`arms.<arm>.shots`); aggregate `s2_summary.json` → FS2 | `extract_stage2_supplementary.py` → `results/stage2/stage2_supplementary.json` → FS2 (re-derived from the per-draw records; no re-fit) | Q 11.6 ± 5.0 (validation-loss), 19.6 ± 9.7 (decision-aligned); 20/20 below B0 |
| E15 | Stage-2 instability diagnostics D1–D3 (and H6) for QGD-Δ | PRE-SPECIFIED (Stage-2 protocol §8) | `s2_fixhp.py` → `s2_fixhp.json`; λ-profile in `main/dNN_<rep>.json`; `s2_analysis.py` → `s2_summary.json` → instability | `extract_stage2_supplementary.py` → `stage2_supplementary.json` → instability_Q | D1 ratio 0.91; D2 range 359; D3 within SD 53.4 vs across SD 40.3 |
| E16 | Stage-2 low-data regime: nested n = 800 / 2,000 / 4,000 per draw, 8 representations, both arms | PRE-SPECIFIED (Stage-2 protocol §7.7) | `s2_lowdata.py` → `analysis/STAGE2/results/lowdata/nN_dNN_<rep>.json` (480 files); `s2_analysis.py` → `s2_summary.json` → lowdata | `extract_stage2_supplementary.py` → `stage2_supplementary.json` → lowdata | n = 4,000, validation-loss: Q − MF −59.8 (Holm p = 0.032) |
| E17 | Stage-2 molecular strata of the TEST graphs (CH, CHN, CHO, CHNO, F), validation-loss arm | PRE-SPECIFIED (Stage-2 protocol §7.8) | `s2_analysis.py` (per-edge certificates in `main/dNN_<rep>.npz`) → `s2_summary.json` → strata | `extract_stage2_supplementary.py` → `stage2_supplementary.json` → strata | Q − MF negative in 5/5 strata; none supported |

E14–E17 were added to this registry in the documentation-only traceability repair. They were run and recorded by the
original Stage-2 code before this package was assembled; adding them changed no value. In setups B (E9) and C (E14) only
KRR training uses exact features; every certification-edge molecule (TRAIN-edge cross-fits, CAL edges, TEST edges)
receives shot-estimated features of the same realisation.

## Values removed from the scientific record (correction item 6)

| Value | Reason |
|---|---|
| "392" for a no-dynamics model | No traceable source. The only 392 in the repository is an unrelated field of an extended-grid WL model. Replaced by C11 (353), U0 (418) and the Stage-2 ND24 control. |
| Six-draw list 352, 291, 277, 232, 347, 253 | Only 352 traces to a training draw. Replaced by the verified 7 Stage-1 redraws and the 20 Stage-2 draws. |
| "median pair-gap difference ≈ 0.002 kcal/mol (Stage 1)" | Mislabelled. The traced quantity is a median absolute difference of within-formula-centred **per-molecule** GFN2-xTB energies (0.0016 kcal/mol) from the classical S2 analysis, now regenerated by `trace_xtb_level_check.py`. |
| 228 / 321 / 307 (100 shots, 10,000 shots, analog noise; single unseeded runs) | Not regenerable; not used. |
