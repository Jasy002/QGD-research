# QGD-Delta Block 04B: Missing Training Artifact Recovery and Independent Retraining Feasibility Audit

**Date:** 2026-10-24  
**Project:** QGD-Delta research reproducibility package v2  
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`  
**Extended experiments:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\`  
**Status:** Read-only investigation complete — no files modified, no training executed  
**Companion file:** `block04b_artifact_inventory.json` (machine-readable inventory)

---

## 1. Executive Summary

A comprehensive read-only search was conducted across all project directories for artifacts required to independently retrain the QGD-Delta model from scratch. **Many artifacts previously documented as "not bundled" in the reproducibility package's self-containment report were found at alternative locations on the filesystem.** However, two critical inputs remain unrecoverable: the **MultiXC-QM9 raw dataset** and the **QM9-G4(MP2) reference computational data**. Package dependency specifications (requirements files) are also missing.

**Conclusion:** Independent retraining is **partially feasible** — all feature caches, prediction caches, source code, and the QM9 raw molecules CSV are recoverable. Full retraining from raw quantum chemical data is **blocked** by the missing MultiXC-QM9 and QM9-G4(MP2) inputs, and by missing dependency specifications.

---

## 2. Recovered Artifacts Inventory

### 2.1 QM9 Raw Dataset (Recovered)

| File | Location | Size | SHA-256 |
|------|----------|------|---------|
| `qm9_molecules.csv` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\` | 48,109,010 | `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba` |
| `qm9_bias_all_levels.npy` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\` | 123,475,168 | `7354e32ea8d3cc4815adacc4724b47ad3b4165e980369086641921107978fcc1` |
| `qm9_levels.txt` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\` | 2,654 | `d25f8ba25beae6c644220fbc1ba458508ee137bc4fe1d194327483264887a60f` |
| `qm9_ok_mask.npy` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\` | 133,183 | `c31d12c68a6937bfa11e38af2d8bd48777ad2d8fe29ff25d21949e80e810df4a` |
| `qm9_pairs.csv` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\` | 7,135,897 | `fdcf46a5b32eb0e4784d4e68cd95cc899053888c67972608ccf62e1334db91a0` |

The QM9 molecules CSV SHA-256 matches the value recorded in `a1_dataset_recount.json` (`3b072967...`), confirming data integrity.

### 2.2 Feature Caches (Recovered)

| File | Location | Size | SHA-256 |
|------|----------|------|---------|
| `features_ideal.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\data\` | 105,861,799 | `3e8d3d7c08281047ba958515a2251dd1d311d38d6473b5a96500d8a634aee929` |
| `features_noise.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\data\` | 13,324,434 | `27274fcdd61f5ca96f75a8dd7c67e64c132ebe38ed3f878db4319120c93dcfb4` |
| `features_s2.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\STAGE2\cache\` | 168,636,960 | `29c14ca60717156bfbc5662f8704c49807ce15dcf87ce071f0ac24153f9fcff9` |
| `features_U0.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\STAGE1_AUDIT\` | 11,591,351 | `12d781b23a6735e39fbd7fbb648e34ebc2cf4a4f07e486d54dc091a1527d446d` |

### 2.3 Prediction Caches (Recovered)

| File | Location | Size | SHA-256 |
|------|----------|------|---------|
| `preds_Q1.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\data\` | 1,950,432 | `12ed540536d00bdeed6764970d745b0e23cac13b37e0460b80ee1667f3679d8d` |
| `preds_B3.npz` | Same directory | 1,995,161 | `1b63bcd800348f777199a53fc5a23a1d0ffbc21c8545ecfeaf66eede4b763893` |
| `preds_B4.npz` | Same directory | 1,990,568 | `89e1f35efcd383a1d1cd876026721377b320d128150a4e7c8ce97c4131fadb45` |
| `preds_B5MF.npz` | Same directory | 1,908,497 | `999cdeb896a77098d20ff6b3984761acffc1691365b8a1496cbb86037d6b4a6d` |
| `preds_B5WL.npz` | Same directory | 1,961,059 | `50a867babb9bed083d2ede850beed6c0bccd76d53cd37d8abfb23251cf4d8e38` |
| `preds_CTRL_randfeat.npz` | Same directory | 1,963,194 | `aa502ecdba947b29a9a44826faa10d9410ea68906bdf6340ca68c8f92ff3713f` |
| `preds_CTRL_shuffled.npz` | Same directory | 1,943,174 | `2dad80604cf5c59bf8113cef81daf1d218084d040321c9a539817e42bde23669` |
| `preds_Q1_analog.npz` | Same directory | 1,967,591 | `73d1556fd9775d60de22da68d0287c88611bfc60f674cb820af6ff1825524002` |
| `preds_Q1_shots100.npz` | Same directory | 1,959,818 | `3f77c13c1247bb3bf9e1c48a616f4e204a28cc6acae3200f1d1f61beaaeda7ca` |
| `preds_Q1_shots1000.npz` | Same directory | 1,960,698 | `dc2415dbb48d0bec51b6f0231d62be9e5eb9fb67186072f1e2a05538d2e2fdd3` |
| `preds_Q1_shots10000.npz` | Same directory | 1,949,921 | `1aa8e93678644d5322d55e621f21f110de80b388f5f863cb4ef56a034676d107` |
| `preds_meta.json` | Same directory | 22,112 | `26213832d46cca46c1f48f37ebbfa4bfeeb2eb3edf2f57877193d5bd6c556ae8` |

Additional prediction variants found: `preds_B4_n2000.npz`, `preds_B4_n500.npz`, `preds_B5MF_T2.npz`, `preds_B5MF_T4.npz`, `preds_B5MF_gridx.npz`, `preds_B5MF_n2000.npz`, `preds_B5MF_n500.npz`, `preds_B5WL_gridx.npz`, `preds_B5WL_n2000.npz`, `preds_B5WL_n500.npz`, `preds_Q1_T2.npz`, `preds_Q1_T4.npz`, `preds_Q1_gridx.npz`, `preds_Q1_n2000.npz`, `preds_Q1_n500.npz`.

### 2.4 Source Code (Recovered)

| File | Location | Size | SHA-256 |
|------|----------|------|---------|
| `s1_qm9.py` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\S1\scripts\` | 28,001 | `04cd9ca296c9f021d158cec6f4096c5f6239609c1479c624ad13f19e35ce972f` |
| `qml_common.py` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\scripts\` | 2,120 | `830b15ef9482f79a65036f35aefb5f398a4f06cd92e37f252a0de7d20f45f482` |
| `frozen_b0.py` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\scripts\` | 1,261 | `e738a3713c99589883c12f825d1960d4e6c01f9f16cf14daf9482b10845ae76c` |
| `qml_main.py` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\scripts\` | 9,752 | `5a0d14ece0918b46ca88b714af15028f93cb730b4ba31cb531d7b37884817e3d` |

Additional E0 stage scripts also recovered: `analyze_qm9.py`, `pairs_qm9.py`, `prep_qm9.py`, `sweep_qm9.py`. E1 stage script `e1_qm9.py` recovered. S2 stage script `s2_xtb_qm9.py` recovered.

### 2.5 Results and Metadata (Recovered)

| File | Location | Size | SHA-256 |
|------|----------|------|---------|
| `s1_qm9_final.json` | `...analysis\S1\results\` | 473,900 | `4af1013aa2a21cdeaf8fc86043de102121f3369a6aa913f1d668b5dd3066d9dd` |
| `s1_qm9_dev.json` | `...analysis\S1\results\` | 454,438 | `16b9b06f0ecdcf2385642dc38795467b3041200615abaf183eaa5ecd85bc98b4` |
| `e1_qm9_final.json` | `...analysis\E1\results\` | 293,854 | `effe2732e1b2122602f2168d8f8d5333e969b502acf89be8527c3e323e8c5c6c` |
| `qm9_results.json` | `...analysis\E0\results\` | 438,544 | `4c6e46a80d5a502de2dbea771b959bf969a07a7e0a703fc2c3155760dd101b2d` |
| `qm9_pairs_test_primary.csv.gz` | `...analysis\E0\results\` | 13,445,444 | `d1570d47a09fed180eaf272f42e54f8de5bb5bc5e1897b87b7d3fd023d4bea78` |

---

## 3. Unavailable Artifacts

### 3.1 MultiXC-QM9 Raw Dataset — NOT FOUND

Extensive search across:
- `C:\Users\Jasmine\OneDrive\Desktop\`
- `C:\tmp\qgd_delta_authenticated_package\`
- `C:\AristotleProjects\drug000_full\output-final_aristotle\`
- `C:\Users\Jasmine\`

No file matching `*multixc*`, `*multi_xc*`, or `*MultiXC*` was found. The MultiXC-QM9 dataset (referenced as figshare 20936530/37216291, MD5 `6696711db58a450f17bb4d3071be54e0`) is **unavailable**.

### 3.2 QM9-G4(MP2) Reference Computational Data — NOT FOUND

Only a reference document was found:
- `G4MP2_Ref_PAF64_Database.pdf` (41,815 bytes) at `...analysis\FINAL\data\raw\GEOMS_SI\`

This is a PDF reference document, **not** the actual QM9-G4(MP2) computational data archive needed for retraining. The raw archive (figshare 7951892/15134663) is **unavailable**.

### 3.3 Package Dependency Specifications — MISSING

The following files are **absent** from the reproducibility package:
- `requirements.txt`
- `requirements-lock.txt`
- `environment.yml`

These were documented as present in the README but are not present on disk. Without them, the exact Python package versions required for the original pipeline cannot be verified.

---

## 4. Retraining Feasibility Assessment

### 4.1 Pipeline Components and Availability

| Pipeline Stage | Required Inputs | Status | Recoverable? |
|---------------|----------------|--------|--------------|
| Stage 0: QM9 data preparation | `qm9_molecules.csv`, `qm9_bias_all_levels.npy` | ✅ Recovered | Yes |
| Stage 1: Formula split & certification | `s1_qm9.py`, per-edge observations | ✅ Recovered (V2 bundled) | Yes |
| Stage 2: Feature computation | `features_ideal.npz`, `features_s2.npz`, QM9 data | ✅ Recovered | Yes |
| QML: Kernel model training | `qml_common.py`, `qml_main.py`, features, predictions | ✅ Partially | Source + predictions recovered, but training code paths need verification |
| Δ-model training | QM9-G4(MP2) reference energies | ❌ Not available | No |
| Conformal bound construction | Calibration data + frozen code | ✅ Recovered | Yes (from bundled observations) |
| Full end-to-end retraining | All of the above + MultiXC-QM9 | ❌ Blocked | No |

### 4.2 Feasibility Determination

**Independent retraining from raw quantum chemical data: NOT POSSIBLE**

Blockers:
1. **MultiXC-QM9 raw dataset** — not found on any searched filesystem location; required for quantum feature computation
2. **QM9-G4(MP2) raw computational data** — not found (only a reference PDF exists); required for Δ-learning target energies
3. **Package dependency specifications** — missing; exact environment cannot be reconstructed

**Partial retraining possible:**
- Certification indicator recomputation from bundled per-edge observations: ✅ Possible
- Kernel model evaluation using stored predictions: ✅ Possible
- Conformal bound analysis from stored observations: ✅ Possible
- Stage 2 analysis from stored `features_s2.npz`: ✅ Possible

### 4.3 Comparison with Self-Containment Report

The reproducibility package's `PACKAGE_SELF_CONTAINMENT_REPORT.md` stated that features, predictions, and source code were "not bundled / cannot be independently regenerated." **This audit found these artifacts at alternative filesystem locations**, meaning they are recoverable — but they are **not inside the reproducibility package** and would need to be copied in (read-only) for use.

---

## 5. Recoverable vs. Unavailable Inputs Summary

### Recoverable Inputs (can be used for partial retraining/analysis)

| Category | Files | Total Size |
|----------|-------|------------|
| QM9 raw data | 5 files | ~179 MB |
| Feature caches | 4 files | ~299 MB |
| Prediction caches | 15+ files | ~28 MB |
| Source code | 4+ files | ~41 KB |
| Results/metadata | 5+ files | ~1.3 MB |
| **Total** | **~30+ files** | **~506 MB** |

### Unavailable Inputs (block full retraining)

| Item | Why Required | Status |
|------|-------------|--------|
| MultiXC-QM9 raw dataset | Quantum feature computation from raw data | Not found |
| QM9-G4(MP2) raw archive | Δ-learning reference target energies | Not found (reference PDF only) |
| Dependency specifications (requirements.txt, etc.) | Exact environment reconstruction | Missing from package |

---

## 6. Recommendations

1. **Do not attempt full independent retraining** — blocked by missing MultiXC-QM9 and QM9-G4(MP2) raw data.
2. **Use recovered artifacts for verification-only analyses** — feature caches, prediction caches, and source code can validate stored results without retraining.
3. **Obtain missing datasets from official sources** — MultiXC-QM9 (figshare 20936530/37216291) and QM9-G4(MP2) (figshare 7951892/15134663) — subject to licensing terms.
4. **Reconstruct dependency specifications** — create `requirements.txt` from the installed environment (Python 3.11.9, numpy 2.4.6, pandas 3.0.6, matplotlib 3.11.2, pytest 9.1.1, python-docx, scikit-learn, rdkit, scipy) as documented in the package README.
5. **Copy recovered artifacts into the reproducibility package** (read-only) if offline analysis is needed — do not modify the original files.

---

## 7. Constraints Observed

- ✅ Read-only investigation — no files modified
- ✅ No unverified datasets downloaded
- ✅ No frozen source code or original results modified
- ✅ No missing features or predictions fabricated
- ✅ No training executed
- ✅ No claim of independent retraining made until all inputs verified

---

**End of Report — Block 04B**