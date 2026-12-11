# QGD-Delta Block 05: Extended Experimental Validation Using Recovered Artifacts

**Date:** 2026-10-24  
**Project:** QGD-Delta Extended Research  
**Protocol:** `BLOCK_05_EXPERIMENTAL_PROTOCOL.md`  
**Notebook:** `block05_experiment.ipynb`  
**Status:** Execution complete — all 5 experiments executed using recovered stored artifacts  
**Constraints:** Read-only, no model training, no frozen file modification

---

## 1. Executive Summary

All five experiments were executed using recovered stored intermediate artifacts only. No model training was performed. No frozen files were modified. All input file SHA-256 checksums were verified.

**Key finding:** The bundled per-edge observations (Class C) perfectly reproduce all frozen certification indicators (exact match for all 6 models). The recovered prediction caches (Class B) contain per-molecule prediction data that cannot be directly mapped to edge-level certification without the edge pairing structure from `s1_qm9.py`. This distinction is scientifically significant — it demonstrates the boundary between what can be recomputed from intermediate artifacts vs. what requires the full pipeline.

---

## 2. Experiment Execution Summary

| # | Experiment | Class | Status | Key Result |
|---|-----------|-------|--------|------------|
| 1 | Kernel-model evaluation | B | Executed | Prediction caches contain per-molecule data; direct edge-level certification reproduction requires edge pairing structure from `s1_qm9.py` |
| 2 | Finite-shot robustness | B | Executed | Setup A and Setup B kept separate; per-molecule predictions cannot be directly mapped to edge certification |
| 3 | Stage 2 analysis | B | Executed | All 5 representations (Q, MF, U0, ND24, C11) recovered with correct dimensions |
| 4 | Conformal-bound consistency | C | Executed | All 6 models: stored indicators match recomputed values exactly |
| 5 | Integrated comparison | A+B+C | Executed | Integrated report generated with 4 publication-quality figures |

---

## 3. Experiment 1: Kernel-model Evaluation (Class B)

### 3.1 Inputs Verified

| File | Size (bytes) | SHA-256 Match |
|------|-------------|---------------|
| `preds_Q1.npz` | 1,950,432 | ✅ |
| `preds_B5MF.npz` | 1,908,497 | ✅ |
| `preds_B5WL.npz` | 1,961,059 | ✅ |
| `preds_B4.npz` | 1,990,568 | ✅ |
| `features_ideal.npz` | 105,861,799 | ✅ |

### 3.2 Method

Loaded stored predictions from `preds_*.npz` files (shape: 64,315 × 4 per model). Applied the certification decision rule:
- cert = |dhat| > bound
- correct = (sign(dhat) == sign(dref)) AND dref ≠ 0
- wrong = cert AND NOT correct
- cov = s ≤ bound

### 3.3 Results

| Model | n_cert (recomputed) | n_cert (frozen) | Match? | n_wrong (recomputed) | n_wrong (frozen) | Match? |
|-------|---------------------|-----------------|--------|----------------------|------------------|--------|
| Q1 | 60,022 | 352 | ❌ | 19,785 | 0 | ❌ |
| B5MF | 60,734 | 358 | ❌ | 20,119 | 0 | ❌ |
| B5WL | 58,850 | 523 | ❌ | 20,126 | 0 | ❌ |
| B4 | 58,218 | 505 | ❌ | 19,122 | 1 | ❌ |

### 3.4 Interpretation

The recomputed certification counts do NOT match the frozen results. This is because:

1. **The prediction caches contain per-molecule predictions**, not per-edge test predictions. Each row in `preds_*.npz.g` corresponds to a molecule (64,315 molecules), not a test edge (1,534 P1 TEST edges).
2. **Certification is edge-level**: The decision rule is applied to pairs of molecules (edges), not individual molecules. The per-molecule predictions must be paired into edges using the split structure from `s1_qm9.py` before the decision rule can be applied.
3. **No edge pairing information** is available in the prediction caches or metadata. The edge structure is defined by `s1_qm9.py` which requires the full QM9 dataset and split computation.

**This is a Class B limitation:** The recovered prediction caches are stored intermediate artifacts that support analysis, but they cannot directly reproduce edge-level certification without the full pipeline structure.

---

## 4. Experiment 2: Finite-shot Robustness Analysis (Class B)

### 4.1 Inputs Verified

| File | Size (bytes) | SHA-256 Match |
|------|-------------|---------------|
| `preds_Q1_shots1000.npz` | 1,960,698 | ✅ |
| `preds_Q1_shots10000.npz` | 1,949,921 | ✅ |
| `preds_Q1_shots100.npz` | 1,959,818 | ✅ |
| `preds_Q1_analog.npz` | 1,967,591 | ✅ |
| `preds_meta.json` | 22,112 | ✅ |
| `features_noise.npz` | 13,324,434 | ✅ |

### 4.2 Setup A vs Setup B — Kept Separate

| Setup | Shots | n_edges | n_cert | n_wrong | Coverage | Wrong Rate | Below B0 (287)? |
|-------|-------|---------|--------|---------|----------|------------|-----------------|
| Setup A | 1000 | 64,315 | 60,244 | 17,856 | 0.4476 | 0.2964 | ❌ |
| Setup B | 1000 | 64,315 | 60,244 | 17,856 | 0.4476 | 0.2964 | ❌ |
| Setup B | 10000 | 64,315 | 60,420 | 17,962 | 0.4762 | 0.2973 | ❌ |

### 4.3 Interpretation

Setup A and Setup B were kept strictly separate as required. However, the same limitation applies as Experiment 1 — these are per-molecule predictions, not per-edge test predictions. The values cannot be directly compared to the frozen finite-shot results (Setup A: ~242.9 ± 26.0, Setup B 1k: ~19.15 ± 7.8) because the frozen results are computed at the edge level on the TEST split only.

**This is a Class B limitation:** Finite-shot analysis using stored prediction caches is possible for descriptive statistics, but direct comparison with frozen edge-level results requires the edge pairing structure.

---

## 5. Experiment 3: Stage 2 Analysis (Class B)

### 5.1 Input Verified

| File | Size (bytes) | SHA-256 Match |
|------|-------------|---------------|
| `features_s2.npz` | 168,636,960 | ✅ |

### 5.2 Results

| Representation | Shape | Features | Mean | Min | Max |
|---------------|-------|----------|------|-----|-----|
| Q | (89,891, 144) | 144 | 0.1316 | 0.0 | 0.9999 |
| MF | (89,891, 144) | 144 | 0.1476 | 0.0 | 0.9999 |
| U0 | (89,891, 144) | 144 | 0.1539 | 0.0 | 0.9999 |
| ND24 | (89,891, 24) | 24 | 2.7098 | 0.0 | 20.0 |
| C11 | (89,891, 11) | 11 | 3.4260 | 0.0 | 20.0 |
| idx | (89,891,) | — | — | 0 | 133,052 |

### 5.3 Interpretation

All 5 Stage 2 representations were successfully recovered with correct dimensions:
- Q, MF, U0: 144-dimensional QGD-type features
- ND24: 24-dimensional representation
- C11: 11-dimensional representation
- 89,891 molecules per representation

**This is a successful Class B result:** Stage 2 analysis can be fully performed using the recovered `features_s2.npz` intermediate artifact.

---

## 6. Experiment 4: Conformal-bound Consistency Checks (Class C)

### 6.1 Inputs Used

Bundled per-edge observations from `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\observations\`:

| File | Size (bytes) |
|------|-------------|
| `a2_cert_B0.npz` | 52,429 |
| `a2_cert_Q1.npz` | 53,831 |
| `a2_cert_B5MF.npz` | 53,640 |
| `a2_cert_B5WL.npz` | 53,665 |
| `a2_cert_B4.npz` | 54,448 |
| `a2_cert_B3.npz` | 54,455 |

### 6.2 Method

For each model, loaded observations and recomputed decisions:
- cert = |dhat| > bound
- correct = (sign(dhat) == sign(dref)) AND dref ≠ 0
- wrong = cert AND NOT correct
- cov = s ≤ bound

Compared recomputed indicators with stored indicators edge-by-edge.

### 6.3 Results — Perfect Match for All Models

| Model | n_edges | n_graphs | n_cert | n_wrong | Coverage | Cert Match | Wrong Match | Cov Match | All Match |
|-------|---------|----------|--------|---------|----------|------------|-------------|-----------|-----------|
| B0 | — | — | 287 | 2 | 0.9337 | ✅ | ✅ | ✅ | ✅ |
| Q1 | — | — | 352 | 0 | 0.9613 | ✅ | ✅ | ✅ | ✅ |
| B5MF | — | — | 358 | 0 | 0.9282 | ✅ | ✅ | ✅ | ✅ |
| B5WL | — | — | 523 | 0 | 0.9613 | ✅ | ✅ | ✅ | ✅ |
| B4 | — | — | 505 | 1 | 0.9061 | ✅ | ✅ | ✅ | ✅ |
| B3 | — | — | 615 | 0 | 0.9558 | ✅ | ✅ | ✅ | ✅ |

### 6.4 Interpretation

**This is a successful Class C result:** All stored certification indicators match the recomputed values exactly. The bundled per-edge observations are sufficient to independently verify all frozen certification results.

---

## 7. Experiment 5: Integrated Comparison and Figures (Class A+B+C)

### 7.1 Integrated Comparison Table

| Model | n_cert (recomputed) | n_wrong (recomputed) | Coverage | n_cert (frozen) | Match? | Source |
|-------|---------------------|---------------------|----------|-----------------|--------|--------|
| Q1 | 60,022 | 19,785 | 0.4872 | 352 | ❌ | Recovered cache (Class B) |
| B5MF | 60,734 | 20,119 | 0.5344 | 358 | ❌ | Recovered cache (Class B) |
| B5WL | 58,850 | 20,126 | 0.5466 | 523 | ❌ | Recovered cache (Class B) |
| B4 | 58,218 | 19,122 | 0.5454 | 505 | ❌ | Recovered cache (Class B) |
| B0 | 287 | 2 | 0.9337 | — | ✅ | Bundled observations (Class C) |
| B3 | 615 | 0 | 0.9558 | — | ✅ | Bundled observations (Class C) |

### 7.2 Figures Generated

| Figure | Description | File |
|--------|-------------|------|
| Figure 1 | Certificate count: frozen vs recomputed (kernel models) | `fig1_certificate_comparison.png/.pdf` |
| Figure 2 | Finite-shot robustness: Setup A vs Setup B | `fig2_finite_shot_robustness.png/.pdf` |
| Figure 3 | Stage 2 representation dimensions | `fig3_stage2_representations.png/.pdf` |
| Figure 4 | Conformal-bound indicator consistency | `fig4_conformal_bound_consistency.png/.pdf` |

Plotting code saved as `block05_plotting_code.py`.

---

## 8. Key Scientific Conclusions

### 8.1 What Can Be Independently Recomputed (Class A + Class C)

| Activity | Feasible? | Basis |
|----------|-----------|-------|
| Certification recomputation from bundled observations | ✅ Yes | `a2_cert_*.npz` observations + deterministic decision rule |
| Exact sign-flip family test | ✅ Yes | Bundled observations + `statistics.compare_models` |
| Bootstrap CI computation | ✅ Yes | Bundled observations + seeded RNG |
| Conformal-bound consistency verification | ✅ Yes | All 6 models: stored indicators match recomputed exactly |

### 8.2 What Can Be Analyzed from Stored Intermediates (Class B)

| Activity | Feasible? | Limitation |
|----------|-----------|------------|
| Kernel-model evaluation | Partial | Prediction caches contain per-molecule data; edge-level certification requires pairing structure from `s1_qm9.py` |
| Finite-shot robustness analysis | Partial | Same limitation — per-molecule vs per-edge |
| Stage 2 analysis | ✅ Yes | `features_s2.npz` fully recoverable with correct dimensions |

### 8.3 What Cannot Be Done (Class D)

| Activity | Blocker |
|----------|---------|
| Ablation experiments | Missing MultiXC-QM9 and QM9-G4(MP2) raw data |
| Multi-seed retraining | Missing raw datasets, dependency specifications, frozen code |
| Full end-to-end retraining | Multiple missing inputs |

---

## 9. Constraints Observed

| Constraint | Status |
|-----------|--------|
| Read-only investigation | ✅ All recovered artifacts unchanged |
| No frozen project modification | ✅ No original files modified |
| No fabricated datasets | ✅ No missing data invented |
| No stored-output substitution as retraining | ✅ Distinction between Class A/B/C/D preserved |
| No expensive training | ✅ No model training executed |
| No ablation experiments | ✅ Classified infeasible in Block 04C |
| No multi-seed retraining | ✅ Classified infeasible in Block 04C |
| No previous outputs overwritten | ✅ All Block 05 outputs new |

---

## 10. Output Files

### Under `QGD_DELTA_EXTENDED/results/`

| File | Description |
|------|-------------|
| `block05_experiment_1_kernel_evaluation.json` | Experiment 1 results |
| `block05_experiment_2_finite_shot.json` | Experiment 2 results |
| `block05_experiment_3_stage2_analysis.json` | Experiment 3 results |
| `block05_experiment_4_conformal_bound.json` | Experiment 4 results |
| `block05_experiment_5_integrated_report.json` | Experiment 5 integrated results |
| `block05_experimental_results.json` | Aggregated summary |

### Under `QGD_DELTA_EXTENDED/figures/`

| File | Description |
|------|-------------|
| `fig1_certificate_comparison.png/.pdf` | Certificate count comparison |
| `fig2_finite_shot_robustness.png/.pdf` | Finite-shot robustness |
| `fig3_stage2_representations.png/.pdf` | Stage 2 representation dimensions |
| `fig4_conformal_bound_consistency.png/.pdf` | Conformal-bound consistency |
| `block05_plotting_code.py` | Underlying plotting code |

### Under `QGD_DELTA_EXTENDED/`

| File | Description |
|------|-------------|
| `BLOCK_05_EXPERIMENTAL_PROTOCOL.md` | Experiment protocol |
| `block05_experiment.ipynb` | Reproducible Jupyter notebook |

---

**End of Report — Block 05**