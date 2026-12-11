# RESEARCH_PACKAGE_INVENTORY.md — QGD-Δ Stage-1 validation audit

Scope: every file in the project, checked on 2026-09-29. I list a file as present only if it is actually on disk.
"Tracked" means it is in the git history that is shared with the project; "untracked / ignored" means it exists in the
working copy but a `.gitignore` rule keeps it out of git. A fresh clone therefore does **not** contain the untracked
items, and they have to be regenerated.

The project holds 5,204 files outside `.lake/`. Of these, 4,730 are raw GMTKN55 HTML pages and 128 are PAF64/PAH64 geometry
files. Both groups belong to earlier classical stages and are listed as groups.

Legend. **STATUS**: PRESENT-TRACKED / PRESENT-UNTRACKED / MISSING. **RELEVANCE** (to the QGD-Δ abstract): HIGH / MEDIUM /
LOW / NONE. **REPRO. IMPORTANCE**: CRITICAL (a claimed number cannot be regenerated without it) / HIGH / MEDIUM / LOW.

## 1. Items the audit brief asks about that do NOT exist

| Item requested | Finding |
|---|---|
| The submitted abstract as a file | **MISSING.** The submitted text is supplied only in the prompt. The closest file is `analysis/QML/ICSTS2026_QML_ABSTRACT.md`, an earlier draft. Its wording differs: it says "no gain attributable … was detected", while the submitted text says "showing that the improvement … was not attributable"; the draft also includes the 14-qubit/no-hardware and external-set sentences. |
| Notebooks (`.ipynb`) | none |
| Model checkpoints | none. Kernel-ridge models are refitted on every run, and only predictions are stored (`analysis/QML/data/preds_*.npz`, untracked). |
| Qiskit code / Qiskit version | **none.** The quantum dynamics is a custom NumPy/SciPy state-vector simulation (`analysis/QML/scripts/qgd.py`). The words "Qiskit" and "circuit" appear only in the literature audit and in a Trotter resource *estimate*. |
| Environment lock file (conda/poetry/`pip freeze`) | none. `analysis/MANUSCRIPT/requirements.txt` exists but **omits scikit-learn**, which the QML stage needs for the gradient-boosting baseline B3. The versions actually used are recorded inside `analysis/QML/results/qml_results.json` (`env`): Python 3.11.14, numpy 2.4.6, pandas 3.0.6, scipy 1.17.1, scikit-learn 1.9.1. RDKit 2026.3.6 is recorded in the frozen S1 JSON. |
| Container / Dockerfile | none |
| Git history showing the protocol was committed before the results | **not verifiable.** The repository has one squashed commit ("Initial commit", `aa1a26d`) plus the audit commits. `QML_PROTOCOL.md` says it was "written and committed before any QML result", but this history cannot confirm that. |
| Raw source datasets (MultiXC-QM9 CSV, QM9-G4(MP2) tarball) | not in the package. The auditor re-downloaded both from figshare and rebuilt the target (see §3 and `results/a0_data_provenance.json`). |
| Hardware logs / quantum-device job IDs | none. No hardware was used. |
| Seed for the finite-shot features | effectively missing. `compute_features.py` seeds with `hash(mode) % 100000`, and Python salts string hashes per process, so the seed actually used for the recorded 246 was never logged and cannot be recovered. |

## 2. Top-level files

| FILE | PURPOSE | STATUS | DEPENDENCIES | RELEVANCE | REPRO. IMPORTANCE |
|---|---|---|---|---|---|
| `ARISTOTLE_SUMMARY.md` | summaries of all previous work sessions (classical stages E0→MANUSCRIPT, QML stage, draft abstracts) | PRESENT-TRACKED | — | MEDIUM (context) | LOW |
| `README.md` | index of stages and files | PRESENT-TRACKED | — | LOW | LOW |
| `REPORT.md`, `Q1_AUDIT.md`, `STAGE2.md`, `STAGE3.md`, `STAGE4.md` | reports from the earlier quantum-resource-allocation (DRQR) line and the move to certification graphs | PRESENT-TRACKED | — | LOW. They contain no QML method (confirmed in `QML_REPORT.md` §1). | NONE |
| `THEOREM_MAP.md` | map from paper statements to Lean declarations (DRQR line) | PRESENT-TRACKED | `RequestProject/` | LOW | LOW |
| `drug000.pdf`, `drug (1…9).pdf` | the user's original drafts (10 PDFs; pairs (1)/(4) and (3)/(9) have equal sizes but different hashes) | PRESENT-UNTRACKED (`*.pdf` ignored) | — | NONE for QGD-Δ | NONE |
| `Submission Guidelines.pdf` | conference formatting guidelines | PRESENT-UNTRACKED | — | NONE (format only) | NONE |
| `lakefile.toml`, `lean-toolchain`, `lake-manifest.json` | Lean 4.28 / Mathlib build configuration | PRESENT-TRACKED | Mathlib | LOW | LOW |
| `RequestProject/*.lean` (33 files) | formal statements. The ones relevant here are `S1Theory.lean` (graph-max conformal guarantee: `graph_max_simultaneous_coverage`, `graph_false_certification_le`), `QMLRule.lean`, `QMLData.lean` and `QMLDecision.lean` (the pre-registered decision rule applied to the *recorded* numbers) | PRESENT-TRACKED | Mathlib | MEDIUM: the conformal guarantee is formalised abstractly; Lean does **not** check the Python code or any number | LOW for the numbers |

## 3. Data

| FILE | PURPOSE | STATUS | DEPENDENCIES | RELEVANCE | REPRO. IMPORTANCE |
|---|---|---|---|---|---|
| `analysis/E0/data/qm9_molecules.csv` (48 MB, SHA-256 `3b0729…4fba`) | per-molecule table: 133,055 QM9 molecules with SMILES, formula, descriptors, `ref_AE` (G4(MP2) reference), and `b_<level>` (approximate − reference atomisation-energy error, kcal/mol) | PRESENT-TRACKED | built by `E0/scripts/prep_qm9.py` from MultiXC-QM9 + QM9-G4(MP2) (raw data not committed) | **HIGH**: the only data input of QGD-Δ | CRITICAL. **Verified by rebuild from public raw sources**: MultiXC md5 matches figshare; `ref_AE` agrees to 5e-13 and `b_GFN2-xTB` to 6e-5 kcal/mol (float32 storage) for all 133,055 molecules (`a0`) |
| `analysis/E0/data/qm9_ok_mask.npy`, `qm9_bias_all_levels.npy`, `qm9_levels.txt`, `qm9_pairs.csv` | E0 artefacts (parse mask with 0 dropped; biases at 76+ levels; E0 pair sample) | PRESENT-TRACKED | E0 scripts | LOW (E0 only) | LOW |
| `analysis/E0/data/gmtkn55_*`, `raw_gmtkn55/` (4,730 HTML), `gmtkn55_geom/*.tar` | GMTKN55 data for the classical E0/E1 stages | PRESENT (tars untracked) | — | NONE | NONE |
| `analysis/S2/data/x1_molecules.csv`, `x2_molecules.csv`, `x1_experiment.csv`, `qm9_xtb_tblite.csv`, `raw/` (C8H8 xyz, SI pdf/xls) | external sets X1 (PDS 10–14 heavy atoms) and X2 (C8H8, W1-F12); tblite GFN2-xTB cross-check | PRESENT (raw untracked) | S2 scripts | LOW (external results are not in the submitted abstract) | LOW |
| `analysis/FINAL/data/*` (PAF64/PAH64 geometries, `x3_molecules.csv`) | strong-shift external set X3 (not run for QGD-Δ: 16–35 qubits) | PRESENT (tar untracked) | — | NONE | NONE |

## 4. QGD-Δ source code (`analysis/QML/scripts/`, all PRESENT-TRACKED)

| FILE | PURPOSE | DEPENDENCIES | RELEVANCE | REPRO. IMPORTANCE |
|---|---|---|---|---|
| `qgd.py` | graph extraction (RDKit heavy-atom graph), Hamiltonian, exact dynamics (`eigh`, or `expm_multiply` for n > 10), readout features, mean-field (product-state) ODE, finite-shot/readout/parameter-noise sampler, Trotter resource estimate | numpy, scipy, rdkit | **HIGH** (the whole "quantum" component) | CRITICAL |
| `compute_features.py` | computes and caches QGD, MF, WL, Morgan-bit and B3-descriptor features for the 64,315-molecule "universe"; `--noise` computes finite-shot / analog-noise QGD features for 13,974 molecules | qgd.py, qml_common.py | HIGH | CRITICAL (**finite-shot seeding is non-deterministic**, see §1) |
| `qml_common.py` | loads the frozen S1 namespace; fixes TRAIN/CAL/TEST edge masks, the 8,000-molecule training subsample (seed 20260929) and the formula-grouped CV folds | frozen_b0.py | HIGH | CRITICAL |
| `frozen_b0.py` | executes lines 1–457 of the unmodified `analysis/S1/scripts/s1_qm9.py` (data, formula split, graph rule, B0 `evaluate`) | S1 script, E0 CSV | HIGH | CRITICAL |
| `krr.py` | kernel ridge regression (RBF / Tanimoto), formula-grouped 5-fold CV over a 5×4 grid | scipy | HIGH | CRITICAL |
| `qml_main.py` | fits Q1, B5-MF, B5-WL, B4, B3, the controls (shuffled labels, random features, T2/T4, n500/n2000), and the noise, gridcheck and family stages | the above | HIGH | CRITICAL |
| `qml_eval.py` | applies the frozen decision layer to every model; paired sign-flip tests; Holm; writes `qml_results.json` and `qml_edges_primary.csv.gz` | the above | HIGH | CRITICAL |
| `qml_secondary.py` | exploratory paired tests (unadjusted) | edges csv | MEDIUM | MEDIUM |
| `qml_kernel_audit.py` | kernel alignment, geometric difference, **the 0.85 correlation** | preds npz | HIGH (abstract claim 16) | HIGH |
| `qml_external.py` | X1/X2 external evaluation | S2 data | LOW (not in abstract) | LOW |
| `verify_frozen.py` | re-runs frozen B0/B1/B2 and compares with the S1 JSON | frozen_b0 | HIGH | HIGH |
| `test_qgd.py` | unit tests (normalisation, Krylov = eigh, MF exact at U = 0) | qgd | MEDIUM | MEDIUM |
| `check_ledger.py` | compares ledger numbers with the result JSONs (self-consistency only; it does not recompute) | results | MEDIUM | LOW |
| `export_lean_qml.py` | writes the recorded numbers into `RequestProject/QMLData.lean` | results | LOW | LOW |
| `qml_literature.py`, `qml_literature2.py` | literature screen (arXiv/OpenAlex queries) | network | LOW | LOW |
| `run_rest.sh` | ordered driver for the stages after `--stage models` | — | MEDIUM | HIGH (the only record of execution order) |
| `scripts/__pycache__/` | bytecode | PRESENT-UNTRACKED | — | NONE | NONE |

## 5. QGD-Δ configuration, protocol, reports, ledgers (`analysis/QML/`, PRESENT-TRACKED)

| FILE | PURPOSE | RELEVANCE | REPRO. IMPORTANCE / NOTE |
|---|---|---|---|
| `QML_PROTOCOL.md` | "pre-registered" protocol: Hamiltonian constants, comparators, endpoints, tests, decision rule, deviations D1–D2 | HIGH | the pre-registration timing is **unverifiable** (single squashed commit) |
| `QML_REPORT.md` | full QML-stage report, including the sign instability of Q1 − B5-MF (§15.3) | HIGH | — |
| `QML_CLAIM_LEDGER.md` | 23 claims with evidence pointers | HIGH | internal ledger, not independent evidence |
| `QML_ABSTRACT.md`, `ICSTS2026_QML_ABSTRACT.md` | earlier abstract drafts | MEDIUM | differ from the submitted text (see §1) |
| `QML_LITERATURE_AUDIT.md`, `literature/qml_search*.json` | prior-art screen, title/abstract level | LOW for Stage 1 | — |
| Configuration | **no separate configuration file.** All constants are hard-coded: `qgd.py` (Δ_el, η, Ω, U, times, readout), `qml_common.py` (QSEED 20260929, NSUB 8000, NFOLD 5), `krr.py` (grids), S1 script (SEED 20260928, α = 0.05, CAP 10, MINISO 5) | HIGH | — |

## 6. QGD-Δ result files

| FILE | PURPOSE | STATUS | RELEVANCE | REPRO. IMPORTANCE |
|---|---|---|---|---|
| `results/qml_results.json` | all certificate counts, coverage, tests, env, hyper-parameters (source of abstract claims 9–15, 17) | PRESENT-TRACKED | HIGH | reproduced by the clean-clone rerun (see main report §19) |
| `results/qml_secondary_tests.json`, `qml_kernel_audit.json` (0.85), `qml_family_holdout.json`, `qml_external.json`, `frozen_verification.json` | secondary outputs | PRESENT-TRACKED | MEDIUM–HIGH | — |
| `results/models_run.log`, `rest_run.log`, `data/features_run.log`, `data/features_timing.json` | run logs and timings (original machine) | PRESENT-TRACKED | MEDIUM | MEDIUM |
| `results/qml_edges_primary.csv.gz` | per-edge decisions for every model (GFN2-xTB) | PRESENT-UNTRACKED (`*.gz`) | HIGH | regenerated by `qml_eval.py` |
| `data/features_ideal.npz` (101 MB), `data/features_noise.npz` (13 MB) | cached representations | PRESENT-UNTRACKED (`data/*.npz`) | HIGH | ideal features are deterministic (rerun matches, §19); noise features are **not** regenerable |
| `data/preds_*.npz` (26 files) | per-molecule Δ predictions for every model | PRESENT-UNTRACKED | HIGH | regenerated by rerun |
| `data/preds_meta.json` | hyper-parameters, CV tables, timings | PRESENT-TRACKED | HIGH | — |
| Generated figures / tables for QGD-Δ | **none.** There are no QML figures; the tables are markdown inside `QML_REPORT.md` | — | — | — |

## 7. Frozen classical package that QGD-Δ depends on

| FILE | PURPOSE | STATUS | RELEVANCE | REPRO. IMPORTANCE |
|---|---|---|---|---|
| `analysis/S1/scripts/s1_qm9.py` (SHA-256 `04cd9ca2…972f`) | **the "existing classical certification framework" (B0)**: formula split, P1 graph rule, bond correction, scale model, graph-max conformal quantile, certification | PRESENT-TRACKED | HIGH | CRITICAL |
| `analysis/E1/scripts/e1_common.py` | conformal rank/quantile, Clopper–Pearson, cluster bootstrap | PRESENT-TRACKED | HIGH | CRITICAL |
| `analysis/S1/results/s1_qm9_final.json` | frozen B0 results (287/2 etc.) | PRESENT-TRACKED | HIGH | reproduced |
| `analysis/S1/S1_PROTOCOL.md`, `S1_REPORT.md`, `S1_TABLES.md` | B0 protocol and report | PRESENT-TRACKED | MEDIUM | — |
| `analysis/E0`, `E1`, `S2`, `FINAL`, `EXTENSION`, `MANUSCRIPT` (reports, scripts, results, figures, literature, claim ledgers, reproducibility checklists) | the classical study (earlier validation reports: `FINAL/FINAL_VERDICT.md`, `MANUSCRIPT/FINAL_AUDIT_REPORT.md`, `MANUSCRIPT/REPRODUCIBILITY_CHECKLIST.md`, `EXTENSION/EXTENSION_REPRODUCIBILITY.md`) | PRESENT (large `.gz` untracked) | LOW–MEDIUM (context; none concerns QGD-Δ) | LOW |
| Generated figures | `analysis/E0/figures/*.png` (6), `EXTENSION/figures/*.png` (3), `MANUSCRIPT/figures/*.png` (6), all classical | PRESENT-TRACKED | NONE for QGD-Δ | — |

## 8. Files added by this audit (`analysis/STAGE1_AUDIT/`)

| FILE | PURPOSE |
|---|---|
| `STAGE1_QGD_DELTA_VALIDATION_REPORT.md` | the comprehensive Stage-1 report (28 sections) |
| `ABSTRACT_VALIDATION_REPORT.md` | abstract-to-evidence matrix and per-statement classification |
| `ACTUAL_QGD_DELTA_PIPELINE.md` | the pipeline as implemented |
| `RESEARCH_PACKAGE_INVENTORY.md` | this file |
| `scripts/a0_data_provenance.py` | rebuilds target/reference from public raw data |
| `scripts/a1_dataset_recount.py` | independent re-implementation of the split and graph rule, recounting 181/1,534 |
| `scripts/audit_common.py`, `a2_independent_certification.py` | independent decision layer; recount of all certificate numbers |
| `scripts/a3_statistics.py`, `a3b_resplit.py` | statistics at higher resolution; alternative tests; calibration resampling; CAL/TEST re-splits |
| `scripts/a4_finite_shot_repeats.py` | 10 independent, fully seeded 1,000-shot realisations |
| `scripts/a5_failure_first.py`, `krr_runner.py` | extra failure-first diagnostics (composition-only control, U = 0, feature-block ablations, new training subsamples) |
| `scripts/a6_quantum_component_check.py` | independent Kronecker-product/expm re-implementation of the quantum feature map |
| `scripts/a7_rerun_compare.py`, `scripts/npz_hash.py` | comparison of clean-clone reruns with the recorded results |
| `results/*.json` | outputs of the above |
