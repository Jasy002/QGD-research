# 03 — Paper architecture, Introduction blueprint, Methods blueprint, certification mathematics

## 1. Section-by-section architecture

Each section below gives: its purpose (P), its scientific question (Q), the claims allowed (✓), the evidence required (E),
the likely reviewer objection (R), the response (→) and the claims forbidden (✗).

**1. Title.**
* P: name the method and the genre.
* ✓ "Matched-Control Empirical Evaluation".
* R: "quantum" in the title oversells.
* → The subtitle states that this is an evaluation.
* ✗ "advantage", "enhanced", "outperforms".

**2. Abstract.**
* The submitted abstract is frozen and is not rewritten (see `09_ABSTRACT_ALIGNMENT.md`). If the venue requires a
  full-paper abstract, it must keep every frozen number and add the multi-draw and finite-shot qualifiers.
* ✗ Anything that contradicts the frozen abstract's meaning.

**3. Introduction.**
* Q: why decision-level certification, and why attribution matters for QML.
* ✓ The A/B/C distinction, stated explicitly.
* E: the frozen-draw numbers; Stage 2 headline numbers.
* R: "another QML hype paper".
* → State the negative attribution result in the Introduction.
* ✗ "Quantum computing will transform drug discovery"; any advantage framing.

**4. Related work.**
* Q: what already exists.
* ✓ Quantum-evolution and graph-dynamics kernels; quantum reservoirs for molecules; quantum-kernel Δ-learning of a
  semiempirical method (J. Chem. Phys. 2026, DOI 10.1063/5.0336022 as recorded in the project's literature audit);
  QML-benchmarking critiques; conformal prediction in molecular ML and QML; classical Δ-ML.
* E: the project literature audits (QML, Stage 2, Stage 3). Every reference must be verified against its full text
  before submission.
* R: "prior-art overlap".
* → Concede the method family; claim only the evaluation and attribution combination.
* ✗ "first", "no previous work".

**5. Problem formulation.**
* Q: what certifying an isomer ordering means, relative to a reference.
* ✓ The formal definitions in §4 below.
* E: the code (`s1_qm9.py: evaluate`, `qml_eval.py: assess`).
* R: "correctness relative to G4(MP2) is not truth".
* → State this explicitly. Electronic G4(MP2) orderings.
* ✗ "chemically correct orderings".

**6. Method (QGD-Δ).**
* Q: what is computed.
* ✓ Fixed Hamiltonian; exact classical simulation; 144 statistics; RBF-KRR.
* E: `qgd.py`; Stage 1 §5–6.
* R: "is this QML?"
* → Classify it as a fixed simulated quantum feature map plus a classical learner.
* ✗ "trainable quantum model", "quantum kernel evaluated on a device", "molecular-pair representation".

**7. Certification framework.**
* Q: how validity is obtained.
* ✓ The guarantee P(∃ wrong certificate in a new graph) ≤ 7/144, marginal and per graph, under formula-graph
  exchangeability, for any TRAIN-fitted g.
* E: `S1Theory.lean` (abstract statement); Stage 1 §15.
* R: "the guarantee is marginal".
* → Say so.
* ✗ "QGD-Δ guarantees correctness"; "simultaneous across all graphs"; validity under distribution shift.

**8. Experimental design.**
* Q: which comparisons, which units and which statistics.
* ✓ The frozen design; the Stage 1 audit; the Stage 2 20-draw design.
* E: the protocols, labelled with the K9 caveat.
* R: "the test set was reused".
* → Disclose the research-programme reuse.
* ✗ The bare term "pre-registered".

**9. Main results.**
* Q: RQ1.
* ✓ The frozen-draw table with all six models.
* E: §1 of file 01.
* R: "is 0 vs 2 wrong meaningful?"
* → No (exact binomial p = 0.5).
* ✗ "more reliable" based on 0 vs 2.

**10. Quantum attribution.**
* Q: RQ2.
* ✓ MF, U0, ND24, C11, blocks, hybrids, low data, strata.
* E: Stage 1 a5; Stage 2 P1–P8.
* R: "absence of evidence ≠ evidence of absence".
* → Concede it: equivalence was not shown.
* ✗ "proved non-quantum"; "quantum correlations help".

**11. Robustness.**
* Q: RQ3.
* ✓ The 7 + 20 draws, both arms; re-splits; calibration bootstrap.
* E: Stage 1, Stage 2.
* R: "352 is cherry-picked".
* → Show the full distributions.
* ✗ Promoting the PD arm to the headline without labelling it.

**12. Finite-shot analysis.**
* Q: RQ4.
* ✓ Both protocols.
* E: a4; FS1/FS2.
* R: "worse than no Δ-model".
* → Yes; report it.
* ✗ Hardware claims.

**13. Discussion.**
* See file 04, §8.
* ✗ Unsupported mechanisms.

**14. Limitations.**
* See file 04, §9.

**15. Reproducibility.**
* See `08_REPRODUCIBILITY_AUDIT.md`.
* ✗ "fully reproducible" for the stochastic entries (246, 228, 321, 307).

**16. Conclusion.**
* ✓ A in the frozen evaluation; not robust under the original criterion; no B against strong learners; C not
  established; finite shots degrade certification.
* ✗ Any forward-looking advantage claim.

## 2. Introduction blueprint (10 paragraphs)

1. **Selective evaluation.** High-accuracy references (G4(MP2)-level composite methods) are expensive. Screening
   decisions often need only the *ordering* of candidates, so the expensive method should be spent only where a cheap
   method cannot settle that ordering. No drug-discovery hype.
2. **Ordering ≠ regression.** A pairwise ordering is a sign decision on an energy difference. Errors shared by both
   members of a pair cancel, so what matters is the *differential* error and its tail. Low MAE does not imply many
   valid ordering certificates. The evidence for this: in Stage 2, ρ(cert, test MAE) = −0.17 while ρ(cert, q̂) = −0.93.
3. **Approximate method plus reference.** GFN2-xTB is cheap. G4(MP2) on QM9 is the reference. Certification compares the
   corrected approximate gap with a calibrated, distribution-free bound, and refers the pair to the reference otherwise.
4. **Why differential-error (Δ) learning can help.** A learned correction of the per-molecule residual changes the
   approximate gap and the residual. The conformal layer keeps validity for any TRAIN-fitted correction, so a better
   correction can only change *efficiency*, i.e. the number of certificates.
5. **Why quantum-derived representations are interesting.** Graph-driven quantum dynamics yields a representation that
   depends on the whole bonding topology. The quantum-evolution-kernel and quantum-reservoir literature motivates
   testing it. The frame is: interesting enough to test, not expected to win.
6. **The attribution problem.** An improvement over a weak baseline does not show that the quantum component is
   responsible. Matched classical limits (mean field, non-interacting, no dynamics) and strong classical learners are
   needed. This reflects the QML-benchmarking literature in the project's audit.
7. **What QGD-Δ does.** It uses one qubit per heavy atom, an Ising-type graph Hamiltonian, exact classical simulation, a
   144-d per-molecule readout and RBF-KRR of the bond-corrected GFN2-xTB error, and plugs into the unchanged
   certification layer.
8. **What was tested.** A frozen primary evaluation; an independent reproduction and leakage audit; 7 + 20 training draws
   under two selection criteria; matched and ablation controls; finite-shot stress tests.
9. **Main findings** (A/B/C stated explicitly):
   * +65 certificates in the frozen evaluation;
   * not robust under the original criterion (257.5 ± 40.3 over 20 draws, vs 287);
   * robust only with decision-aligned selection (382.9 ± 25.8), which is not quantum-specific;
   * the mean-field control is indistinguishable, and equivalence is not established;
   * stronger classical learners reach 505–615;
   * finite shots push certification below the baseline.
10. **Contributions.** Contributions (i)–(iv) of `07_NOVELTY_AUDIT.md`, worded narrowly.

## 3. Methods blueprint: what must be reported (A–V)

| Item | Must report |
|---|---|
| A. Dataset | MultiXC-QM9 (figshare 20936530, md5 6696711d…54e0) inner-joined with QM9-G4(MP2) (figshare 7951892) on the QM9 index. 133,055 molecules; C/H/N/O/F; 1–9 heavy atoms; 0 dropped |
| B. Formula grouping | isomer = same formula, different RDKit canonical SMILES (stereo-agnostic); 617 formulas |
| C. Partition | formula-level hash split (seed 20260928): TRAIN 127 / CAL 219 / TEST 271 formulas; 34,610 / 52,532 / 45,913 molecules; graphs need ≥ 5 molecules → 143 CAL and 181 TEST graphs. P1 rule: ≤ 10 formula-seeded anchors, each paired with its most Morgan-2-Tanimoto-similar isomer, de-duplicated. 1,534 TEST edges (mean 8.48 per graph). State that the edges are a similarity-selected sample |
| D. Reference | AE_ref = AE_G4(MP2),0K + 0.9854·ZPE (Eh × 627.5095), i.e. an electronic G4(MP2) AE |
| E. GFN2-xTB | MultiXC values, eV × 23.0605. The independent tblite recomputation (K8) |
| F. Δ-target | b(x) = AE_xTB − AE_ref; r(x) = b(x) − ĉᵀz(x), with z = atom and bond counts plus rings and ĉ fitted on TRAIN. State the sign convention. Per-atom offsets cancel within pairs; bond-count differences occur in 14.2 % of TEST pairs |
| G. Molecular graph | RDKit heavy-atom graph; node labels (element, attached-H count); edge weights 1 / 1.5 / 2 / 3 (Kekulé/aromatic) |
| H. Qubit assignment | heavy atom index t ↔ qubit t; n = 1–9 (QM9) |
| I. Dynamics | H = (Ω/2)Σ X_u − Σ δ_u n_u + U Σ_E w_uv n_u n_v; δ_C,N,O,F = 0, 0.5, 1.0, 1.5; η = 0.25; Ω = U = 1; initial state \|0…0⟩; t ∈ {0.5, …, 4.0}. Exact `eigh` (n ≤ 10), complex128. State that the constants were fixed before the primary run, which is not independently verifiable |
| J. Features | per time: P_t(N = k), k = 0..9; element-mean ⟨n⟩ (C, N, O, F); bond-order-mean ⟨n_u n_v⟩ (4) → 144. Stored as float32 |
| K. Learner | TRAIN-standardised RBF-KRR; γ = m / median squared distance; 8,000-molecule TRAIN subsample (seed 20260929); 5-fold formula-grouped CV (MSE); grid m ∈ {0.25…4}, λ ∈ {10⁻³…1}; selected (0.25, 0.01). Disclose that the grid edge was hit (D2) |
| L. Conformal calibration | 10 pair descriptors ψ_e; log-linear scale σ_e fitted on TRAIN edges with 5-fold cross-fitted predictions; graph-max score; rank ⌈(n+1)(1−α)⌉ = 137 of n = 143 |
| M. Certification | §4 below |
| N. Mean-field control | product-state Bloch equations with a self-consistent field; RK4, dt = 0.005 (converged to 9 × 10⁻¹⁰); Poisson-binomial P(N = k); factorised ⟨n_u n_v⟩; identical everything else. Exact at U = 0 (unit test) |
| O. WL | subtree features, h = 3, on the same labelled weighted graph; document-frequency filter ≥ 5 (deviation D1, made before fitting); RBF kernel; same grid |
| P. Fingerprint | Morgan-2, 2,048 bits; Tanimoto^p kernel; same subsample and grid |
| Q. Gradient boosting | 217 RDKit descriptors + 1,024 Morgan counts; HistGradientBoosting (600 iterations, lr 0.1, 63 leaves, early stopping on a non-grouped random 10 %); full TRAIN; untuned |
| R. Hyper-parameters | grids for both stages; selection criteria MSE-CV (frozen), PD-CV (Stage 2 secondary), FIX (diagnostic); Cholesky-infeasibility rule (Stage 2 deviation 1) |
| S. Seeds | split 20260928; subsample and folds 20260929; Stage 1 redraws 20260929 + 100 + j; Stage 2 draws [20261001, 1, j]; shots [20261001, 3, S, r, i] (Stage 2) and [20260929, i, 7000 + r, S] (Stage 1 a4); recorded finite-shot run: **unseedable** (salted `hash`) |
| T. 20-draw design | 8,000-molecule draws from the TRAIN pool (they overlap); fixed CAL/TEST split; 8 representations × 2 arms; validity gate (mean coverage ≥ 0.93, pooled wrong rate ≤ 1 %); paired Wilcoxon over draws, Holm over 8; two-level bootstrap; δ = 15 |
| U. Finite shots | multinomial sampling of S shots per time point from the exact Born distribution; protocol (i) train and deploy on shots (Stage 1 a4: 13,974 molecules, 10 realisations); protocol (ii) exact training, shot deployment (FS1/FS2: 6,283 edge molecules); hyper-parameters copied from the ideal model |
| V. Statistics | §5 of `06_STATISTICS_AUDIT.md` |

## 4. Certification mathematics (verified against `s1_qm9.py: evaluate` and `qml_eval.py: assess`)

The atomisation-energy (AE) convention is used throughout; a larger AE means more stable. For an edge e = (i, k) inside a
formula graph G:

1. **Reference energy difference:** d_ref,e = AE_ref(i) − AE_ref(k). The certified ordering is sign(d_ref,e).
2. **Approximate (bond-corrected) difference:** d̂⁰_e = [AE_ℓ(i) − AE_ℓ(k)] − ĉᵀ[z(i) − z(k)].
3. **Predicted differential error:** Δĝ_e = g(i) − g(k), where g is the per-molecule Δ-model (B0: g ≡ 0).
   **Corrected gap:** d̂_e = d̂⁰_e − Δĝ_e.
4. **Residual (conformal score input):** ε_e = d̂_e − d_ref,e = (r_i − g_i) − (r_k − g_k). The code checks this
   identity to 5 × 10⁻¹³.
5. **Scale:** σ_e = exp(θ̂ᵀψ_e), with θ̂ = argmin Σ_TRAIN edges (log(|ε_e| + 0.1) − θᵀψ_e)², fitted on cross-fitted TRAIN-edge
   residuals.
6. **Graph score:** R_G = max_{e∈G} |ε_e| / σ_e.
7. **Calibration quantile:** q̂ = R_(⌈(n+1)(1−α)⌉) over the n = 143 CAL graphs, with α = 0.05, i.e. the 137th smallest.
8. **Simultaneous (within-graph) bound:** b_e = q̂ σ_e. If R_G ≤ q̂, then |ε_e| ≤ b_e for every e ∈ G.
9. **Certification condition:** certify e iff |d̂_e| > b_e. The decision uses no reference value.
10. **Incorrect certificate:** e is certified and not (sign d̂_e = sign d_ref,e and d_ref,e ≠ 0).
11. **Coverage.** Graph coverage is the fraction of TEST graphs in which every edge has |ε_e| ≤ b_e (Clopper–Pearson CI
    over 181 graphs). The **certification rate** is certified / 1,534.
12. **Guarantee.** If the CAL graphs and a new graph are exchangeable and (ĉ, g, θ̂) depend only on TRAIN, then
    P(∃ incorrect certificate in the new graph) ≤ 1 − 137/144 = 7/144 ≈ 0.049. This holds marginally over the
    calibration draw, per graph, and for any g.
13. **Expensive evaluations avoided.**
    * Edge level: the number certified.
    * Molecule level: 2,749 minus the number of distinct molecules in uncertified edges (the code's
      `reference_molecules_needed`).
    * This accounting does **not** count the calibration references (CAL portion) or the training references as a cost.
      Say so.

Notation rule: the paper uses exactly these symbols. Do not introduce a pair-level representation φ(i, k), a
"quantum uncertainty", or a calibrated quantity that the code does not compute.
