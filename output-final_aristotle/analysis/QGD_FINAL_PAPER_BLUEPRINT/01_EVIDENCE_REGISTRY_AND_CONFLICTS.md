# 01 — Evidence registry, source hierarchy and conflict register

This file rebuilds the evidence base for the QGD-Δ paper. It invents no number. Every value below has a project
file behind it. Values that cannot be traced to a file are flagged **UNVERIFIED** and kept out of the paper.

Evidence levels (from the brief):
* **L1**: verified outputs, reruns, independent reimplementation;
* **L2**: Stage 1 validation;
* **L3**: Stage 2 validation;
* **L4**: the submitted abstract (a frozen historical snapshot);
* **L5**: exploratory notes;
* **L6**: general knowledge, used for interpretation only.

Path abbreviations:
* `QML/` = `analysis/QML/`
* `S1A/` = `analysis/STAGE1_AUDIT/`
* `ST2/` = `analysis/STAGE2/`
* `BP/` = this folder

---

## 1. Frozen primary experiment (the abstract's experiment). L1, reproduced in Stage 1

Configuration:
* GFN2-xTB → G4(MP2), atomisation-energy convention, frozen formula-level split (seed 20260928);
* TEST: 181 formula graphs, 1,534 edges, 2,749 distinct molecules; CAL: 143 graphs;
* frozen 8,000-molecule TRAIN subsample (seed 20260929), frozen 5 × 4 grid, MSE-based 5-fold formula-grouped CV;
* graph-max split-conformal layer, α = 0.05, rank 137 of 143.

Sources:
* recorded: `QML/results/qml_results.json`;
* reruns: `S1A/results/rerun1/`, `rerun2/` (two clean-clone reruns gave identical results; `S1A/results/a7_rerun_compare_run{1,2}.json`);
* independent decision layer: `S1A/results/a2_independent_certification.json` and `a2_cert_*.npz`.

| Model | Certified | Wrong | Graph coverage [95 % CP] | Median bound (kcal/mol) | Test molecules still needing G4(MP2) (of 2,749) | Pair-residual MAE (kcal/mol) |
|---|---|---|---|---|---|---|
| B0, frozen certification graph (no Δ-model) | 287 | 2 | 0.934 [0.887, 0.965] | 10.56 | 2,256 | 3.39 |
| Q1, QGD-Δ | 352 | 0 | 0.961 [0.922, 0.984] | 11.49 | 2,155 | 2.72 |
| B5-MF, mean-field approximation of the same Hamiltonian | 358 | 0 | 0.928 [0.880, 0.961] | 10.47 | 2,145 | 2.79 |
| B5-WL, Weisfeiler–Lehman kernel | 523 | 0 | 0.961 [0.922, 0.984] | 8.45 | 1,882 | 1.96 |
| B4, Tanimoto/Morgan fingerprint kernel | 505 | 1 | **0.906 [0.854, 0.944]** (below target) | 8.68 | 1,912 | 2.56 |
| B3, gradient boosting (full TRAIN, 34,610 molecules) | 615 | 0 | 0.956 [0.915, 0.981] | 6.63 | 1,719 | 1.44 |

Paired graph-level tests, Q1 minus comparator. Source: `QML_REPORT.md` §14.2, recomputed in `S1A/results/a3_statistics.json`.

| Comparator | Δ certificates | 95 % graph-cluster bootstrap CI | Holm p (as recorded, 10⁴ permutations) | Graphs better / worse |
|---|---|---|---|---|
| B0 | +65 | [39, 92] (10⁴ resamples); [39, 91] (10⁵) | 0.0005 (resolution floor) | 67 / 23 |
| B5-MF | −6 | [−26, 14] | 0.62 | 28 / 33 |
| B5-WL | −171 | [−201, −141] | 0.0005 (floor) | 10 / 108 |
| B4 | −153 | [−181, −124] | 0.0005 (floor) | 12 / 106 |
| B3 | −263 | [−298, −229] | 0.0005 (floor) | 4 / 133 |

Exact p-values were computed in this blueprint. This is a read-only recomputation from the committed certificate
vectors: `BP/scripts/exact_signflip_check.py` → `BP/results/exact_signflip_check.json`. It enumerates the sign-flip null
distribution exactly over all 181 graphs.

| Comparator | Exact raw p | Exact Holm-adjusted p (five comparators) |
|---|---|---|
| B0 | 2.20 × 10⁻⁶ | **4.39 × 10⁻⁶** |
| B5-MF | 0.622 | 0.622 |
| B5-WL | 3.1 × 10⁻²⁴ | 1.3 × 10⁻²³ |
| B4 | 6.9 × 10⁻²¹ | 2.1 × 10⁻²⁰ |
| B3 | 6.1 × 10⁻³⁶ | 3.0 × 10⁻³⁵ |

Other verified quantities on the frozen draw:

| Quantity | Value | Source | Level |
|---|---|---|---|
| Q1 vs MF prediction correlation, molecule level (2,749 TEST-edge molecules) | Pearson 0.8546; Spearman 0.841 | `a3_statistics.json` | L1/L2 |
| Same correlation, pair level | 0.726 | same | L2 |
| Centred kernel–target alignment | Q1 0.041; MF 0.043; WL 0.044; Tanimoto 0.089 | `QML/results/qml_kernel_audit.json` | L1 |
| Geometric difference g(K_MF ‖ K_Q) | 57.6 (reg 10⁻³), 8.0 (reg 10⁻¹) | same | L1 |
| Shuffled-label control | 200 / 3 wrong / 0.945 | `qml_results.json` | L1 |
| Random 144-d feature control | 208 / 2 wrong / 0.945 | same | L1 |
| B3LYP/TZP level: B0 vs Q1 | 830 vs 806, Δ −24, Holm p 0.036 (**reversal**) | `QML_REPORT.md` §14.3 | L1 |
| PBE/SZ; PBE/DZP: Q1 − B0 | +25 (p 0.010); +52 (p 0.0005) | same | L1 |
| External X1 (40 graphs, 79 edges, 8–14 heavy atoms) | B0 4 / Q1 3 / MF 17 (2 wrong, coverage 0.75) / WL 8 / B4 7 / B3 11 | `qml_external.json` | L1 (underpowered) |
| External X2 (C8H8, 946 pairs, W1-F12) | B0 180/2, Q1 211/1, MF 403/8, WL 552/1, B4 535/1, B3 531/0 | same | L1 (single graph) |
| Qubits | 1–9 on QM9 (82 % of molecules have 9); 8–14 on X1 | `S1A` report §5 | L1 |
| Trotter estimate (no circuit was built) | mean 749–754 / max 1,040 two-qubit gates; depth mean 518–521 / max 680 | `S1A` report §5; `QML_REPORT.md` §11 | L1 (estimate) |

## 2. Stage 1 validation (L2)

| Finding | Value | Source |
|---|---|---|
| Deterministic reproduction | 92/92 model × level entries and 20/20 paired tests identical in two clean-clone reruns | `S1A` report §19 |
| Independent decision layer | identical certificate sets | `a2_independent_certification.json` |
| Dataset recount | 181 graphs / 1,534 pairs / 2,749 molecules | `a1_dataset_recount.json` |
| Target rebuilt from the public raw files | max \|Δb\| 6.1 × 10⁻⁵ kcal/mol (float32 storage) | `a0_data_provenance.json` |
| Leakage | none found (formula-, molecule-, pair- and graph-level) | `S1A` report §9 |
| Representation | per molecule (144-d); pairs enter only through differences g(i) − g(k) | `S1A` report §4, §7 |
| Quantum component | exact classical state-vector simulation; fixed, untrained feature map; classical RBF-KRR; no hardware; no Qiskit | `S1A` report §5 |
| Training-subsample redraws (frozen grid, MSE-CV) | Q1: 352/0, 335/0, 272/5, 233/2, 136/1, 257/0, 252/1. Mean 262.4 ± 71.1; above B0 in 2 of 7 | `a5_failure_first.json`, `a5b_*.json`, `a5c_subsample_summary.json` |
| Same redraws, MF | 358, 319, 316, 328, 376, 366, 200 (mean 323 ± 59; above B0 in 6 of 7) | same |
| 200 CAL/TEST re-splits, frozen models | Q1 380 ± 37; B0 255 ± 53; MF 338 ± 37; WL 537 ± 43; B4 483 ± 29; B3 614 ± 35. Q1 − B0 mean +125 (SD 59; positive in 98.5 %); Q1 − MF mean +41.7 (SD 35.4; positive in 89.5 %) | `a3b_resplit.json` |
| Calibration bootstrap | Q1 − B0 mean +93, 95 % range [−25, 244]; Q1 − MF mean −2, range [−118, 115] | `a3_statistics.json` |
| 11-descriptor composition/bond-count RBF (C11/COMP) | 353 / 2 / 0.934 | `a5_failure_first.json` |
| Interaction off (U = 0) | 418 / 1 / 0.928; +66 vs Q1 (CI [43, 90]) | same |
| Feature blocks (Q1 / MF) | P(N = k) only 76 / 230; element block only 349 / 302; bond block only 307 / 299 | same |
| Seeded finite-shot repeats, 1,000 shots, train and deploy on shot features | 242.9 ± 26.0 (range 196–281; 95 % t-interval [224.3, 261.5]); 10/10 below B0; 6 wrong in total | `a4_finite_shot_repeats.json` |
| Unseeded reruns of the recorded finite-shot code | 1,000 shots: 265/0 and 277/0. 100 shots: 148, 233. 10,000 shots: 311, 332. Analog noise: 203, 262 | `rerun1/`, `rerun2/` |

## 3. Stage 2 validation (L3)

The Stage 2 design used 20 pre-specified training draws (seeds `default_rng([20261001, 1, j])`), the frozen CAL/TEST split
and an extended common grid (m ∈ 2⁻⁶…2¹, λ ∈ 10⁻⁵…1). Sources: `ST2/STAGE2_RESULTS.md`, `ST2/results/s2_summary.json`,
`ST2/results/s2_tables.md`.

| Quantity | Value |
|---|---|
| Q (QGD-Δ), MSE-CV arm (frozen criterion; **primary**) | 257.5 ± 40.3 (median 253.5; range 173–315); above B0 in 5/20; coverage 0.959; wrong rate 0.56 % |
| Q, PD-CV arm (decision-aligned; **secondary**) | 382.9 ± 25.8 (range 329–423); above B0 in 20/20; coverage 0.946; wrong rate 0.33 % |
| PD − MSE for Q | +125.4 [103.9, 146.9]; SD ratio 0.64 [0.42, 0.99] |
| P5, Q − MF | MSE −17.8 [−50.4, 15.0] (inconclusive); PD +5.0 [−22.7, 33.2] (inconclusive). Equivalence margin ±15 not met |
| P6, Q − U0 | MSE −180.2; PD −46.2 (both negative). U0 fails the coverage gate (0.904 / 0.905) |
| P3, C11⊕Q − C11⊕U0 (both pass the gate) | MSE −120.3; PD −53.9 (negative) |
| P4, Q − C11 | MSE −67.1 (negative); PD +54.8 (supported) |
| P1, C11⊕Q − C11 | MSE +20.4 [−18.6, 53.5] (inconclusive); PD +75.3 (supported) |
| ND24 (no dynamics) | MSE 494.6, PD 480.4; **fails the coverage gate** (0.882 / 0.907) |
| MF, PD arm | 377.9; coverage 0.922, **fails the gate** |
| Instability diagnostics | within-draw calibration-bootstrap SD 53.4 ≥ across-draw SD 40.3; ρ(cert, q̂) = −0.93; λ-profile range 359 certificates |
| FS1: recorded model trained on exact features, deployed on shots | 1,000 shots: 19.1 ± 7.8 (3–34; 20 realisations; wrong rate 15.2 %). 10,000 shots: 39.9 ± 15.4 (10 realisations; 6.0 %). Engineering check at 100,000 shots: 131 / 1 |
| FS2: each draw's model, 1 realisation at 1,000 shots | Q MSE 11.6 ± 5.0; Q PD 19.6 ± 9.7 |
| Low data (n = 800 / 2,000 / 4,000) | Q − MF never supported (MSE −59.2 / −21.6 / −59.8; PD +4.5 / +4.2 / −4.8) |
| Strata (CH, CHN, CHO, CHNO, F) | Q − MF negative in point estimate in all five |
| Mechanical status (pre-specified mapping) | **E: evidence insufficient**, leaning towards "no quantum-specific contribution" but not formally equivalent |

## 4. Conflict register

Each conflict is listed as follows, as the brief requires: CONFLICT → SOURCE → VALUE → STATUS → RESOLUTION → USABLE IN PAPER?

| # | Conflict | Sources and values | Status | Resolution | Usable in the paper? |
|---|---|---|---|---|---|
| K1 | Title wording | Brief and Stage 1 report: "…Certified Isomer Energy **Ordering**…". `QML/ICSTS2026_QML_ABSTRACT.md` (closest draft): "…Certified Isomer Energy **Ranking**…". Stage 1 inventory: the submitted abstract does **not exist as a file** in the project | UNRESOLVED (the submission record is outside the project) | Use the title as recorded in the conference submission system. The brief's "Ordering" is the working assumption | Yes, after checking against the submission record |
| K2 | Representation level | Submitted abstract (per Stage 1): "molecular-pair representations". Code: per-molecule 144-d features | INCORRECT as worded (Stage 1) | Paper: "per-molecule representation; pairwise decisions use differences of molecular predictions" | Corrected wording only |
| K3 | Control description | Submitted abstract: mean-field model "using the same dynamics". Code: product-state (mean-field) **approximation** of the same Hamiltonian | INCORRECT as worded | Paper: "mean-field (product-state) approximation of the same Hamiltonian dynamics" | Corrected wording only |
| K4 | p-value for Q1 vs B0 | Abstract: Holm p = 0.0005 (10⁴-permutation floor). Stage 1: Monte-Carlo 10⁶, raw p ≤ 1.0 × 10⁻⁶ (floor), Holm ≤ 5.0 × 10⁻⁶. Brief: "≈ 4.4e-6, later exact permutation analysis" — **no file in the project recorded it before this blueprint** | Recomputed here: exact raw 2.20 × 10⁻⁶, exact Holm **4.39 × 10⁻⁶** (`BP/results/exact_signflip_check.json`). This matches the brief's 4.4e-6 | Keep the abstract's 0.0005 as the historical value. The paper reports "p < 0.001 (exact sign-flip enumeration, Holm-adjusted: 4.4 × 10⁻⁶)", with a footnote explaining that 0.0005 was the resolution floor of 10⁴ permutations | Yes, with a provenance footnote. Conditional on the single frozen draw |
| K5 | Finite-shot value | Abstract: 246 (recorded; single, unseeded draw). Unseeded reruns: 265, 277. Stage 1 seeded: 242.9 ± 26.0 (same protocol). Stage 2 FS1: 19.1 ± 7.8, FS2: 11.6–19.6 (**different protocol**: trained on exact features, deployed on shots) | 246 is not exactly reproducible (salted `hash()`); 242.9 ± 26.0 is VERIFIED; FS1/FS2 are VERIFIED, for a different question | Paper: report 242.9 ± 26.0 as the corrected version of the abstract's experiment (246 lies inside its range), and FS1/FS2 as a separate deployment scenario. **Never pool them** | Yes, as two clearly labelled protocols |
| K6 | "24-number no-dynamics = 392" | Brief (Stage 2 input) only. The only 392 in the files is an unrelated secondary field of the extended-grid WL model (`cert_beyond_2B_frozen`) | UNVERIFIED (`ST2/STAGE1_SOURCE_RECONCILIATION.md`) | **Remove.** Use C11 = 353 and U0 = 418 (Stage 1), and ND24 (Stage 2, independently defined) | No |
| K7 | Training-draw list | Brief: 352, 291, 277, 232, 347, 253. Repository: 352, 335, 272, 233, 136, 257, 252 | Six-draw list UNRESOLVED (only 352 traces to a draw; 277 and 347 are other quantities; 291, 232 and 253 are untraceable). Seven-draw list VERIFIED | Use the seven verified Stage 1 draws (supplementary) and the 20 Stage 2 draws (main robustness) | Verified list only |
| K8 | GFN2-xTB independent check | Brief: "median pair-gap difference ≈ 0.002 kcal/mol (Stage 1)". Files: the classical S2 stage (`analysis/S2/S2_PROTOCOL.md`, `S2_REPORT.md`), tblite on the QM9 geometries vs MultiXC: median \|difference of **within-formula demeaned** per-molecule values\| = 0.0016 kcal/mol, RMS 0.021, over 34,593 TRAIN-formula molecules. Stage 1 separately rebuilt the target from the public MultiXC file (max 6.1 × 10⁻⁵) | Value traceable (0.0016 ≈ 0.002), but the **source** (the classical S2 stage, not Stage 1) and the **quantity** (demeaned per-molecule values, not pair gaps) differ from the brief | Paper: "an independent GFN2-xTB recomputation (tblite) reproduced the MultiXC values within formula (median absolute deviation of demeaned values 0.0016 kcal/mol; 34,593 molecules)" | Yes, with corrected wording and source |
| K9 | "Pre-registered" | `QML_PROTOCOL.md` and `ST2/STAGE2_ENHANCEMENT_PROTOCOL.md` say they were committed before the results. Stage 1 found a single squashed commit. The current repository has one commit ("Initial commit"), and the Stage 2 commit cited in the reconciliation (a3cd077) is not in this history | UNVERIFIABLE from the project | Paper: "the analysis protocol was specified in writing before the experiments were run; the timestamps are not independently verifiable". Do not use the bare term "pre-registered" without this qualifier | Qualified wording only |
| K10 | Fingerprint baseline validity | Abstract: 505 with no caveat. Evidence: 1 wrong; coverage 0.906, CP upper limit 0.944 < 0.95 on this realisation; mean coverage over re-splits 0.952 | VERIFIED caveat | Report it in the main table | Yes |
| K11 | Gradient-boosting data budget | Abstract: 615 with no caveat. B3 trained on all 34,610 TRAIN molecules with 1,241 descriptors (by design) | VERIFIED caveat | Disclose. Note that B4 and B5-WL beat Q1 by 153–171 at the same 8,000-molecule budget | Yes |
| K12 | Interaction-off "better" | Stage 1: U0 418 at coverage 0.928 (single draw). Stage 2: U0 437.8 / 429.1 at coverage 0.904 / 0.905 (fails the gate) | Both VERIFIED; coverage qualifier needed | Present U0 as a diagnostic. The gate-passing C11⊕U0 > C11⊕Q comparison carries the "interaction does not help" conclusion | Yes, with the coverage qualifier |
| K13 | Attribution sentence | Submitted abstract: "…showing that the improvement … was not attributable to the quantum component". Draft: "no gain attributable … was detected". Stage 1: OVERSTATED (absence of evidence). Stage 2: inconclusive, not equivalent | Abstract sentence OVERSTATED | Paper: "no quantum-attributable gain was detected; equivalence with the mean-field control was not established". This keeps the abstract's meaning (no quantum advantage) without the "showing" | Qualified wording |
| K14 | Generality of "QGD-Δ improves on B0" | Abstract: unqualified. Evidence: frozen draw only. MSE-arm draws: 5/20 above B0. Reversed at B3LYP/TZP | Qualifier needed | Paper: "in the frozen evaluation"; give the multi-draw result next to it | Yes, qualified |
| K15 | "Pairs" | Abstract: "1,534 isomer pairs". Evidence: similarity-selected anchor edges (P1 rule), 0.0035 % of all within-formula pairs | Qualifier needed | Paper: "1,534 similarity-selected isomer pairs (edges)" | Yes |
| K16 | Reference energy | The reference is G4(MP2) 0 K AE with the scaled ZPE added back, i.e. an **electronic** G4(MP2) atomisation energy | VERIFIED | Paper: orderings are electronic-energy orderings relative to G4(MP2) | Yes |
| K17 | CI upper limit | [39, 92] (10⁴ bootstrap) vs [39, 91] (10⁵) | Monte-Carlo noise | Report [39, 92] as in the abstract; note [39, 91] at 10⁵ | Yes |
| K18 | The abstract's "pre-registered decision rule", applied | `QML_REPORT.md` §17: mechanical status **C** ("novel but not empirically better"). Stage 2 status **E** | Both VERIFIED (and kernel-checked as rule applications in the Lean files) | Report both as protocol outcomes, with the K9 qualifier. Note that "novel" in status C rested on an audit later superseded (`ST2/STAGE2_LITERATURE_AUDIT.md`, S1/S2 overlap 4–5) | Yes, with qualification |

**Default rule applied.** Unresolved values (K6 and the six-draw list in K7) are removed from the paper.
