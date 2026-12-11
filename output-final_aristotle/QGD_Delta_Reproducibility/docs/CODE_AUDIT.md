# Code audit (items A–V)

Scope: the complete repository — the original analysis code under `analysis/` (classical stages E0/E1/S1/S2, QML stage,
Stage-1 audit, Stage 2) and this package. Method: reading of the code paths that produce every reported number,
re-execution (see `REPRODUCIBILITY_REPORT.md`, levels R0–R9), an independent re-implementation of the certification
layer, an exact re-implementation of the sign-flip test, and the package test suite (`tests/`, 42 tests).

Classification
* **CRITICAL** — a defect that changes a reported scientific result. *Any CRITICAL finding stops manuscript finalisation.*
* **MAJOR** — does not change a reported number, but affects provenance, interpretation or a required disclosure.
* **MINOR** — hygiene or reproducibility convenience; no effect on results or interpretation.
* **VERIFIED** — checked and found correct.

**Result: no CRITICAL finding. No code discrepancy changes a reported scientific result.** The original scientific code
under `analysis/` was not modified. All fixes below are reproducibility additions inside this package.

## Summary table

| Item | Area | Classification | One-line finding |
|---|---|---|---|
| A | Data loading | VERIFIED | Inner join of MultiXC-QM9 and QM9-G4(MP2) on the QM9 index; 133,055 rows, 0 dropped; md5 of the source matches figshare; SHA-256 manifest added |
| B | Formula-level grouping | VERIFIED | Isomers = same formula, different RDKit canonical SMILES strings (RDKit default isomeric SMILES, which keep stereochemical marks: stereo-aware comparison); 617 formulas |
| C | Train/validation/test separation | VERIFIED + MAJOR (C2) | Formula-disjoint split reproduced; the TEST split was also used by earlier project stages (disclosed) |
| D | Leakage | VERIFIED + MINOR (D2) | Training rows all TRAIN; 0 CAL/TEST molecules in training; TRAIN-only standardisation and tuning |
| E | Random seeds | VERIFIED + MAJOR (E2) | All seeds fixed and listed, except the historical single finite-shot run (salted `hash`) |
| F | QGD feature generation | VERIFIED + MINOR (F2) | Features regenerate identically from SMILES (200 molecules); RDKit version not recorded originally |
| G | Mean-field implementation | VERIFIED | Product-state Bloch equations, RK4 dt = 0.005; equals exact dynamics at U = 0 (unit test) |
| H | GFN2-xTB reference | VERIFIED + MAJOR (H2) | Values match MultiXC; the 0.0016 kcal/mol level check had no recording script and was mislabelled — traced and regenerated |
| I | G4(MP2) reference | VERIFIED | Electronic G4(MP2) AE (0 K AE + 0.9854·ZPE); recomputation max diff 4.5 × 10⁻¹³ kcal/mol |
| J | Classical baselines | VERIFIED + MAJOR (J2, J3) + MINOR (J4, J5) | Implementations as described; fingerprint under-coverage and gradient-boosting data budget must be disclosed |
| K | Hyper-parameter search | VERIFIED + MAJOR (K2, K3) | Grid-edge selections in the frozen grid and in Stage 2 (PD-CV) |
| L | Conformal / certification | VERIFIED | Frozen certifier executed unchanged; an independent re-implementation agrees for all eight models |
| M | Pair construction | VERIFIED | P1 rule reproduced: 1,534 TEST pairs, 1,197 CAL pairs, 742 TRAIN pairs |
| N | Certificate counting | VERIFIED | Counts, incorrect certificates, coverage and molecules needed recomputed from per-pair outputs |
| O | Statistical tests | VERIFIED + MAJOR (O2) | Historical MC sign-flip p reported at its resolution floor; exact enumeration added |
| P | Confidence intervals | VERIFIED + MINOR (P2) | Graph-cluster bootstrap reproduced; upper limit 92 vs 91 at 10⁵ resamples (MC noise) |
| Q | Holm correction | VERIFIED | Step-down over five comparators per level; exact values recomputed |
| R | Finite-shot simulation | VERIFIED + MAJOR (R2) + MINOR (R3, R4) | Setups A and B reproduced (one realisation each re-run); setups are distinct and kept apart |
| S | Figure generation | MINOR (fixed) | No figure scripts existed for the manuscript figures; `scripts/generate_figures.py` added (reads results only) |
| T | Table generation | MINOR (fixed) | No table scripts existed; `scripts/generate_tables.py` added |
| U | Dependency versions | MINOR (fixed) | No lock file existed; exact pins and full freeze added |
| V | Output provenance | MAJOR (V2, V3) + MINOR (V4–V6) | Squashed history (protocol timing unverifiable); untraceable numbers removed; repository hygiene |

## Detailed findings

### A. Data loading — VERIFIED
`analysis/E0/scripts/prep_qm9.py` joins `molecules_qm9.csv` (MultiXC-QM9, figshare 20936530) with the QM9-G4(MP2)
release (figshare 7951892) on the QM9 index; 133,055 molecules, none dropped. `analysis/STAGE1_AUDIT/scripts/a0_data_provenance.py`
confirms the md5 of the source file and recomputes the reference and GFN2-xTB columns (max differences 4.5 × 10⁻¹³ and
6.1 × 10⁻⁵ kcal/mol, the latter float32 storage precision). *Fix (package):* `scripts/make_data_manifest.py` and
`data/checksums.txt` (SHA-256 of 26 files; `--verify` passes).

### B. Formula-level grouping — VERIFIED
Isomer groups are formulas; isomers are molecules with distinct RDKit canonical SMILES strings. The strings are
written by `Chem.MolToSmiles` with default settings (isomeric SMILES, stereochemical marks kept), so the comparison is
stereo-aware (corrected wording; the earlier text said "stereo-agnostic"). Checked by
`tests/test_data_split.py` (all pairs share a formula).

### C. Train/validation/test separation
* **C1 VERIFIED.** Formula-level hash split (seed 20260928) reproduced: 127/219/271 formulas, 34,610/52,532/45,913
  molecules; formulas disjoint. Hyper-parameter validation uses formula-grouped folds inside TRAIN only.
* **C2 MAJOR (disclosure).** The same TEST split had been used by the earlier classical study and by the Stage-1 audit
  before Stage 2. No tuning used TEST, but researcher-level choices after seeing TEST results cannot be excluded.
  *Action:* disclosed in the manuscript (Limitation 11) and in the reviewer response.

### D. Leakage
* **D1 VERIFIED.** All Δ-model training rows are TRAIN molecules; 0 TEST-edge and 0 CAL molecules in training; the scale
  model uses five-fold cross-fitted predictions on TRAIN edges; certification uses no TEST reference value
  (`main_results.json → leakage`; `tests/test_data_split.py`).
* **D2 MINOR.** In the historical noise stage (setup A), CAL molecules that are not certification-edge molecules keep
  exact features. They do not enter any certificate count (only an auxiliary statistic). No action beyond documentation
  (`FINITE_SHOT_REGISTRY.md`).
* **D3 NOTE.** The 20 Stage-2 training draws are drawn from the same TRAIN pool and overlap; the between-draw SD is
  therefore not the SD over independent training sets. Stated in `STATISTICS_REGISTRY.md` §5.

### E. Random seeds
* **E1 VERIFIED.** Split 20260928; subsample and folds 20260929; Stage-1 redraws 20260929 + 100 + j; Stage 2
  [20261001, 1, j]; finite shots [20260929, i, 7000 + r, S] (setup A) and [20261001, 3, S, r, i] (setup B); feature
  regeneration check 20261002. All listed in `config/seeds.yaml`.
* **E2 MAJOR (provenance).** The historical single finite-shot run (246 certificates) used
  `default_rng([20260929, i, hash(mode) % 100000])`; Python's `str` hash is salted per process, so this realisation
  cannot be regenerated. *Action:* the manuscript reports the seeded setup-A re-run (242.9 ± 26.0) and mentions 246 only as
  the historical value. Unseeded single runs at 100 shots (228), 10,000 shots (321) and with analog noise (307) are not
  used.

### F. QGD feature generation
* **F1 VERIFIED.** `analysis/QML/scripts/qgd.py`: Hamiltonian, exact `eigh` evolution, Z-basis readout, 144 features as
  in the protocol; regenerated for 200 random molecules with max abs difference 0.0 (`reproduce_main_result.py
  --regen-features 200`).
* **F2 MINOR.** The RDKit version was not recorded by the original runs; rdkit 2026.3.6 reproduces the cache in the
  200-molecule check. Pinned in `requirements.txt`.

### G. Mean-field implementation — VERIFIED
`qgd.meanfield`: product-state Bloch equations in the self-consistent field, RK4 dt = 0.005 (step-halving change
9 × 10⁻¹⁰), Poisson-binomial P(N = k), factorised ⟨n_u n_v⟩. `analysis/QML/scripts/test_qgd.py` asserts equality with the
exact dynamics and identical features at U = 0. MF features regenerate identically (F1).

### H. GFN2-xTB reference
* **H1 VERIFIED.** GFN2-xTB energies are the MultiXC-QM9 values (eV × 23.0605).
* **H2 MAJOR (provenance; correction item 6).** The previously quoted "≈ 0.002 kcal/mol median pair-gap difference
  (Stage 1)" had no recording script and was mislabelled. The quantity actually comes from the classical S2 analysis
  (`analysis/S2/S2_PROTOCOL.md` §2): the median absolute difference of **per-molecule** GFN2-xTB energies (tblite vs
  MultiXC), **centred within formula**, over 34,593 TRAIN-formula molecules: 0.0016 kcal/mol (RMS 0.021). *Fix
  (package):* `scripts/trace_xtb_level_check.py` regenerates it (`results/provenance/xtb_level_check.json`); the manuscript
  describes it exactly so (§6.3).

### I. G4(MP2) reference — VERIFIED
AE_ref = (AE_G4(MP2),0K + 0.9854·ZPE) × 627.5095 kcal/mol: an electronic G4(MP2) atomisation energy. Manuscript wording
"electronic G4(MP2) reference" (correction item 3).

### J. Classical baselines
* **J1 VERIFIED.** WL (h = 3), Morgan-2 Tanimoto kernel and histogram gradient boosting implemented as described; counts
  523/0, 505/1, 615/0 reproduced; all kernel models use the same 8,000-molecule subsample and grid.
* **J2 MAJOR (disclosure; item 7).** The fingerprint kernel under-covers on this split: graph coverage 0.906, CP 95%
  [0.854, 0.944] (upper limit < 0.95); mean over 200 re-splits 0.952. Disclosed in Table 3, Figure 3 and §7.2.
* **J3 MAJOR (disclosure; item 7).** Gradient boosting was trained on all 34,610 TRAIN molecules, ≈ 4.3× the 8,000 of the
  kernel models (protocol choice). Disclosed in §6.6, Table 3 and Figure 3.
* **J4 MINOR.** Gradient-boosting early stopping uses a random (not formula-grouped) 10% validation split within TRAIN.
  This can only make B3's own model selection optimistic within TRAIN; it does not touch CAL/TEST and does not affect any
  QGD-Δ number. Documented.
* **J5 MINOR.** WL vocabulary filtered to labels present in ≥ 5 subsample molecules (protocol deviation D1, recorded
  before fitting). Documented in §6.6.

### K. Hyper-parameter search
* **K1 VERIFIED.** 5 × 4 grid, five-fold formula-grouped MSE-CV, first-minimum tie rule; refit reproduces (0.25, 0.01)
  for QGD-Δ and (0.25, 0.001) for MF.
* **K2 MAJOR (disclosure).** Every RBF model (QGD-Δ, MF, WL) selected the lowest bandwidth multiplier of the frozen grid
  (0.25). An exploratory extended-grid re-tune exists (protocol deviation D2); the primary result uses the frozen grid.
  Disclosed (Limitation 2).
* **K3 MAJOR (disclosure).** In Stage 2 under PD-CV the QGD-Δ bandwidth sits on the lower edge of the extended grid in
  95% of draws (protocol: report if > 25%). Disclosed in §7.3 and Table 4.
* **K4 NOTE.** WL, fingerprint and gradient boosting were not re-tuned or re-drawn in Stage 2 (protocol §11). Disclosed
  (Limitation 4).

### L. Conformal / certification — VERIFIED
The frozen certifier (`analysis/S1/scripts/s1_qm9.py`, lines 1–457, SHA-256 equal to the recorded value) is executed
unchanged; the residual identity ε_e = (r_i − g_i) − (r_k − g_k) is checked; rank ⌈144 × 0.95⌉ = 137 of 143 CAL graphs.
The independent re-implementation of the Stage-1 audit (`analysis/STAGE1_AUDIT/scripts/audit_common.py`, exposed
as `src/certification.py::independent_certify`) reproduced the counts of all eight models at all four levels
(`analysis/STAGE1_AUDIT/results/a2_independent_certification.json`); the package test
`tests/test_certification.py` re-checks that both layers give identical certificate sets for B0, QGD-Δ and MF.

### M. Pair construction — VERIFIED
P1 rule (≤ 10 formula-seeded anchors, most Morgan-2-Tanimoto-similar isomer, de-duplicated, formulas with ≥ 5 molecules)
reproduced: 181/1,534 (TEST), 143/1,197 (CAL), 88/742 (TRAIN). The pairs are a similarity-selected sample (stated in
§6.1).

### N. Certificate counting — VERIFIED
Certified, incorrect (certified and sign mismatch or d_ref = 0), graph coverage and molecules needed recomputed from the
per-pair file `results/main_results/test_edge_certificates.csv` by `reproduce_main_result.py` (201 checks).

### O. Statistical tests
* **O1 VERIFIED.** Graph-level paired sign-flip test reproduced verbatim (`src/statistics.py::paired_test_mc`), same seed.
* **O2 MAJOR (provenance; item 4).** With 10⁴ permutations and an add-one estimate, the smallest attainable p is
  9.999 × 10⁻⁵; the reported Holm p = 0.0005 is 5 × this floor, i.e. an upper bound. *Fix (package):* exact enumeration
  (`src/statistics.py::exact_signflip`, verified against brute force in `tests/test_statistics.py`): raw
  p = 2.195 × 10⁻⁶, Holm p = 4.391 × 10⁻⁶. The manuscript uses the exact values and explains the historical one.

### P. Confidence intervals
* **P1 VERIFIED.** Graph-cluster percentile bootstrap (10⁴), same RNG stream: +65 [39, 92] etc.
* **P2 MINOR.** At 10⁵ resamples the Stage-1 audit obtained [39, 91]; the difference is Monte-Carlo noise. The manuscript
  keeps the recorded [39, 92].

### Q. Holm correction — VERIFIED
`src/statistics.py::holm` reproduces `qml_eval.holm`; family = {B0, B3, B4, B5-MF, B5-WL} per level.

### R. Finite-shot simulation
* **R1 VERIFIED.** Multinomial sampling of S shots per time from the exact Born distribution (`qgd.sample_probs`). Setup
  A rep 0 regenerated 252/1 and setup B rep 0 (1,000 shots) 32/9, both identical to the stored values.
* **R2 MAJOR (correction item 5).** Two different experiments existed under the single label "finite shot": setup A
  (trained and deployed on shot features; 242.9 ± 26.0) and setup B (exact training, shot deployment; 19.15 ± 7.8, 15.1%
  incorrect). They are reported separately everywhere and never pooled (`FINITE_SHOT_REGISTRY.md`).
* **R3 MINOR (design note).** Setup A keeps the noiseless hyper-parameters (0.25, 0.01) and refits the KRR model on shot
  features (as in the recorded noise stage); it is not re-tuned on shot features. Stated in §6.11.
* **R4 MINOR.** `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py` and `analysis/STAGE2/scripts/s2_shots_fs1.py`
  execute their full runs at import time. The package re-derives results from their stored outputs and only invokes them
  in the explicit `--rerun-*` modes.

### S. Figure generation — MINOR (fixed)
`scripts/generate_figures.py` builds Figures 1–5 from the result JSON/CSV files only; numbers in labels are read from the
results, not typed. Figures 1–2 are schematic/descriptive.

### T. Table generation — MINOR (fixed)
`scripts/generate_tables.py` builds Tables 1–7 (.md, .csv) from the results.

### U. Dependency versions — MINOR (fixed)
Python 3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1 as recorded by the original runs
(`qml_results.json → env`); rdkit 2026.3.6 (see F2). `requirements.txt` (exact pins), `requirements-lock.txt` (full
freeze), `environment.yml`.

### V. Output provenance
* **V1 VERIFIED.** The manuscript numbers are re-derived and checked (294 checks; `REPRODUCIBILITY_REPORT.md`), except
  four reported values that are read from stored result files without package regeneration (descriptive binomial p,
  WL re-split means, external sets X1 and X2; see `../QGD_Delta_Traceability/DATA_PROVENANCE.md`).
* **V2 MAJOR (correction item 2).** The repository history is a single squashed commit; the claim that the protocols were
  written before the runs rests on the documents themselves. The manuscript does not say "preregistered".
* **V3 MAJOR (correction item 6).** Untraceable values removed: "392 no-dynamics", the six-draw list
  (352, 291, 277, 232, 347, 253), the mislabelled "Stage-1 pair gap ≈ 0.002" (see H2).
* **V4 MINOR.** A tracked `__pycache__` file in `analysis/E1` is modified by imports; reverted during the audit; the
  package sets `PYTHONDONTWRITEBYTECODE=1`.
* **V5 MINOR.** Two compressed edge tables (`*.csv.gz`) are excluded by `.gitignore`; not read by the package;
  regenerated by the original pipeline.
* **V6 MINOR.** Original scripts write into `analysis/` when re-run; the package's default modes write only inside the
  package.

## Changes made during the audit (no scientific logic changed)

All additions live in `QGD_Delta_Reproducibility/`: thin wrappers (`src/`), reproduction scripts, exact sign-flip test,
xTB-level trace, table and figure generators, data manifest, reference verification, configuration, tests and
documentation. `analysis/` was not modified (one accidental `__pycache__` change was reverted).
