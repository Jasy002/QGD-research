# Research Evidence Map — ICSTS 2026 QGD Poster (Paper CS-0033)

Every poster claim is mapped to its source file, manuscript page/section, table, or figure reference, with verification status.

**Source of truth:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (authoritative final manuscript), `QGD_Delta_LaTeX/main.tex` (LaTeX rendering), `QGD_Delta_Reproducibility/` (reproducibility package with result files).

**Status vocabulary:** VERIFIED = value appears in both the manuscript and its package result file; PARTIALLY TRACEABLE = supported but one chain link is weaker; RECOMPUTED = computed by package from original data; RECORDED = single recorded source; HISTORICAL = retained only as historical value, not a result.

---

## A. Research Problem & Motivation

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| Molecular energy ordering is a screening decision | "which of two isomers is lower in energy" | `01_FINAL_MANUSCRIPT.md` | §1 Intro | — | VERIFIED |
| High-accuracy electronic-structure methods are too expensive for uniform screening | qualitative | `01_FINAL_MANUSCRIPT.md` | §1 Intro | — | VERIFIED |
| Low-cost GFN2-xTB errors can match isomer energy gaps | qualitative | `01_FINAL_MANUSCRIPT.md` | §1 Intro | — | VERIFIED |
| Certification declares a low-cost ordering correct only when gap exceeds calibrated bound | qualitative | `01_FINAL_MANUSCRIPT.md` | §1 Intro, §3.11 | — | VERIFIED |
| Split conformal prediction gives finite-sample guarantees under exchangeability | qualitative | `01_FINAL_MANUSCRIPT.md` | §1 Intro | — | VERIFIED |
| Δ-learning trains on difference between low-cost and high-level property | qualitative | `01_FINAL_MANUSCRIPT.md` | §1 Intro | — | VERIFIED |

---

## B. Dataset & Experimental Setup

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| QM9 molecules after MultiXC-QM9 + G4(MP2) join | 133,055 molecules, C/H/N/O/F, 1–9 heavy atoms, none dropped | `results/main_results/main_results.json` | §3.1, Table 1 | Table 1; Fig. 2a | VERIFIED |
| TRAIN split | 127 formulas / 34,610 molecules | `results/main_results/main_results.json` | §3.12, Table 1 | Table 1; Fig. 2a | VERIFIED |
| CAL split | 219 formulas / 52,532 molecules (143 graphs / 1,197 pairs) | `results/main_results/main_results.json` | §3.12, Table 1 | Table 1; Fig. 2a | VERIFIED |
| TEST split | 271 formulas / 45,913 molecules (181 graphs / 1,534 pairs / 2,749 molecules) | `results/main_results/main_results.json` | §3.12, Table 1 | Abstract; Table 1; Fig. 2a | VERIFIED |
| Formula enters graph if ≥ 5 molecules | qualitative | `01_FINAL_MANUSCRIPT.md` | §3.1 | — | VERIFIED |
| ≤ 10 anchors per formula; anchor paired with most Tanimoto-similar isomer | qualitative | `01_FINAL_MANUSCRIPT.md` | §3.1 | — | VERIFIED |
| Test pairs are similarity-selected, not all isomer pairs | qualitative | `01_FINAL_MANUSCRIPT.md` | §3.1 | — | VERIFIED |
| Reference: electronic G4(MP2) atomisation energy | [AE_G4(MP2),0K + 0.9854·ZPE] × 627.5095 kcal/mol | `01_FINAL_MANUSCRIPT.md` | §3.3 | Table 1 | VERIFIED |
| Primary low-cost level: GFN2-xTB | MultiXC-QM9, eV × 23.0605 = kcal/mol | `01_Final_MANUSCRIPT.md` | §3.4 | Table 1 | VERIFIED |
| Secondary levels: PBE/SZ, PBE/DZP, B3LYP/TZP | from same source | `01_FINAL_MANUSCRIPT.md` | §3.4 | Table 1; Table 6a | VERIFIED |
| Δ-learning target: bond-corrected GFN2-xTB error | r(x) = b(x) − ĉᵀz(x) | `01_FINAL_MANUSCRIPT.md` | §3.4, §3.8 | — | VERIFIED |
| Δ-model training set: 8,000 TRAIN molecules, seed 20260929 | every kernel model | `01_FINAL_MANUSCRIPT.md` | §3.8, Table 1 | Table 1 | VERIFIED |
| GFN2-xTB level identity (tblite vs MultiXC) | median |Δ| = 0.0016 kcal/mol, RMS 0.021 (34,593 molecules) | `results/provenance/xtb_level_check.json` | §3.4 | Table 6b | RECOMPUTED |

---

## C. QGD Methodology

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| One qubit per heavy atom | 1–9 qubits on QM9; up to 14 for X1 | `01_FINAL_MANUSCRIPT.md` | §3.5 | Fig. 1 | VERIFIED |
| Exact classical state-vector simulation | no quantum hardware, no noise model | `01_FINAL_MANUSCRIPT.md` | §3.5, §3.6 | Fig. 1 | VERIFIED |
| Hamiltonian | H(x) = (Ω/2)ΣX_u − Σδ_u n_u + UΣw_uv n_u n_v | `01_FINAL_MANUSCRIPT.md` | §3.6, Eq. 1 | Fig. 1 | VERIFIED |
| Detunings | δ_C=0, δ_N=0.5, δ_O=1.0, δ_F=1.5, η=0.25 | `01_FINAL_MANUSCRIPT.md` | §3.6 | Fig. 1 | VERIFIED |
| Drive Ω=1, interaction U=1 | fixed a priori, not tuned | `01_FINAL_MANUSCRIPT.md` | §3.6 | Fig. 1 | VERIFIED |
| Readout times | t ∈ {0.5, 1.0, …, 4.0} (8 times) | `01_FINAL_MANUSCRIPT.md` | §3.6 | Fig. 1 | VERIFIED |
| Features per molecule | 144 (18 per time × 8 times) | `01_FINAL_MANUSCRIPT.md` | §3.7 | Fig. 1 | VERIFIED |
| Feature blocks: excitation-number (PN), element-resolved (EL), bond-order-resolved (BO) | 10 + 4 + 4 = 18 per time | `01_FINAL_MANUSCRIPT.md` | §3.7 | — | VERIFIED |
| Mean-field control: product-state approximation of same Hamiltonian | Bloch-vector RK4, identical features/kernel/training | `01_FINAL_MANUSCRIPT.md` | §3.9 | Fig. 1; Table 3 | VERIFIED |
| Classical baselines: B0, WL, fingerprint, gradient boosting | B0: g ≡ 0; WL: h=3; FP: Morgan-2 2048 bits; GB: 34,610 molecules | `01_FINAL_MANUSCRIPT.md` | §3.10 | Table 1; Table 3; Fig. 3 | VERIFIED |
| Gradient boosting data asymmetry | ≈ 4.3× more training data than kernel models | `01_FINAL_MANUSCRIPT.md` | §3.10, §4.3 | Table 3; Fig. 3 | VERIFIED |
| Split-conformal certification | graph-max bound, α=0.05, 137th of 143 CAL graphs | `01_FINAL_MANUSCRIPT.md` | §3.11 | Fig. 2b | VERIFIED |
| Certify iff |d̂_e| > b_e | decision uses no TEST reference value | `01_FINAL_MANUSCRIPT.md` | §3.11 | Fig. 2b | VERIFIED |

---

## D. Main Results (frozen evaluation, GFN2-xTB → G4(MP2))

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| B0 certified pairs / incorrect | 287 / 2 | `results/main_results/main_results.json` | §4.1, Table 2 | Table 2; Fig. 3 | VERIFIED |
| B0 graph coverage | 0.934 [0.887, 0.965] | `results/main_results/main_results.json` | Table 2 | Table 2 | VERIFIED |
| QGD-Δ certified pairs / incorrect | 352 / 0 | `results/main_results/main_results.json` | §4.1, Table 2 | Table 2; Fig. 3 | VERIFIED |
| QGD-Δ graph coverage | 0.961 [0.922, 0.984] | `results/main_results/main_results.json` | Table 2 | Table 2 | VERIFIED |
| QGD-Δ − B0 difference | +65 certificates | `results/statistics/main_tests.json` | Abstract; §4.1 | Table 2; Fig. 3 | VERIFIED |
| QGD-Δ − B0 95% CI | [39, 92] | `results/statistics/main_tests.json` | Abstract; §4.1 | Table 2; Fig. 3 | VERIFI |
| QGD-Δ − B0 graphs better / worse | 67 / 23 | `results/statistics/main_tests.json` | §4.1 | — | VERIFIED |
| QGD-Δ − B0 exact raw p | 2.20 × 10⁻⁶ | `results/statistics/exact_signflip.json` | §3.14, §4.1 | Table 2 | RECOMPUTED |
| QGD-Δ − B0 Holm-adjusted p | 4.39 × 10⁻⁶ | `results/statistics/main_tests.json` | Abstract; §4.1 | Table 2; Fig. 3 | VERIFIED |
| Historical MC Holm p (resolution floor) | 0.0005 | `results/statistics/main_tests.json` | §3.14 | Table 2 | VERIFIED |
| B0 → QGD-Δ: reference molecules still needed | 2,256 → 2,155 of 2,749 | `results/main_results/main_results.json` | §4.1 | — | VERIFIED |
| B0 → QGD-Δ: median bound (kcal/mol) | 10.56 → 11.49 | `results/main_results/main_results.json` | §4.1 | — | VERIFIED |
| B0 → QGD-Δ: pair-residual MAE (kcal/mol) | 3.39 → 2.72 | `results/main_results/main_results.json` | §4.1 | — | VERIFIED |

---

## E. Matched Controls & Classical Baselines (frozen evaluation)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| Mean-field certified pairs / incorrect | 358 / 0 | `results/main_results/main_results.json` | §4.2, Table 3 | Table 3; Fig. 3 | VERIFIED |
| Mean-field graph coverage | 0.928 [0.880, 0.961] | `results/main_results/main_results.json` | Table 3 | Table 3 | VERIFIED |
| QGD-Δ − mean-field difference | −6 certificates | `results/statistics/main_tests.json` | Abstract; §4.2 | Table 3; Fig. 3 | VERIFIED |
| QGD-Δ − MF 95% CI | [−26, 14] | `results/statistics/main_tests.json` | Abstract; §4.2 | Table 3; Fig. 3 | VERIFIED |
| QGD-Δ − MF exact Holm p | 0.622 | `results/statistics/main_tests.json` | Abstract; §4.2 | Table 3; Fig. 3 | VERIFIED |
| Pearson r(QGD-Δ, MF): molecule / pair level | 0.85 / 0.73 | `results/main_results/main_results.json` | Abstract; §4.2 | — | VERIFIED |
| Kernel–target alignment: QGD-Δ / MF / WL / fingerprint | 0.041 / 0.043 / 0.044 / 0.089 | `analysis/QML/results/qml_kernel_audit.json` | §4.2 | — | VERIFIED |
| WL kernel certified pairs / incorrect | 523 / 0 | `results/main_results/main_results.json` | §4.3, Table 3 | Table 3; Fig. 3 | VERIFIED |
| WL graph coverage | 0.961 | `results/main_results/main_results.json` | Table 3 | Table 3 | VERIFIED |
| Fingerprint kernel certified pairs / incorrect | 505 / 1 | `results/main_results/main_results.json` | §4.3, Table 3 | Table 3; Fig. 3 | VERIFIED |
| Fingerprint graph coverage | 0.906 [0.854, 0.944] — UNDER-COVERED | `results/controls/controls.json` | Abstract; §4.3 | Table 3; Fig. 3 | VERIFIED |
| Gradient boosting certified pairs / incorrect | 615 / 0 | `results/main_results/main_results.json` | §4.3, Table 3 | Table 3; Fig. 3 | VERIFIED |
| Gradient boosting graph coverage | 0.956 | `results/main_results/main_results.json` | Table 3 | Table 3 | VERIFIED |
| Gradient boosting training molecules | 34,610 (≈ 4.3× the 8,000 kernel subsample) | `results/controls/controls.json` | Abstract; §3.10 | Table 3; Fig. 3 | VERIFIED |
| Shuffled-label control: 200 / 3 incorrect | 200 / 3 | `results/controls/controls.json` | §4.2 | Table 3 | VERIFIED |
| Random-feature control: 208 / 2 incorrect | 208 / 2 | `results/controls/controls.json` | §4.2 | Table 3 | VERIFIED |
| C11 descriptors: 353 / 2 incorrect | 353 / 2 | `results/controls/controls.json` | §4.2 | Table 3 | VERIFIED |
| Interaction off (U=0): 418 / 1 incorrect, coverage 0.928 | 418 / 1 | `results/controls/controls.json` | §4.2 | Table 3 | VERIFIED |
| U0 − QGD-Δ: +66 [43, 90] | +66 [43, 90] | `results/controls/controls.json` | §4.2 | — | VERIFIED |

---

## F. Feature-Block Ablations (single split, no inferential test)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| Excitation-number (PN) block only: QGD-Δ / MF | 76 / 230 | `results/controls/controls.json` | §4.4 | — | VERIFIED |
| Element (EL) block only: QGD-Δ / MF | 349 / 302 | `results/controls/controls.json` | §4.4 | — | VERIFIED |
| Bond-order (BO) block only: QGD-Δ / MF | 307 / 299 | `results/controls/controls.json` | §4.4 | — | VERIFIED |

---

## G. Training-Draw Variability (Stage 2, 20 pre-specified draws)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| QGD-Δ validation-loss: mean ± SD (range) | 257.5 ± 40.3 (173–315) | `results/stage2/stage2_summary.json` | §5, Table 4 | Table 4; Fig. 4 | VERIFIED |
| QGD-Δ validation-loss: draws above B0 | 5/20 | `results/stage2/stage2_summary.json` | Abstract; §5 | Fig. 4 | VERIFIED |
| QGD-Δ decision-aligned: mean ± SD (range) | 382.9 ± 25.8 (329–423) | `results/stage2/stage2_summary.json` | §5, Table 4 | Table 4; Fig. 4 | VERIFIED |
| QGD-Δ decision-aligned: draws above B0 | 20/20 | `results/stage2/stage2_summary.json` | §5 | Fig. 4 | VERIFIED |
| Mean-field validation-loss: mean ± SD (range) | 275.3 ± 75.4 (159–408) | `results/stage2/stage2_summary.json` | §5, Table 4 | Table 4; Fig. 4 | VERIFIED |
| Mean-field decision-aligned: mean ± SD (range) | 377.9 ± 58.6 (244–450) | `results/stage2/stage2_summary.json` | §5, Table 4 | Table 4 | VERIFIED |
| Mean-field decision-aligned: fails coverage gate (0.922) | 0.922 < 0.93 | `results/stage2/stage2_summary.json` | §5 | Table 4 | VERIFIED |
| QGD-Δ − MF contrast: −17.8 (val-loss), +4.95 (PD-CV), both inconclusive | inconclusive | `results/stage2/stage2_summary.json` | §5 | — | VERIFIED |
| Stage-2 pre-specified status | E (evidence insufficient for quantum-specific contribution) | `results/stage2/stage2_summary.json` | §5 | — | VERIFIED |
| Seven Stage-1 post-hoc redraws QGD-Δ | 352, 335, 272, 233, 136, 257, 252 | `results/controls/controls.json` | §5 | — | VERIFIED |
| Seven redraws: mean 262.4 ± 71.1; above B0 in 2/7 | 262.4 ± 71.1; 2/7 | `results/controls/controls.json` | §5 | — | VERIFIED |
| Calibration-bootstrap SD (53.4) ≥ across-draw SD (40.3) | 53.4 vs 40.3 | `results/stage2/stage2_supplementary.json` | §5, Table 4b | Table 4b | VERIFIED |

---

## H. Finite-Shot Results (three setups, never pooled, 1,000 shots unless noted)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| Setup A: trained AND deployed on 1,000-shot features | 242.9 ± 26.0 (range 196–281) | `results/finite_shot/finite_shot_setupA.json` | Abstract; §6 | Table 5; Fig. 5a | VERIFIED |
| Setup A: 6 incorrect of 2,429 pooled (0.2%); 10/10 below B0 | 6 / 0.2%; 10/10 | `results/finite_shot/finite_shot_setupA.json` | Abstract; §6 | Table 5 | VERIFIED |
| Historical value 246: NOT regenerable (salted hash seed); reported as historical only | 246 | `results/finite_shot/finite_shot_setupA.json` | §3.15, §6, §9.13 | Table 5 | HISTORICAL |
| Setup B: frozen exact-feature model on shot features, 1,000 shots | 19.15 ± 7.8 (range 3–34) | `results/finite_shot/finite_shot_setupB.json` | Abstract; §6 | Table 5; Fig. 5b | VERIFIED |
| Setup B: 58/383 = 15.1% incorrect; 20/20 below B0 | 15.1%; 20/20 | `results/finite_shot/finite_shot_setupB.json` | Abstract; §6 | Table 5 | VERIFIED |
| Setup B: 10,000 shots: 39.9 ± 15.4; 24 incorrect (6.0%) | 39.9 ± 15.4; 6.0% | `results/finite_shot/finite_shot_setupB.json` | §6 | Table 5 | VERIFIED |
| Setup C: each draw's exact-feature model on one 1,000-shot realisation | QGD-Δ val-loss: 11.6 ± 5.0 | `results/stage2/stage2_supplementary.json → FS2` | §6 | Table 5c; Fig. 5c | VERIFIED |
| Setup C: QGD-Δ val-loss: 70 incorrect (30.2%), 20/20 below B0 | 30.2%; 20/20 | `results/stage2/stage2_supplementary.json → FS2` | §6 | Table 5c | VERIFIED |
| Setup C: QGD-Δ PD-CV: 19.6 ± 9.7; 48 incorrect (12.2%) | 12.2% | `results/stage2/stage2_supplementary.json → FS2` | §6 | Table 5c | VERIFIED |

---

## I. Secondary Low-Cost Levels (robustness)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| PBE/SZ: B0 / QGD-Δ / MF | 41 / 66 / 74 | `results/main_results/main_results.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| PBE/SZ: QGD-Δ − B0 = +25 [9, 42], p = 0.0093 | +25 [9, 42] | `results/statistics/main_tests.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| PBE/DZP: B0 / QGD-Δ / MF | 679 / 731 / 750 | `results/main_results/main_results.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| PBE/DZP: QGD-Δ − B0 = +52 [30, 74], p = 1.4 × 10⁻⁵ | +52 [30, 74] | `results/statistics/main_tests.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| B3LYP/TZP: B0 / QGD-Δ / MF | 830 / 806 / 851 | `results/main_results/main_results.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| B3LYP/TZP: QGD-Δ − B0 = −24 [−45, −3], p = 0.037 | −24 [−45, −3] | `results/statistics/main_tests.json` | §7.1, Table 6a | Table 6a | VERIFIED |
| MF ≥ QGD-Δ at every level | qualitative | `01_FINAL_MANUSCRIPT.md` | §4.2, §7.1 | Table 6a | VERIFIED |

---

## J. External Sets & Other Robustness

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Table / Figure | Status |
|---|---|---|---|---|---|
| External X1: 40 graphs, 79 pairs, 10–14 heavy atoms | B0 4, Q1 3, MF 17, WL 8, FP 7, GB 11 | `analysis/QML/results/qml_external.json` | §7.2, Table 6b | Table 6b | VERIFIED |
| External X1: MF coverage 0.75 with 2 incorrect | 0.75 | `analysis/QML/results/qml_external.json` | §7.2 | Table 6b | VERIFIED |
| External X2: single C8H8 graph, W1-F12 reference | B0 180 (2 wrong), Q1 211 (1 wrong) | `analysis/QML/results/qml_external.json` | §7.2, Table 6b | Table 6b | VERIFIED |
| 200 CAL/TEST re-splits: QGD-Δ / B0 / MF mean | 380 / 255 / 338 | `results/controls/controls.json` | §7.2 | Table 6b | VERIFIED |
| Calibration-graph bootstrap: QGD-Δ − B0 mean +93 [−25, 244] | +93 [−25, 244] | `results/controls/controls.json` | §7.2 | — | VERIFIED |

---

## K. Limitations (all disclosed in manuscript)

| Poster Claim | Value / Wording | Source File | Manuscript Ref. | Status |
|---|---|---|---|---|
| Single frozen draw and split | L1 | `06_FINAL_LIMITATIONS.md` | §9.1 | VERIFIED |
| Selection-rule dependence (PD-CV effect) | L2 | `06_FINAL_LIMITATIONS.md` | §9.2 | VERIFIED |
| Grid-edge selections | L3 | `06_FINAL_LIMITATIONS.md` | §9.2 | VERIFIED |
| Calibration-set variance | L4 | `06_FINAL_LIMITATIONS.md` | §9.3 | VERIFIED |
| No quantum-specific attribution | L5 | `06_FINAL_LIMITATIONS.md` | §9.4 | VERIFIED |
| Interaction-off coverage gate failure | L6 | `06_FINAL_LIMITATIONS.md` | §9.4 | VERIFIED |
| Classical baselines certified more | L7 | `06_FINAL_LIMITATIONS.md` | §9.5 | VERIFIED |
| Fingerprint under-coverage | L8 | `06_FINAL_LIMITATIONS.md` | §9.5 | VERIFIED |
| Gradient-boosting data budget | L9 | `06_FINAL_LIMITATIONS.md` | §9.5 | VERIFIED |
| B3LYP/TZP reversal | L12 | `06_FINAL_LIMITATIONS.md` | §9.6 | VERIFIED |
| Reference dependence (G4(MP2)) | L13 | `06_FINAL_LIMITATIONS.md` | §9.7 | VERIFIED |
| Dataset scope (QM9 ≤ 9 heavy atoms, similarity-selected) | L14 | `06_FINAL_LIMITATIONS.md` | §9.8 | VERIFIED |
| Simulation only; fixed feature map | L15 | `06_FINAL_LIMITATIONS.md` | §9.9 | VERIFIED |
| Finite-shot sensitivity | L16 | `06_FINAL_LIMITATIONS.md` | §9.10 | VERIFIED |
| Protocol timing not verifiable | L17 | `06_FINAL_LIMITATIONS.md` | §9.11 | VERIFIED |
| Conditional inference; TEST reuse | L18 | `06_FINAL_LIMITATIONS.md` | §9.12 | VERIFIED |
| Historical values (p=0.0005, 246) | L19 | `06_FINAL_LIMITATIONS.md` | §9.13 | VERIFIED |

---

## L. What the Poster Does NOT Claim

| Claim | Status | Reason | Source |
|---|---|---|---|
| Quantum advantage | NOT CLAIMED | No hardware experiment; exact classical simulation | §8, §9 |
| Quantum hardware execution | NOT CLAIMED | All features from classical simulation | §3.5 |
| Quantum supremacy | NOT CLAIMED | Explicitly disclaimed | §1 Intro |
| Superiority over all classical baselines | NOT SUPPORTED | WL 523, FP 505, GB 615 all exceed QGD-Δ 352 | §4.3 |
| Improvement robust across training draws | NOT SUPPORTED | 5/20 draws above B0 under validation-loss | §5 |
| Finite-shot usefulness | NOT SUPPORTED | All three setups below B0 at 1,000 shots | §6 |
| Quantum-specific attribution | NOT SUPPORTED | MF 358 vs QGD-Δ 352, p = 0.622 | §4.2 |

---

## M. Key Verified Numbers Summary (for poster display)

| Metric | B0 | QGD-Δ | Mean-Field | WL | Fingerprint | Gradient Boosting |
|---|---|---|---|---|---|---|
| Certified pairs (of 1,534) | 287 | 352 | 358 | 523 | 505 | 615 |
| Incorrect certificates | 2 | 0 | 0 | 0 | 1 | 0 |
| Graph coverage | 0.934 | 0.961 | 0.928 | 0.961 | 0.906† | 0.956 |
| Training molecules | — | 8,000 | 8,000 | 8,000 | 8,000 | 34,610‡ |
| Difference vs QGD-Δ | −65 | — | +6 | +171 | +153 | +263 |
| 95% CI vs QGD-Δ | [39, 92] | — | [−26, 14] | [141, 201] | [124, 181] | [229, 298] |
| Holm p vs QGD-Δ | 4.39e-6 | — | 0.622 | 1.3e-23 | 2.1e-20 | 3.0e-35 |

† Fingerprint under-covers on this split (CP upper 0.944 < 0.95)  
‡ Gradient boosting trained on ≈ 4.3× more molecules, untuned settings

---

## Document Provenance

- **Manuscript (authoritative):** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (final), `QGD_Delta_LaTeX/main.tex` (LaTeX rendering)
- **Claim-evidence map:** `QGD_Delta_Manuscript/04_FINAL_CLAIM_EVIDENCE_MAP.md` (134 registry rows, 0 discrepancies)
- **Limitations:** `QGD_Delta_Manuscript/06_FINAL_LIMITATIONS.md`
- **Traceability conflicts:** `QGD_Delta_Traceability/TRACEABILITY_CONFLICTS.md` (C-1, C-2, C-3, S-1 all resolved)
- **Reproducibility package:** `QGD_Delta_Reproducibility/` (result files, scripts, registries)
- **All values verified** against both the manuscript and the package result files unless marked otherwise.