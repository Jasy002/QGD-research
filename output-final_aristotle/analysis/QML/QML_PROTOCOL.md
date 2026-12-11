# QML stage — pre-registered protocol (written and committed before any QML result on CAL/TEST/external data was computed)

Status: **frozen at commit time**. Any later deviation is logged in §9 with its reason.

## 0. Scope and frozen inputs

* The classical study "Calibrated Certification Graphs for Decision-Relevant Isomer Energy Comparison Relative to a
  G4(MP2) Reference" (stages E0, E1, S1, S2, FINAL, EXTENSION, MANUSCRIPT) is **frozen**. No file under
  `analysis/E0 … analysis/MANUSCRIPT`, `RequestProject/` or the root documents is modified.
* B0 is the frozen Stage-1 pipeline, loaded by executing lines 1–457 of the unmodified `analysis/S1/scripts/s1_qm9.py`
  (`scripts/frozen_b0.py`). `scripts/verify_frozen.py` must reproduce the frozen B0/B1/B2 numbers at all four levels
  before any QML number is computed (done: `results/frozen_verification.json`, `all_match = true`).
* Frozen split: formula-level TRAIN / CAL / TEST (seed 20260928), frozen graph rule P1 (≤10 anchors per formula,
  most-similar isomer by Morgan-2 Tanimoto), α = 0.05.

## 1. Research question of this stage

Does a representation produced by **interacting quantum many-body dynamics driven by the molecular graph** carry
information about the *differential* error of a low-cost electronic-structure method (relative to G4(MP2)) that
(i) makes the frozen graph-level certification layer certify more isomer orderings at the same validity, and
(ii) is **not** reproduced by a classical model that receives exactly the same graph and the same Hamiltonian?

## 2. Selected method Q1 — Quantum Graph-Dynamics Δ-kernel certification (QGD-Δ)

Per molecule x (heavy-atom graph, node labels = element and attached-H count, edge weights = bond order
1 / 1.5 / 2 / 3 from RDKit Kekulé-aromatic perception):

* one qubit per heavy atom (n ≤ 9 on QM9);
* Hamiltonian H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_{(u,v)∈E} w_uv n_u n_v, n_u = (1 − Z_u)/2,
  δ_u = δ_el(u) + η·nH(u) with δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, Ω = 1, U = 1
  (fixed a priori; **not tuned**);
* initial state |0…0⟩; readout in the Z basis at T = 8 times t ∈ {0.5, 1.0, …, 4.0};
* measured feature vector φ_Q(x) ∈ R^144: per time, P_t(N = k) for k = 0..9 (N = Σ n_u), element-resolved mean
  excitation for C/N/O/F, bond-order-resolved mean ⟨n_u n_v⟩ for bond orders 1/1.5/2/3;
* quantum (projected) kernel K_Q(x, x') = exp(−γ ‖φ̃_Q(x) − φ̃_Q(x')‖²), φ̃ standardised with TRAIN statistics;
* predictor: kernel ridge regression g_Q of the frozen bond-corrected per-molecule error r(x) = bc(x) (target
  y = approximate − G4(MP2) atomisation-energy error after the frozen bond-count correction), fitted on TRAIN
  molecules only;
* decision layer: the **frozen B0 code unchanged**, applied to the Δ-corrected errors bc − g_Q (i.e. the corrected
  approximate gap d̂′ = d̂ − (g_Q(i) − g_Q(k))): scale model on TRAIN edges, graph-max split-conformal quantile on CAL
  graphs, certification on TEST graphs. For TRAIN-edge molecules the scale model uses 5-fold formula-grouped
  cross-fitted predictions (no in-sample residuals).

What is quantum: H(x), its time evolution and the Z-basis measurement statistics φ_Q. What is classical: descriptor
standardisation, KRR, the scale model, conformal calibration and certification.

## 3. Comparators (identical data, split, target, preprocessing, tuning budget, decision layer)

| ID | Method |
|---|---|
| B0 | frozen certification graph (no Δ-model, g = 0) |
| B1 | 2B (independent per-molecule bound), reported for each Δ-model |
| B2 | Bonferroni per graph (frozen), reported for each Δ-model |
| B3 | strongest classical ML: histogram gradient boosting on RDKit 2-D descriptors + Morgan-2 counts, **full TRAIN** |
| B4 | strong classical kernel: Tanimoto (Morgan-2, 2048 bits) KRR on the matched training subsample |
| B5-MF | **matched classical control**: identical H(x), times, readout features and kernel, but the dynamics is the classical product-state (mean-field) limit — same graph, same parameters, no quantum correlations |
| B5-WL | matched classical graph kernel: Weisfeiler–Lehman subtree features (h = 3) of the same labelled weighted graph, RBF kernel KRR |
| Q1 | QGD-Δ (above) |

Kernel models (Q1, B4, B5-MF, B5-WL) use the same random training subsample of 8 000 TRAIN molecules (seeded) and the
same 5 × 4 grid (γ-multiplier × ridge λ) selected by 5-fold formula-grouped CV on the subsample (MSE of r). B3 uses its
own fixed default hyper-parameters on the full TRAIN portion (it is given more data on purpose: the strongest
classical baseline is not weakened).

## 4. Endpoints (primary level GFN2-xTB; secondary: PBE/SZ, PBE/DZP, B3LYP/TZP)

Primary endpoint (decision-level): number of certified TEST edges under the graph-max layer (GM), with graph-level
coverage and number of wrong certificates reported alongside.
Secondary: predictive MAE/RMSE of the per-molecule and pairwise differential error on TEST molecules; graph
coverage (Clopper–Pearson); incorrect-certification rate; median bound d / (2B_frozen); expensive evaluations
avoided (= certified edges); Bonferroni and 2B layers with each Δ-model; external X1 (PDS 10–14, G4(MP2)) and X2
(C8H8, W1-F12) under the frozen S2 construction; wall-clock cost; quantum resources.

## 5. Statistical tests

* Paired comparison of certificate counts per TEST graph (Q1 − comparator), graph-level sign-flip permutation test
  (10 000 permutations, two-sided) and graph cluster-bootstrap 95 % CI of the difference; Holm correction over the
  comparators {B0, B3, B4, B5-MF, B5-WL} at the primary level.
* Predictive error: paired graph-cluster bootstrap CI for the MAE difference of the pairwise residual.

## 6. Failure-first tests (all reported, whatever the outcome)

shuffled training labels; random (graph-independent) Hamiltonian features; chemical-family (element-class)
holdout of the Δ-model training data; small-data regime (500, 2 000 training molecules); qubit sensitivity
(truncating the readout to molecules' first m atoms is not meaningful, so qubit sensitivity is studied by
restricting to molecules with n ≤ 7 vs n = 8, 9 and by the X1 set with 10–14 qubits); circuit-depth sensitivity
(T ∈ {2, 4, 8} time points; t_max ∈ {1, 2, 4}); shot noise (S ∈ {100, 1 000, 10 000} shots per time point);
realistic analog noise (readout bit-flip 2 %, shot-to-shot Gaussian 5 % fluctuation of Ω, δ, U).

## 7. Decision rule (applied mechanically)

* **E (rejected)**: Q1 loses validity (graph coverage CP upper bound < 0.90 or wrong certificates > B0's + 3) or
  certifies fewer edges than B0 at the primary level.
* **D (not novel enough)**: the novelty audit finds overlap ≥ 5 with an existing method.
* **A (accepted)**: Q1 significantly (Holm-adjusted p < 0.05) exceeds **every** classical comparator (B0, B3, B4,
  B5-MF, B5-WL) at the primary level, with no validity loss, the advantage over B5-MF survives shots = 1 000 and the
  noise model, and X1 external evidence is not worse than B0.
* **B (conditionally accepted)**: Q1 significantly exceeds B0 and the matched control B5-MF, but not every classical
  comparator, or the external evidence is underpowered/indeterminate.
* **C (novel but not empirically better)**: none of A/B/D/E.

## 8. Leakage controls

formula-disjoint TRAIN/CAL/TEST (frozen); Δ-models fitted on TRAIN molecules only; standardisation and hyper-parameter
selection on TRAIN only; no CAL/TEST/external reference value used before certification; external sets never used for
tuning; X1 formulas are disjoint from QM9 (frozen S2 check); certificate decisions verified invariant to permuting
reference values.

## 9. Deviations log

(none at commit time)

* **D1 (computational, before any model was fitted).** The Weisfeiler–Lehman (h = 3) label vocabulary of the
  8 000-molecule subsample has 80 490 labels; a dense RBF kernel on 80 490 columns for 64 315 molecules was not
  practical. B5-WL keeps labels present in at least 5 subsample molecules (standard document-frequency filtering).
  Decided from the vocabulary size only, before any target or result was seen.

* **D2 (post hoc, exploratory).** After the primary evaluation, every RBF-kernel model (Q1, B5-MF, B5-WL) was found to
  have selected the smallest pre-registered bandwidth multiplier (0.25). To check that the conclusion is not an
  artefact of the grid edge, the three models are re-tuned on the extended grid {1/32, 1/16, 1/8, 1/4, 1/2} (same
  CV folds, same λ grid). Reported as exploratory; the pre-registered decision uses the pre-registered grid.
