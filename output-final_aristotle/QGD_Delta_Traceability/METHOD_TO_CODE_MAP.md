# QGD-Δ — Methods → code map

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Each major methods statement of the final manuscript is mapped to its implementation:
MANUSCRIPT STATEMENT → FILE → FUNCTION / CODE BLOCK → INPUT → OUTPUT. The quoted manuscript text is checked
verbatim against the cited section, and every code location is resolved against the committed source when the file
is generated. Status counts over 26 items (after the traceability repair): VERIFIED: 26, PARTIALLY TRACEABLE: 0,
NOT TRACEABLE: 0, CONFLICT: 0.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** The two former
> documentation conflicts were resolved by correcting the manuscript wording to match the code; the code was not
> changed. 2b (C-1): §3.1 now states that isomers are compared as RDKit canonical SMILES strings written with RDKit's
> default (isomeric) settings, so the comparison is stereo-aware. 22b (C-2): §3.15 now states that in setups B and C
> only model training uses exact features and that calibration and deployment both use shot-estimated features of the
> same realisation. The interpretive sentence that previously followed in §3.15 (that the exchangeability assumption
> does not hold in setups B and C, justified by the incorrect description) was **not** resolved in the first repair. **Second repair:** it was re-assessed against the code (shot features of
> CAL and TEST molecules come from per-molecule seeded streams of the same realisation; g, ĉ and θ̂ depend only on TRAIN
> data) and replaced by the statement that exchangeability holds under the same conditions as in the noiseless
> evaluation (S-1 in `TRACEABILITY_CONFLICTS.md`). No reported number changed.

All 24 requested items are mapped (26 rows including sub-items 2b and 22b).

The package `src/` modules (`qgd_features.py`, `mean_field.py`, `classical_baselines.py`, `certification.py`,
`finite_shot.py`) only re-export the original functions under `analysis/`; nothing is re-implemented. The table
therefore cites the original definitions.


| # | Item | Section | Manuscript statement | File / function / code block | Input | Output | Status |
|---|---|---|---|---|---|---|---|
| 1 | Dataset loading | §3.1 | "inner-joined with the QM9-G4(MP2) data [13] on the QM9 index" | `analysis/E0/scripts/prep_qm9.py:20`; `analysis/QML/scripts/frozen_b0.py:13`; `QGD_Delta_Reproducibility/src/data_loading.py:19` | MultiXC-QM9 `molecules_qm9.csv` + QM9-G4(MP2) `data_publication` (downloaded, not committed) | `analysis/E0/data/qm9_molecules.csv` (133,055 rows) | VERIFIED |
| 2 | Formula grouping | §3.1 | "A formula enters the certification graphs if it has at least five molecules" | `analysis/S1/scripts/s1_qm9.py:21`; `analysis/S1/scripts/s1_qm9.py:103`; `analysis/S1/scripts/s1_qm9.py:69` | `qm9_molecules.csv` (`chemformula`) | formula → molecule groups (in memory) | VERIFIED |
| 2b | Isomer definition (corrected wording: RDKit canonical SMILES strings, default isomeric settings, stereo-aware) | §3.1 | "same formula and different RDKit canonical SMILES strings. These strings are written by RDKit with its default settings (isomeric SMILES), which keep the stereochemical marks of the input SMILES, so the comparison is stereo-aware" | `analysis/S1/scripts/s1_qm9.py:79`; `analysis/E0/scripts/prep_qm9.py:54` | `qm9_molecules.csv` column `can` | isomer candidates of each anchor | VERIFIED (repaired C-1) |
| 3 | Train/validation/test split | §3.12 | "Formulas were assigned to TRAIN, CAL and TEST by a seeded formula-level split (seed 20260928)" | `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:33`; `analysis/S1/scripts/s1_qm9.py:43`; `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/preprocessing.py:24` | `qm9_molecules.csv` | `por` (portion per molecule); `results/main_results/main_results.json` → dataset, leakage | VERIFIED |
| 4 | Molecular graph construction | §3.2 | "the RDKit heavy-atom graph is built from its SMILES" | `analysis/QML/scripts/qgd.py:21` | `can` SMILES (`compute_features.py` uses `CAN = d.can.values`) | (elements, attached-H counts, bond list with bond orders) | VERIFIED |
| 5 | Per-molecule representation | §3.2 | "Each molecule receives its own representation; no pair-level representation is used" | `analysis/QML/scripts/compute_features.py:19`; `analysis/QML/scripts/compute_features.py:23`; `analysis/QML/scripts/qgd.py:147` | one SMILES per molecule | `analysis/QML/data/features_ideal.npz` arrays QGD (64315, 144), MF (64315, 144) (rows aligned with `U` (64315,)) | VERIFIED |
| 6 | Qubit assignment | §3.5 | "One qubit is assigned to each heavy atom (1–9 qubits on QM9; up to 14 for the external set X1)" | `analysis/QML/scripts/qgd.py:21`; `analysis/QML/scripts/qgd.py:90` | heavy-atom list | n = number of heavy atoms; per-molecule qubit count stored as `nq` (64315,) in `features_ideal.npz` | VERIFIED |
| 7 | Hamiltonian construction | §3.6 | "δ_u = δ_el(u) + η · nH(u), δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, drive Ω = 1 and interaction strength U = 1" | `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:13`; `analysis/QML/scripts/qgd.py:33`; `analysis/QML/scripts/qgd.py:57` | graph from item 4 | dense or sparse H (2ⁿ × 2ⁿ) | VERIFIED |
| 8 | Interaction term | §3.6 | "U Σ_(u,v)∈E w_uv n_u n_v" | `analysis/QML/scripts/qgd.py:49` | edges with bond-order weights | diagonal of H | VERIFIED |
| 9 | Quantum dynamics | §3.6 | "For up to ten qubits the state is evolved exactly by dense diagonalisation of H (complex128); for larger graphs (X1 only) a sparse Krylov matrix exponential is used" | `analysis/QML/scripts/qgd.py:70`; `analysis/QML/scripts/qgd.py:14` | H, \|0…0⟩ | Born distributions at t = 0.5…4.0 (8 × 2ⁿ) | VERIFIED |
| 10 | Feature extraction | §3.7 | "This gives 18 features per time and 144 features per molecule" | `analysis/QML/scripts/qgd.py:88`; `analysis/QML/scripts/qgd.py:17`; `analysis/QML/scripts/qgd.py:16` | Born distributions | 144-dimensional vector (cache QGD (64315, 144)) | VERIFIED |
| 11 | Δ target construction | §3.4 | "the Δ-learning target is the bond-corrected error r(x) = b(x) − ĉᵀz(x)" | `analysis/S1/scripts/s1_qm9.py:164`; `analysis/S1/scripts/s1_qm9.py:26`; `analysis/QML/scripts/qml_main.py:29` | `b_<level>` columns of `qm9_molecules.csv`; TRAIN mask | per-molecule corrected errors `BC[level]` | VERIFIED |
| 12 | Regression / model fitting | §3.8 | "are kernel ridge regressions of r(x) trained on the same seeded subsample of 8,000 TRAIN molecules (seed 20260929)" | `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/qml_common.py:13` | feature cache + `BC` | `analysis/QML/data/preds_<model>.npz` (g, 64,315 × 4 levels), `preds_meta.json` (hp, CV tables) | VERIFIED |
| 13 | Mean-field approximation | §3.9 | "integrated with a fourth-order Runge–Kutta scheme (dt = 0.005)" | `analysis/QML/scripts/qgd.py:123`; `analysis/QML/scripts/qgd.py:106`; `analysis/QML/scripts/qgd.py:184`; `analysis/QML/scripts/test_qgd.py:17` | same graph and parameters | MF features (cache MF (64315, 144)); predictions `preds_B5MF.npz` | VERIFIED |
| 14 | WL baseline | §3.10 | "Weisfeiler–Lehman subtree features (h = 3) [26] of the same labelled weighted graph" | `analysis/QML/scripts/compute_features.py:37`; `analysis/QML/scripts/qml_common.py:45`; `analysis/QML/scripts/qml_common.py:48`; `analysis/QML/scripts/qml_main.py:95` | `can` SMILES → item 4 graph | WL count matrix (64315, 80490) (before the ≥ 5-molecule filter); `preds_B5WL.npz` | VERIFIED |
| 15 | Fingerprint baseline | §3.10 | "Morgan-2 fingerprints [27] (2,048 bits) with the kernel K = Tᵖ" | `analysis/S1/scripts/s1_qm9.py:63`; `analysis/S1/scripts/s1_qm9.py:64`; `analysis/QML/scripts/krr.py:7`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qml_main.py:96` | QM9 `smiles` column (note: not `can`) | MB bit matrix (64315, 2048); `preds_B4.npz` | VERIFIED |
| 16 | Gradient-boosting baseline | §3.10 | "histogram gradient boosting [28] on 217 RDKit 2-D descriptors and 1,024 Morgan count features" | `analysis/QML/scripts/compute_features.py:52`; `analysis/QML/scripts/qml_main.py:56`; `QGD_Delta_Reproducibility/src/classical_baselines.py:15` | `can` SMILES; all TRAIN molecules | B3 matrix (89891, 1241) (217 + 1,024 = 1,241 columns); `preds_B3.npz` | VERIFIED |
| 17 | Calibration | §3.11 | "the ⌈(n + 1)(1 − α)⌉ = 137th smallest score of the n = 143 CAL graphs (α = 0.05)" | `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:179`; `analysis/E1/scripts/e1_common.py:17`; `analysis/E1/scripts/e1_common.py:22`; `analysis/S1/scripts/s1_qm9.py:19` | CAL-graph residuals and σ | q̂ (`qGM`), conformal rank (`main_results.json` → models.*.conformal_rank where recorded) | VERIFIED |
| 18 | Conformal certification (scale model) | §3.11 | "using five-fold cross-fitted Δ-predictions (no in-sample residuals)" | `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:28`; `analysis/QML/scripts/qml_main.py:33` | TRAIN-edge residuals, 10 pair descriptors | σ_e for every edge | VERIFIED |
| 19 | Pair construction | §3.1 | "each anchor is paired with its most similar isomer by Morgan-2 Tanimoto similarity, and duplicate pairs are removed" | `analysis/S1/scripts/s1_qm9.py:69`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:37` | formula groups + fingerprints | edge table `EDGES` (types P1/P2/P3; P1 used); TEST: 1,534 P1 edges | VERIFIED |
| 20 | Certificate decision rule | §3.11 | "certify e if and only if \|d̂_e\| > b_e" | `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/certification.py:27` | d̂_e, b_e, d_ref (only for scoring) | `results/main_results/test_edge_certificates.csv` (cert, wrong, covered per TEST edge and model) | VERIFIED |
| 21 | Statistical analysis | §3.14 | "the p-value comes from a two-sided sign-flip (randomisation) test of symmetry of d_g about zero" | `analysis/QML/scripts/qml_eval.py:61`; `analysis/QML/scripts/qml_eval.py:73`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `analysis/E1/scripts/e1_common.py:28`; `analysis/STAGE2/scripts/s2_analysis.py:81` | per-edge certificate vectors | `results/statistics/main_tests.json`, `exact_signflip.json`; Stage-2 `s2_summary.json` | VERIFIED |
| 22 | Finite-shot simulation | §3.15 | "Finite-shot features were obtained by multinomial sampling of S shots per evolution time from the exact Born distribution" | `analysis/QML/scripts/qgd.py:164`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:36`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_common.py:40` | exact Born distributions (`analysis/STAGE2/cache/exactP_edge.npy` for setups B/C) | setup A/B/C records; details: FINITE_SHOT_TRACEABILITY.md | VERIFIED |
| 22b | Features used in finite-shot setups B and C (corrected wording) | §3.15 | "In setups B and C only model training uses exact features … Every certification-edge molecule receives shot-estimated features of the same realisation … so calibration and deployment both use sampled features" | `analysis/STAGE2/scripts/s2_common.py:87`; `analysis/STAGE2/scripts/s2_run.py:47`; `analysis/STAGE2/scripts/s2_run.py:61`; `analysis/STAGE2/scripts/s2_shots_fs1.py:28`; `analysis/STAGE2/scripts/s2_run.py:116` | shot-feature realisation for every edge molecule | certification of setups B/C | VERIFIED (repaired C-2; interpretation S-1 pending) |
| 23 | Figure generation | Figures | manuscript Figures 1–5 | `QGD_Delta_Reproducibility/scripts/generate_figures.py`; `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py` | package result files | `QGD_Delta_Reproducibility/figures/*.png\|pdf` | VERIFIED |
| 24 | Table generation | Tables | manuscript Tables 1–7, 4b, 5c, 6c, 6d | `QGD_Delta_Reproducibility/scripts/generate_tables.py:35`; `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:47`; `QGD_Delta_Reproducibility/scripts/build_manuscript_package.py` | package result files | `QGD_Delta_Reproducibility/tables/*.md\|csv`, injected verbatim into the manuscript | VERIFIED |

## Details

### 1. Dataset loading — VERIFIED

MANUSCRIPT STATEMENT (§3.1): "inner-joined with the QM9-G4(MP2) data [13] on the QM9 index"
→ FILE / FUNCTION: `analysis/E0/scripts/prep_qm9.py:20`; `analysis/QML/scripts/frozen_b0.py:13`; `QGD_Delta_Reproducibility/src/data_loading.py:19`
→ INPUT: MultiXC-QM9 `molecules_qm9.csv` + QM9-G4(MP2) `data_publication` (downloaded, not committed)
→ OUTPUT: `analysis/E0/data/qm9_molecules.csv` (133,055 rows)

Note: reference and error definitions: `prep_qm9.py` constants `EV, EH = 23.0605, 627.5095` and the 0.9854 ZPE scale

### 2. Formula grouping — VERIFIED

MANUSCRIPT STATEMENT (§3.1): "A formula enters the certification graphs if it has at least five molecules"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:21`; `analysis/S1/scripts/s1_qm9.py:103`; `analysis/S1/scripts/s1_qm9.py:69`
→ INPUT: `qm9_molecules.csv` (`chemformula`)
→ OUTPUT: formula → molecule groups (in memory)

### 2b. Isomer definition — VERIFIED (repaired; formerly CONFLICT C-1)

MANUSCRIPT STATEMENT (§3.1, corrected): "same formula and different RDKit canonical SMILES strings. These strings are written by RDKit with its default settings (isomeric SMILES), which keep the stereochemical marks of the input SMILES, so the comparison is stereo-aware: two molecules whose SMILES differ only in stereochemical marks are treated as different isomers."
FORMER WORDING: "same formula and different RDKit canonical SMILES (stereo-agnostic)"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:79`; `analysis/E0/scripts/prep_qm9.py:54`
→ INPUT: `qm9_molecules.csv` column `can`
→ OUTPUT: isomer candidates of each anchor

Note: The code compares the `can` column, written by `Chem.MolToSmiles(m)` with RDKit defaults (isomeric SMILES). 103,696 of 133,055 `can` strings contain stereo marks (`@`, `/`, `\`), so the comparison is stereo-aware, not stereo-agnostic. Implementation: `prep_qm9.py:54` writes `can=Chem.MolToSmiles(m)` (RDKit defaults, `m` parsed from the input `smiles` column); `s1_qm9.py:79` selects isomer candidates by `S[can[S] != can[a]]` (exact string inequality within the formula group). The corrected manuscript wording states exactly this and nothing broader. Read-only check: in 0 of the 1,534 TEST pairs the two SMILES become identical after the stereo marks are removed. This string check is necessary but not sufficient, because removing marks can change canonical atom order; a definitive check needs RDKit, which is not available in the audit environment. Both members of every TEST pair have the graph's formula: True.

### 3. Train/validation/test split — VERIFIED

MANUSCRIPT STATEMENT (§3.12): "Formulas were assigned to TRAIN, CAL and TEST by a seeded formula-level split (seed 20260928)"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:33`; `analysis/S1/scripts/s1_qm9.py:43`; `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/preprocessing.py:24`
→ INPUT: `qm9_molecules.csv`
→ OUTPUT: `por` (portion per molecule); `results/main_results/main_results.json` → dataset, leakage

Note: TRAIN if sha256(`20260928|S1|<formula>`)[0] mod 8 < 2, CAL if < 5, else TEST. The `split` column inside `qm9_molecules.csv` comes from an earlier stage (`prep_qm9.py`, seed 20260927, cal/test only) and is NOT used by the frozen evaluation.

### 4. Molecular graph construction — VERIFIED

MANUSCRIPT STATEMENT (§3.2): "the RDKit heavy-atom graph is built from its SMILES"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:21`
→ INPUT: `can` SMILES (`compute_features.py` uses `CAN = d.can.values`)
→ OUTPUT: (elements, attached-H counts, bond list with bond orders)

Note: edge weight = RDKit `GetBondTypeAsDouble()` (1, 1.5, 2, 3); explicit H folded into `GetTotalNumHs(includeNeighbors=True)`

### 5. Per-molecule representation — VERIFIED

MANUSCRIPT STATEMENT (§3.2): "Each molecule receives its own representation; no pair-level representation is used"
→ FILE / FUNCTION: `analysis/QML/scripts/compute_features.py:19`; `analysis/QML/scripts/compute_features.py:23`; `analysis/QML/scripts/qgd.py:147`
→ INPUT: one SMILES per molecule
→ OUTPUT: `analysis/QML/data/features_ideal.npz` arrays QGD (64315, 144), MF (64315, 144) (rows aligned with `U` (64315,))

### 6. Qubit assignment — VERIFIED

MANUSCRIPT STATEMENT (§3.5): "One qubit is assigned to each heavy atom (1–9 qubits on QM9; up to 14 for the external set X1)"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:21`; `analysis/QML/scripts/qgd.py:90`
→ INPUT: heavy-atom list
→ OUTPUT: n = number of heavy atoms; per-molecule qubit count stored as `nq` (64315,) in `features_ideal.npz`

Note: X1 range read from `analysis/QML/results/qml_external.json` → qubits_x. Repair note: `qubits_x` is computed over all external molecules X1 ∪ X2 (`qml_external.py:102,107,167`), so its minimum 8 comes from X2 (C8H8); the maximum 14 belongs to X1 (`analysis/S2/data/x1_molecules.csv`: 10–14 heavy atoms). The §3.5 statement "up to 14 for the external set X1" is therefore supported; see C-3 in `TRACEABILITY_CONFLICTS.md`: the §7.2 range, formerly "8–14", now reads "10–14" (second repair).

### 7. Hamiltonian construction — VERIFIED

MANUSCRIPT STATEMENT (§3.6): "δ_u = δ_el(u) + η · nH(u), δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, drive Ω = 1 and interaction strength U = 1"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:13`; `analysis/QML/scripts/qgd.py:33`; `analysis/QML/scripts/qgd.py:57`
→ INPUT: graph from item 4
→ OUTPUT: dense or sparse H (2ⁿ × 2ⁿ)

Note: constants also mirrored in `config/main_config.yaml` → qgd_hamiltonian (descriptive only; not read by code)

### 8. Interaction term — VERIFIED

MANUSCRIPT STATEMENT (§3.6): "U Σ_(u,v)∈E w_uv n_u n_v"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:49`
→ INPUT: edges with bond-order weights
→ OUTPUT: diagonal of H

Note: `dg = dg + U * w * B[:, u] * B[:, v]`

### 9. Quantum dynamics — VERIFIED

MANUSCRIPT STATEMENT (§3.6): "For up to ten qubits the state is evolved exactly by dense diagonalisation of H (complex128); for larger graphs (X1 only) a sparse Krylov matrix exponential is used"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:70`; `analysis/QML/scripts/qgd.py:14`
→ INPUT: H, |0…0⟩
→ OUTPUT: Born distributions at t = 0.5…4.0 (8 × 2ⁿ)

Note: `np.linalg.eigh` for n ≤ 10, `scipy.sparse.linalg.expm_multiply` otherwise; no hardware call exists in the code

### 10. Feature extraction — VERIFIED

MANUSCRIPT STATEMENT (§3.7): "This gives 18 features per time and 144 features per molecule"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:88`; `analysis/QML/scripts/qgd.py:17`; `analysis/QML/scripts/qgd.py:16`
→ INPUT: Born distributions
→ OUTPUT: 144-dimensional vector (cache QGD (64315, 144))

### 11. Δ target construction — VERIFIED

MANUSCRIPT STATEMENT (§3.4): "the Δ-learning target is the bond-corrected error r(x) = b(x) − ĉᵀz(x)"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:164`; `analysis/S1/scripts/s1_qm9.py:26`; `analysis/QML/scripts/qml_main.py:29`
→ INPUT: `b_<level>` columns of `qm9_molecules.csv`; TRAIN mask
→ OUTPUT: per-molecule corrected errors `BC[level]`

Note: z = atom counts (C,H,N,O,F), bond counts by order (single, double, triple, aromatic) and ring count (`BOND` list)

### 12. Regression / model fitting — VERIFIED

MANUSCRIPT STATEMENT (§3.8): "are kernel ridge regressions of r(x) trained on the same seeded subsample of 8,000 TRAIN molecules (seed 20260929)"
→ FILE / FUNCTION: `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/qml_common.py:13`
→ INPUT: feature cache + `BC`
→ OUTPUT: `analysis/QML/data/preds_<model>.npz` (g, 64,315 × 4 levels), `preds_meta.json` (hp, CV tables)

Note: standardisation with training statistics and γ = m / median squared distance over 4,000 random training pairs (`default_rng(0)`) are in `krr.Rep`; one (m, λ) per level column

### 13. Mean-field approximation — VERIFIED

MANUSCRIPT STATEMENT (§3.9): "integrated with a fourth-order Runge–Kutta scheme (dt = 0.005)"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:123`; `analysis/QML/scripts/qgd.py:106`; `analysis/QML/scripts/qgd.py:184`; `analysis/QML/scripts/test_qgd.py:17`
→ INPUT: same graph and parameters
→ OUTPUT: MF features (cache MF (64315, 144)); predictions `preds_B5MF.npz`

Note: the U = 0 identity (manuscript: 'checked by a unit test') is `analysis/QML/scripts/test_qgd.py` (original-stage test); it is not part of the 42-test package suite

### 14. WL baseline — VERIFIED

MANUSCRIPT STATEMENT (§3.10): "Weisfeiler–Lehman subtree features (h = 3) [26] of the same labelled weighted graph"
→ FILE / FUNCTION: `analysis/QML/scripts/compute_features.py:37`; `analysis/QML/scripts/qml_common.py:45`; `analysis/QML/scripts/qml_common.py:48`; `analysis/QML/scripts/qml_main.py:95`
→ INPUT: `can` SMILES → item 4 graph
→ OUTPUT: WL count matrix (64315, 80490) (before the ≥ 5-molecule filter); `preds_B5WL.npz`

### 15. Fingerprint baseline — VERIFIED

MANUSCRIPT STATEMENT (§3.10): "Morgan-2 fingerprints [27] (2,048 bits) with the kernel K = Tᵖ"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:63`; `analysis/S1/scripts/s1_qm9.py:64`; `analysis/QML/scripts/krr.py:7`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qml_main.py:96`
→ INPUT: QM9 `smiles` column (note: not `can`)
→ OUTPUT: MB bit matrix (64315, 2048); `preds_B4.npz`

### 16. Gradient-boosting baseline — VERIFIED

MANUSCRIPT STATEMENT (§3.10): "histogram gradient boosting [28] on 217 RDKit 2-D descriptors and 1,024 Morgan count features"
→ FILE / FUNCTION: `analysis/QML/scripts/compute_features.py:52`; `analysis/QML/scripts/qml_main.py:56`; `QGD_Delta_Reproducibility/src/classical_baselines.py:15`
→ INPUT: `can` SMILES; all TRAIN molecules
→ OUTPUT: B3 matrix (89891, 1241) (217 + 1,024 = 1,241 columns); `preds_B3.npz`

### 17. Calibration — VERIFIED

MANUSCRIPT STATEMENT (§3.11): "the ⌈(n + 1)(1 − α)⌉ = 137th smallest score of the n = 143 CAL graphs (α = 0.05)"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:179`; `analysis/E1/scripts/e1_common.py:17`; `analysis/E1/scripts/e1_common.py:22`; `analysis/S1/scripts/s1_qm9.py:19`
→ INPUT: CAL-graph residuals and σ
→ OUTPUT: q̂ (`qGM`), conformal rank (`main_results.json` → models.*.conformal_rank where recorded)

### 18. Conformal certification (scale model) — VERIFIED

MANUSCRIPT STATEMENT (§3.11): "using five-fold cross-fitted Δ-predictions (no in-sample residuals)"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:28`; `analysis/QML/scripts/qml_main.py:33`
→ INPUT: TRAIN-edge residuals, 10 pair descriptors
→ OUTPUT: σ_e for every edge

Note: θ̂ = least squares of log(s + 0.1) on TRAIN edges (`evaluate`); cross-fitted TRAIN-edge predictions from the `xfit` branch of `run_kernel`

### 19. Pair construction — VERIFIED

MANUSCRIPT STATEMENT (§3.1): "each anchor is paired with its most similar isomer by Morgan-2 Tanimoto similarity, and duplicate pairs are removed"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:69`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:37`
→ INPUT: formula groups + fingerprints
→ OUTPUT: edge table `EDGES` (types P1/P2/P3; P1 used); TEST: 1,534 P1 edges

### 20. Certificate decision rule — VERIFIED

MANUSCRIPT STATEMENT (§3.11): "certify e if and only if |d̂_e| > b_e"
→ FILE / FUNCTION: `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/certification.py:27`
→ INPUT: d̂_e, b_e, d_ref (only for scoring)
→ OUTPUT: `results/main_results/test_edge_certificates.csv` (cert, wrong, covered per TEST edge and model)

### 21. Statistical analysis — VERIFIED

MANUSCRIPT STATEMENT (§3.14): "the p-value comes from a two-sided sign-flip (randomisation) test of symmetry of d_g about zero"
→ FILE / FUNCTION: `analysis/QML/scripts/qml_eval.py:61`; `analysis/QML/scripts/qml_eval.py:73`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `analysis/E1/scripts/e1_common.py:28`; `analysis/STAGE2/scripts/s2_analysis.py:81`
→ INPUT: per-edge certificate vectors
→ OUTPUT: `results/statistics/main_tests.json`, `exact_signflip.json`; Stage-2 `s2_summary.json`

Note: details: STATISTICS_TRACEABILITY.md

### 22. Finite-shot simulation — VERIFIED

MANUSCRIPT STATEMENT (§3.15): "Finite-shot features were obtained by multinomial sampling of S shots per evolution time from the exact Born distribution"
→ FILE / FUNCTION: `analysis/QML/scripts/qgd.py:164`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:36`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_common.py:40`
→ INPUT: exact Born distributions (`analysis/STAGE2/cache/exactP_edge.npy` for setups B/C)
→ OUTPUT: setup A/B/C records; details: FINITE_SHOT_TRACEABILITY.md

### 22b. Features used in finite-shot setups B and C — VERIFIED (repaired; formerly CONFLICT C-2)

MANUSCRIPT STATEMENT (§3.15, corrected): "In setups B and C only model training uses exact features: the kernel model is fitted on exact features of the 8,000 training molecules. Every certification-edge molecule receives shot-estimated features of the same realisation — TRAIN-edge molecules for the cross-fitted scale model, CAL-edge molecules for calibration and TEST-edge molecules for deployment — so calibration and deployment both use sampled features."
FORMER WORDING: "In setups B and C calibration uses exact features while deployment uses sampled ones, so the exchangeability assumption behind the guarantee does not hold."
→ FILE / FUNCTION: `analysis/STAGE2/scripts/s2_common.py:87`; `analysis/STAGE2/scripts/s2_run.py:47`; `analysis/STAGE2/scripts/s2_run.py:61`; `analysis/STAGE2/scripts/s2_shots_fs1.py:28`; `analysis/STAGE2/scripts/s2_run.py:116`
→ INPUT: shot-feature realisation for every edge molecule
→ OUTPUT: certification of setups B/C

Note: In the code, `needed_sets` defines the sampled molecules as TRAIN-edge ∪ CAL-edge ∪ TEST-edge molecules, and `blocks_for` replaces the QGD block of every one of them by its shot features. The CAL-graph scores (calibration) and the cross-fitted TRAIN-edge residuals (σ-model) are therefore computed from shot-feature predictions of the same realisation. Only the KRR training on the 8,000-molecule subsample uses exact features. The Stage-2 protocol §10 says the same ('Every edge molecule (TRAIN-edge cross-fits, CAL edges, TEST edges)'). The manuscript sentence ('calibration uses exact features') does not describe the code. Reported numbers are unaffected. The stated reason why the guarantee does not hold therefore needs rewording; whether CAL/TEST exchangeability holds in setups B and C is a methodological question this audit does not settle.

Repair note: the corrected sentence describes the code (`run_one`/`s2_shots_fs1.py` fit on `rows = POS2[sub]`, exact rows; the cross-fit `pe2` and the predictions `ev2` use the deployment rows `dep[...]`, which carry shot features for TRAIN-edge, CAL-edge and TEST-edge molecules). The former consequence clause on exchangeability was escalated as S-1 in the first repair; in the second repair it was replaced by the code-based statement that exchangeability holds under the same conditions as in the noiseless evaluation (per-molecule shot seeds `s2_common.shot_rng`, used by `s2_run._shot_feat`).

### 23. Figure generation — VERIFIED

MANUSCRIPT STATEMENT (Figures): manuscript Figures 1–5
→ FILE / FUNCTION: `QGD_Delta_Reproducibility/scripts/generate_figures.py`; `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py`
→ INPUT: package result files
→ OUTPUT: `QGD_Delta_Reproducibility/figures/*.png|pdf`

Note: details: FIGURE_TRACEABILITY.md

### 24. Table generation — VERIFIED

MANUSCRIPT STATEMENT (Tables): manuscript Tables 1–7, 4b, 5c, 6c, 6d
→ FILE / FUNCTION: `QGD_Delta_Reproducibility/scripts/generate_tables.py:35`; `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:47`; `QGD_Delta_Reproducibility/scripts/build_manuscript_package.py`
→ INPUT: package result files
→ OUTPUT: `QGD_Delta_Reproducibility/tables/*.md|csv`, injected verbatim into the manuscript

Note: details: TABLE_TRACEABILITY.md

## Configuration files versus code constants

`config/main_config.yaml`, `config/seeds.yaml` and `config/experiment_registry.yaml` are **descriptive mirrors**.
The package code reads only `repo_root` and `paths` from `main_config.yaml` (`src/utilities.py`). The scientific
settings (Hamiltonian constants, grids, seeds, α, CAP, MINISO) are constants in the original scripts listed above.
The audit compared the mirrored values with the code constants:

| Setting | present in main_config.yaml | code constant as described | Result |
|---|---|---|---|
| omega / interaction_U / eta_hydrogen | yes | yes | consistent |
| delta_by_element | yes | yes | consistent |
| times 0.5…4.0 | yes | yes | consistent |
| alpha | yes | yes | consistent |
| Δ-training subsample 8,000 | yes | yes | consistent |
| KRR grid (m, λ, Tanimoto p) | yes | yes | consistent |
| n_cal_graphs 143 / n_test_graphs 181 / n_test_pairs 1534 | yes | result-derived counts (main_results.json): equal | consistent |

Wording note: `main_config.yaml` → models.B3 says "1,241 RDKit descriptors + Morgan counts"; the cached matrix has 1,241 columns = 217 RDKit descriptors + 1,024 Morgan count bits (manuscript §3.10 is correct). The YAML values are copies, so the consistency audit's acceptance of numbers found in the YAML files (`manuscript_consistency_audit.py`, check 2) is weaker evidence than a code constant.
