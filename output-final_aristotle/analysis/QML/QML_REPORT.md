# QML stage report — can quantum machine learning be the primary contribution?

All numbers in this document come from files in `analysis/QML/results/` produced by the scripts in
`analysis/QML/scripts/`. The frozen classical package was not modified (checked with `git status`; see §1).
Sections 1–13 were written **before** the QML results existed; sections 14–17 report the executed experiment.

---

## 1. FROZEN PACKAGE VERIFICATION

* `analysis/E0/data/qm9_molecules.csv` SHA-256 = `3b0729…4fba`, identical to the hash recorded in the frozen
  `analysis/S1/results/s1_qm9_final.json`.
* The frozen B0 code is not re-implemented: `scripts/frozen_b0.py` executes lines 1–457 of the unmodified
  `analysis/S1/scripts/s1_qm9.py` (SHA-256 `04cd9ca2…972f`) and stops before the frozen main loop.
* `scripts/verify_frozen.py` → `results/frozen_verification.json`: at all four levels (GFN2-xTB, PBE/SZ, PBE/DZP,
  B3LYP/TZP) the re-run reproduces the frozen q_GM, graph coverage, certificate counts, wrong-certificate counts and
  new-certificate counts of B0 (GM), B1 (2B, "M0") and B2 (Bonferroni, "BF") to ≤ 1e-8 (the frozen JSON stores 10
  decimals). `all_match = true`. All frozen leakage checks pass.
* `scripts/qml_external.py` re-derives the frozen Stage-2 external B0 numbers (X1A: 4 certificates, 0 wrong, graph
  coverage 0.95; X2ALL: 180 certificates, 2 wrong) before any Δ-model is evaluated externally (assertion in the script).
* No file outside `analysis/QML/` was changed. (One tracked `__pycache__` file of the frozen E1 scripts was
  rewritten by Python during the first verification run; it was restored with `git checkout`, and all later runs set
  `PYTHONDONTWRITEBYTECODE=1`.)

**What the five "core" files actually contain.** `ARISTOTLE_SUMMARY.md`, `Q1_AUDIT.md`, `STAGE2.md`,
`STAGE3.md`, `STAGE4.md` were read in full for their decision-relevant content. **None of them contains a QML
methodology.** They document the *quantum-resource-allocation* line of work (DRQR: decision-relevant quantum
refinement), its audit, and its conversion into the classical certification-graph study:

| File | Problem actually addressed | Quantum role concluded there |
|---|---|---|
| `Q1_AUDIT.md` | DRQR: certified top-k screening with an adaptive fidelity ladder of quantum estimators | "Could the adaptive mechanism be classical? Yes, entirely" (§3.9); QAOA/QUBO/CVaR/QMA/Grover removed |
| `STAGE2.md` | all-levels-biased multi-fidelity top-k certification theory | "If the quantum estimator were replaced by a classical noisy estimator, would DRQR be mathematically identical? Yes, exactly" (§10) |
| `STAGE3.md` | frozen DRQR spec + arXiv novelty audit | "Quantum-necessity audit … which DRQR theorems change? None" (B.10); framing D (general framework, quantum as motivating application) |
| `STAGE4.md` | problem re-selection → certification graphs with partially shared (differential) error | "Quantum-specific novelty: low (1/5)" (AA) |
| `ARISTOTLE_SUMMARY.md` | the frozen classical study E0 → MANUSCRIPT | "any quantum role" listed as **not established**; "quantum advantage" on the forbidden-claims list |

So the answers to the brief's evidence-chain questions 2–4, *as far as these five files go*, are: no QML methodology
was considered, none was rejected, and no QML candidate has evidence. Every quantum component that did appear
(quantum estimators as expensive fidelity levels, QAOA/QUBO etc.) was shown to be removable. The QML work below is
therefore new in this stage; it is not a continuation of a QML thread in those files.

---

## 2. LITERATURE NOVELTY VERDICT

Full audit: `QML_LITERATURE_AUDIT.md` (1 352 unique records, arXiv + Crossref; titles screened, ~35 abstracts read,
no full text; Scholar/Scopus/WoS not accessible).

* Quantum-kernel regression of molecular energies/properties exists (PES quantum GP, BDE with QSVR/QNN, QSAR QMKL).
* Quantum graph kernels exist (Gaussian-boson-sampling kernel; quantum evolution kernel; neutral-atom graph feature
  maps), used for classification of generic graph benchmarks.
* QML with conformal guarantees exists (quantum conformal prediction; adaptive conformal for drifting hardware).
* Tuned vector-encoded fidelity kernels behave like RBF kernels, and the ZZ feature map has a closed-form classical
  Gaussian surrogate (arXiv 2503.05602, 2608.29422; random-Fourier-feature dequantisation 2505.15902).
  Large benchmarks find tuned classical models usually win (arXiv 2403.07059, 2409.04406, 2604.18837).
* **Not found:** QML Δ-learning of low-level→high-level electronic-structure error; QML for differential
  (isomer-pair) error or isomer ordering; QML combined with graph-level simultaneous conformal certification; a quantum
  graph-dynamics kernel used for molecular regression.

Verdict: **no retrieved method reaches overlap ≥ 5**. The open space is a *combination/application* gap, not a new
QML mechanism. "First" cannot be claimed (search limits).

---

## 3. TOP 3 QML CANDIDATES

Common setting: per-molecule error of a low-cost level after the frozen bond-count correction,
r(x) = E_low(x) − E_G4(MP2)(x) − c·n_bonds(x) (kcal/mol). A pair (i, k) of isomers is certified when
|d̂_ik| > bound_ik. A learned correction g changes d̂_ik to d̂_ik − (g(i) − g(k)) and the residual to
(r_i − g_i) − (r_k − g_k). The frozen graph-max conformal layer then gives valid bounds for **any** g fitted on TRAIN
formulas (exchangeability of formula graphs). A better g can only change *efficiency* (bound width and number of
certificates), never validity. This is decisive for all three candidates: QML cannot improve validity, only efficiency.

### C-A. Vector-encoded quantum-kernel differential Δ-learning (QK-ΔΔ)
1. *Gap:* no QK Δ-learning of isomer differential errors found.
2. *Closest work:* QK regression of molecular energetics (arXiv 2510.06563, 2202.10601); classical surrogates of the
   ZZ map (2608.29422).
3. *Formulation:* x ∈ R⁸ (PCA of descriptors), U_φ(x) = ZZ-feature-map circuit, K_Q = |⟨0|U_φ(x′)†U_φ(x)|0⟩|²,
   f_Q = KRR, antisymmetric pairwise use f(i) − f(k).
4. *Why QML:* none specific; the target is not quantum-structured.
5. *Data:* TRAIN molecules (≈35 k).
6. *Architecture:* 8 qubits, ZZ map, fidelity kernel (O(N²) circuit evaluations).
7. *Classical equivalent:* RBF/Mahalanobis Gaussian kernel (known analytic surrogate).
8. *Expected failure:* RBF reproduces it; the 8-feature bottleneck discards the isomer-distinguishing graph
   information (atom counts are constant inside a formula graph).
9. *Feasibility:* easy.
10. *Strength:* weak (kernel swap).

### C-B. Quantum graph-dynamics Δ-kernel for certified isomer ordering (QGD-Δ) — **selected**
1. *Gap:* quantum many-body graph dynamics has been used for graph *classification*; not for learning differential
   electronic-structure errors, and not evaluated at the decision level against the classical limit of the same
   dynamics.
2. *Closest work:* quantum evolution kernel (arXiv 2107.03247), neutral-atom graph feature maps (2211.16337),
   quantum reservoirs for molecular properties (2609.11071).
3. *Formulation:* §7.
4. *Why QML:* the representation is the measured output of an interacting quantum dynamics whose Hamiltonian *is*
   the molecular graph, so it is a function of the whole bonding topology rather than of a hand-selected feature
   vector. Whether its quantum correlations carry information beyond the classical limit is testable exactly: the
   mean-field limit of the same Hamiltonian is a same-information classical control.
5. *Data:* the frozen QM9 portions; external X1/X2 from the frozen Stage 2.
6. *Architecture:* one qubit per heavy atom (≤ 9 on QM9, ≤ 14 on X1), analog Ising-type evolution, Z-basis
   readout at 8 times; projected (measurement-based) kernel: **one** quantum run set per molecule (O(N) not O(N²)).
7. *Classical equivalents:* mean-field dynamics of the same H (B5-MF), Weisfeiler–Lehman kernel of the same graph
   (B5-WL), Tanimoto/Morgan kernel (B4), gradient boosting on rich descriptors (B3).
8. *Expected failure:* classical graph kernels or fingerprints match or beat it; the quantum correlations add
   nothing over mean field; exact simulation stops at ~20–30 qubits, so large molecules (PAF64) cannot be tested.
9. *Feasibility:* exact statevector simulation for n ≤ 14 in < 1 s per molecule.
10. *Strength:* medium, conditional on beating B5-MF **and** the strong classical models.

### C-C. Quantum uncertainty-aware scale model / quantum active escalation (QGP-σ)
1. *Gap:* QGP posterior variance as the normaliser of graph-level conformal scores — not found.
2. *Closest work:* quantum conformal prediction (2304.03398); QK-GP with shot-aware acquisition (2606.28833).
3. *Formulation:* σ_Q(pair) = √(Var_QGP[g(i) − g(k)]), score = |residual|/σ_Q, graph-max conformal.
4. *Why QML:* not specific.
5. *Data:* as C-B.
6. *Architecture:* fidelity-kernel GP.
7. *Classical equivalent:* classical GP variance; the frozen 10-feature log-linear scale model.
8. *Expected failure:* no gain — the frozen EXTENSION stage already found that alternative risk scores gave no
   benefit and that edge errors within a graph are nearly uncorrelated (≈ 0.06).
9. *Feasibility:* easy.
10. *Strength:* weak.

---

## 4. WHY THE OTHER TWO ARE REJECTED

* **C-A rejected** (before implementation): it is a quantum-kernel swap on a vector of classical features; the
  literature already gives a closed-form classical surrogate for the ZZ-map kernel and shows tuned fidelity kernels
  collapse to RBF (L14); the 8-feature bottleneck removes the information that distinguishes isomers; the QML part is
  decorative by construction. Criteria violated: "merely a quantum kernel swap", "classical kernel reproduces it
  trivially", "QML decorative".
* **C-C rejected** (before implementation): it changes only the normaliser of the conformal score, which the frozen
  EXTENSION stage showed does not change efficiency; conformal validity is model-agnostic, so QML contributes nothing
  to the guarantee; "QML + conformal" is already published (L9–L11). Active escalation is not a learning problem here
  because the certifier already decides per edge whether the reference is needed. Criteria violated: "decorative",
  "evaluation cannot establish meaningful improvement", "buzzword combination".

---

## 5. SELECTED QML METHOD

**QGD-Δ: Quantum Graph-Dynamics Δ-kernel certification.** Selected on the a-priori criteria A–H of the brief, not
on a pilot result (no pilot was run): (A) the gap it occupies is the least crowded of the three (overlap ≤ 2 with any
retrieved paper, versus 3 for C-A); (B) the quantum dynamics *is* the representation, and its contribution can be
isolated by an exact same-information classical limit; (C) the target is the decision-relevant quantity of the frozen
study (differential error behind isomer-ordering certificates); (D) exactly simulable for every QM9 and X1/X2
molecule; (E) strong and matched classical controls exist; (F) analog Ising-type evolution with Z readout is
NISQ-style (neutral-atom-like), and resources are countable; (G) a positive result against B5-MF *and* B3/B4 would be
publishable, and a negative one is informative; (H) the endpoint is the certificate count of the frozen decision layer.

---

## 6. EXACT NOVELTY GAP

Among the records retrieved (§2), none (i) uses interacting quantum dynamics driven by the molecular graph as the
representation for learning the *differential* error of a low-cost electronic-structure method relative to a
high-level reference, (ii) evaluates it by the number of *valid, graph-level-simultaneous* isomer-ordering
certificates, and (iii) attributes any gain by comparison with the mean-field (classical) limit of the same
dynamics and with same-graph classical kernels. The gap is a combination/application gap; each ingredient exists.

---

## 7. MATHEMATICAL FORMULATION

**Input.** Molecule x ↦ heavy-atom graph G(x) = (V, E), node labels (element e_u, attached-H count h_u), edge
weights w_uv ∈ {1, 1.5, 2, 3} (bond order, aromatic = 1.5).

**Quantum encoding (analog).** n = |V| qubits, n_u = (1 − Z_u)/2,

  H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_{(u,v)∈E} w_uv n_u n_v,  δ_u = δ_{e_u} + η h_u,

with (δ_C, δ_N, δ_O, δ_F) = (0, 0.5, 1.0, 1.5), η = 0.25, Ω = U = 1 (fixed, not tuned).
U_φ(x, t) = exp(−i H(x) t), |ψ_x(t)⟩ = U_φ(x, t)|0⟩^{⊗n}, t ∈ 𝒯 = {0.5, 1.0, …, 4.0}.

**Quantum representation.** Born probabilities p_{x,t}(b) = |⟨b|ψ_x(t)⟩|² over bitstrings b, reduced to
φ_Q(x) = ⊕_{t∈𝒯} [ P_t(N = k)_{k=0..9}, ⟨n⟩_{t,C}, ⟨n⟩_{t,N}, ⟨n⟩_{t,O}, ⟨n⟩_{t,F}, ⟨n_u n_v⟩_{t,w=1}, …_{w=1.5}, …_{w=2}, …_{w=3} ] ∈ R¹⁴⁴,
where N = Σ_u n_u. With S shots these are empirical frequencies.

**Quantum (projected) kernel.** K_Q(x, x′) = exp(−γ ‖φ̃_Q(x) − φ̃_Q(x′)‖²), φ̃ = TRAIN-standardised φ_Q,
γ = m / median‖φ̃_Q(x) − φ̃_Q(x′)‖² (TRAIN pairs).

**Predictor.** f_Q = argmin_{f∈ℋ_{K_Q}} Σ_{x∈S} (r(x) − f(x))² + λ‖f‖², S = 8 000 TRAIN molecules;
(m, λ) ∈ {0.25, 0.5, 1, 2, 4} × {10⁻³, 10⁻², 10⁻¹, 1} chosen by 5-fold formula-grouped CV on S.

**Target.** y = r(x) (frozen bond-corrected error); the decision-relevant quantity is the differential residual
e_ik = (r_i − f_Q(x_i)) − (r_k − f_Q(x_k)).

**Decision layer (frozen, unchanged).** Scale σ_ik = exp(θᵀψ_ik) with the frozen 10 pair features, θ fitted on TRAIN
edges (cross-fitted residuals); score R_g = max_{(i,k)∈g} |e_ik|/σ_ik per formula graph g; q̂ = ⌈(n_cal+1)(1−α)⌉-th
smallest R_g over CAL graphs; certify (i, k) in a TEST graph iff |d̂_ik − f_Q(x_i) + f_Q(x_k)| > q̂ σ_ik.
Guarantee (frozen, machine-checked for the abstract statement): if CAL and TEST formula graphs are exchangeable
and f_Q, θ depend only on TRAIN, P(some certificate in a new graph is wrong relative to G4(MP2)) ≤ α (up to
the finite-sample term of the frozen analysis). **This guarantee does not depend on f_Q being quantum.**

**Quantum vs classical.** Quantum: H(x), its evolution, the Z-basis measurements. Classical: graph extraction,
standardisation, KRR, scale model, conformal quantile, certification. Removing the quantum part (replacing φ_Q by the
mean-field φ_MF of the same H) changes the method into the matched classical control B5-MF; the claim "the quantum
representation improves certification" is then exactly what the comparison Q1 vs B5-MF tests.

---

## 8. EXPERIMENTAL DESIGN

Pre-registered in `QML_PROTOCOL.md` (committed before any QML result). Frozen split (TRAIN 34 610 / CAL 52 532 /
TEST 45 913 molecules; 143 CAL and 181 TEST P1 graphs, 1 534 TEST edges). Four levels; primary GFN2-xTB.
External: X1 (40 graphs, 79 edges, 10–14 heavy atoms, G4(MP2)) and X2 (C8H8, 946 pairs, W1-F12), frozen Stage-2
construction, QM9 calibration unchanged. X3 (PAF64) cannot be run for Q1 (up to 35 qubits).
Failure-first tests: shuffled labels, random features, family holdout, small data (500 / 2 000), depth (2 / 4 / 8 time
points), qubit strata, shots (100 / 1 000 / 10 000), analog noise (2 % readout flips, 5 % quasi-static parameter noise,
1 000 shots).

## 9. FAIR CLASSICAL BASELINES

B0 frozen certification graph; B1 2B; B2 Bonferroni (both also recomputed on top of every Δ-model); B3 gradient
boosting on 210 RDKit descriptors + 1 024 Morgan counts, **full TRAIN**; B4 Tanimoto-kernel KRR (Morgan-2, 2 048
bits); B5-MF mean-field limit of the identical Hamiltonian, identical readout features, kernel, grid and subsample;
B5-WL Weisfeiler–Lehman (h = 3) features of the identical labelled weighted graph, identical kernel family, grid and
subsample. Every Δ-model uses the same target, split, CV folds, decision layer and evaluation code.

## 10. SUCCESS CRITERIA

Decision rule A–E of `QML_PROTOCOL.md` §7. Reported for every model: MAE/RMSE of the differential residual;
graph coverage (Clopper–Pearson); wrong certificates; certificates; median bound; reference molecules still needed
(expensive calculations); external X1/X2; wall-clock; qubits, time points, shots, Trotter-circuit estimates;
shot-noise and analog-noise sensitivity.

## 11. REQUIRED COMPUTATIONAL RESOURCES

Exact statevector simulation, one run set per molecule: 2ⁿ ≤ 512 amplitudes on QM9 (dense diagonalisation),
≤ 16 384 on X1 (Krylov propagation). Hardware-equivalent budget per molecule: 8 time points × S shots
(8 000 circuit executions at S = 1 000); a projected kernel needs no pairwise quantum evaluations. Gate-model
equivalent (first-order Trotter, 10 steps per unit time, t_max = 4): 40 steps, 2·|E|·40 CNOTs. *Corrected after
measurement over 3 000 random QM9 molecules (`scripts/qgd.py: trotter_resources`):* mean 754 / max 1 040 CNOTs,
mean depth 521 / max 680; X1: mean 896 / max 1 280 CNOTs. (The pre-execution text quoted one 9-atom molecule,
720 CNOTs, depth 440.) This is beyond reliable current gate-model hardware without error mitigation, so an analog
implementation is the realistic target. Classical side: 8 000 × 8 000 KRR, ≈ minutes on 8 cores.

## 12. EXPECTED TIMELINE (as planned before execution)

Feature simulation ≈ 10 min; model fitting and tuning ≈ 1 h; controls ≈ 1–2 h; noise features ≈ 30 min; external
≈ 10 min; analysis same day. A manuscript would additionally need full-text literature reading and, if the method
survives, a hardware or hardware-noise-calibrated run, which is out of scope here.

## 13. FIRST IMPLEMENTATION STEP

Implement and unit-test the simulator (`scripts/qgd.py`, `scripts/test_qgd.py`): normalisation; Krylov path equals
the dense path; at U = 0 the mean-field dynamics is exact and the quantum and mean-field feature vectors coincide
(so B5-MF differs from Q1 only through interaction-generated correlations). All four tests pass.

---

# RESULTS (executed after the protocol was committed)

Sources: `results/qml_results.json` (all internal numbers), `results/qml_secondary_tests.json`,
`results/qml_external.json`, `results/qml_family_holdout.json`, `results/qml_kernel_audit.json`,
`data/features_timing.json`, `data/preds_meta.json`. Deviations: D1 (WL vocabulary filter, before fitting), D2
(extended bandwidth grid, post hoc, exploratory) — `QML_PROTOCOL.md` §9. External X3 (PAF64) was not run (§16).

## 14. MAIN RESULTS

### 14.1 Primary level (GFN2-xTB), frozen QM9 TEST: 181 formula graphs, 1 534 edges, 2 749 distinct molecules

| Model | Certified edges (GM) | Wrong | Graph coverage [95 % CP] | Median bound (kcal/mol) | Molecules still needing G4(MP2) | Bonferroni certs | 2B certs | MAE of differential residual (kcal/mol) |
|---|---|---|---|---|---|---|---|---|
| B0 frozen (no Δ-model) | 287 | 2 | 0.934 [0.887, 0.965] | 10.56 | 2 256 | 185 | 42 | 3.39 |
| **Q1 QGD-Δ** | **352** | 0 | 0.961 [0.922, 0.984] | 11.49 | 2 155 | 331 | 210 | 2.72 |
| B5-MF (mean-field limit, same H) | 358 | 0 | 0.928 [0.880, 0.961] | 10.47 | 2 145 | 313 | 225 | 2.79 |
| B5-WL (WL kernel, same graph) | 523 | 0 | 0.961 [0.922, 0.984] | 8.45 | 1 882 | 429 | 407 | 1.96 |
| B4 Tanimoto KRR | 505 | 1 | 0.906 [0.854, 0.944] | 8.68 | 1 912 | 500 | 326 | 2.56 |
| B3 gradient boosting (full TRAIN) | **615** | 0 | 0.956 [0.915, 0.981] | 6.63 | **1 719** | 585 | 536 | **1.44** |

B1 (2B) and B2 (Bonferroni) are the "2B certs" and "Bonferroni certs" columns; the B0 row reproduces the frozen
numbers exactly. All six models have ≤ 2 wrong certificates. The 0.95 target lies inside the 95 % Clopper–Pearson
interval of graph coverage for five models; B4 (0.906, CP upper limit 0.944) under-covers on this TEST realisation
(correction added when the claim ledger was checked mechanically; the earlier text said "all six"). For Q1 and its
matched control B5-MF validity is not the differentiator, as expected for a conformal layer on a TRAIN-fitted model.

### 14.2 Pre-registered paired tests (Q1 − comparator, certificates per TEST graph; sign-flip permutation, Holm over five comparators)

| Comparator | Difference | 95 % cluster-bootstrap CI | Holm p | Graphs better / worse |
|---|---|---|---|---|
| B0 | **+65** | [+39, +92] | 0.0005 | 67 / 23 |
| B5-MF | −6 | [−26, +14] | 0.62 | 28 / 33 |
| B5-WL | −171 | [−201, −141] | 0.0005 | 10 / 108 |
| B4 | −153 | [−181, −124] | 0.0005 | 12 / 106 |
| B3 | −263 | [−298, −229] | 0.0005 | — |

Differential-residual MAE, Q1 − comparator (graph bootstrap CI): B0 −0.67 [−0.88, −0.45]; B5-MF −0.08
[−0.21, +0.06]; B4 +0.16 [−0.02, +0.34]; B5-WL +0.75 [+0.56, +0.95]; B3 +1.28 [+1.10, +1.46] kcal/mol.

### 14.3 Secondary levels (certified edges / wrong)

| Level | B0 | Q1 | B5-MF | B5-WL | B4 | B3 | Q1 vs B0 (Holm p) | Q1 vs B5-MF (Holm p) |
|---|---|---|---|---|---|---|---|---|
| PBE/SZ | 41/0 | 66/0 | 74/0 | 224/1 | 174/1 | 348/0 | +25 (0.010) | −8 (0.28) |
| PBE/DZP | 679/0 | 731/1 | 750/0 | 874/0 | 810/0 | 960/0 | +52 (0.0005) | −19 (0.046) |
| B3LYP/TZP | 830/0 | 806/1 | 851/0 | 887/0 | 950/0 | 1 140/0 | **−24 (0.036)** | −45 (0.0005) |

At no level does Q1 exceed B5-MF, B5-WL, B4 or B3. At B3LYP/TZP Q1 certifies *fewer* edges than the frozen B0.

### 14.4 External evidence (GFN2-xTB, QM9 calibration unchanged; frozen Stage-2 construction reproduced first)

| Set | B0 | Q1 | B5-MF | B5-WL | B4 | B3 |
|---|---|---|---|---|---|---|
| X1 (40 graphs, 79 edges, 8–14 heavy atoms, G4(MP2)): certs / wrong / graph coverage | 4 / 0 / 0.95 | 3 / 0 / 0.95 | 17 / **2** / **0.75** | 8 / 0 / 0.95 | 7 / 0 / 0.95 | 11 / 0 / 0.925 |
| X2 (C8H8, 946 pairs, W1-F12): certs / wrong | 180 / 2 | 211 / 1 | 403 / **8** | 552 / 1 | 535 / 1 | 531 / 0 |

X1 is underpowered (frozen power analysis: 0.37 to separate 0.95 from 0.90 coverage). On X1 Q1 is not better than
B0 (3 vs 4 certificates). The mean-field model extrapolates badly to larger molecules (X1 differential MAE 8.34 vs
2.47 kcal/mol for B0) and loses coverage (0.75); the quantum features do not show this failure (MAE 2.73).
X2 is a single adversarial graph (no graph-level coverage for any model).

### 14.5 Element-class holdout (Δ-model, correction, scale model and CAL all exclude the class; B0 matches the frozen S1 numbers in every class)

| Held-out class (TEST graphs) | B0 | Q1 | B5-MF | B5-WL | B4 |
|---|---|---|---|---|---|
| CHN (37) | 64/0 | 66/0 | 76/0 | 90/0 | 92/1 |
| CHNO (60) | 70/0 | **152/1** | 142/0 | 129/1 | 135/0 |
| CHO (42) | 47/0 | 54/0 | 50/0 | 96/0 | 95/0 |
| F (28) | 18/0 | 34/0 | 27/2 | 42/0 | 48/0 |

Descriptive only (no paired test was pre-registered for subgroups). Q1 has the most certificates in one of four
held-out classes (CHNO) and is never the best in the other three.

## 15. QUANTUM-SPECIFIC AUDIT — why Q1 improves on B0, and why that is not a quantum effect

1. **The gain over B0 is a Δ-learning effect, not a quantum effect.** The mean-field (product-state, classically
   efficient) limit of the *same* Hamiltonian with the *same* readout, kernel, grid and subsample gives 358 vs 352
   certificates (difference −6, CI [−26, +14], Holm p = 0.62). Removing quantum correlations does not remove the gain.
2. **Different geometry, not more target-relevant geometry.** The geometric difference g(K_MF‖K_Q) is 57.6 at
   regularisation 10⁻³ and 8.0 at 10⁻¹ (trace-normalised, 2 000 TRAIN molecules): the quantum kernel is *not* a
   rescaled mean-field kernel. But its centred alignment with the target is 0.041, versus 0.043 (B5-MF), 0.044
   (B5-WL) and 0.089 (Tanimoto). Q1 and B5-MF predictions on TEST molecules correlate at 0.85.
3. **The sign of Q1 − B5-MF is not stable** (exploratory, unadjusted): evolution to t_max = 1: +35 [19, 51];
   t_max = 2: +90 [70, 111]; t_max = 4 (pre-registered): −6; 500 training molecules: +26 [10, 43]; 2 000: −27
   [−47, −7]; 8 000: −6; extended bandwidth grid: −44 [−66, −22]. A quantum-correlation effect that changes sign
   with evolution time, data size and bandwidth grid is not a reproducible advantage. The t_max = 2 result is a
   post-hoc, hypothesis-generating observation; even that variant (425 certificates) is below B4 (505), B5-WL (523)
   and B3 (615), all p ≤ 0.0001.
4. **Feature selection / parameter count / regularisation / kernel choice.** Q1, B5-MF and B5-WL share the kernel
   family, the grid, the CV folds and the training set. B5-WL, which uses exactly the same labelled weighted graph
   and no quantum simulation, is better by 171 certificates. The limiting factor is the representation's information
   about the differential error, not the learning machinery.
5. **Controls behave as expected.** Shuffled training labels: 200 certificates, random 144-d features: 208 — both
   *below* B0 (287), with 3 and 2 wrong certificates and graph coverage 0.945. The pipeline does not manufacture
   certificates, and validity is preserved even with a useless model (it only widens the bounds).

## 16. FAILURE-FIRST, NOISE AND RESOURCE AUDIT

| Test (GFN2-xTB) | Q1 certs / wrong / graph coverage | Reference |
|---|---|---|
| ideal statevector | 352 / 0 / 0.961 | B0 287, B5-MF 358 |
| 100 shots per time point | 228 / 1 / 0.901 | below B0 |
| 1 000 shots | 246 / 1 / 0.983 | below B0 (−41, CI [−72, −10]) |
| 10 000 shots | 321 / 1 / 0.934 | above B0 (+34, CI [8, 60]); below ideal |
| analog noise (1 000 shots, 2 % readout flips, 5 % quasi-static Ω/δ/U noise) | 307 / 0 / 0.917 | vs B0 +20, CI [−9, 50]; vs B5-MF −51, CI [−77, −26] |
| evolution t_max = 1 / 2 / 4 (2 / 4 / 8 time points) | 420 / 425 / 352 | B5-MF: 385 / 335 / 358 |
| training size 500 / 2 000 / 8 000 | 369 / 338 / 352 | B4: 391 / 421 / 505 |
| qubit strata (edges with 5 / 6 / 7 / 8 / 9 heavy atoms) | 4 / 25 / 87 / 113 / 123 | B5-MF: 3 / 21 / 87 / 114 / 133 |
| 10–14 qubits (X1) | 3 certs (B0: 4) | underpowered |
| 16–35 qubits (PAF64, X3) | **not run** — exact simulation infeasible | — |

With a realistic shot budget (1 000 per time point, 8 000 circuit executions per molecule) Q1 is *worse than using
no Δ-model at all*; ≈ 10⁴ shots per time point (8 × 10⁴ executions per molecule, ≈ 5 × 10⁹ for the 64 315 molecules
used here) are needed to keep most of the ideal gain, which itself only matches a classical ODE.

**Resources (measured).** Qubits: 1–9 (QM9; mean 8.8 over 3 000 sampled molecules), 8–14 (X1). Time points 8, one
initial state, Z-basis readout. Quantum kernel evaluations: none pairwise (projected kernel); one run set per
molecule (64 315 molecules). Exact simulation of all 64 315 molecules: 290 s on 8 cores; mean-field ODE: 627 s
(unoptimised Python RK4); noisy-analog simulation of 16 921 molecules: 370 s. KRR training incl. 5 × 4 × 5-fold
tuning on 8 000 molecules and prediction of 64 315: 96 s (Q1), 134 s (B5-MF), 195 s (B5-WL), 165 s (B4);
B3 (HGB, 34 610 molecules, 4 levels incl. cross-fitting): 1 354 s. Gate-model equivalent: §11 (mean 754 CNOTs).
No hardware was used; nothing here is evidence about hardware performance.

## 17. FINAL DECISION

**C. QML NOVEL BUT NOT EMPIRICALLY BETTER.**

Mechanical application of the pre-registered rule (`QML_PROTOCOL.md` §7), also evaluated by the Lean kernel on the
recorded numbers (`RequestProject/QMLRule.lean`, `QMLData.lean`, `QMLDecision.lean`: `qml_status_observed`,
`qml_comparisons_observed`, `qml_noise_and_external_fail`, `qml_not_accepted`, and the general
`not_accepted_without_matched_gain`; no `sorry`, axioms at most `propext`, `Quot.sound`):
* not E — Q1 is valid (CP upper limit 0.984, 0 wrong) and certifies more than B0 at the primary level (352 > 287);
* not D — highest prior-art overlap found is 3 (< 5);
* not A — Q1 does not beat B3, B4, B5-WL or B5-MF; the noise and X1 conditions also fail;
* not B — Q1 does not beat the matched classical control B5-MF (−6, p = 0.62);
* hence C.

Read plainly: the quantum-graph-dynamics representation is a legitimate, not-previously-reported *combination*,
and it improves the frozen certifier as any reasonable Δ-model does, but every part of that improvement is
reproduced or exceeded by classical models using the same or less information. **QML does not deserve to become the
primary paradigm on this evidence. The classical certification-graph study stays as it is (unchanged, frozen).**

## 18. ANSWERS TO THE TWELVE QUESTIONS

1. **Problem actually solved.** Selective escalation in isomer energy comparison: certify, relative to G4(MP2), the
   ordering of isomer pairs from a low-cost method with graph-level simultaneous conformal bounds, and send only the
   uncertified pairs to the expensive reference. In this stage: can a QML Δ-model make that certifier more efficient?
2. **QML methodologies considered.** None in the five core files (they are about quantum resource allocation, and
   all quantum components there were shown removable). In this stage: C-A vector-encoded quantum-kernel Δ-learning,
   C-B quantum graph-dynamics Δ-kernel, C-C quantum-kernel uncertainty/scale model.
3. **Rejected and why.** C-A: quantum-kernel swap with a published closed-form classical surrogate; 8-feature
   bottleneck. C-C: changes only the conformal normaliser, which the frozen EXTENSION showed does not matter; QML +
   conformal already published. Both rejected before implementation (§4).
4. **Strongest evidence.** C-B (QGD-Δ), the only one implemented. Its evidence is negative relative to classical
   models (§14–16).
5. **Is the novelty genuine?** Only as a combination/application: no retrieved paper reaches overlap ≥ 5, the
   closest (quantum evolution graph kernels, quantum-kernel regression of molecular energies) reach 2–3. Title/abstract
   screening only; "first" cannot be claimed.
6. **Hypothesis tested.** H: features from interacting quantum dynamics driven by the molecular graph carry
   information about differential low-cost-method errors that increases the number of valid graph-level isomer-order
   certificates beyond (i) the frozen certifier and (ii) the mean-field limit of the same dynamics, and is competitive
   with strong classical models.
7. **Experiments still required before calling it successful.** None can rescue the pre-registered claim on this
   data. To revisit the hypothesis at all: a confirmatory test of the post-hoc t_max ≈ 2 signal on data not used here
   (a new G4(MP2)-level isomer set of ≥ 180 formula graphs, which the frozen FINAL stage found does not exist
   publicly); molecules large enough that exact simulation is infeasible, run on hardware, with the shot budget
   stated; and a regime where classical graph kernels demonstrably fail.
8. **Baselines it must beat or match.** B0, B1 (2B), B2 (Bonferroni), B3 (gradient boosting), B4 (Tanimoto KRR),
   B5-MF (mean-field limit of the same Hamiltonian), B5-WL (WL kernel of the same graph). It beats only B0/B1/B2 at
   three of four levels.
9. **What falsifies it.** Pre-registered: Q1 not significantly above B5-MF, or below any classical comparator.
   Observed: both.
10. **Safe claims.** Q1 is valid under the frozen guarantee (as any TRAIN-fitted model is); on QM9 at GFN2-xTB it
    certifies 352 vs 287 edges of the frozen certifier, with 0 vs 2 wrong certificates; the same gain is obtained by
    the mean-field classical limit, and larger gains by classical graph kernels, fingerprints and gradient boosting;
    ≥ 10⁴ shots per time point are needed to keep most of the gain; the method was simulated, not run on hardware.
11. **Unsupported even if it had succeeded.** Quantum advantage (the systems are ≤ 14 qubits and exactly
    simulable); hardware performance; behaviour beyond 14 heavy atoms; correctness relative to anything other than
    G4(MP2); generality beyond C/H/N/O/F; savings that count the 36 801 calibration references as free.
12. **Q1-level manuscript?** Not as a QML-primary paper: the central hypothesis failed against the matched control
    and strong classical baselines. The defensible outputs are (a) the frozen classical paper, unchanged, and (b) at
    most a methods note / negative-result benchmark ("a matched-control audit of quantum graph-dynamics features for
    decision-certified Δ-learning"), which is honest and reproducible but not a Q1-strength positive QML contribution.

The final claim ledger is `QML_CLAIM_LEDGER.md`; the abstract generated from it is `QML_ABSTRACT.md`.
