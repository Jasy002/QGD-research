# QGD-Δ — Abstract traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Source: the `## Abstract` section of `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`. The abstract text is
present verbatim in `03_FINAL_ABSTRACT.md`: **yes**.

Every sentence of the abstract is listed below. For each numerical or experimentally specific statement the table
gives the traced claim, its evidence-registry row, result file, script, function, table/figure, origin and status.
Origins: frozen primary evaluation, classical control, Stage-2, finite-shot, robustness analysis, historical record.
The abstract contains **no historical value**: the historical Monte-Carlo p = 0.0005 and the historical finite-shot
value 246 appear only in the body (§4.1, §6).


### Sentence 1

> In hybrid quantum–classical screening, an expensive reference calculation is needed only for molecules whose energies could change a downstream decision.

No numerical or experimentally specific statement (problem statement / research question).

### Sentence 2

> We study one such decision, the energy ordering of two isomers, and ask whether a quantum-derived molecular representation lets a fixed certification procedure settle more orderings without the reference calculation, and whether any gain can be attributed to its quantum interaction component.

No numerical or experimentally specific statement (problem statement / research question).

### Sentence 3

> In QGD-Δ, each molecule is represented by measurement statistics of simulated interacting dynamics on its heavy-atom graph (one qubit per heavy atom); a kernel Δ-model trained on these per-molecule features predicts the GFN2-xTB error relative to an electronic G4(MP2) reference, and pair corrections are differences of per-molecule predictions.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| (method/qualitative) | "one qubit per heavy atom" | — | heavy-atom graph → one qubit per heavy atom (n = number of heavy atoms); see METHOD_TO_CODE_MAP item 6 | analysis/QML/scripts/qgd.py | `analysis/QML/scripts/qgd.py:21` | — | method statement | VERIFIED |
| (method/qualitative) | "a kernel Δ-model trained on these per-molecule features predicts the GFN2-xTB error relative to an electronic G4(MP2) reference" | — | target = bond-count-corrected per-molecule GFN2-xTB − G4(MP2) atomisation-energy error (s1_qm9.py::correct); KRR (krr.py); see items 11–12 | analysis/QML/scripts/qml_main.py | `analysis/QML/scripts/qml_main.py:33` | — | method statement | VERIFIED |
| (method/qualitative) | "pair corrections are differences of per-molecule predictions" | — | dhat = Eh[I] − Eh[K] with Eh = ref + bc, bc = BC − g (qml_eval.py line `bcq = BC[lv] - g[:, lv_j]`); see item 19 | analysis/S1/scripts/s1_qm9.py | `analysis/S1/scripts/s1_qm9.py:184` | — | method statement | VERIFIED |

### Sentence 4

> The predictions enter an unchanged split-conformal certification procedure (B0) that certifies a pair only when its corrected gap exceeds a graph-calibrated bound.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| (method/qualitative) | "unchanged split-conformal certification procedure (B0)" | — | the frozen s1_qm9.py::evaluate is executed unchanged; see items 17, 18 and 20 | QGD_Delta_Reproducibility/src/certification.py | `QGD_Delta_Reproducibility/src/certification.py:27` | — | method statement | VERIFIED |

### Sentence 5

> On a held-out QM9 test split of 181 formula groups and 1,534 isomer pairs, with all quantum features computed by exact classical simulation and no quantum hardware, B0 certified 287 pairs (2 incorrect) and QGD-Δ 352 (0 incorrect): +65 certificates (95% graph-cluster bootstrap CI [39, 92]; exact sign-flip test, Holm-adjusted p = 4.39 × 10⁻⁶).

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| D06 | "181 formula groups and 1,534 isomer pairs" | "TEST graphs / pairs / molecules" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TEST.n_p1_graphs, n_p1_edges | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23` … | Table 1 | frozen primary evaluation (data set) | VERIFIED |
| F01 | "B0 certified 287 pairs (2 incorrect)" | "B0 (original certifier): certified / incorrect (GFN2-xTB)" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B0.GFN2-xTB.{n_cert,n_wrong} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34` … | Table 2; Figure 3 | frozen primary evaluation | VERIFIED |
| F02 | "QGD-Δ 352 (0 incorrect)" | "QGD-Δ: certified / incorrect (GFN2-xTB)" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.Q1.GFN2-xTB.{n_cert,n_wrong} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34` … | Table 2; Figure 3 | frozen primary evaluation | VERIFIED |
| F03 | "+65 certificates (95% graph-cluster bootstrap CI [39, 92]" | "QGD-Δ − B0: difference and 95% graph-cluster bootstrap CI" [VERIFIED] | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.{diff,ci95} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | Table 2; Figure 3 | frozen primary evaluation | VERIFIED |
| F04 | "Holm-adjusted p = 4.39 × 10⁻⁶" | "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)" [RECOMPUTED] | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → tests.B0.p_exact_holm | QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py` | Table 2; Figure 3 | frozen primary evaluation (statistics) | VERIFIED |
| (method/qualitative) | "with all quantum features computed by exact classical simulation and no quantum hardware" | — | dense state-vector evolution (eigendecomposition); no hardware call exists in the code | analysis/QML/scripts/qgd.py | `analysis/QML/scripts/qgd.py:70` | — | method statement | VERIFIED |

### Sentence 6

> The gain was not attributable to the quantum component: a mean-field approximation of the same Hamiltonian certified 358 pairs (QGD-Δ − mean-field −6, 95% CI [−26, 14], p = 0.622), and the two models' per-molecule predictions correlated at r = 0.85.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| M01 | "certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622)" | "QGD-Δ − MF: difference, CI, exact Holm p" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5MF.GFN2-xTB.n_cert; statistics/main_tests.json tests.GFN2-xTB.B5MF.{diff,ci95}; statistics/exact_signflip.json tests.B5MF.p_exact_holm | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py; QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34` … | Table 3; Figure 3 | classical control (matched mean-field) | VERIFIED |
| M03 | "correlated at r = 0.85" | "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → correlation_Q1_MF.molecule_pearson | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py:113` | Table 3 (notes) | classical control (matched mean-field) | VERIFIED |

### Sentence 7

> Classical learners certified more pairs (Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615); the fingerprint kernel under-covered on this split and gradient boosting used about 4.3 times more training data.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| K01 | "Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615" | "WL kernel: certified / incorrect (GFN2-xTB)" [VERIFIED] | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B5WL,B4,B3}.GFN2-xTB.n_cert | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34` … | Table 3; Figure 3 | classical control (baselines) | VERIFIED |
| K07 | "about 4.3 times more training data" | "Gradient boosting training molecules vs kernel models (ratio)" [VERIFIED] | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B3_data_budget.ratio | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/QML/scripts/qml_main.py:56` | Table 3 | classical control (asymmetry) | VERIFIED |
| (method/qualitative) | "the fingerprint kernel under-covered on this split" | — | controls.json → caveats.B4_undercoverage (traced as K05) | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | — | frozen primary evaluation (classical control caveat) | VERIFIED |

### Sentence 8

> Over 20 repeated training draws QGD-Δ certified 257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20) and 382.9 ± 25.8 under a decision-aligned selection rule that raised the matched controls similarly.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| S01 | "257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20)" | "Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED] | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.{mean,sd,n_above_B0} | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80` … | Table 4; Figure 4 | Stage-2 (validation-loss selection) | VERIFIED |
| S02 | "382.9 ± 25.8 under a decision-aligned selection rule" | "Stage 2, QGD-Δ, decision-aligned: mean ± SD (range) of 20 draws" [VERIFIED] | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.PD.{mean,sd} | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80` … | Table 4; Figure 4 | Stage-2 (decision-aligned selection) — PIPELINE-SELECTION RESULT | VERIFIED |
| (method/qualitative) | "a decision-aligned selection rule that raised the matched controls similarly" | — | stage2_summary.json → representations.{MF,C11}.PD (traced as S06, S07); PIPELINE-SELECTION RESULT — NOT QUANTUM-SPECIFIC EVIDENCE | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py` | — | Stage-2 (decision-aligned selection) | VERIFIED |

### Sentence 9

> With 1,000 shots per evolution time, certification fell below B0 in all three finite-shot setups studied, and with B3LYP/TZP as the low-cost level the gain over B0 reversed (−24).

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| FS-ALL | "certification fell below B0 in all three finite-shot setups" | — (traced directly) | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → FA.n_below_B0; FB.by_shots.1000.max; SUP.FS2.{MSE,PD}_Q.n_below_B0 | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py; QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | Tables 5, 5c; Figure 5 | finite-shot (setups A, B, C; reported separately, not pooled) | VERIFIED |
| R04 | "the gain over B0 reversed (-24)" | "B3LYP/TZP: QGD-Δ − B0 [CI]" [VERIFIED] | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.B3LYP/TZP.B0.diff | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | Table 6 (panel A) | robustness analysis (secondary low-cost level) | VERIFIED |
| (method/qualitative) | "With 1,000 shots per evolution time" | — | shots = 1,000 in finite_shot_setupA.json (shots), finite_shot_setupB.json (by_shots.1000) and stage2_supplementary.json (FS2 seed policy) | analysis/QML/scripts/qgd.py | `analysis/QML/scripts/qgd.py:164` | — | finite-shot (setups A, B, C) | VERIFIED |

### Sentence 10

> QGD-Δ improved the original certification pipeline in the frozen evaluation, but the study provides no evidence of a quantum-specific contribution, and classical baselines certified more pairs on this task.

| Claim ID | Statement | Evidence-registry entry | Source result file | Source script | Function | Table/Figure | Origin | Status |
|---|---|---|---|---|---|---|---|---|
| (method/qualitative) | "QGD-Δ improved the original certification pipeline in the frozen evaluation, but the study provides no evidence of a quantum-specific contribution, and classical baselines certified more pairs on this task" | — | summary of F01–F04, M01–M04, S01–S12 and K01; see CLAIM_STRENGTH_AUDIT.md | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` | — | conclusion (frozen evaluation + matched controls + Stage-2 + classical controls) | VERIFIED |

## Coverage check

* Abstract claims traced: 13 (VERIFIED: 13, PARTIALLY TRACEABLE: 0, NOT TRACEABLE: 0, CONFLICT: 0).
* Abstract claims not located in a sentence (should be empty): none.
* Number tokens in the abstract: 32. Tokens not inside a traced statement: none.
  (The token '2' in 'G4(MP2)' and in '(2 incorrect)' is covered by F01; method names such as 'GFN2-xTB' contain digits that are not results.)
* Origin mix: frozen primary evaluation (F01–F04, D06, M01, M03), classical controls (K01, K07), Stage-2 (S01, S02), finite-shot (FS-ALL: setups A, B, C reported separately, not pooled), robustness (R04). Historical records: none in the abstract.
