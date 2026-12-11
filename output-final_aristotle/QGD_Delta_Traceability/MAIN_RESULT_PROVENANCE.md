# QGD-Δ — Main result provenance (primary frozen evaluation)

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

This file traces the primary frozen evaluation (GFN2-xTB → electronic G4(MP2), held-out TEST split) end to
end, separately for the original certification framework **B0** and for **QGD-Δ** (model id `Q1`). All numbers are
read from the evidence files when this file is generated (Section 3). Model ids used in the code: `B0` = frozen
certifier without Δ-model; `Q1` = QGD-Δ; `B5MF` = mean-field; `B5WL` = Weisfeiler–Lehman; `B4` = fingerprint kernel;
`B3` = gradient boosting.

## 1. Pipeline — original certification framework (B0)


| Stage | What happens / value | Independent read-back | Code location |
|---|---|---|---|
| INPUT DATA | `analysis/E0/data/qm9_molecules.csv` (133,055 rows; SHA-256 `3b0729673bdb2dbb…`, listed in `data/checksums.txt`) built by `analysis/E0/scripts/prep_qm9.py` (inner join MultiXC-QM9 × QM9-G4(MP2); `ref_AE = (AE_G4(MP2),0K + 0.9854 ZPE) × 627.5095`; `b = AE_level × 23.0605 − ref_AE`) | same file | `analysis/E0/scripts/prep_qm9.py:20` |
| PREPROCESSING | formula-level split `por_f` (sha256 of `20260928\|S1\|<formula>` mod 8 → TRAIN < 2, CAL < 5, else TEST); certification graphs `build` (≥ 5 molecules per formula, ≤ 10 anchors, most-Tanimoto-similar isomer, duplicates removed); bond-count correction `correct(b, BOND, TRAIN)`; 10 pair descriptors `features` | same, executed unchanged inside `qml_common.setup` and the package `data_loading.setup` | `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/S1/scripts/s1_qm9.py:164`; `analysis/S1/scripts/s1_qm9.py:116`; `analysis/QML/scripts/qml_common.py:23` |
| MOLECULAR REPRESENTATION | none: B0 has no Δ-model (per-molecule prediction g ≡ 0) |  | `analysis/QML/scripts/qml_eval.py:89` |
| PREDICTION | corrected error bc = b − X·coef (bond-count correction only) |  | `analysis/S1/scripts/s1_qm9.py:164` |
| PAIR DIFFERENCING | Eh = ref + bc; Δ̂_ik = Eh_i − Eh_k (computable from approximate energies + correction only); s_ik = \|bc_i − bc_k\| |  | `analysis/S1/scripts/s1_qm9.py:184` |
| CERTIFICATION | σ_ik = exp(φᵀθ) (θ: least squares of log(s+0.1) on TRAIN pairs); q = conformal rank of the CAL graph maxima of s/σ (α = 0.05; rank 137 of 143); certify iff \|Δ̂\| > σ·q; wrong iff sign(Δ̂) ≠ sign(Δ_ref) or Δ_ref = 0 |  | `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/E1/scripts/e1_common.py:22`; `QGD_Delta_Reproducibility/src/certification.py:27` |
| COUNTING | n_cert = 287, n_wrong = 2, graph coverage 0.934, median bound 10.56 kcal/mol, reference molecules needed 2,256 | recount from `test_edge_certificates.csv` (model B0): n_cert = 287, n_wrong = 2, coverage 0.934, median bound 10.56, reference molecules 2,256 | `analysis/QML/scripts/qml_eval.py:34` |
| STATISTICS | B0 is the comparator of the paired tests (Section 3) |  |  |
| FINAL RESULT | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B0.GFN2-xTB | original: `analysis/QML/results/qml_results.json` → models.B0.GFN2-xTB.GM (n_cert 287) |  |
| TABLE / FIGURE | Table 2 (row 1); Figure 3 (bar 'B0'); Table 6 panel A (GFN2-xTB row) |  | `QGD_Delta_Reproducibility/scripts/generate_tables.py`, `generate_figures.py` |
| MANUSCRIPT CLAIM | Abstract (F01), §4.1 |  |  |

## 2. Pipeline — QGD-Δ (Q1)

| Stage | What happens / value | Independent read-back | Code location |
|---|---|---|---|
| INPUT DATA | `analysis/E0/data/qm9_molecules.csv` (133,055 rows; SHA-256 `3b0729673bdb2dbb…`, listed in `data/checksums.txt`) built by `analysis/E0/scripts/prep_qm9.py` (inner join MultiXC-QM9 × QM9-G4(MP2); `ref_AE = (AE_G4(MP2),0K + 0.9854 ZPE) × 627.5095`; `b = AE_level × 23.0605 − ref_AE`) | same file | `analysis/E0/scripts/prep_qm9.py:20` |
| PREPROCESSING | formula-level split `por_f` (sha256 of `20260928\|S1\|<formula>` mod 8 → TRAIN < 2, CAL < 5, else TEST); certification graphs `build` (≥ 5 molecules per formula, ≤ 10 anchors, most-Tanimoto-similar isomer, duplicates removed); bond-count correction `correct(b, BOND, TRAIN)`; 10 pair descriptors `features` | same, executed unchanged inside `qml_common.setup` and the package `data_loading.setup` | `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/S1/scripts/s1_qm9.py:164`; `analysis/S1/scripts/s1_qm9.py:116`; `analysis/QML/scripts/qml_common.py:23` |
| MOLECULAR REPRESENTATION | heavy-atom graph from SMILES → H = (Ω/2)ΣX_u − Σδ_u n_u + UΣw_uv n_u n_v (Ω = U = 1, η = 0.25, δ by element) → exact state-vector evolution from \|0…0⟩ at t = 0.5…4.0 → Z-basis distribution → 18 features × 8 times = 144 per molecule; cached in `analysis/QML/data/features_ideal.npz` (key `QGD`; SHA-256 `3e8d3d7c08281047…`) | `reproduce_main_result.py --regen-features N` (documented deeper re-execution) recomputes a sample from SMILES | `analysis/QML/scripts/qgd.py:21`; `analysis/QML/scripts/qgd.py:33`; `analysis/QML/scripts/qgd.py:57`; `analysis/QML/scripts/qgd.py:70`; `analysis/QML/scripts/qgd.py:88`; `analysis/QML/scripts/compute_features.py:19` |
| PREDICTION | KRR, RBF γ = m / median squared distance, 5-fold formula-grouped MSE-CV over m ∈ {0.25,…,4}, λ ∈ {10⁻³,…,1}, trained on the 8,000-molecule TRAIN subsample (seed 20260929); per-molecule predictions g stored in `analysis/QML/data/preds_Q1.npz` (SHA-256 `12ed540536d00bde…`); selected (m, λ) in `preds_meta.json` | `reproduce_main_result.py --refit` (documented deeper re-execution; recorded max prediction difference 1.6e-10 kcal/mol) | `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/qml_common.py:23`; `QGD_Delta_Reproducibility/src/data_loading.py:33` |
| PAIR DIFFERENCING | bc = BC − g (per molecule); Δ̂_ik = Eh_i − Eh_k with Eh = ref + bc: the pair correction is the difference g_i − g_k of two per-molecule predictions |  | `analysis/QML/scripts/qml_eval.py:90`; `analysis/S1/scripts/s1_qm9.py:184` |
| CERTIFICATION | identical frozen layer as B0 (σ-model refitted on TRAIN pairs with the Q1-corrected residuals; CAL graph-max conformal quantile; same rule) |  | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184` |
| COUNTING | n_cert = 352, n_wrong = 0, graph coverage 0.961, median bound 11.49, reference molecules needed 2,155, pair-residual MAE 2.72 | recount (model Q1): n_cert = 352, n_wrong = 0, coverage 0.961, median bound 11.49, reference molecules 2,155, MAE 2.72 | `analysis/QML/scripts/qml_eval.py:34` |
| STATISTICS | QGD-Δ − B0 = +65; 95% graph-cluster bootstrap CI [39, 92] (10⁴ resamples); exact sign-flip raw p = 2.2e-06, Holm (5 comparators) 4.39e-06; historical 10⁴-MC Holm p 0.0005 | recount of per-graph differences from the certificate table: diff +65, graphs better/worse 67/23; `exact_signflip.json` (independent decision layer): p_exact 2.2e-06, Holm 4.39e-06 | `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `analysis/QML/scripts/qml_eval.py:61` |
| FINAL RESULT | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.Q1.GFN2-xTB; `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0 | original: `analysis/QML/results/qml_results.json` → models.Q1.GFN2-xTB.GM (n_cert 352) and tests.GFN2-xTB.B0 |  |
| TABLE / FIGURE | Table 2 (row 2 + notes); Figure 3 (bar 'QGD-Δ' + bracket annotation); Figure 2b (scatter of Q1 test pairs); Table 6 panel A |  | `QGD_Delta_Reproducibility/scripts/generate_tables.py`, `generate_figures.py` |
| MANUSCRIPT CLAIM | Abstract (F02–F04), §4.1 (F05–F11), Table 7 row 1 |  |  |

## 3. Primary numerical results (read from the evidence files)

| Quantity | Value (read at generation) | Evidence source | Cross-check | Claim ID(s) |
|---|---|---|---|---|
| Molecular formula groups (TEST graphs) | 181 | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TEST.n_p1_graphs | recount 181 | D05, D06 |
| Isomer-pair count (TEST) | 1,534 | dataset.TEST.n_p1_edges | recount 1,534 | D05, D06 |
| Distinct TEST molecules | 2,749 | dataset.TEST.n_p1_molecules | recount 2,749 | D05 |
| Baseline (B0) certificates | 287 | models.B0.GFN2-xTB.n_cert | recount 287; original 287 | F01 |
| Baseline incorrect certificates | 2 | models.B0.GFN2-xTB.n_wrong | recount 2; original 2 | F01 |
| QGD-Δ certificates | 352 | models.Q1.GFN2-xTB.n_cert | recount 352; original 352 | F02 |
| QGD-Δ incorrect certificates | 0 | models.Q1.GFN2-xTB.n_wrong | recount 0; original 0 | F02 |
| Certificate difference QGD-Δ − B0 | +65 | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.diff | recount +65; original +65 | F03 |
| 95% CI (graph-cluster bootstrap, 10⁴) | [39, 92] | tests.GFN2-xTB.B0.ci95 | original [39.0, 92.0] | F03 |
| Raw statistical test (exact sign-flip p) | 2.2e-06 | tests.GFN2-xTB.B0.p_exact | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` p_exact 2.2e-06 | F05 |
| Holm-adjusted p (exact) | 4.39e-06 | tests.GFN2-xTB.B0.p_holm_exact | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` 4.39e-06; `analysis/QGD_FINAL_PAPER_BLUEPRINT/results/exact_signflip_check.json` (blueprint copy) | F04, F05 |
| Historical Monte-Carlo Holm p | 0.0005 | tests.GFN2-xTB.B0.p_holm_mc | original `analysis/QML/results/qml_results.json` tests.GFN2-xTB.B0.p_holm 0.0005 (raw p_perm 0.0001 = 1/10,001 floor) | F06 |
| Molecule-level correlation QGD-Δ vs MF | 0.85 | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → correlation_Q1_MF.molecule_pearson | registry row 'molecule level' | M03, M04 |
| Pair-level correlation QGD-Δ vs MF | 0.73 | correlation_Q1_MF.pair_pearson | registry row 'pair level' | M04 |

## 4. Notes

* The original certification framework (B0) and QGD-Δ use the **same** split, certification graphs, σ-descriptor set,
  calibration rule and α. The only difference is the per-molecule Δ-prediction g subtracted before differencing
  (g ≡ 0 for B0).
* The package re-derives the frozen evaluation from the stored per-molecule predictions (`preds_*.npz`) by executing
  the frozen `evaluate` unchanged. Fitting the models again is a documented optional deeper re-execution
  (`--refit`); it was not run for this audit.
* Two decision-layer implementations are in the package: the frozen layer and the independent Stage-1 layer
  (`audit_common.independent_certify`, whose certificate vectors are stored in
  `analysis/STAGE1_AUDIT/results/a2_cert_*.npz`). The exact p-values of `exact_signflip.json` come from the
  independent layer, and those of `main_tests.json` come from the frozen layer. They agree (Section 3).
* The 95% CI [39, 92] uses 10⁴ bootstrap resamples (`qml_eval.py::paired_test`, seed 20260929 + 99). The Stage-1
  high-resolution record `a3_statistics.json` gives [39, 91] with 10⁵ resamples. This is a Monte-Carlo resolution
  difference, not a conflict (see `STATISTICS_TRACEABILITY.md`).
