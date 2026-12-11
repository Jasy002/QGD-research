# STAGE 1 — QGD-Δ FULL VALIDATION AND REPRODUCTION AUDIT

**Object audited.** The submitted (frozen) conference abstract *"Quantum Graph-Dynamics Δ-Learning for Certified Isomer
Energy Ordering: A Matched-Control Empirical Evaluation"* and the research package in this repository
(`analysis/QML/` together with the frozen classical certification-graph package it depends on).

**Audit posture.** Adversarial. No tuning, no change of test set, thresholds, baselines or statistical tests. Everything
the audit added is diagnostic and labelled as such. Audit code and outputs are in `analysis/STAGE1_AUDIT/`
(`scripts/a0…a7`, `results/`).

**Companion files.** `ABSTRACT_VALIDATION_REPORT.md` (full abstract-to-evidence matrix), `RESEARCH_PACKAGE_INVENTORY.md`,
`ACTUAL_QGD_DELTA_PIPELINE.md`.

**Environment of the audit reruns.** Python 3.11.14, numpy 2.4.6, pandas 3.0.6, scipy 1.17.1, scikit-learn 1.9.1,
rdkit 2026.3.6, installed from PyPI into a fresh virtual environment. These are exactly the versions recorded in
`qml_results.json`. Linux, 8 logical CPUs, 64 GB RAM. Qiskit was not used by the study and is not needed.

---

## 1. Executive verdict

**FINAL VERDICT: SCIENTIFIC VALIDITY FAILURE.** The failure is in the analysis and interpretation; the software and the
data are sound.

* **Reproduction: PASS for every deterministic number.** A clean clone run twice from scratch (§19) reproduces all
  92 deterministic model × level certificate/wrong/coverage entries and all 20 paired tests exactly, and the ideal Δ
  predictions bit-for-bit. That covers 287/2, 352/0, 358, 523, 505, 615, +65 [39, 92], Holm 0.0005, −6, p = 0.62 and
  r = 0.8546. An independent re-implementation of the decision layer (§11) and of the split/graph rule (§8) gives the same
  numbers. The target was rebuilt from the public raw sources (§8). The quantum feature map was re-implemented
  independently (§5). No leakage was found (§9). **The finite-shot result (246) is not reproducible** (unseeded sampler).
* **Scientific validity: FAIL**, for three reasons.
  1. **The headline improvement over the classical framework (+65, 95 % CI [39, 92], Holm p = 0.0005) is conditional
     on one arbitrary random training subsample and one calibration draw, and does not survive re-drawing them.**
     Six further random 8,000-molecule training subsamples, drawn with the study's own procedure and re-tuned on its own
     grid, give Q1 − B0 = +48, −15 (with **5 wrong certificates**), −54, −151, −30 and −35 (§18). Over all seven subsamples
     (frozen + 6), Q1 averages **262 ± 71** certificates, **below** B0's 287, and beats B0 in only **2 of 7**. The
     frozen subsample is the most favourable of the seven. The mean-field control beats B0 in 6 of 7. Re-splitting CAL/TEST changes the difference by ±59 (SD). The reported CI and p-value treat these
     sources of variation as fixed, so they do not measure the reliability of the *method*.
  2. **The abstract's attribution statement is not supported by the evidence.** The abstract says the matched control
     result is "showing that the improvement over the classical framework was not attributable to the quantum
     component". The evidence is one non-significant test on one split (−6, p = 0.62). The sign of Q1 − B5-MF flips
     across evolution times, training sizes, bandwidth grids, feature blocks, training subsamples and CAL/TEST re-splits,
     ranging from −44 to +90 with significance in both directions (§12, §18). A non-significant test cannot "show"
     non-attribution.
  3. Two methodological descriptions in the abstract are **factually incorrect**: "molecular-pair representations"
     (the representation is per molecule) and "a matched classical mean-field model using the same dynamics" (it is
     the mean-field *approximation* of the same Hamiltonian). One numerical quantity is reported with false precision:
     p = 0.0005 is the Monte-Carlo floor of a 10,000-permutation test.
* **What survives, and is actually strengthened.** The abstract's closing conclusion, that the study "does not establish
  a quantum-specific performance advantage", is well supported:
  * Q1 is far below the WL-kernel, fingerprint-kernel and gradient-boosting baselines (p < 1e-5).
  * An RBF model on **11 classical composition/bond-count descriptors** certifies 353 pairs, the same as Q1.
  * **Switching the qubit–qubit interaction off (U = 0)** removes every quantum correlation and makes the dynamics
    trivially classical, yet it certifies **418** pairs (+66 over Q1, p ≤ 1e-5, permutation floor) (§18).
  * Finite shots at 1,000 per time point leave Q1 below the classical framework in 12 of 12 regenerated realisations
    (mean 243, SD 26).
* **Why not CONDITIONAL PASS.** The pipeline is reproducible and valid. However, the abstract's quantitative
  improvement claim, together with its CI and p-value, would have to be re-derived under a design that includes
  training-sample and split variability, and its attribution sentence would have to be withdrawn. That is a change of
  analysis and conclusion, not a clarification. The manuscript must not be built on the abstract's current Results
  sentences.

---

## 2. Abstract-to-evidence matrix

The full 21-row matrix (CLAIM, TYPE, SOURCE/EVIDENCE, CODE LOCATION, DATASET, EXPERIMENT, VERIFICATION STATUS, POTENTIAL
ISSUE, SAFE FINAL WORDING) is in `ABSTRACT_VALIDATION_REPORT.md` §1. Condensed version for the 18 claims listed in the
brief:

| # | Claim | Status | Key evidence / issue |
|---|---|---|---|
| 1 | simulated interacting quantum dynamics on graphs | VERIFIED | exact classical state-vector simulation, re-implemented independently (≤ 1.8e-15) |
| 2 | one qubit per heavy atom | VERIFIED | all 64,315 featurised molecules; 1–9 qubits |
| 3 | dynamics produces molecular-pair representations | **INCORRECT** | per-molecule 144-d features; pairs only via differencing |
| 4 | predicts GFN2-xTB error vs G4(MP2) | PARTIALLY VERIFIED | per-molecule residual after a TRAIN-fitted bond-count correction |
| 5 | fed into a classical certification framework | VERIFIED | frozen S1 `evaluate`, executed unmodified |
| 6 | split conformal calibration | VERIFIED | graph-max score, rank 137/143, α = 0.05 |
| 7 | certify when gap > bound | VERIFIED | reference-free gap (identity to 5e-13) |
| 8 | 181 groups / 1,534 pairs | VERIFIED | independent recount |
| 9 | classical: 287 / 2 wrong | VERIFIED | reruns plus independent layer |
| 10 | QGD-Δ: 352 / 0 wrong | VERIFIED (frozen subsample only) | six other subsamples: 335/0, 272/5, 233/2, 136/1, 257/0, 252/1 |
| 11 | +65, CI [39, 92], Holm p = 0.0005 | +65 VERIFIED (frozen draw); CI PARTIALLY; p PARTIALLY (floor) | conditional inference; Q1 < B0 in 5 of 7 training subsamples |
| 12 | mean-field 358, −6, p = 0.62 | VERIFIED (numbers); "same dynamics" **INCORRECT**; "not attributable" **OVERSTATED** | sign-unstable comparison |
| 13 | WL kernel 523 | VERIFIED | — |
| 14 | fingerprint kernel 505 | VERIFIED | 1 wrong; under-covers (0.906) — omitted in the abstract |
| 15 | gradient boosting 615 | VERIFIED | trained on 4.3× more molecules (by design) |
| 16 | correlation 0.85 | VERIFIED (molecule level) | pair level 0.73 |
| 17 | 1,000 shots → 246 | 1,000 shots VERIFIED; 246 PARTIALLY | unseeded single draw; regenerated 243 ± 26 |
| 18 | no quantum-specific advantage established | VERIFIED | strengthened by the audit diagnostics |

---

## 3. Research-package inventory

Details are in `RESEARCH_PACKAGE_INVENTORY.md`. Findings that matter:
* **Complete for the QGD-Δ numbers.** Source, data, frozen dependencies, result JSONs and logs are present, and every
  deterministic number regenerates from a fresh clone in about 2 h.
* **Not in git:** feature caches, prediction files and per-edge CSVs (`*.npz`, `*.gz` are gitignored). They regenerate.
* **Absent:** notebooks, checkpoints, any Qiskit code, an environment lock (`requirements.txt` omits scikit-learn), a
  logged seed for the finite-shot features, raw source datasets (the auditor re-downloaded them), and a git history that
  could confirm the claimed pre-registration order (a single squashed commit).
* The submitted abstract does not exist as a file. The closest draft (`analysis/QML/ICSTS2026_QML_ABSTRACT.md`) is more
  cautious than the submitted text: it has "no gain attributable … was detected", and it includes the 14-qubit,
  no-hardware and external-set sentences.

---

## 4. Actual implemented pipeline

Full step-by-step account with tags: `ACTUAL_QGD_DELTA_PIPELINE.md`. In short:

SMILES → RDKit heavy-atom graph (H folded into node labels, bond-order weights) → one qubit per heavy atom → classical
exact simulation of e^{−iHt}|0…0⟩ with an Ising-type graph Hamiltonian at 8 times → exact Born-probability readout →
144 summary statistics → TRAIN-standardised RBF kernel ridge regression (8,000 TRAIN molecules; formula-grouped 5-fold CV
on a 5 × 4 grid) predicting the bond-corrected per-molecule GFN2-xTB error → frozen certification layer (log-linear scale
model on TRAIN edges; graph-max split-conformal quantile over 143 CAL graphs) → certify a TEST pair iff |corrected gap| >
q̂·σ → 352 certificates, 0 wrong.

The step flagged **AMBIGUOUS** is the "pair representation": there is none. Nothing required to produce the abstract's
primary numbers is **MISSING**. **NOT VERIFIED:** the claims that the Hamiltonian constants were fixed a priori and that
the protocol was committed before the results.

---

## 5. Quantum-component audit

| Item | Finding (verified by code and execution) |
|---|---|
| number of qubits | n = number of heavy atoms, 1–9 on QM9 (82 % of featurised molecules have 9); 8–14 on the external set X1 (not in the abstract) |
| qubit ↔ atom mapping | heavy atom t (RDKit index order) ↔ qubit t; checked for all molecules (`a6`) |
| graph → Hamiltonian | H = (Ω/2)ΣX_u − Σδ_u n_u + UΣ_{bonds} w_uv n_u n_v; δ_u = element offset + 0.25 × (attached H); w = bond order |
| initial state | \|0…0⟩ |
| evolution | exact: dense `numpy.linalg.eigh` (n ≤ 10), `expm_multiply` (n > 10); complex128 |
| circuit / dynamics depth | no circuit exists. Continuous-time evolution to t_max = 4 (units Ω = 1). A first-order Trotter circuit would need 40 steps; over 2,000 random molecules it would have mean 749 (max 1,040) two-qubit gates and mean depth 518 (max 680) (`a6`). This is an *estimate*; no circuit was built or run |
| time points | 8 (t = 0.5 … 4.0) |
| observables | full Z-basis distribution, reduced to P(N = k), element-mean ⟨n⟩ and bond-order-mean ⟨n_u n_v⟩ |
| measurement | exact probabilities (primary); multinomial shots (variants) |
| feature extraction | 18 per time → 144 |
| simulator / backend | custom NumPy/SciPy code (`qgd.py`); **not Qiskit**; no hardware |
| precision | complex128 simulation; features stored as float32 (≤ 3e-8 rounding) |
| shots | none in the primary result; 100 / 1,000 / 10,000 per time point in variants |
| random seeds | primary: none needed (deterministic). Finite shots: `default_rng([20260929, i, hash(mode) % 100000])`, which is **not reproducible** because `hash` is salted per process |
| noise model | none in the primary result. The "analog" variant uses 2 % readout flips and 5 % quasi-static Gaussian noise on Ω, δ, U (5 realisations) with 1,000 shots |
| independent check | Kronecker-product Paulis + `scipy.linalg.expm` for 12 random molecules: features agree to ≤ 1.8e-15; mean-field ODE converged to ≤ 9e-10 (dt 0.005 vs 0.0005); at U = 1, exact and mean-field occupations differ by up to 0.52, so the control is genuinely different dynamics; at U = 0 they coincide to 3e-11 |

**Classification (brief categories A–E): C, used as the feature stage of D.** QGD-Δ is a *classical simulation of quantum
dynamics* whose measurement statistics serve as a fixed, non-trainable feature map for a *classical* learner (KRR). It
is not B (the quantum dynamics is really simulated, with interaction-induced correlations that the mean-field control
lacks). It is not A in the sense of a quantum-mechanical process executed as a representation, because nothing runs on
quantum hardware.

| Term | Does QGD-Δ contain it? |
|---|---|
| **Quantum model** (trainable quantum circuit / quantum kernel evaluated on a device) | **No.** Nothing quantum is trained, and the kernel is a classical RBF on 144 real numbers |
| **Quantum simulation** (a quantum device simulating a quantum system) | **No** |
| **Classical simulation of quantum dynamics** | **Yes.** This is the entire "quantum" component |
| **QML learning component** | **Only in the loose "quantum feature map + classical learner" sense.** The learning component itself is classical kernel ridge regression |

Required manuscript wording: "features obtained from exact classical simulation of an interacting spin Hamiltonian
defined on the molecular graph (one spin/qubit per heavy atom), used as a fixed feature map for classical kernel ridge
regression". The word "quantum machine learning" may appear only with this qualification. No "quantum advantage" language.

---

## 6. Mathematical formulation (as implemented)

For a molecule x with heavy-atom graph G(x) = (V, E, w), n = |V|:

1. **Feature map.** H(x) = (Ω/2)Σ_u X_u − Σ_u δ_u n_u + U Σ_{uv∈E} w_uv n_u n_v, and |ψ_t(x)⟩ = e^{−iH(x)t}|0⟩^{⊗n}.
   Then p_t(b) = |⟨b|ψ_t⟩|², and
   φ(x) = ⊕_{t∈𝒯} [ (Σ_{|b|=k} p_t(b))_{k=0..9}, (mean_{u:el(u)=E} ⟨n_u⟩_t)_{E∈{C,N,O,F}}, (mean_{uv∈E: w=o} ⟨n_u n_v⟩_t)_{o∈{1,1.5,2,3}} ] ∈ ℝ^144.
2. **Target.** b_ℓ(x) = AE_ℓ(x) − AE_ref(x) with AE_ref = AE_{G4(MP2),0K} + 0.9854·ZPE. Then
   r(x) = b_ℓ(x) − ĉᵀz(x), where ĉ = argmin Σ_{x∈TRAIN}(b_ℓ(x) − cᵀz(x))² and z = atom and bond counts plus rings.
3. **Learner.** g = argmin_{f∈ℋ_k} Σ_{x∈S}(r(x) − f(x))² + λ‖f‖², with k(x, x′) = exp(−γ‖φ̃(x) − φ̃(x′)‖²), |S| = 8,000 TRAIN
   molecules, and (γ-multiplier, λ) chosen by formula-grouped CV.
4. **Pair residual and gap.** For e = (i, k): ε_e = r̃_i − r̃_k with r̃ = r − g;
   d̂_e = [AE_ℓ(i) − AE_ℓ(k)] − ĉᵀ[z(i) − z(k)] − [g(i) − g(k)] = d_ref,e + ε_e.
5. **Scale.** σ_e = exp(θ̂ᵀψ_e), with θ̂ = argmin Σ_{TRAIN edges}(log(|ε_e| + 0.1) − θᵀψ_e)² (cross-fitted g on TRAIN edges).
6. **Calibration.** R_G = max_{e∈G}|ε_e|/σ_e; q̂ = R_{(⌈(n+1)(1−α)⌉)} over the n = 143 CAL graphs.
7. **Decision.** Certify e iff |d̂_e| > q̂σ_e. Correct iff sign d̂_e = sign d_ref,e ≠ 0.
8. **Guarantee (formalised in `RequestProject/S1Theory.lean`, `graph_false_certification_le`).** If the CAL graphs
   and a new TEST graph are exchangeable and (ĉ, g, θ̂) depend only on TRAIN, then
   P(∃ wrong certificate in the new graph) ≤ 1 − ⌈(n+1)(1−α)⌉/(n+1) = 7/144 ≈ 0.049.
   This holds for any g, quantum or not.

---

## 7. Δ-target audit

* **Quantity predicted:** the per-molecule **residual GFN2-xTB atomisation-energy error after a linear bond-count
  correction**, r(x) (kcal/mol). It is not an absolute energy, not an energy difference, not a pairwise quantity, and
  not an uncertainty scale. The pairwise differential error is derived as r(x_i) − r(x_k).
* **Exact definition:** b = (−E_MultiXC,GFN2-xTB[eV]) × 23.0605 − (AE_G4MP2,0K[Eh] + 0.9854·ZPE[Eh]) × 627.5095, and
  r = b − ĉᵀz. Rebuilt from the public raw files with independent code: 133,055/133,055 molecules, max |Δb| = 6.1e-5
  kcal/mol (float32 storage), max |Δref| = 4.5e-13 (`a0`).
* **Sign convention:** atomisation-energy convention (larger AE means more stable). b > 0 means GFN2-xTB over-binds. The
  certified "ordering" is the sign of the AE difference, which is the negative of the total-energy difference for
  isomers. The convention is used consistently for d̂ and d_ref, so correctness counting is unaffected.
* **Units:** kcal/mol throughout (eV × 23.0605; Eh × 627.5095).
* **Reference definition caveat:** adding the scaled ZPE back to the 0 K G4(MP2) atomisation energy makes the reference
  an **electronic** (ZPE-free) G4(MP2) AE. The certified orderings are therefore electronic-energy orderings, not
  0 K-enthalpy orderings. The manuscript must say this.
* **Raw-error magnitude:** the raw GFN2-xTB AE error has mean 586 kcal/mol and SD 65, because GFN2-xTB atomic reference
  energies differ from G4(MP2)'s. Per-atom offsets cancel exactly within isomer pairs (identical composition in all
  1,534 test pairs); bond-count differences occur in 14.2 % of test pairs.
* **Deployment-time information:** the certification gap uses only the approximate energies, the TRAIN-fitted
  correction and g. The code writes it as d_ref + ε, which is algebraically identical (checked to 5e-13). Caveat: that
  check uses AE_ℓ = AE_ref + b, so it confirms the algebra, not an independent approximate-energy file. The rebuild in
  `a0` confirms b against the raw MultiXC energies.
* **Leakage (G4(MP2) information at inference):** **none found.** g is trained on TRAIN molecules only (8,000/8,000 in
  TRAIN; 0 CAL or TEST molecules in the training set, `a2`). Standardisation, the kernel bandwidth median and the WL
  vocabulary use TRAIN-subsample rows only. CAL references enter only the conformal quantile, which is their intended
  role. TEST references enter only the correctness count. The frozen "reference-permutation invariance" check is
  tautological (the certification function never reads `dref`) and should not be cited as a leakage test.

---

## 8. Dataset audit

| Item | Finding |
|---|---|
| source / version | MultiXC-QM9 `molecules_qm9.csv` (DTU data, figshare article 20936530, md5 `6696711d…54e0`, verified) inner-joined on the QM9 index with QM9-G4(MP2) `data_publication_main.v2` (figshare 7951892) |
| molecule count | 133,055 (MultiXC rows); all 133,055 have a G4(MP2) entry (133,858 G4(MP2) rows); 0 dropped by the join, 0 dropped by RDKit parsing |
| elements / size | C, H, N, O, F; 1–9 heavy atoms (110,877 molecules have 9) |
| isomer definition | same `chemformula`, different RDKit canonical SMILES (stereo-agnostic 2-D). 386 molecules share a canonical SMILES with another molecule; they can never be paired with each other |
| formula groups | 617 formulas → TRAIN 127 / CAL 219 / TEST 271 (hash of formula) |
| test graphs | TEST formulas with ≥ 5 molecules: **181** (recomputed) |
| isomer pairs | **1,534** (recomputed), 2,749 distinct molecules, 3–10 pairs per graph (mean 8.48) |
| construction | up to 10 random anchors per formula (formula-seeded), each paired with its most Morgan-2-similar isomer; unordered de-duplication; graphs with fewer than 2 edges dropped. The 1,534 pairs are 0.0035 % of the 43.3 M within-formula pairs of those 181 formulas; they are a *similarity-selected sample*, not "all isomer pairs" |
| excluded molecules | none at the data level; formulas with < 5 molecules produce no graph |
| duplicates / mirrored pairs | unordered de-duplication (i, k) = (k, i) is applied; no duplicate pairs remain |
| failed calculations | no NaN in any `b_` column |
| ordering | molecules in QM9-index order; anchors drawn by a seeded RNG; the edge order does not affect any count |

**EXPECTED vs OBSERVED.** 181 → 181; 1,534 → 1,534. No discrepancy. Independent code: `scripts/a1_dataset_recount.py`,
`results/a1_dataset_recount.json`, edge list `results/a1_test_p1_edges.csv`.

---

## 9. Leakage audit

| Channel | Finding |
|---|---|
| formula-level | TRAIN/CAL/TEST formula sets are disjoint (frozen check, reconfirmed) |
| molecule-level | a molecule belongs to exactly one portion; 0 TEST-edge and 0 CAL molecules in the Δ training set |
| pair-level | all edges lie within one portion |
| graph-level | CAL and TEST graphs are disjoint |
| duplicate structures | identical SMILES occur only within one formula, hence within one portion, so they cannot leak across portions |
| mirrored pairs | de-duplicated |
| correlated isomers | isomers of one formula stay together (formula-level split); dependence within a graph is handled by the graph-level unit of analysis |
| preprocessing / scaling | bond correction fitted on TRAIN; feature standardisation and bandwidth median on the TRAIN subsample; WL vocabulary and document-frequency filter on the TRAIN subsample |
| hyper-parameters | formula-grouped CV on the TRAIN subsample only |
| conformal calibration | q̂ from CAL graphs only; σ from TRAIN edges with cross-fitted residuals |
| model selection | **not verifiable.** The choice of the QGD Hamiltonian constants, the 8 times, the readout statistics and the selection of Q1 among three candidates are documented as made before any CAL/TEST result, but there is a single commit. The TEST split had also already been used by six earlier classical stages (E0 → EXTENSION), including exploratory analyses. This does not directly leak into QGD-Δ, but it is research-programme-level re-use of the "held-out" set |
| threshold selection | α = 0.05 fixed since S1 |
| baseline selection | comparator set fixed in `QML_PROTOCOL.md` §3 (timing not verifiable) |
| post-hoc | D2 (extended bandwidth grid) was run after the primary results. It is labelled exploratory and does not enter the primary numbers |

**Did test data influence feature selection, hyper-parameters, circuit, architecture, threshold, quantile or baselines?**
Nothing in the code shows such influence. Whether it happened through the researchers' choices cannot be excluded,
because the pre-registration cannot be verified.

---

## 10. Classical baseline audit (the "existing certification framework", B0)

* **Input:** per-molecule r(x) (no Δ-model, g ≡ 0); 10 pair descriptors ψ_e (constant, Tanimoto, mean heavy atoms,
  |Δrings|, |Δarom|, Σ|Δbond counts|, |Δrotatable|, |ΔHBD| + |ΔHBA|, |Δfsp3|, same scaffold).
* **Error bound:** σ_e q̂ (graph-max split conformal), as in §6.
* **Graph construction:** P1 rule (§8).
* **Calibration:** 143 CAL graphs, rank 137. B0 q̂ = 7.70.
* **Baseline "2B":** B = conformal quantile of |r| over CAL molecules at α/2 (B0: B = 17.27 kcal/mol); pair bound 2B.
  This is the independent-bound comparator, not the abstract's "classical framework".
* **Coverage target:** 0.95 simultaneous within graph (guarantee ≥ 137/144).
* **Decision rule:** certify iff |d̂| > σ q̂.
* **Recomputed:** 287 certified, 2 wrong, graph coverage 0.934 (169/181). Frozen JSON, verify script, two clean-clone
  reruns and the independent decision layer (`a2`) all agree. The 2 wrong B0 certificates are not certified by Q1.
* **Variability (audit):** over 200 random CAL/TEST re-splits of the same 324 graphs, B0 averages 254.9 ± 53.0
  certificates (range 167–360) (`a3b`).

---

## 11. QGD-Δ reproduction

| Quantity | Recorded | Rerun 1 (clean clone) | Rerun 2 (clean clone) | Independent layer (`a2`) | Re-tuned from features (`a5`) |
|---|---|---|---|---|---|
| certified | 352 | 352 | 352 | 352 | 352 |
| wrong | 0 | 0 | 0 | 0 | 0 |
| graph coverage | 0.9613 | 0.9613 | 0.9613 | 0.9613 | 0.9613 |
| q̂ | 6.638970 | identical | identical | 6.638970 | 6.638970 |
| hyper-parameters (m, λ) | (0.25, 0.01) | identical | identical | — | (0.25, 0.01) |
| max \|Δ prediction\| vs recorded | — | 0.0 | max \|Δ\| = 0.0 | — | 2.0e-10 |

Runtime (rerun 1, this machine): full pipeline 7,315 s. Ideal feature generation took 3,365 s (on the original machine:
290 s QGD + 627 s MF with 8 workers; the slowdown here came from BLAS thread oversubscription during `eigh`). Seed 20260929
(subsample, folds); the split seed is 20260928. Tolerances are in §19. Simulator: exact `eigh`. Model: RBF-KRR,
m = 0.25, λ = 0.01.

**Robustness to the arbitrary training subsample** (audit, same code path, re-tuned): Q1 = 352 (frozen seed), 335
(seed 1), 272 with 5 wrong (seed 2), 233/2, 136/1, 257/0, 252/1 (seeds 3–6). Mean over the seven subsamples: 262 ± 71. The
recorded 352 is the maximum. Details in §18.

---

## 12. Mean-field reproduction and matching audit

* **Reproduced:** 358 certified, 0 wrong, graph coverage 0.928, q̂ 5.934. Q1 − B5-MF = −6, CI [−26, 14], p = 0.624
  (10⁴ permutations) or 0.622 (10⁶). Identical in reruns and in the independent layer.
* **Matching (what is and is not the same):**

| Aspect | Same? |
|---|---|
| input information (SMILES → same labelled weighted graph) | yes |
| Hamiltonian, parameters, initial state, time grid | yes |
| dynamics | **no.** Product-state (Gutzwiller) Bloch equations dS_u/dt = B_u × S_u with self-consistent field h_u = δ_u − UΣ_v w_uv⟨n_v⟩ (RK4, dt = 0.005). The sign conventions were checked against H |
| readout | same 144-d layout, but P(N = k) is the Poisson-binomial of the marginals and ⟨n_u n_v⟩ = ⟨n_u⟩⟨n_v⟩ (product distribution) |
| dimensionality | yes (144) |
| kernel family, grid, CV folds, training subsample | yes |
| target, split, decision layer | yes |

  The control is well matched. The abstract's phrase "using the same dynamics" is wrong; "the mean-field approximation
  of the same Hamiltonian dynamics" is correct.
* **Is the statistical test appropriate?** A two-sided sign-flip permutation test on per-graph certificate-count
  differences (181 graphs) is an appropriate paired, cluster-respecting test *conditional on the fitted models and the
  calibration draw*. Wilcoxon on the same differences gives p = 0.614. **It is not a test of equivalence.** With CI
  [−26, 14], only differences above about +14 can be excluded on this split. It cannot "show" that the gain is not
  quantum.
* **Stability of Q1 − B5-MF across specifications (all certificate differences; GFN2-xTB):**

| Setting | Q1 − B5-MF | Source |
|---|---|---|
| pre-registered (T = 8, n = 8,000, frozen subsample, frozen split) | −6 (p = 0.62) | R, RR |
| t_max = 1 (T = 2) | **+35** (p = 0.0002) | R (exploratory) |
| t_max = 2 (T = 4) | **+90** (p = 0.0001) | R (exploratory) |
| n = 500 | **+26** (p = 0.004) | R |
| n = 2,000 | **−27** (p = 0.010) | R |
| extended bandwidth grid | **−44** (p = 0.0002) | R (exploratory) |
| training subsample seed 1 | +16 (p = 0.17) | `a5` |
| training subsample seed 2 | **−44** (p = 0.0003) | `a5` |
| training subsample seeds 3–6 | **−95, −240, −109, +52** (all p < 1e-4) | `a5b` |
| 200 random CAL/TEST re-splits (frozen models) | mean +41.7, SD 35.4, positive in 89.5 % | `a3b` |
| only the P(N = k) block | −154 | `a5` |
| only the element block | **+47** | `a5` |
| only the bond block | −8 | `a5` |

  The Q1 − B5-MF difference is a specification-dependent quantity whose sign is not determined by the data.
  **Conclusion: attribution is unresolved.** The data do not show a quantum-specific contribution, and they do not show
  its absence.

---

## 13. Classical benchmark reproduction

| Model | Features | Training data | Hyper-parameters | Certified / wrong / graph coverage | Reproduced |
|---|---|---|---|---|---|
| B5-WL | WL subtree labels (h = 3) of the same labelled weighted graph, count vectors, labels kept if present in ≥ 5 subsample molecules (D1), RBF | 8,000 subsample | CV grid (0.25, 0.01) | 523 / 0 / 0.961 | yes (R, RR, `a2`) |
| B4 | Morgan-2 2,048-bit fingerprints, Tanimoto^p kernel | 8,000 subsample | CV grid (p = 1, λ = 1e-3) | 505 / **1** / **0.906** (CP [0.854, 0.944]: under-covers on this split) | yes |
| B3 | 217 RDKit descriptors + 1,024 Morgan counts (1,241-d), HistGradientBoosting (600 iterations, lr 0.1, 63 leaves, early stopping on a random 10 % split) | all 34,610 TRAIN molecules | fixed defaults, not tuned | 615 / 0 / 0.956 | yes |

* Same target, split and decision layer for all models, and TRAIN-edge molecules are cross-fitted for all of them.
  **No baseline was weakened.**
* **Advantage checks.** B3 receives 4.3× more training molecules and a much richer descriptor set by design. This is
  disclosed in the protocol, but the abstract does not mention it. Even restricted to the same 8,000-molecule budget,
  the kernel baselines B4 and B5-WL beat Q1 by 153 and 171. B3's early-stopping split is not formula-grouped, which is a
  minor internal-validation issue: it can only hurt or help B3's own fit and cannot leak TEST data. B4's under-coverage
  is a realisation-level event (across 200 re-splits B4's mean graph coverage is 0.952), and it should be reported.
* Under re-splitting (`a3b`), Q1 is below B5-WL, B4 and B3 in 100 %, 99 % and 100 % of splits.

---

## 14. Statistical audit

| Quantity | Recorded | Recomputed | Test used | Appropriate? |
|---|---|---|---|---|
| Q1 − B0 | +65 | +65 | sum of per-graph differences | yes (paired) |
| 95 % CI | [39, 92] | [39, 92] (same seed); [39, 91] with 10⁵ resamples | graph-cluster percentile bootstrap (181 graphs) | conditional only (see below) |
| Holm p | 0.0005 | raw ≤ 1e-6 with 10⁶ permutations → Holm ≤ 5e-6 | two-sided sign-flip permutation, Holm over {B0, B3, B4, B5-MF, B5-WL} | test OK; **the reported value is the 10⁴-permutation floor**, and it should be written as "p < 0.001" |
| Q1 − B5-MF | −6 | −6 | same | conditional; not an equivalence test |
| p (MF) | 0.62 | 0.624 (10⁴) / 0.622 (10⁶); Wilcoxon 0.614 | same; Holm-adjusted = raw (largest p) | yes, as a conditional superiority test |
| r | 0.85 | 0.8546 (Pearson, 2,749 TEST-edge molecules); Spearman 0.841; pair-level 0.726 | Pearson | yes, if labelled "molecule-level" |

* **Unit of analysis:** the formula graph, which is correct. Pairs within a graph share molecules and a formula and are
  not independent. A naive pair-level McNemar test ignores this clustering and gives smaller p-values (e.g. Q1 vs B0:
  1.9e-8). It must not be used.
* **Multiple comparisons:** Holm over the five pre-registered comparators at the primary level is correct. Exploratory
  analyses (T2, T4, n500, n2000, gridx and the audit diagnostics) are unadjusted and must be labelled exploratory.
* **Main problem (conditional inference).** All CIs and p-values condition on (i) one random training subsample, (ii)
  one set of tuned hyper-parameters, (iii) one CAL draw and (iv) one TEST draw; only (iv) is resampled. The audit
  measured the omitted sources:
  * training subsample: Q1 − B0 ∈ {+65, +48, −15, −54, −151, −30, −35} over seven subsamples (mean −25; positive in
    2 of 7) (`a5`, `a5b`, `a5c`);
  * calibration (bootstrap of CAL graphs): Q1 − B0 mean +93, 95 % range [−25, 244]; Q1 − B5-MF mean −2, range
    [−118, 115] (`a3`). Bootstrapping an extreme order statistic is only a rough guide;
  * CAL/TEST re-split: Q1 − B0 mean +125 (SD 59, positive in 98.5 %); Q1 − B5-MF mean +42 (SD 35, positive in 89.5 %)
    (`a3b`).

  **Recommended analysis (not substituted here):** a repeated-split / repeated-subsample design (e.g. ≥ 20 training
  subsamples × ≥ 50 formula-level CAL/TEST re-splits, models retrained per subsample). Report the distribution of the
  certificate differences and the fraction of designs with a positive difference, with a hierarchical or
  nested-bootstrap interval. Pre-specify equivalence margins (TOST) if the manuscript is to argue non-attribution.
* **2 vs 0 wrong certificates:** no inferential value (exact binomial p = 0.5; the validity guarantee is per graph and
  marginal).

---

## 15. Conformal-validity audit

* **Score:** R_G = max_{e∈G} |ε_e|/σ_e (graph maximum of the normalised absolute differential residual).
* **Quantile:** the ⌈(n+1)(1 − α)⌉ = 137-th smallest of n = 143 CAL graph scores (α = 0.05). This is the standard
  split-conformal rank; the independent re-implementation agrees exactly.
* **Target coverage:** simultaneous coverage of all edges of a new graph with probability ≥ 137/144 = 0.951, hence
  P(any wrong certificate in the graph) ≤ 0.049. Selection of which edges to certify is safe because it happens inside
  the graph (`graph_max_selection_safe`).
* **Assumptions required (exact):**
  (a) the CAL graphs and each TEST graph are exchangeable as whole formula units, which is plausible because formula
      assignment is a pseudo-random hash and the same graph rule is used in every portion;
  (b) the score function (ĉ, g, θ̂) is fixed independently of CAL and TEST. This holds because all are fitted on TRAIN,
      with cross-fitting on TRAIN edges;
  (c) correctness is relative to G4(MP2) (electronic, ZPE-removed);
  (d) the guarantee is **marginal** over the calibration draw and **per graph**. It is not conditional on the realised
      CAL set, not simultaneous across the 181 graphs, and not a statement about the number of wrong certificates.
* **Distribution shift:** no validity is claimed or implied beyond the QM9 formula population. The frozen EXTENSION
  stage proved that no distribution-free guarantee can hold under arbitrary shift (`arbitrary_shift_impossible`).
* **Does plugging in QGD-Δ change the guarantee?** No, as long as g is trained on TRAIN only, which it is. The guarantee
  holds for any g, including a useless one: the shuffled-label and random-feature controls keep coverage at 0.945. The
  QML component can change *efficiency* (number of certificates), not *validity*. **Model selection caveat:** if the
  manuscript picked among Q1 variants (T2, T4, gridx, U = 0, subsamples) using TEST certificate counts, the reported
  count of the selected variant would be optimistically biased. Validity would stay intact only if CAL played no role
  in the choice.
* **Empirical coverage:** Q1 0.961 [0.922, 0.984]; B0 0.934; B5-MF 0.928; B4 0.906 (under the target on this
  realisation). Re-split means are 0.946–0.952 for all six models (`a3b`), consistent with the guarantee.

---

## 16. Finite-shot audit

* **Where shots are applied:** at each of the 8 time points, 1,000 bitstrings are drawn from the exact distribution
  (8,000 samples per molecule). All 18 features of that time point are computed from the same empirical distribution.
  Sampling covers the 13,974 molecules in the training subsample or in any edge. The remaining CAL molecules keep ideal
  features, which affects only the 2B envelope, not the GM decision. Hyper-parameters are taken from the ideal model,
  not re-tuned.
* **Seed:** `np.random.default_rng([20260929, i, hash(mode) % 100000])`. Python's `hash(str)` is salted per interpreter
  (confirmed: `hash('shots1000') % 100000` gave 80612, 89715 and 47576 in three processes). The recorded draw cannot be
  regenerated.
* **Is 246 a single run or an average?** A single run.
* **Reproduction:** from the stored noisy features, 246 / 1 wrong is reproduced exactly, and the downstream steps are
  deterministic. From scratch, rerun 1 gives 265 / 0 and rerun 2 gives 277 / 0. The three draws of the same code are 246 (recorded), 265 and 277, and all are below B0 = 287.
* **Repeated finite-shot runs (audit, fully seeded, 10 independent realisations, same pipeline):**

| statistic (1,000 shots/time point) | value |
|---|---|
| mean certificates | 242.9 |
| SD | 26.0 |
| range | 196 – 281 |
| 95 % t-interval of the mean | [224.3, 261.5] |
| wrong certificates, total over 10 runs | 6 |
| runs below B0 (287) | 10 / 10 |

  Source: `results/a4_finite_shot_repeats.json`. The other finite-shot and noise variants are equally unstable across
  unseeded reruns: 100 shots 228 → 148, 10,000 shots 321 → 311, analog 307 → 203 (recorded → rerun 1). "Analog noise
  above B0 (307)" is therefore not a robust finding.
* **Safe statement:** "At 1,000 shots per time point, QGD-Δ certified 243 ± 26 pairs (mean ± SD over 10 sampling
  realisations; range 196–281), below the classical framework in every realisation."

---

## 17. Quantum-resource audit

| Resource | Value |
|---|---|
| qubits per molecule | 1–9 (QM9); max 9; 14 on X1 (not in the abstract) |
| evolution | continuous time t ≤ 4 (Ω = 1); 8 readout times |
| circuit-equivalent (estimate only) | 40 first-order Trotter steps; mean 749 / max 1,040 two-qubit gates; mean depth 518 / max 680 |
| measurements (finite-shot variant) | 8 × S shots per molecule; S = 1,000 → 8,000 shots per molecule, 1.1 × 10⁸ for the 13,974 sampled molecules; S = 10,000 recovers most of the ideal gain (recorded 321, rerun 311) |
| number of quantum evaluations | one simulation per molecule (64,315 molecules), with no pairwise kernel circuits |
| simulator memory | state vector 8 KB (n = 9), dense H 4 MB (n = 9); trivial |
| simulation runtime | recorded 290 s for 64,315 molecules on 8 workers (≈ 0.036 CPU-s per molecule); this audit 3,365 s wall for QGD + MF under BLAS oversubscription |
| classical preprocessing | RDKit graph extraction (negligible); mean-field ODE 627 s (unoptimised Python RK4) |
| classical ML cost | KRR tuning + prediction 96 s (Q1) … 195 s (B5-WL); B3 1,354 s (original machine) |

**Is the cost justified?** No. The same pipeline without any quantum simulation does as well or better:
* 11 composition/bond-count descriptors give 353 certificates;
* the classical WL features give 523;
* the classical fingerprints give 505;
* U = 0, a closed-form single-spin evolution, gives 418.

Every QM9 system here is exactly simulable in milliseconds, so there is no computational rationale. On hardware, the
finite-shot results imply ≥ 10⁴ shots per time point would be needed merely to approach the noiseless result.
**No quantum computational advantage is claimed or supported.**

---

## 18. Failure-first audit

Existing controls from the package, all reproduced in rerun 1 unless marked, plus the audit's new diagnostics (`a5`,
`a5b`). GFN2-xTB, frozen split. B0 = 287. Q1 = 352.

| Test | Result | Interpretation |
|---|---|---|
| shuffled labels (Q1 hyper-parameters) | 200 / 3 wrong / 0.945 | below B0; validity preserved |
| random 144-d features | 208 / 2 / 0.945 | below B0; validity preserved |
| **no quantum interaction (U = 0)** — audit | **418 / 1 / 0.928**; vs Q1 **+66** (CI [43, 90], p ≤ 1e-5); vs B5-MF +60 | removing the interaction, the only source of quantum correlations, *increases* certification. Strong evidence against a quantum-specific mechanism. Diagnostic only; not a proposal to adopt U = 0 |
| mean-field replacement (B5-MF) | 358 / 0 | ≈ Q1 on the frozen split |
| **composition/bond-count descriptors only (11-d RBF)** — audit | **353 / 2 / 0.934**; vs Q1 +1 (p = 1.0) | the whole Q1 gain over B0 is reproduced without any graph dynamics |
| reduced qubit count | not meaningful as an intervention (qubits = heavy atoms). By qubit stratum (edges with 5/6/7/8/9 heavy atoms), Q1 certifies 4/25/87/113/123 vs B5-MF 3/21/87/114/133 | no trend favouring more qubits |
| reduced dynamics depth (T = 2, 4, 8) | Q1 420 / 425 / 352; B5-MF 385 / 335 / 358 | shorter evolution certifies more; the Q1 − MF sign changes |
| feature ablation — audit | P(N = k) only: Q1 76, MF 230; element block only: Q1 349, MF 302; bond block only: Q1 307, MF 299 | Q1's performance comes almost entirely from the 32 element-mean occupation features (349 ≈ 352). The P(N = k) block, the most direct carrier of many-body correlations, is the worst block for Q1 |
| shot noise | §16: 243 ± 26 at 1,000 shots | below B0 in every realisation |
| molecular-family shift (element-class holdout; recorded, reproduced in rerun 1) | Q1 vs B0: CHN 66 vs 64; CHNO 152 vs 70; CHO 54 vs 47; F 34 vs 18; B5-MF 76/142/50/27; coverage ≥ 0.95 for Q1 | Q1 is not worse under family holdout; Q1 and B5-MF are similar |
| small-data regime (n = 500 / 2,000) | Q1 369 / 338; B5-MF 343 / 365; B4 391 / 421 | no consistent Q1 advantage |
| out-of-distribution (X1, 10–14 heavy atoms; recorded) | Q1 3, B0 4, B3 11 certificates (40 graphs) | underpowered; no advantage |
| **training-subsample resampling** — audit (`a5`, `a5b`, `a5c`) | Q1 over 7 subsamples (frozen, seeds 1–6): 352/0, 335/0, 272/5, 233/2, 136/1, 257/0, 252/1 (mean 262 ± 71; > B0 in 2/7). B5-MF: 358, 319, 316, 328, 376, 366, 200 (mean 323 ± 59; > B0 in 6/7). Q1 − B5-MF: −6, +16, −44, −95, −240, −109, +52 | the headline 352/0 and +65 come from the most favourable of seven subsamples. In the 5 subsamples where CV picked λ = 10⁻³, Q1 gave 136–272; in the 2 with λ = 10⁻², it gave 335–352. The MSE-based CV objective is misaligned with the graph-maximum (extreme-value) calibration score, and Q1 is far more sensitive to this than B5-MF |
| **CAL/TEST re-splits (200)** — audit | Q1 380 ± 37; B0 255 ± 53; B5-MF 338 ± 37; B5-WL 537 ± 43; B4 483 ± 29; B3 614 ± 35 | the ranking B3 > B5-WL > B4 > {Q1, B5-MF} > B0 is stable; Q1 vs B5-MF is not |

**What actually causes the observed result.** The improvement of Q1 over B0 on the frozen split is a generic
**Δ-learning effect**. A nonlinear correction of the per-molecule residual error, learnable from composition-level and
occupation-level descriptors, removes part of the systematic error. For Q1 this effect is **fragile**: it depends on the
training subsample and on the ridge parameter chosen by an MSE-based CV criterion that does not target the
graph-maximum score driving certification. It disappears in 5 of 7 subsamples. Nothing in the evidence requires quantum
correlations. Removing them (U = 0) or approximating them away
(mean field) does not reduce performance, and a model without any dynamics does equally well.

---

## 19. Independent rerun

**Procedure.** `git clone` of the repository into an empty directory (feature caches, predictions and edge files are
absent from git, so everything is regenerated), a fresh virtual environment with the recorded versions, and then the
pipeline in `run_rest.sh` order: `verify_frozen` → `compute_features` → `qml_main --stage models` →
`compute_features --noise` → `--stage noise` → `--stage gridcheck` → `--stage family` → `qml_external` → `qml_eval` →
`qml_secondary` → `qml_kernel_audit` → `check_ledger`. Driver: `scripts/run_pipeline_clean_clone.sh`;
logs and outputs of rerun 1 and rerun 2 in `results/rerun1/` and `results/rerun2/`. Comparison: `scripts/a7_rerun_compare.py`.

**Pre-declared tolerances.** Features |Δ| ≤ 1e-6; Δ-predictions |Δ| ≤ 1e-6 kcal/mol; certificate counts, wrong counts and
certificate sets exact; CI/p exact (fixed seeds); correlation |Δ| ≤ 1e-6. Finite-shot quantities were expected to differ.

| Item | RUN 1 | RUN 2 | DIFFERENCE (vs recorded) | PASS/FAIL |
|---|---|---|---|---|
| frozen B0 verification (4 levels, GM/2B/BF, q̂) | all match | all match | 0 | PASS |
| ideal features (U, MF, WL, MB, B3, nq) | bitwise identical | bitwise identical | 0 | PASS |
| ideal QGD features | max \|Δ\| 7.3e-12 (2.4e-6 of entries; float32 rounding) | max \|Δ\| 7.3e-12 (float32 rounding) | ≤ 1e-11 | PASS |
| Δ-predictions, 22 deterministic models | max \|Δ\| = 0.0 | max \|Δ\| = 0.0 | 0 | PASS |
| certificate counts / wrong / coverage, 92 deterministic model × level entries | 92/92 identical | 92/92 identical | 0 | PASS |
| paired tests (20; diff, CI, Holm p) | 20/20 identical | 20/20 identical | 0 | PASS |
| r(Q1, B5-MF) | 0.8546410216603233 | 0.8546410216603233 | 0 | PASS |
| family holdout, external, secondary tests | identical | identical | 0 | PASS |
| finite-shot / analog entries (16) | all differ (e.g. 1,000 shots: 265 vs 246) | all differ (1,000 shots: 277 vs 246; 100: 233 vs 228; 10,000: 332 vs 321; analog: 262 vs 307) | up to ±104 certificates | **FAIL (exact)**; PASS for "below B0 at 1,000 shots" |
| `check_ledger.py` | 3 failures (L14: shots/analog) | 3 failures (L14: shots/analog), identical pattern | — | FAIL (finite-shot only) |
| figures / tables | the QML stage generates none | — | — | n/a |
| runtime | 7,315 s | 8,191 s | — | — |

**Why exact reproduction is impossible for finite shots:** see §16 (salted `hash`). Everything else is bit-reproducible
under the recorded environment.

---

## 20. Reproducibility verdict

**Deterministic results: REPRODUCIBLE** (exact, two clean-clone runs, plus independent re-implementations of the data
rebuild, split, graph rule, decision layer and quantum feature map).
**Stochastic results (finite-shot, analog noise): NOT REPRODUCIBLE as reported** (unseeded). They are reproducible
only in distribution after the seed fix.
Repairs needed:
* replace `hash(mode)` with a fixed integer per mode;
* add scikit-learn (1.9.1) to `requirements.txt`, or ship a lock file;
* commit, or archive with checksums, the feature and prediction caches, or document the ~2 h regeneration;
* obtain a verifiable (timestamped) protocol record for any future pre-registration claim.

---

## 21. Abstract consistency verdict

Every number in the abstract is traceable, and all deterministic numbers are exact. Beyond the numbers:
* "molecular-pair representations" and "matched classical mean-field model using the same dynamics" are **INCORRECT** as
  worded;
* "showing that the improvement … was not attributable to the quantum component" is **OVERSTATED**;
* "the results therefore show an improvement over the existing certification approach" is **OVERSTATED** in scope and
  robustness (reversed at B3LYP/TZP; QGD-Δ is below the framework in 5 of 7 training subsamples);
* "Holm-adjusted p = 0.0005" reports a floor as a value;
* "246" is an unseeded single realisation;
* "predict GFN2-xTB error … for each isomer pair" and "quantum machine learning" are **PARTIALLY VERIFIED** and need
  qualification.

Per-statement classification: `ABSTRACT_VALIDATION_REPORT.md` §2.

---

## 22. Critical errors

1. **CE-1: Inference conditional on arbitrary draws, presented as a method-level result.** The +65, [39, 92] and
   p = 0.0005 reflect one training subsample, one hyper-parameter selection and one calibration draw. Over seven random
   training subsamples drawn and tuned with the study's own procedure, QGD-Δ certifies 262 ± 71 pairs, *fewer* than the
   classical framework (287), and exceeds it in only 2 of 7. The recorded subsample is the most favourable. The
   headline improvement claim is not established as a property of QGD-Δ.
2. **CE-2: Unsupported attribution claim.** "showing that the improvement … was not attributable to the quantum
   component" rests on one non-significant, non-equivalence test whose sign is specification- and split-dependent.
3. **CE-3: Non-reproducible finite-shot result.** 246 comes from an unseeded sampler (salted `hash`), and exact
   regeneration is impossible.

## 23. Major issues

1. **MI-1:** the abstract describes the control as using "the same dynamics"; it uses the mean-field approximation.
2. **MI-2:** "molecular-pair representations" is wrong. The model is per molecule, and the pair enters by differencing.
3. **MI-3:** the level-specific result is not disclosed. At B3LYP/TZP, Q1 certifies 24 fewer pairs than B0 (806 vs 830,
   Holm p = 0.036).
4. **MI-4:** the QML framing. The "quantum" component is a classical exact simulation used as a fixed feature map with
   a classical learner, and this must be stated explicitly.
5. **MI-5:** the protocol and the Hamiltonian constants are claimed to be pre-registered or fixed a priori, but a single
   squashed commit makes this unverifiable. The TEST split was also reused across six earlier stages.
6. **MI-6:** the certificate-count gain over B0 is reproduced by an 11-descriptor classical model and exceeded by the
   non-interacting (U = 0) variant. The abstract's framing ("QGD-Δ improved over the framework") invites a reading the
   evidence does not support.
7. **MI-7:** a hyper-parameter sits at the grid edge (m = 0.25) for every RBF model. The extended grid changes Q1 − B5-MF
   to −44.

## 24. Minor issues

1. p = 0.0005 is the permutation floor; report p < 0.001, or use more permutations.
2. The bootstrap CI upper limit (92) is Monte-Carlo dependent ([39, 91] with 10⁵ resamples).
3. B4's under-coverage (0.906) and 1 wrong certificate are omitted from the abstract.
4. B3's training-set advantage (34,610 vs 8,000 molecules, 1,241 descriptors) is not mentioned.
5. The 0.85 correlation is molecule-level; the pair-level value is 0.73.
6. "1,534 isomer pairs" are similarity-selected anchor edges, not all pairs.
7. The reference is an electronic (ZPE-removed) G4(MP2) AE, and correctness is relative to G4(MP2) only. The draft
   abstract said this; the submitted abstract does not.
8. The frozen "reference-permutation invariance" leakage check is tautological.
9. `requirements.txt` lacks scikit-learn.
10. Noise-variant hyper-parameters are copied from the ideal model rather than re-tuned. This is a conservative choice,
    but it should be stated.
11. "Qubit" language without hardware: max 9 qubits on QM9, all simulated exactly.
12. 386 molecules have duplicate canonical SMILES; they are harmless, but the 2-D representation ignores stereochemistry
    and conformers.

## 25. Required fixes (before manuscript construction)

1. Fix the finite-shot seeding (deterministic per-mode integers), and regenerate all noise variants with ≥ 10
   realisations each, reporting mean ± SD and range.
2. Re-analyse the primary comparisons under a repeated design: training subsamples × formula-level CAL/TEST re-splits,
   with models retrained per subsample. Report distributions, not single-draw CIs.
3. Replace the attribution sentence. Either (a) state "no quantum-specific contribution was detected; the sign of the
   Q1 − mean-field difference was not stable", or (b) pre-specify an equivalence margin and run TOST under the repeated
   design.
4. Correct the method descriptions: per-molecule representation; mean-field *approximation* of the same Hamiltonian;
   classical simulation plus classical KRR.
5. Report all four approximate levels, including the B3LYP/TZP reversal.
6. Report p-values without false precision.
7. Disclose B4's under-coverage and B3's larger training set.
8. Add the composition-only, U = 0 and feature-block controls as pre-specified controls in Stage 2 (not tuned).
9. Record the environment fully (lock file) and archive the caches with checksums.
10. Keep U = 0, T = 2/4 and gridx strictly as diagnostics. Selecting any of them for the headline, based on TEST counts,
    would be test-set optimisation.

## 26. Claims currently safe

* The pipeline description: exact classical simulation of an interacting spin Hamiltonian on the heavy-atom graph (one
  qubit per heavy atom, ≤ 9 on QM9), used as a fixed feature map for classical KRR that predicts the bond-corrected
  per-molecule GFN2-xTB error relative to G4(MP2), inserted into an unchanged graph-max split-conformal certification
  layer.
* On the frozen split with the frozen training subsample: 287/2 (framework), 352/0 (QGD-Δ), 358 (mean field), 523, 505
  (1 wrong, under-covering), 615. Q1 − mean field −6 (p = 0.62).
* The WL-kernel, fingerprint-kernel and gradient-boosting baselines certify significantly more pairs than QGD-Δ; this
  is robust across 200 re-splits.
* Per-molecule prediction correlation with the mean-field model is r = 0.85.
* At 1,000 shots per time point, QGD-Δ certifies fewer pairs than the classical framework, in every one of 12
  regenerated realisations.
* The study does not establish, and the audit evidence argues against, a quantum-specific performance advantage.
* Conformal validity (≥ 0.951 simultaneous within-graph coverage relative to G4(MP2), under formula-graph
  exchangeability) is independent of the learner and is not affected by the quantum feature map.

## 27. Claims currently unsafe

* "QGD-Δ improves certification over the existing framework" as a general property, with CI [39, 92] and p = 0.0005:
  QGD-Δ is below the framework in 5 of 7 training subsamples (mean 262 vs 287), and the result is reversed at B3LYP/TZP.
* "The improvement was not attributable to the quantum component": attribution is unresolved.
* "The mean-field model uses the same dynamics."
* "Quantum dynamics derives molecular-pair representations."
* "QGD-Δ produces no incorrect certificates" as a property: across 7 subsamples it produced 0, 0, 5, 2, 1, 0 and 1.
* "246 certificates at 1,000 shots" as a precise value.
* Any statement about hardware, scaling beyond 9 (QM9) or 14 (X1) qubits, other chemistry, or correctness beyond G4(MP2).
* Any "quantum advantage", "quantum-enhanced", or "first" claim.

## 28. Exact next-stage experimental plan (Stage 2 — still validation, not optimisation)

All items are pre-specified here, before being run. Nothing may be selected on TEST counts.

1. **Seed fix and noise regeneration.** Replace `hash(mode)` with a fixed integer per mode. Run 100, 1,000 and 10,000
   shots and the analog model with 20 realisations each. Report mean, SD, range and the fraction of realisations above
   B0.
2. **Repeated design for the primary comparison.** R = 20 random 8,000-molecule TRAIN subsamples (seeds 20260929 + 1000
   + r). For each, fit Q1, B5-MF, B5-WL, B4, B0 and COMP (11-descriptor RBF), plus B3 on full TRAIN with 5 seeds, all
   re-tuned on the pre-registered grid. Evaluate each on 50 formula-level CAL/TEST re-splits of the 324 non-TRAIN graphs
   (CAL size 143), with fixed re-split seeds. Primary estimand: mean certificate difference Q1 − B0 and Q1 − B5-MF over
   the design. Uncertainty: two-level (subsample × split) bootstrap. Decision: Q1 − B5-MF is declared "no
   quantum-specific contribution" only if its 90 % interval lies within ±20 certificates (TOST margin fixed now at 20,
   ≈ 1.3 % of 1,534 pairs), and "quantum-specific contribution" only if its 95 % interval is > 0.
3. **Mechanistic controls, pre-specified:** U = 0; U ∈ {0.25, 0.5, 2} (sensitivity only); feature blocks; time grids
   T = 2/4/8; composition-only model. They go through the same repeated design and are reported in full. None may be
   promoted to the headline.
4. **All four approximate levels** in the same design, reported side by side.
5. **Equivalence and superiority reporting** with graph-cluster units; Holm within each pre-declared family; raw
   Monte-Carlo p-values with at least 10⁵ permutations.
6. **Validity monitoring:** graph coverage and wrong-certificate rates per design cell; flag any cell with a CP upper
   bound < 0.95.
7. **Reproducibility package:** lock file, cache checksums, one-command driver, and a timestamped protocol (e.g. an
   external registry or a signed tag) before item 2 is run.
8. **Manuscript gate:** construct the manuscript only from quantities produced by items 1–6. The current abstract
   Results sentences are replaced by their repeated-design counterparts, whatever direction they take.
