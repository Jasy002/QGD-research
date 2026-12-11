# FINAL REPRODUCIBILITY CHECKLIST (Phase 5)

Verified on 2026-09-28 in a fresh `git clone` of the committed tree (log: `results/clean_clone_rerun.txt`).

| item | evidence | status |
|---|---|---|
| Protocol files | `analysis/S1/S1_PROTOCOL.md`, `analysis/S2/S2_PROTOCOL.md`, `analysis/FINAL/FINAL_PROTOCOL.md`, `analysis/EXTENSION/EXTENSION_PROTOCOL.md`, each committed before the corresponding statistics (git history is the time stamp); deviations listed in the stage reports | **PASS** |
| Data provenance | QM9 G4(MP2): [kim2019qm9g4mp2] (figshare 10.6084/m9.figshare.7951892); approximate levels: MultiXC-QM9 [nandi2023]; X1: [dandu2020]; X2: [karton2012c8h8], figshare 10.6084/m9.figshare.22976018; X3: PAF64, figshare 10.6084/m9.figshare.28147052. Processing documented in `analysis/E0/E0_REPORT.md`, `analysis/S2/S2_REPORT.md`, `analysis/FINAL/FINAL_DATA_AUDIT.md` | **PASS** |
| Dataset identifiers | DOIs above; all registry-verified (`literature/bib_verified.json`) | **PASS** |
| Dataset hashes | recomputed now and equal to the hashes stored in the frozen result JSONs: `qm9_molecules.csv` 3b072967…, `x1_molecules.csv` 45dd436e…, `x2_molecules.csv` 54e18a48…, `x3_molecules.csv` 37073ba8…; raw-file hashes in `analysis/S2/data/raw_sha256.json`, `analysis/FINAL/data/raw_sha256.json` | **PASS** |
| Code | all scripts in `analysis/*/scripts/` and `analysis/MANUSCRIPT/scripts/`; no manual edits to generated tables | **PASS** |
| Environment | Python 3.11.14; versions recorded in each result JSON `env`; pinned list added as `analysis/MANUSCRIPT/requirements.txt` (documentation fix applied in this phase — previously no single requirements file existed) | **PASS** (after fix) |
| Software versions | numpy 2.4.6, pandas 3.0.6, scipy 1.17.1, RDKit 2026.03.6, tblite 0.7.0, PySCF 2.14.0, matplotlib 3.11.2; Lean 4.28.0 + Mathlib (pinned in `lean-toolchain`, `lake-manifest.json`). The frozen S2 report lists package versions that do not reproduce S2 byte-for-byte (documented in `analysis/FINAL/REPRODUCIBILITY.md` §2); the versions above do | **PARTIAL** (one documented legacy discrepancy in a frozen report; not edited) |
| Random seeds | SEED = 20260928 everywhere; hash-based split and anchors; all generators seeded (`FINAL/REPRODUCIBILITY.md` §1) | **PASS** |
| Lean builds | `lake build` succeeded (8,056 jobs) | **PASS** |
| No `sorry` | `rg sorry RequestProject/` finds no occurrence; axiom audit of 204 final + 16 extension declarations shows only `propext`, `Classical.choice`, `Quot.sound` (`results/lean_axiom_audit_final.txt`, `results/lean_axiom_audit_ext.txt`) | **PASS** |
| Lean ↔ code correspondence | abstract statements only; Python correspondence checked by review and pre-registered rule matching, not formally | **PARTIAL** (by design; disclosed in manuscript §6) |
| Result hashes | S1 `4af1013a…`, S2 `9c27a315…`, FINAL `a6416b77…`, EXTENSION `ab367dae…` (committed) | **PASS** |
| Clean-clone reproduction | S1: byte-identical; S2: byte-identical; FINAL: byte-identical; EXTENSION: CSVs byte-identical, JSON differs only by float round-off (max rel. 1.08e-13, 73 fields, 0 non-float differences) | **PASS** (EXTENSION numerically, not bitwise) |
| GFN2-xTB recomputation from raw geometries | performed in the FINAL clean run for X3 (`FINAL/REPRODUCIBILITY.md` §1: identical energies); X1 energies taken from the committed CSV in this phase | **PARTIAL** (X1 not recomputed in this phase) |
| Figure reproducibility | `scripts/make_ms_figures_tables.py` re-run: all six PNGs byte-identical | **PASS** |
| Table reproducibility | same script: `MS_TABLES.md` and `results/ms_numbers.json` (162 values with JSON paths) byte-identical | **PASS** |
| Manuscript number trace | `scripts/presubmission_checks.py`: 0 untraced numbers | **PASS** |
| Citation verification | `scripts/build_references.py`: all cited keys registry-verified | **PASS** |

**Overall: PASS with three documented PARTIAL items**, none of which affects a frozen number.

## Reproduction commands
```
pip install -r analysis/MANUSCRIPT/requirements.txt
lake build                                              # Lean development (RequestProject/)
cd analysis/S1 && python3 scripts/s1_qm9.py --final     # s1_qm9_final.json (< 30 min here)
cd analysis/S2 && python3 scripts/s2_main.py            # s2_final.json
cd analysis/FINAL && python3 scripts/final_main.py      # final.json
cd analysis/EXTENSION && python3 scripts/ext_main.py --tag run1 && python3 scripts/make_ext_tables.py
cd analysis/MANUSCRIPT && python3 scripts/make_ms_figures_tables.py && python3 scripts/build_references.py \
   && python3 scripts/presubmission_checks.py
```
