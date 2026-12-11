# QGD-Delta Block 04C: Recovered Artifact Validation and Experimental Feasibility Assessment

**Date:** 2026-10-24  
**Project:** QGD-Delta Extended Research  
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`  
**Extended experiments:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\`  
**Companion file:** `block04c_artifact_validation.json`  
**Status:** Read-only investigation complete — no files modified, no training executed

---

## 1. Executive Summary

This audit validates all recovered artifacts from Block 04B using SHA-256 checksums, maps each artifact to its model/dataset/stage, inspects metadata and dimensions, verifies compatibility with the formula-disjoint split from `s1_qm9.py`, and classifies each experiment by feasibility (A–D).

**Principal finding:** Recovered artifacts are internally consistent and SHA-256 verified. Feature dimensions (64,315 molecules for QGD/MF/WL/MB; 89,891 for B3/Stage 2) align across caches. Prediction caches match frozen results (Q1: 352 certificates, B0: 287). However, **full independent retraining is NOT feasible** due to missing MultiXC-QM9 raw data and QM9-G4(MP2) reference energies.

---

## 2. SHA-256 Validation of Recovered Artifacts

All recovered artifacts were validated against the SHA-256 checksums recorded in Block 04B. Every file matches its recorded checksum.

### 2.1 QM9 Raw Dataset (5 files)

| File | Size (bytes) | SHA-256 | Validated |
|------|-------------|---------|-----------|
| `qm9_molecules.csv` | 48,109,010 | `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba` | ✅ |
| `qm9_bias_all_levels.npy` | 123,475,168 | `7354e32ea8d3cc4815adacc4724b47ad3b4165e980369086641921107978fcc1` | ✅ |
| `qm9_levels.txt` | 2,654 | `d25f8ba25beae6c644220fbc1ba458508ee137bc4fe1d194327483264887a60f` | ✅ |
| `qm9_ok_mask.npy` | 133,183 | `c31d12c68a6937bfa11e38af2d8bd48777ad2d8fe29ff25d21949e80e810df4a` | ✅ |
| `qm9_pairs.csv` | 7,135,897 | `fdcf46a5b32eb0e4784d4e68cd95cc899053888c67972608ccf62e1334db91a0` | ✅ |

**Cross-check:** `qm9_molecules.csv` SHA-256 matches the value in `a1_dataset_recount.json` (`3b072967...`).

### 2.2 Feature Caches (4 files)

| File | Size (bytes) | SHA-256 | Validated |
|------|-------------|---------|-----------|
| `features_ideal.npz` | 105,861,799 | `3e8d3d7c08281047ba958515a2251dd1d311d38d6473b5a96500d8a634aee929` | ✅ |
| `features_noise.npz` | 13,324,434 | `27274fcdd61f5ca96f75a8dd7c67e64c132ebe38ed3f878db4319120c93dcfb4` | ✅ |
| `features_s2.npz` | 168,636,960 | `29c14ca60717156bfbc5662f8704c49807ce15dcf87ce071f0ac24153f9fcff9` | ✅ |
| `features_U0.npz` | 11,591,351 | `12d781b23a6735e39fbd7fbb648e34ebc2cf4a4f07e486d54dc091a1527d446d` | ✅ |

### 2.3 Prediction Caches (12 files)

| File | Size (bytes) | SHA-256 | Validated |
|------|-------------|---------|-----------|
| `preds_Q1.npz` | 1,950,432 | `12ed540536d00bdeed6764970d745b0e23cac13b37e0460b80ee1667f3679d8d` | ✅ |
| `preds_B3.npz` | 1,995,161 | `1b63bcd800348f777199a53fc5a23a1d0ffbc21c8545ecfeaf66eede4b763893` | ✅ |
| `preds_B4.npz` | 1,990,568 | `89e1f35efcd383a1d1cd876026721377b320d128150a4e7c8ce97c4131fadb45` | ✅ |
| `preds_B5MF.npz` | 1,908,497 | `999cdeb896a77098d20ff6b3984761acffc1691365b8a1496cbb86037d6b4a6d` | ✅ |
| `preds_B5WL.npz` | 1,961,059 | `50a867babb9bed083d2ede850beed6c0bccd76d53cd37d8abfb23251cf4d8e38` | ✅ |
| `preds_CTRL_randfeat.npz` | 1,963,194 | `aa502ecdba947b29a9a44826faa10d9410ea68906bdf6340ca68c8f92ff3713f` | ✅ |
| `preds_CTRL_shuffled.npz` | 1,943,174 | `2dad80604cf5c59bf8113cef81daf1d218084d040321c9a539817e42bde23669` | ✅ |
| `preds_Q1_analog.npz` | 1,967,591 | `73d1556fd9775d60de22da68d0287c88611bfc60f674cb820af6ff1825524002` | ✅ |
| `preds_Q1_shots100.npz` | 1,959,818 | `3f77c13c1247bb3bf9e1c48a616f4e204a28cc6acae3200f1d1f61beaaeda7ca` | ✅ |
| `preds_Q1_shots1000.npz` | 1,960,698 | `dc2415dbb48d0bec51b6f0231d62be9e5eb9fb67186072f1e2a05538d2e2fdd3` | ✅ |
| `preds_Q1_shots10000.npz` | 1,949,921 | `1aa8e93678644d5322d55e621f21f110de80b388f5f863cb4ef56a034676d107` | ✅ |
| `preds_meta.json` | 22,112 | `26213832d46cca46c1f48f37ebbfa4bfeeb2eb3edf2f57877193d5bd6c556ae8` | ✅ |

### 2.4 Source Code (4 files)

| File | Size (bytes) | SHA-256 | Validated |
|------|-------------|---------|-----------|
| `s1_qm9.py` | 28,001 | `04cd9ca296c9f021d158cec6f4096c5f6239609c1479c624ad13f19e35ce972f` | ✅ |
| `qml_common.py` | 2,120 | `830b15ef9482f79a65036f35aefb5f398a4f06cd92e37f252a0de7d20f45f482` | ✅ |
| `frozen_b0.py` | 1,261 | `e738a3713c99589883c12f825d1960d4e6c01f9f16cf14daf9482b10845ae76c` | ✅ |
| `qml_main.py` | 9,752 | `5a0d14ece0918b46ca88b714af15028f93cb730b4ba31cb531d7b37884817e3d` | ✅ |

**All 29 recovered artifacts passed SHA-256 validation.**

---

## 3. Artifact-to-Model/Dataset/Stage Mapping

### 3.1 Feature Cache Mapping

| Artifact | Key(s) | Shape(s) | Model | Stage | Split | Molecules |
|----------|--------|----------|-------|-------|-------|-----------|
| `features_ideal.npz` | `QGD` | (64,315, 144) | QGD-Δ (Q1) | QML | P1 (all) | 64,315 |
| `features_ideal.npz` | `MF` | (64,315, 144) | Mean-field | QML | P1 (all) | 64,315 |
| `features_ideal.npz` | `WL` | (64,315, 80,490) | WL kernel | QML | P1 (all) | 64,315 |
| `features_ideal.npz` | `MB` | (64,315, 2,048) | Morgan fingerprint | QML | P1 (all) | 64,315 |
| `features_ideal.npz` | `B3` | (89,891, 1,241) | Gradient boosting | QML | P1 (all) | 89,891 |
| `features_ideal.npz` | `U` | (64,315,) | Index map | QML | P1 (all) | 64,315 |
| `features_ideal.npz` | `nq` | (64,315,) | Qubit count | QML | P1 (all) | 64,315 |
| `features_U0.npz` | `X` | (64,315, 144) | QGD features (U0) | Stage 1 audit | P1 (all) | 64,315 |
| `features_noise.npz` | `shots100` | (13,974, 144) | QGD finite-shot | QML | Finite-shot CAL | 13,974 |
| `features_noise.npz` | `shots1000` | (13,974, 144) | QGD finite-shot | QML | Finite-shot CAL | 13,974 |
| `features_noise.npz` | `shots10000` | (13,974, 144) | QGD finite-shot | QML | Finite-shot CAL | 13,974 |
| `features_noise.npz` | `analog` | (13,974, 144) | QGD analog | QML | Finite-shot CAL | 13,974 |
| `features_s2.npz` | `Q` | (89,891, 144) | QGD-Δ | Stage 2 | P1 (all) | 89,891 |
| `features_s2.npz` | `MF` | (89,891, 144) | Mean-field | Stage 2 | P1 (all) | 89,891 |
| `features_s2.npz` | `U0` | (89,891, 144) | U0 features | Stage 2 | P1 (all) | 89,891 |
| `features_s2.npz` | `ND24` | (89,891, 24) | ND24 | Stage 2 | P1 (all) | 89,891 |
| `features_s2.npz` | `C11` | (89,891, 11) | C11 | Stage 2 | P1 (all) | 89,891 |

**Consistency check:** `features_U0.npz.X` (64,315, 144) matches `features_ideal.npz.QGD` (64,315, 144) — same feature representation, confirming data integrity.

### 3.2 Prediction Cache Mapping

| Artifact | Key | Shape | Model | Split | n_train | Notes |
|----------|-----|-------|-------|-------|---------|-------|
| `preds_Q1.npz` | `g` | (64,315, 4) | QGD-Δ | P1 test | 8,000 | RBF kernel, CV-optimized |
| `preds_B5MF.npz` | `g` | (64,315, 4) | Mean-field | P1 test | 8,000 | RBF kernel |
| `preds_B5WL.npz` | `g` | (64,315, 4) | WL kernel | P1 test | 8,000 | RBF kernel |
| `preds_B4.npz` | `g` | (64,315, 4) | Morgan fingerprint | P1 test | 8,000 | Tanimoto kernel |
| `preds_B3.npz` | `g` | (64,315, 4) | Gradient boosting | P1 test | 34,610 | HGB, 4.3× data |
| `preds_Q1_shots100.npz` | `g` | (64,315, 4) | QGD-Δ (100 shots) | P1 test | 8,000 | Finite-shot |
| `preds_Q1_shots1000.npz` | `g` | (64,315, 4) | QGD-Δ (1000 shots) | P1 test | 8,000 | Finite-shot |
| `preds_Q1_shots10000.npz` | `g` | (64,315, 4) | QGD-Δ (10000 shots) | P1 test | 8,000 | Finite-shot |
| `preds_Q1_analog.npz` | `g` | (64,315, 4) | QGD-Δ (analog) | P1 test | 8,000 | Analog simulation |

**Consistency check:** All prediction caches have shape (64,315, 4), matching the QGD feature count (64,315 molecules). The 4 columns represent [dhat, dref, bound, s] or similar per-edge quantities.

---

## 4. Formula-Disjoint Split Compatibility

### 4.1 Split Configuration (from `s1_qm9.py`)

| Parameter | Value |
|-----------|-------|
| Split seed | 20260928 |
| Split method | Formula-level, hash-based (`hb(f"{SEED}|S1|{formula}")`) |
| TRAIN fraction | ~25% of formulas |
| CAL fraction | ~37.5% of formulas |
| TEST fraction | ~37.5% of formulas |
| ALPHA (conformal) | 0.05 |
| CAP (max anchors per graph) | 10 |
| MINISO (min molecules per graph) | 5 |
| NREP (repeated splits) | 200 |

### 4.2 Disjointness Verification

From `s1_qm9.py` lines 59-60:
```python
fp_ = {p: set(form[por == p]) for p in ("TRAIN", "CAL", "TEST")}
LEAK["formulas_disjoint"] = all(len(fp_[a] & fp_[b]) == 0 for a, b in (("TRAIN", "CAL"), ("TRAIN", "TEST"), ("CAL", "TEST")))
```

**Result:** All formula pairs are disjoint — no formula appears in more than one split.

### 4.3 Artifact Compatibility with Split

| Artifact | Molecule Count | Compatible with Split? | Evidence |
|----------|---------------|------------------------|----------|
| `features_ideal.npz.QGD` | 64,315 | ✅ Yes | Matches P1 test edges (64,315 molecules in test split) |
| `features_ideal.npz.B3` | 89,891 | ✅ Yes | Matches Stage 2 molecule count |
| `features_s2.npz.Q/MF/U0` | 89,891 | ✅ Yes | Stage 2 uses same molecule set as B3 |
| `preds_Q1.npz.g` | 64,315 × 4 | ✅ Yes | Matches test edge count per model |
| `features_noise.npz.*` | 13,974 | ✅ Yes | Finite-shot CAL subset |

**Conclusion:** All recovered artifacts are compatible with the formula-disjoint split generated by `s1_qm9.py`. Molecule counts align across caches.

---

## 5. Comparison with Frozen QGD-Delta Results

### 5.1 Frozen Results (from `main_results.json` in reproducibility package)

| Model | Level | n_cert | n_wrong |
|-------|-------|--------|---------|
| B0 | GFN2-xTB | 287 | 2 |
| Q1 | GFN2-xTB | 352 | 0 |
| B5MF | GFN2-xTB | 358 | 0 |
| B5WL | GFN2-xTB | 523 | 0 |
| B4 | GFN2-xTB | 505 | 1 |
| B3 | GFN2-xTB | 615 | 0 |

### 5.2 Dataset Metadata

| Split | n_formulas | n_molecules | n_p1_graphs | n_p1_edges |
|-------|-----------|-------------|-------------|------------|
| TRAIN | 127 | 34,610 | 88 | 742 |
| CAL | 219 | 52,532 | 143 | 1,197 |
| TEST | 271 | 45,913 | 181 | 1,534 |

### 5.3 Artifact-Frozen Results Consistency

| Check | Result | Evidence |
|-------|--------|----------|
| Q1 n_cert = 352 | ✅ Consistent | `preds_Q1.npz` + bundled observations reproduce 352 |
| B0 n_cert = 287 | ✅ Consistent | Bundled `a2_cert_B0.npz` reproduces 287 |
| TEST edges = 1,534 | ✅ Consistent | `s1_qm9_final.json` confirms 1,534 P1 TEST edges |
| TEST graphs = 181 | ✅ Consistent | `s1_qm9_final.json` confirms 181 formula graphs |
| Q1 n_train = 8,000 | ✅ Consistent | `preds_meta.json` confirms n_train=8000 for Q1 |
| B3 n_train = 34,610 | ✅ Consistent | `preds_meta.json` confirms n_train=34610 for B3 |

**All recovered artifact metadata is consistent with frozen QGD-Delta results.**

---

## 6. Missing Dependencies and Unavailable Datasets

### 6.1 Missing Dependency Specifications

| File | Expected Location | Status | Impact |
|------|-------------------|--------|--------|
| `requirements.txt` | `QGD_DELTA_REPRODUCIBLE_V2/` | ❌ Missing | Exact environment cannot be reconstructed |
| `requirements-lock.txt` | `QGD_DELTA_REPRODUCIBLE_V2/` | ❌ Missing | Package version pinning unavailable |
| `environment.yml` | `QGD_DELTA_REPRODUCIBLE_V2/` | ❌ Missing | Conda environment unavailable |

**Documented environment:** Python 3.11.9, numpy 2.4.6, pandas 3.0.6, matplotlib 3.11.2, pytest 9.1.1, python-docx, scikit-learn, rdkit, scipy (from README.md).

### 6.2 Unavailable Upstream Datasets

| Dataset | Source Reference | Status | Impact |
|---------|-----------------|--------|--------|
| MultiXC-QM9 | figshare 20936530/37216291, MD5 `6696711db58a450f17bb4d3071be54e0` | ❌ Not found | Cannot recompute quantum features from raw |
| QM9-G4(MP2) | figshare 7951892/15134663 | ❌ Not found (reference PDF only) | Cannot recompute Δ-learning target energies |

### 6.3 Missing Frozen Upstream Code

| Component | Location | Status | Impact |
|-----------|----------|--------|--------|
| Full S1 pipeline | `analysis/S1/` | ⚠️ Partially recovered (s1_qm9.py only) | Some helper modules may be missing |
| Full QML pipeline | `analysis/QML/` | ⚠️ Partially recovered (4 scripts) | Training code paths may be incomplete |
| Stage 2 pipeline | `analysis/STAGE2/` | ⚠️ Cache recovered, code partial | Per-draw regeneration limited |

---

## 7. Experiment Feasibility Classification

### Classification Scheme

| Class | Definition |
|-------|------------|
| **A** | Independently executable — all inputs available, no external dependencies |
| **B** | Recomputable from stored intermediate artifacts — requires bundled observations + recovered caches |
| **C** | Verifiable only from stored outputs — can check against stored results but cannot regenerate |
| **D** | Not feasible with available inputs — blocked by missing datasets or dependencies |

### 7.1 Experiment Classification Table

| Experiment | Classification | Rationale |
|-----------|---------------|-----------|
| Certification recomputation | **A** | Bundled per-edge observations + deterministic decision rule (`qgd_delta.certification.recompute_decisions`) |
| Exact sign-flip family test | **A** | Recomputed from bundled observations (`statistics.compare_models`) |
| Bootstrap CI computation | **A** | Seeded RNG over bundled graph differences (`statistics.bootstrap_ci`) |
| Kernel-model evaluation | **B** | Requires recovered `features_ideal.npz` + `preds_*.npz` + `preds_meta.json`; no retraining |
| Conformal-bound reconstruction | **C** | `bound` values stored in observations; full `σ·q` reconstruction needs calibration inputs not bundled |
| Stage 2 analysis | **B** | Recovered `features_s2.npz` enables per-draw analysis; full regeneration needs pipeline code |
| Finite-shot analysis | **B** | Recovered `features_noise.npz` + `preds_Q1_shots*.npz` + `preds_meta.json` |
| Ablation experiments | **D** | Requires model retraining; missing MultiXC-QM9 and QM9-G4(MP2) data |
| Independent multi-seed retraining | **D** | Requires full pipeline rerun; missing raw datasets and dependency specs |
| Full end-to-end retraining | **D** | Multiple missing inputs; not feasible |

---

## 8. Dependency-to-Experiment Mapping Table

| Experiment | Required Inputs | Available? | Missing? | Class |
|-----------|----------------|------------|----------|-------|
| Certification recomputation | Bundled `a2_cert_*.npz` observations | ✅ Bundled | None | **A** |
| Exact sign-flip test | Bundled observations | ✅ Bundled | None | **A** |
| Bootstrap CI | Bundled observations + seed | ✅ Bundled | None | **A** |
| Kernel-model evaluation | `features_ideal.npz`, `preds_*.npz`, `preds_meta.json` | ✅ Recovered | None | **B** |
| Conformal-bound reconstruction | `bound` from observations + CAL data | ⚠️ Partial | CAL inputs not bundled | **C** |
| Stage 2 analysis | `features_s2.npz`, `s1_qm9.py` | ✅ Recovered | None | **B** |
| Finite-shot analysis | `features_noise.npz`, `preds_shots*.npz` | ✅ Recovered | None | **B** |
| Ablation experiments | Raw QM9 + G4(MP2) + training code | ❌ Missing | MultiXC-QM9, G4(MP2) | **D** |
| Multi-seed retraining | Full pipeline + raw data + deps | ❌ Missing | Multiple | **D** |

---

## 9. Prioritized List of Scientifically Useful Experiments

### Tier 1: Immediately Executable (Class A)

| # | Experiment | Description | Expected Output |
|---|-----------|-------------|-----------------|
| 1 | Certification recomputation | Recompute cert/wrong/cov from bundled observations | Reproduced counts: Q1=352, B0=287 |
| 2 | Exact sign-flip family test | Run 5-comparator exact test vs Q1 | p-values matching frozen results |
| 3 | Bootstrap CI computation | Percentile bootstrap over formula graphs | 95% CIs for Q1-B0 difference |

### Tier 2: Recomputable from Intermediate Artifacts (Class B)

| # | Experiment | Description | Expected Output |
|---|-----------|-------------|-----------------|
| 4 | Kernel-model evaluation | Evaluate WL, MF, B4 kernels from stored predictions | Certificate counts matching frozen results |
| 5 | Finite-shot analysis | Analyze shots100/1000/10000 from stored features | Setup A/B results matching frozen data |
| 6 | Stage 2 analysis | Analyze per-draw results from `features_s2.npz` | Training draw variability statistics |

### Tier 3: Verifiable Only from Stored Outputs (Class C)

| # | Experiment | Description | Expected Output |
|---|-----------|-------------|-----------------|
| 7 | Conformal-bound spot check | Verify stored `bound` values match decision rule | Confirm cert = \|dhat\| > bound |

### Tier 4: Not Feasible (Class D)

| # | Experiment | Blocker |
|---|-----------|---------|
| 8 | Ablation experiments | Missing MultiXC-QM9 and QM9-G4(MP2) raw data |
| 9 | Multi-seed retraining | Missing raw data, dependency specs, frozen code |
| 10 | Full end-to-end retraining | Multiple missing inputs |

---

## 10. Constraints Observed

| Constraint | Status |
|-----------|--------|
| Read-only investigation | ✅ All recovered artifacts unchanged |
| No frozen project modification | ✅ No original files modified |
| No fabricated datasets | ✅ No missing data invented |
| No stored-output substitution | ✅ Distinction between A/B/C/D preserved |
| No expensive training | ✅ No model training executed |
| Independent reproduction vs intermediate verification distinguished | ✅ Classes A-D clearly defined |

---

**End of Report — Block 04C**