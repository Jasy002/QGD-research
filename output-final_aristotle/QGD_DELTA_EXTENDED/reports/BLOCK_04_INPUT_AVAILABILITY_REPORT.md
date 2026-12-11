# QGD-Delta Block 04: Input Availability Report

**Date:** 2026-10-24  
**Project:** QGD-Delta multi-seed stability and reproducibility  
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`  
**Extended experiments:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\`  
**Status:** Read-only verification — no files modified, no training started

---

## 1. Bundled Inputs (Available in Reproducibility Package)

The following inputs are **bundled** in the reproducibility package and available for Block 04 experiments:

### 1.1 Per-Edge Certification Observations

| File | Size (bytes) | Contents | SHA-256 |
|------|-------------|----------|---------|
| `data/observations/a2_cert_B0.npz` | 52,429 | dhat, dref, bound, s, cert, wrong, cov, inv | `1608f57c...` |
| `data/observations/a2_cert_Q1.npz` | 53,831 | dhat, dref, bound, s, cert, wrong, cov, inv | `8d6295fb...` |
| `data/observations/a2_cert_B5MF.npz` | 53,640 | dhat, dref, bound, s, cert, wrong, cov, inv | `c1380fe3...` |
| `data/observations/a2_cert_B5WL.npz` | 53,665 | dhat, dref, bound, s, cert, wrong, cov, inv | `16c7a3ee...` |
| `data/observations/a2_cert_B4.npz` | 54,448 | dhat, dref, bound, s, cert, wrong, cov, inv | `3a208735...` |
| `data/observations/a2_cert_B3.npz` | 54,455 | dhat, dref, bound, s, cert, wrong, cov, inv | `6e05c296...` |
| `data/observations/a2_cert_CTRL_shuffled.npz` | 53,643 | Control model observations | `882c978c...` |
| `data/observations/a2_cert_CTRL_randfeat.npz` | 53,650 | Control model observations | `91e64a7c...` |
| `data/observations/a2_cert_Q1_analog.npz` | 53,778 | Q1 analog observations | `173c220f...` |
| `data/observations/a2_cert_Q1_shots100.npz` | 53,879 | Finite-shot 100 observations | — |
| `data/observations/a2_cert_Q1_shots1000.npz` | 53,852 | Finite-shot 1000 observations | — |
| `data/observations/a2_cert_Q1_shots10000.npz` | 53,807 | Finite-shot 10000 observations | — |

### 1.2 Stored Result Summaries

| File | Size (bytes) | Contents |
|------|-------------|----------|
| `data/results/main_results.json` | 48,688 | Per-model certification counts by approximate level |
| `data/results/main_tests.json` | 7,555 | Statistical test results |
| `data/results/exact_signflip.json` | 1,846 | Exact sign-flip test results |
| `data/results/finite_shot_setupA.json` | 1,217 | Setup A finite-shot results |
| `data/results/finite_shot_setupB.json` | 2,767 | Setup B finite-shot results |
| `data/results/stage2_summary.json` | 31,232 | Stage 2 per-draw summaries |
| `data/results/controls.json` | 12,415 | Control model results |
| `data/results/test_edge_certificates.csv` | 749,853 | Per-edge test certificates |

### 1.3 Metadata and Provenance

| File | Size (bytes) | Contents |
|------|-------------|----------|
| `data/metadata/a0_data_provenance.json` | 701 | Data provenance |
| `data/metadata/a1_dataset_recount.json` | 1,538 | Dataset recount and split |
| `data/metadata/a1_test_p1_edges.csv` | 29,196 | Test P1 edges |
| `data/metadata/a2_independent_certification.json` | 7,954 | Independent certification |
| `data/metadata/a3_statistics.json` | 4,500 | Statistics metadata |
| `data/metadata/a3b_resplit.json` | 2,749 | Resplit analysis |
| `data/metadata/a4_finite_shot_repeats.json` | 2,415 | Finite-shot repeats |
| `data/metadata/a6_quantum_component_check.json` | 6,888 | Quantum component check |
| `data/metadata/a7_rerun_compare_run1.json` | 24,136 | Rerun comparison run 1 |
| `data/metadata/a7_rerun_compare_run2.json` | 24,134 | Rerun comparison run 2 |

### 1.4 Source Code

| File | Size (bytes) | Role |
|------|-------------|------|
| `src/qgd_delta/__init__.py` | 348 | Package init |
| `src/qgd_delta/certification.py` | 4,623 | Certification decision recomputation |
| `src/qgd_delta/statistics.py` | 5,210 | Exact sign-flip, bootstrap CI, Holm |
| `src/qgd_delta/load_data.py` | 7,215 | Data access layer |
| `src/qgd_delta/paths.py` | 1,330 | Package-relative path resolution |
| `src/qgd_delta/statistical_tests.py` | 2,712 | Statistical test wrappers |
| `src/qgd_delta/finite_shot_analysis.py` | 1,602 | Finite-shot analysis |
| `src/qgd_delta/preprocessing.py` | 1,840 | Preprocessing utilities |
| `src/qgd_delta/qgd_features.py` | 955 | QGD feature definitions |
| `src/qgd_delta/mean_field.py` | 696 | Mean-field approximation |
| `src/qgd_delta/classical_baselines.py` | 1,185 | Classical baseline definitions |
| `src/qgd_delta/utilities.py` | 3,231 | General utilities |
| `src/qgd_delta/inventory.py` | 4,674 | File inventory with SHA-256 |

---

## 2. Inputs Required for Full Retraining (NOT Available)

The following inputs are **required** for full end-to-end model retraining but are **not bundled** in the reproducibility package:

| Input | Required For | Source Location | Evidence Class | Status |
|-------|-------------|-----------------|---------------|--------|
| MultiXC-QM9 raw dataset | Feature computation, model training | figshare 20936530/37216291 | External, licensing-restricted | **NOT AVAILABLE** |
| QM9-G4(MP2) archive | Reference energies for Δ-learning | figshare 7951892/15134663 | External, licensing-restricted | **NOT AVAILABLE** |
| Feature caches (`features_*.npz`) | Model retraining | `analysis/QML/data/` | Not redistributed (>100 MB each) | **NOT AVAILABLE** |
| Prediction caches (`preds_*.npz`) | Model evaluation | Multiple locations | Not redistributed | **NOT AVAILABLE** |
| Stage 2 feature cache | Stage 2 per-draw regeneration | `analysis/STAGE2/cache/features_s2.npz` | Not bundled | **NOT AVAILABLE** |
| Frozen upstream code (S1) | Full pipeline rerun, split regeneration | `analysis/S1/` | Not bundled | **NOT AVAILABLE** |
| Frozen upstream code (QML) | Feature generation, kernel training | `analysis/QML/` | Not bundled | **NOT AVAILABLE** |
| Conformal calibration inputs | `bound = σ·q` reconstruction | Multiple frozen code paths | Not bundled | **NOT AVAILABLE** |

---

## 3. Retrainability Assessment

| Experiment | Retrainable? | Basis | Alternative |
|------------|-------------|-------|-------------|
| Core certification recomputation | **Yes** | Bundled per-edge observations + deterministic decision rule | `scripts/reproduce_all.py` |
| Exact sign-flip family test | **Yes** | Recomputed from bundled observations | `statistics.compare_models()` |
| Bootstrap CI | **Yes** | Seeded RNG over bundled graph differences | `statistics.bootstrap_ci()` |
| Finite-shot summary | **Yes** | Bundled per-run JSON values | `finite_shot_analysis.finite_shot_table()` |
| Full Δ-model training | **No** | Missing raw data, features, predictions, frozen code | None |
| Conformal bound construction | **No** | Missing calibration inputs and frozen code | Stored `bound` values |
| Stage 2 per-draw regeneration | **No** | Missing `features_s2.npz` and pipeline state | Stored summaries only |
| Full end-to-end pipeline | **No** | Multiple missing inputs and external dependencies | Core recomputation only |

---

## 4. Impact on Block 04 Experiments

| Experiment | Affected by unavailable inputs? | Mitigation |
|------------|--------------------------------|------------|
| Five-seed certification recomputation | **No** | Operates on bundled per-edge observations only |
| Five-seed exact sign-flip test | **No** | Operates on bundled per-edge observations only |
| Five-seed bootstrap CI | **No** | Operates on bundled per-graph differences only |
| Perturbation stability analysis | **No** | Synthetic perturbation of stored bounds |
| Full model retraining across seeds | **Yes — blocked** | Cannot retrain Δ models; only recompute from stored observations |
| Stage 2 per-draw analysis across seeds | **Yes — blocked** | Cannot regenerate Stage 2 draws; only read stored summaries |

---

## 5. Conclusion

**Block 04 can proceed** with the five-seed multi-seed stability experiment using only the **core feasible workflow** (recomputation from bundled per-edge observations). The experiments are:

1. **Deterministic recomputation** of certification indicators, counts, and exact sign-flip tests — identical across all seeds (no seed dependency in the core workflow).
2. **Seed-dependent bootstrap CI** — uses `np.random.default_rng(seed)` for percentile bootstrap over formula graph differences.
3. **Optional perturbation stability** — synthetically perturbs stored bounds by a seed-derived factor.

**Full model retraining from raw data is NOT possible** with the bundled inputs. The input availability gap is documented and does not block the core Block 04 experiments.

**No files were modified.** This is a read-only verification report.

---

**End of Input Availability Report**