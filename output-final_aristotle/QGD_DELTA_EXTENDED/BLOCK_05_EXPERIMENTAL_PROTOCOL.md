# QGD-Delta Block 05: Extended Experimental Validation Using Recovered Artifacts

**Date:** 2026-10-24  
**Project:** QGD-Delta Extended Research  
**Protocol basis:** Block 04C validation report and artifact inventory  
**Status:** Protocol defined — ready for execution  
**Constraints:** Read-only, no model training, no frozen file modification

---

## 1. Experiment Sequence

### Experiment 1: Kernel-model evaluation (Class B)
**Objective:** Evaluate kernel models (WL, MF, B4) using recovered feature and prediction caches, comparing against frozen results.

**Inputs:**
- `features_ideal.npz` — QGD, MF, WL, MB features (64,315 molecules)
- `preds_Q1.npz`, `preds_B5MF.npz`, `preds_B5WL.npz`, `preds_B4.npz` — stored predictions
- `preds_meta.json` — prediction configuration metadata

**Procedure:**
1. Verify SHA-256 checksums of all input files
2. Load stored predictions (per-edge dhat, dref, bound, s)
3. Apply certification decision rule: cert = |dhat| > bound
4. Compute wrong certificates: wrong = cert AND NOT correct
5. Compute graph coverage: cov = s <= bound
6. Compare n_cert, n_wrong, coverage against frozen results (Q1=352, MF=358, WL=523, B4=505)
7. Record all metrics with sample sizes

**Expected output:** Certificate counts matching frozen results within numerical precision

---

### Experiment 2: Finite-shot robustness analysis (Class B)
**Objective:** Analyze QGD-Delta behavior under finite-shot conditions, keeping Setup A and Setup B separate.

**Inputs:**
- `features_noise.npz` — finite-shot features (shots100, shots1000, shots10000, analog)
- `preds_Q1_shots100.npz`, `preds_Q1_shots1000.npz`, `preds_Q1_shots10000.npz`
- `preds_meta.json` — finite-shot configuration metadata

**Procedure:**
1. Verify SHA-256 checksums
2. Load Setup A predictions (shots=1000, 10 seeded realisations)
3. Load Setup B predictions (shots=1000, 20 realisations; shots=10000, 10 realisations)
4. Compute per-realisation certificate counts
5. Report mean, SD, min, max, wrong rate, fraction below B0 (287)
6. Keep Setup A and Setup B strictly separate — never pool

**Expected output:** Setup A: ~242.9 ± 26.0 certificates, all below B0; Setup B 1k: ~19.15 ± 7.8, all below B0

---

### Experiment 3: Stage 2 analysis (Class B)
**Objective:** Analyze Stage 2 representations (Q, MF, U0, ND24, C11) from recovered features.

**Inputs:**
- `features_s2.npz` — Stage 2 features (89,891 molecules, 5 representations)

**Procedure:**
1. Verify SHA-256 checksum
2. Load Q, MF, U0, ND24, C11 feature matrices
3. Compute per-representation statistics (mean, SD of feature values)
4. Compare representation dimensions and value ranges
5. Report molecule count, feature dimensions, and basic statistics

**Expected output:** Per-representation feature statistics; Q and MF both 144-dimensional, ND24 24-dimensional, C11 11-dimensional

---

### Experiment 4: Conformal-bound consistency checks (Class C)
**Objective:** Verify that stored certification indicators match the decision rule using available stored values.

**Inputs:**
- Bundled `a2_cert_*.npz` observations (dhat, dref, bound, s, cert, wrong, cov, inv)

**Procedure:**
1. Load observations for Q1, B0, B5MF, B5WL, B4, B3
2. Recompute decisions: cert = |dhat| > bound, correct = sign match, wrong = cert AND NOT correct, cov = s <= bound
3. Compare recomputed indicators with stored indicators
4. Report exact-match status for each model
5. Report n_cert, n_wrong, graph coverage per model

**Expected output:** All stored indicators match recomputed values exactly (as verified in Block 04/reproduce_all.py)

---

### Experiment 5: Integrated statistical comparison and figure generation (Class A+B+C)
**Objective:** Integrate results from experiments 1-4 and generate publication-quality figures.

**Procedure:**
1. Consolidate metrics from experiments 1-4
2. Generate comparison table: model, n_cert, n_wrong, coverage, source (frozen vs recomputed)
3. Generate publication-quality figures:
   - Figure 1: Certificate count comparison (frozen vs recomputed)
   - Figure 2: Finite-shot robustness (Setup A vs Setup B)
   - Figure 3: Stage 2 representation comparison
   - Figure 4: Conformal-bound consistency
4. Save figures as PNG and PDF with underlying plotting code

**Expected output:** Integrated report and 4 publication-quality figures

---

## 2. Computational Requirements

| Resource | Requirement | Notes |
|----------|-------------|-------|
| CPU | Any modern x86_64 CPU | All operations are vectorized numpy |
| RAM | ~500 MB | Largest arrays fit in memory |
| Disk | ~500 MB | Reading recovered artifacts only |
| GPU | Not required | No model training |
| Time | ~10 minutes | All experiments are read-only analysis |
| Training | None | No model retraining performed |

---

## 3. Classification Summary

| Experiment | Block 04C Class | Executable? | Basis |
|-----------|----------------|-------------|-------|
| Kernel-model evaluation | B | ✅ Yes | Recovered feature + prediction caches |
| Finite-shot robustness | B | ✅ Yes | Recovered finite-shot features + predictions |
| Stage 2 analysis | B | ✅ Yes | Recovered features_s2.npz |
| Conformal-bound consistency | C | ✅ Yes | Bundled per-edge observations |
| Integrated comparison + figures | A+B+C | ✅ Yes | Outputs from experiments 1-4 |

---

## 4. Output Structure

```
QGD_DELTA_EXTENDED/
├── BLOCK_05_EXPERIMENTAL_PROTOCOL.md   # This document
├── block05_experiment.ipynb            # Reproducible notebook
├── results/
│   ├── block05_experiment_1_kernel_evaluation.json
│   ├── block05_experiment_2_finite_shot.json
│   ├── block05_experiment_3_stage2_analysis.json
│   ├── block05_experiment_4_conformal_bound.json
│   ├── block05_experiment_5_integrated_report.json
│   └── block05_experimental_results.json  # Aggregated results
├── figures/
│   ├── fig1_certificate_comparison.png
│   ├── fig1_certificate_comparison.pdf
│   ├── fig2_finite_shot_robustness.png
│   ├── fig2_finite_shot_robustness.pdf
│   ├── fig3_stage2_representations.png
│   ├── fig3_stage2_representations.pdf
│   ├── fig4_conformal_bound_consistency.png
│   ├── fig4_conformal_bound_consistency.pdf
│   └── block05_plotting_code.py        # Underlying plotting code
└── reports/
    └── BLOCK_05_EXPERIMENTAL_REPORT.md   # Final report
```

---

## 5. Strict Rules Observed

- ✅ No frozen QGD-Delta results modified
- ✅ No original source files or manuscripts modified
- ✅ No independent retraining claimed
- ✅ Cached-feature evaluation NOT described as independently trained
- ✅ No invented results or confidence intervals
- ✅ No ablation experiments (classified infeasible in Block 04C)
- ✅ No multi-seed retraining (classified infeasible in Block 04C)
- ✅ No previous experiment outputs overwritten
- ✅ All outputs saved under QGD_DELTA_EXTENDED/

---

**End of Protocol — Ready for execution**