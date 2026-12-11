# 08 — Reproducibility audit (submission checklist)

| Area | Status | Evidence | What must be recovered or done before submission |
|---|---|---|---|
| DATA | **AVAILABLE** | `analysis/E0/data/qm9_molecules.csv` (SHA-256 recorded in the frozen S1 JSON); public sources with md5 (MultiXC figshare 20936530; G4(MP2) figshare 7951892); rebuilt independently (`S1A/results/a0_data_provenance.json`) | Cite the figshare DOIs and checksums in the paper |
| CODE | **AVAILABLE** (with a known defect) | `analysis/QML/scripts/` (frozen pipeline); `S1A/scripts/` (audit, independent layer); `ST2/scripts/`; this folder's script | The frozen `compute_features.py` still seeds finite-shot sampling with salted `hash()` (line 29). Ship the frozen code unchanged for provenance, and document that the seeded scripts (`S1A/scripts/a4_finite_shot_repeats.py`, `ST2/scripts/s2_shots_fs1.py`) produce the reported finite-shot results |
| ENVIRONMENT | **PARTIAL** | Versions recorded in the result JSONs and the Stage 1/2 reports: Python 3.11.14, numpy 2.4.6, pandas 3.0.6, scipy 1.17.1, scikit-learn 1.9.1, rdkit 2026.3.6 | `analysis/MANUSCRIPT/requirements.txt` omits scikit-learn, and no lock file exists. Create a QGD-specific lock file. Bitwise reproduction of the Stage 2 low-data files depends on the BLAS thread count (deviation 2) |
| SEEDS | **PARTIAL** | All deterministic seeds recorded (file 03, item S) | The recorded finite-shot and analog values (246, 228, 321, 307) are unseedable. Report them as historical only |
| SPLITS | **AVAILABLE** | Formula hash split (seed 20260928); recount script `a1_dataset_recount.py`; edge list `a1_test_p1_edges.csv` | — |
| FEATURES | **PARTIAL** | Regenerable (`compute_features.py`, `s2_features.py`; about 1–2 h). Caches are git-ignored (`analysis/QML/data/*.npz`, `ST2/cache/`), although present in this working copy | Archive the caches with checksums (Zenodo-style deposit), or document the regeneration time and its float32 tolerance (≤ 1e-11) |
| HYPERPARAMETERS | **AVAILABLE** | Grids and selected values recorded per fit (`qml_results.json`, `ST2/results/main/*.json`) | Report the grid-edge selections |
| REFERENCE ENERGIES | **AVAILABLE** | G4(MP2) with the ZPE convention documented (S1A §7) | State the "electronic G4(MP2)" convention in the Methods section |
| STATISTICAL TESTS | **AVAILABLE** | `QML/scripts/qml_eval.py`, `S1A/scripts/a3_statistics.py`, `ST2/scripts/s2_analysis.py`, `BP/scripts/exact_signflip_check.py` | Use exact p-values (this folder) |
| FINITE-SHOT SETTINGS | **AVAILABLE** (corrected versions) | a4 (10 realisations, seeds), FS1/FS2 (seeds) | Label the two protocols |
| RESULT FILES | **AVAILABLE** | JSON/NPZ under `QML/results`, `S1A/results`, `ST2/results` | Bundle a manifest with checksums |
| FIGURES | **MISSING** | The QML stage generated no figures (S1A §19) | Generate Figs 1–5 (file 04, §5) from the committed results with a script; no new experiment is needed |
| TABLES | **PARTIAL** | Machine-generated `ST2/results/s2_tables.md`; frozen tables in `QML_REPORT.md` | Generate Tables 1–7 by script from the JSON files |
| PROTOCOL TIMESTAMPS | **MISSING** (unverifiable) | Single squashed commit | Cannot be recovered. Reword the claims (K9). If an external archive or registry record exists outside this project, cite it |
| SUBMITTED ABSTRACT TEXT | **MISSING** from the project | Stage 1 inventory: the submitted text is not a file; the closest draft is `QML/ICSTS2026_QML_ABSTRACT.md` | Retrieve the exact submitted text and title from the conference submission record (K1) |
