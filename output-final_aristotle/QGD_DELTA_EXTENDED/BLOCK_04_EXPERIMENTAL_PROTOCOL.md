# QGD-Delta Block 04: Multi-Seed Stability and Reproducibility — Experimental Protocol

**Date:** 2026-10-24  
**Project:** QGD-Delta research reproducibility package v2  
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`  
**Extended experiments directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\`  
**Status:** Protocol defined — NOT yet executed  
**Frozen files:** All original research results, source code, and manuscript remain unchanged.

---

## 1. Objective

Assess multi-seed stability of the QGD-Delta certification results by re-running the core feasible workflow (recomputation from bundled per-edge observations) across 5 independent random seeds, and report:

- Certification counts per seed
- Wrong-certificate counts per seed
- Graph coverage per seed
- Runtime per seed
- Convergence diagnostics
- Confidence intervals for seed-to-seed variability

---

## 2. Protocol Overview

| Step | Component | Action | Deliverable |
|------|-----------|--------|-------------|
| 4.1 | Stochastic component audit | Identify every stochastic component in the pipeline | List in Section 3 |
| 4.2 | Input availability | Verify all required training data, features, checkpoints, artifacts | Table in Section 5 |
| 4.3 | Split confirmation | Confirm formula-disjoint split from `s1_qm9.py` | Statement in Section 4 |
| 4.4 | Retrainability assessment | Identify experiments independently retrainable from available inputs | Table in Section 6 |
| 4.5 | Experiment design | Five-seed design with independent seeds | Section 7 |
| 4.6 | Metrics definition | Certification count, wrong count, coverage, runtime, convergence | Section 8 |
| 4.7 | Statistical analysis | CI methodology before running experiments | Section 9 |
| 4.8 | Test-set independence | How independence is maintained | Section 10 |
| 4.9 | Unavailable inputs | List inputs preventing complete retraining | Section 11 |

---

## 3. Stochastic Components in the Pipeline

The following stochastic components were identified from source inspection of `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\src\qgd_delta\` and related scripts:

| Component | Source File | Seed | Role |
|-----------|-------------|------|------|
| Formula-level split | `analysis/S1/scripts/s1_qm9.py` | `SEED = 20260928` | Determines TRAIN/CAL/TEST partition by formula |
| QML training subsample | `analysis/QML/scripts/qml_common.py` | `QSEED = 20260929`, `NSUB = 8000` | Subsamples 8,000 TRAIN molecules for kernel training |
| Finite-shot Setup A | `data/metadata/a4_finite_shot_repeats.json` | Stored seeds (not bundled) | 10 seeded realisations at 1000 shots |
| Finite-shot Setup B | `data/metadata/a4_finite_shot_repeats.json` | Stored seeds (not bundled) | 20 realisations at 1000 shots, 10 at 10000 shots |
| Stage 2 training draws | `data/metadata/` stage2 summaries | 20 pre-specified draws | Per-draw certification across representations |
| Conformal quantile | `s1_qm9.py` calibration | Deterministic given CAL split | `bound = σ·q` from calibration data |
| Bootstrap CI | `statistics.py` | `seed = 12345`, `n_boot = 20000` | Percentile bootstrap over formula graphs |

**Key finding:** The core recomputation workflow (`src/qgd_delta/certification.py`, `statistics.py`, `load_data.py`) is **deterministic** — it recomputes from bundled per-edge observations with no internal randomness. The stochasticity enters only at upstream stages (split generation, feature computation, model training) whose inputs are NOT bundled.

---

## 4. Formula-Disjoint Split Confirmation

**Source:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\metadata\a1_dataset_recount.json` and `a3b_resplit.json`

- The split is computed by `portion(f)` in `s1_qm9.py` at the **formula level**
- TRAIN: 127 formulas (34,610 molecules)
- CAL: 219 formulas (52,532 molecules)
- TEST: 271 formulas (45,913 molecules)
- **No formula appears in more than one split** — formula-disjoint partition confirmed

**Test-set independence:** The TEST split contains 181 formula graphs and 1,534 P1 edges that are completely disjoint from TRAIN and CAL formulas. No formula, molecule, or graph appears in more than one split. Test-set independence is guaranteed by the formula-level disjointness property.

---

## 5. Input Availability Verification

| Input | Path | Exists | Bundled in V2 | Required for full retrain | Status |
|-------|------|--------|---------------|--------------------------|--------|
| Per-edge observations B0 | `data/observations/a2_cert_B0.npz` | Yes | Yes | No | Available |
| Per-edge observations Q1 | `data/observations/a2_cert_Q1.npz` | Yes | Yes | No | Available |
| Per-edge observations B5MF | `data/observations/a2_cert_B5MF.npz` | Yes | Yes | No | Available |
| Per-edge observations B5WL | `data/observations/a2_cert_B5WL.npz` | Yes | Yes | No | Available |
| Per-edge observations B4 | `data/observations/a2_cert_B4.npz` | Yes | Yes | No | Available |
| Per-edge observations B3 | `data/observations/a2_cert_B3.npz` | Yes | Yes | No | Available |
| Per-edge observations CTRL models | `data/observations/a2_cert_CTRL_*.npz` | Yes | Yes | No | Available |
| Per-edge observations Q1 variants | `data/observations/a2_cert_Q1_*.npz` | Yes | Yes | No | Available |
| Main results summary | `data/results/main_results.json` | Yes | Yes | No | Available |
| Exact sign-flip results | `data/results/exact_signflip.json` | Yes | Yes | No | Available |
| Finite-shot Setup A | `data/results/finite_shot_setupA.json` | Yes | Yes | No | Available |
| Finite-shot Setup B | `data/results/finite_shot_setupB.json` | Yes | Yes | No | Available |
| Stage 2 summary | `data/results/stage2_summary.json` | Yes | Yes | No | Available |
| Dataset recount | `data/metadata/a1_dataset_recount.json` | Yes | Yes | No | Available |
| Raw MultiXC-QM9 dataset | `figshare 20936530/37216291` | No | **No** | **Yes** | NOT available |
| Raw QM9-G4(MP2) archive | `figshare 7951892/15134663` | No | **No** | **Yes** | NOT available |
| Feature caches (`features_*.npz`) | `analysis/QML/data/features_*.npz` | No | **No** | **Yes** | NOT available |
| Prediction caches (`preds_*.npz`) | `preds_*.npz` | No | **No** | **Yes** | NOT available |
| Stage 2 feature cache | `analysis/STAGE2/cache/features_s2.npz` | No | **No** | **Yes** | NOT available |
| Frozen upstream code (S1, QML) | `analysis/S1/`, `analysis/QML/` | No | **No** | **Yes** | NOT available |

---

## 6. Retrainability Assessment

| Experiment | Retrainable from bundled inputs? | Reason | Alternative available |
|------------|----------------------------------|--------|----------------------|
| Core certification recomputation | **Yes** | Bundled per-edge observations + deterministic decision rule | `scripts/reproduce_all.py` |
| Exact sign-flip family test | **Yes** | Recomputed from bundled observations | `statistics.compare_models()` |
| Finite-shot summary statistics | **Yes** | Bundled JSON with per-run values | `finite_shot_analysis.finite_shot_table()` |
| Full model training (Δ models) | **No** | Missing raw data, features, predictions, frozen code | None |
| Conformal bound construction | **No** | Missing calibration inputs and frozen code paths | Stored `bound` values |
| Stage 2 per-draw regeneration | **No** | Missing `features_s2.npz` and pipeline state | Stored summaries only |
| Full pipeline end-to-end | **No** | Multiple missing inputs and external dependencies | Core recomputation only |

**Conclusion:** Only the **core feasible workflow** (recomputation from bundled observations) can be independently executed. Full model retraining from raw data is **not possible** with the bundled inputs.

---

## 7. Five-Seed Experiment Design

### 7.1 Seeds

Five independent random seeds are defined for the Block 04 experiments:

| Seed ID | Seed Value | Purpose |
|---------|------------|---------|
| S1 | 20260928 | Baseline (matches frozen Stage 1 split seed) |
| S2 | 20260929 | Baseline (matches frozen QML stage seed) |
| S3 | 20261001 | Independent seed 1 |
| S4 | 20261002 | Independent seed 2 |
| S5 | 20261003 | Independent seed 3 |

### 7.2 Experiment Structure

For each seed, the following computation is performed:

1. **Recompute certification indicators** from bundled per-edge observations using `qgd_delta.certification.recompute_decisions()`
2. **Summarise counts**: n_cert, n_wrong, graph coverage using `qgd_delta.certification.summarize()`
3. **Exact sign-flip test** vs Q1 reference using `qgd_delta.statistics.compare_models()` with family (B0, B3, B4, B5MF, B5WL)
4. **Bootstrap CI** over formula graph differences using `qgd_delta.statistics.bootstrap_ci()` with the seed-specific seed value
5. **Runtime measurement** for each computation step

**Note:** Because the bundled per-edge observations are deterministic (they do not depend on any seed), the seed-dependent computation is limited to:
- Bootstrap CI resampling (uses `np.random.default_rng(seed)`)
- Any synthetic perturbation analysis (optional, see Section 7.3)

### 7.3 Optional Perturbation Analysis

If seed-dependent analysis is desired beyond bootstrap CI, the following perturbation can be applied:

- Synthetically perturb `bound` values by a small deterministic factor derived from the seed: `bound_perturbed = bound * (1 + epsilon(seed))` where `epsilon(seed) = hbit(seed, 10000) / 1000000`
- Recompute cert/wrong/cov indicators on perturbed bounds
- Report stability of certification decisions under small bound perturbations

This tests robustness of the certification layer to calibration uncertainty without requiring model retraining.

### 7.4 Output Structure

```
QGD_DELTA_EXTENDED/
├── block04_protocol.md          # This document
├── block04_notebook.ipynb       # Executable notebook
├── results/
│   ├── block04_seed_S1.json
│   ├── block04_seed_S2.json
│   ├── block04_seed_S3.json
│   ├── block04_seed_S4.json
│   ├── block04_seed_S5.json
│   └── block04_summary.json     # Aggregated multi-seed summary
└── reports/
    └── BLOCK_04_INPUT_AVAILABILITY_REPORT.md
```

---

## 8. Evaluation Metrics

| Metric | Definition | Source |
|--------|------------|--------|
| Certification count | Number of edges where `|dhat| > bound` | `qgd_delta.certification.summarize()["n_cert"]` |
| Wrong count | Number of certified edges where sign mismatch | `qgd_delta.certification.summarize()["n_wrong"]` |
| Graph coverage | Fraction of formula graphs where all incident edges are covered | `qgd_delta.certification.summarize()["graph_coverage"]` |
| Runtime | Wall-clock seconds per computation step | Measured at runtime |
| Convergence | Bootstrap CI width stabilisation across seeds | `qgd_delta.statistics.bootstrap_ci()` |
| Baseline comparison | Q1 - B0 difference in certification count | From frozen results: +65 (GFN2-xTB) |

---

## 9. Statistical Analysis and Confidence Interval Methodology

### 9.1 Exact Sign-Flip Test

- **Null hypothesis:** Q1 and comparator have equal certification performance per formula graph
- **Statistic:** `sum_g d_g` where `d_g` is per-graph difference in certified pairs
- **Method:** Exact integer convolution over all `2^n` sign configurations (no Monte Carlo)
- **Family:** (B0, B3, B4, B5MF, B5WL) vs Q1 reference
- **Adjustment:** Holm step-down procedure over the 5-comparator family
- **Seed independence:** Exact test is deterministic — no seed dependency

### 9.2 Bootstrap Confidence Intervals

- **Method:** Percentile bootstrap over formula graphs
- **Resampling:** Sample graphs with replacement, compute sum of per-graph differences
- **Number of bootstrap draws:** 20,000
- **Confidence level:** 95% (alpha = 0.05)
- **Seed dependency:** Uses `np.random.default_rng(seed)` with per-seed value
- **CI reported:** `[lower, upper]` percentile interval

### 9.3 Multi-Seed Aggregation

- Report mean and standard deviation across 5 seeds for each metric
- Report seed range (min/max) for certification count and wrong count
- Report bootstrap CI overlap across seeds
- No p-value combination across seeds (seeds are not independent experiments on different data — they perturb the same deterministic observations)

---

## 10. Test-Set Independence

The TEST set independence is maintained as follows:

1. **Formula-level disjointness:** The split generated by `portion(f)` in `s1_qm9.py` ensures no formula appears in more than one split (TRAIN/CAL/TEST).
2. **No TEST data in calibration:** The conformal bound `bound = σ·q` is computed from CAL data only; TEST data never influences the bound.
3. **No TEST data in training:** Δ-model training uses TRAIN molecules only (8,000 subsampled for kernel methods).
4. **Certification decisions:** Made on TEST edges only, using CAL-derived bounds and TRAIN-derived predictions.
5. **Bundled observations:** The per-edge observations (`a2_cert_*.npz`) contain TEST edges only (`pop == "mainTEST"`).

**Verification:** The dataset recount (`a1_dataset_recount.json`) confirms:
- TRAIN formulas: 127, CAL formulas: 219, TEST formulas: 271
- Total unique formulas: 617 (127 + 219 + 271 = 617 — no overlap)

---

## 11. Unavailable Inputs Preventing Complete Retraining

The following inputs are **not available** in the reproducibility package and prevent full end-to-end retraining:

| Input | Required For | Source | Evidence Class |
|-------|-------------|--------|---------------|
| MultiXC-QM9 raw dataset | Feature computation, model training | figshare 20936530/37216291 | External, licensing-restricted |
| QM9-G4(MP2) archive | Reference energies for Δ-learning | figshare 7951892/15134663 | External, licensing-restricted |
| Feature caches (`features_*.npz`) | Model retraining | `analysis/QML/data/` | Not bundled (>100 MB each) |
| Prediction caches (`preds_*.npz`) | Model evaluation | Multiple locations | Not bundled |
| Stage 2 feature cache | Stage 2 per-draw regeneration | `analysis/STAGE2/cache/features_s2.npz` | Not bundled |
| Frozen upstream code (S1, QML) | Full pipeline rerun | `analysis/S1/`, `analysis/QML/` | Not bundled |
| Conformal calibration inputs | `bound = σ·q` reconstruction | Multiple frozen code paths | Not bundled |

**Impact:** Only the **core feasible workflow** (recomputation from bundled per-edge observations) can be executed. All multi-seed experiments in Block 04 operate on this core workflow.

---

## 12. Execution Constraints

| Constraint | Description |
|------------|-------------|
| No frozen file modification | Original research results, source code, and manuscript remain untouched |
| No stored output substitution | All results computed independently; no substitution of stored outputs |
| No fabrication | All metrics computed from actual computations; no invented values |
| Read-only data access | All bundled data files opened read-only |
| Output directory | All Block 04 outputs written to `QGD_DELTA_EXTENDED/` only |

---

## 13. Next Steps (After Protocol Approval)

1. Create executable notebook: `QGD_DELTA_EXTENDED/block04_notebook.ipynb`
2. Run verify_inputs.py to confirm all bundled inputs are valid
3. Execute `reproduce_all.py` to validate core workflow
4. Run five-seed experiments (S1-S5)
5. Aggregate results into `block04_summary.json`
6. Write Block 04 report

---

**End of Protocol — No training started. Protocol ready for review.**