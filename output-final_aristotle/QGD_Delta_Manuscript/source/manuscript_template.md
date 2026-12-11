# Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation

[Author Name(s)] · [Affiliation(s)] · Corresponding author: [e-mail address]

*Working title. No record of the exact submitted title is stored in the project. The closest stored draft of the
historical conference abstract uses "Ranking" ("…Certified Isomer Energy Ranking…"); this manuscript uses the working
title with "Ordering". The two wordings have not been reconciled by the authors (see 03_FINAL_ABSTRACT.md).*

## Abstract

In hybrid quantum–classical screening, a reference calculation is needed only when a molecule's energy could change a
downstream decision. We study two-isomer ordering and ask whether a quantum-derived representation lets a fixed
certification procedure settle more orderings, and whether any gain is attributable to its quantum interaction
component. QGD-Δ represents each molecule by statistics of simulated interacting dynamics on its heavy-atom graph; a
kernel Δ-model predicts the GFN2-xTB error relative to G4(MP2); pair corrections enter an unchanged split-conformal
certification procedure (B0) certifying a pair only when its corrected gap exceeds a calibrated bound. On a held-out
QM9 split (181 formula groups, 1,534 pairs; classically simulated, no quantum hardware), B0 certified 287 pairs (2
incorrect) and QGD-Δ 352 (0 incorrect): +65 (95% graph-cluster CI [39, 92]; exact sign-flip Holm p = 4.39 × 10⁻⁶).
The gain was not attributable to the quantum component: mean-field certified 358 (QGD-Δ − MF = −6 [−26, 14],
p = 0.622; r = 0.85), and classical learners certified more (WL 523, fingerprint 505, gradient boosting 615 (4.3× more
data); fingerprint kernel under-covered). Across 20 draws QGD-Δ certified 257.5 ± 40.3 under validation-loss
selection (5/20 above B0) and 382.9 ± 25.8 under decision-aligned selection, which raised mean-field to 377.9 ± 58.6
at coverage 0.922 (< 0.95 gate), invalidating it. At 1,000 shots it fell below B0 in all three finite-shot setups; at
B3LYP/TZP it reversed (−24). QGD-Δ improved the pipeline in one frozen evaluation, but shows no quantum-specific
contribution; classical baselines certified more pairs.

**Keywords:** quantum machine learning; matched classical control; Δ-learning; split conformal prediction; isomer energy
ordering; selective escalation

## 1. Introduction

**Molecular energy ordering.** Many screening decisions in computational chemistry are comparisons: which of two isomers
is lower in energy, and hence which should be carried forward. High-accuracy electronic-structure methods can answer
such comparisons reliably but are too expensive to apply uniformly across a screening library.

**Approximate electronic-structure error.** Low-cost methods such as the semiempirical GFN2-xTB method [@bannwarth2019]
are fast, but their errors can be of the same order as isomer energy gaps. Whether a low-cost ordering can be trusted
depends on whether its predicted gap is larger than its possible error.

**Decision-level certification.** A certification procedure turns this observation into a resource-allocation rule: it
declares a low-cost ordering correct only when the predicted gap exceeds a calibrated error bound, and escalates the
remaining pairs to a reference calculation. The number of certified pairs then measures how many reference comparisons
are avoided, and the validity requirement is that certificates are rarely wrong. Split conformal prediction
[@vovk2005; @papadopoulos2002; @lei2018; @angelopoulos2023] provides such bounds with a finite-sample guarantee under
exchangeability.

**Δ-learning.** Δ-learning trains a model on the difference between a low-cost and a high-level property
[@ramakrishnan2015]. A Δ-model that predicts part of the low-cost error shrinks residuals and can therefore enlarge the
set of certifiable pairs without changing the certification rule.

**Quantum-derived representations.** Quantum machine learning (QML) has been proposed as a source of molecular
representations for such models. In graph-dynamics feature maps, a graph defines a Hamiltonian, and measurement
statistics of the resulting time evolution serve as features [@henry2021qek; @albrecht2023]. This study evaluates one
such proposal, QGD-Δ (quantum graph-dynamics Δ-learning): each molecule's heavy-atom graph defines a Hamiltonian of
interacting two-level systems, the measurement statistics of its simulated time evolution are that molecule's
features, a classical kernel Δ-model learns the low-cost error from these features, and the per-molecule predictions
are passed to an existing, unchanged certification procedure (Figure 1).

**Necessity of matched classical controls.** An improvement of a pipeline by a quantum-derived representation does not
by itself show that the quantum component is responsible. Classical learners given data can emulate certain quantum
models [@huang2021power], quantum kernel values can concentrate [@thanasilp2024], and a systematic benchmark reports
that tuned classical baselines were generally not outperformed by the QML models studied [@bowles2024]. Attribution
therefore requires a classical control that shares everything except the quantum interaction component, passed through
the identical pipeline.

**Research question.** *Does a quantum-derived graph-dynamics representation improve decision-level certification of
molecular isomer energy ordering, and can any observed improvement be attributed specifically to the quantum
interaction component rather than to generic representation or classical learning effects?* Both parts are
falsifiable: the first fails if QGD-Δ does not certify more pairs than the original procedure at the nominal validity
level; the second fails if a matched classical approximation of the same Hamiltonian, or a model without the
interaction term, achieves the same gain.

This paper is a matched-control empirical evaluation. Its contributions are:

1. a decision-level evaluation of a quantum-derived graph-dynamics representation inside an unchanged split-conformal
   certification procedure for isomer energy ordering, with correctness defined relative to an electronic G4(MP2)
   reference;
2. a matched classical control — a mean-field approximation of the same Hamiltonian with identical features, kernel,
   training data and decision layer — together with interaction-off, descriptor and established classical baselines;
3. a separation of the evidence into improvement over the original pipeline, comparison with classical controls,
   quantum-specific attribution, training-draw variability, finite-shot behaviour and reference-method dependence;
4. a reproducibility package that reproduces or verifies the reported numerical results, tables and figures from the
   provided scripts and stored result artifacts, and records the provenance of each value.

The study makes no claim of quantum computational advantage, no claim about quantum hardware, and no claim of
superiority over classical methods.

## 2. Related work

**Δ-learning and reference data.** Δ-learning trains a model on the difference between a low-cost and a high-level
quantum-chemical property [@ramakrishnan2015]. We use the QM9 set of small organic molecules [@ramakrishnan2014],
G4(MP2) energies computed for the QM9 molecules [@narayanan2019chemsci] with the G4(MP2) composite method
[@curtiss2007g4mp2], and approximate-level energies, including GFN2-xTB [@bannwarth2019], from the MultiXC-QM9 data set
[@nandi2023].

**Uncertainty quantification and conformal prediction.** Calibrated uncertainty for molecular property prediction has
been studied extensively [@hirschfeld2020; @pernot2022]. Conformal prediction [@vovk2005] and its split (inductive)
variant [@papadopoulos2002; @lei2018; @angelopoulos2023] give finite-sample, distribution-free coverage under
exchangeability. Our calibration unit is a formula graph rather than a single pair, which relates the procedure to
conformal prediction for grouped data [@dunn2023]. The certification layer itself is unchanged from earlier work on the
same data within this project and is not a contribution of this paper.

**Graph-dynamics quantum feature maps.** Graph-dependent Hamiltonian evolution with measured observables has been used
to build graph kernels [@henry2021qek] and executed on a neutral-atom processor [@albrecht2023]; node attributes have been
encoded as local detunings [@rydbergattr2025]; and fixed quantum dynamics have been used as a molecular representation
with a classical read-out [@qrc2024]. More generally, quantum states can serve as feature maps for kernel methods
[@schuld2019; @havlicek2019]. Projected quantum kernels can be matched by classical learners given data
[@huang2021power], quantum kernel values can concentrate [@thanasilp2024], and a systematic benchmark found that tuned
classical baselines were generally not outperformed [@bowles2024]. A quantum-kernel Δ-learning correction of a
semiempirical method has also been reported [@kautish2026].

**Positioning.** QGD-Δ combines known components: a graph-dynamics feature map of the kind above, a classical kernel
ridge Δ-model and an existing conformal certification layer. The contribution claimed here is limited to the evaluation
design — the decision-level endpoint, the matched mean-field and interaction-off controls passed through an identical
pipeline, and the separation of pipeline improvement from quantum attribution — and not to the feature map, the learner
or the certification procedure. The generalizable lesson is that a quantum representation of molecular graphs should be
evaluated at the decision level against product-state and data-matched classical controls before any advantage is
attributed to its quantum part; this study provides a worked template and a concrete instance in which that attribution
fails. The literature comparison rests on the references listed; no systematic review was
performed, and the verification level of each reference (full text of an openly available version, metadata only, or
not verifiable) is recorded in 07_FINAL_REFERENCE_AUDIT.md.

## 3. Methods

**Problem formulation.** Let 𝒢 be a set of formula graphs. The nodes of a graph G are molecules with the same
molecular formula; its edges e = (i, k) are isomer pairs. Energies are atomisation energies (AE), so a larger AE means a
more stable isomer. For every edge the reference gap is d_ref,e = AE_ref(i) − AE_ref(k). A predicted ordering is correct
when sign(d̂_e) = sign(d_ref,e) and d_ref,e ≠ 0. A certification procedure observes only low-cost information and
outputs, for every edge, "certify" (the low-cost ordering is declared correct) or "escalate" (a reference calculation is
required). The objective is to maximise the number of certified edges subject to a validity constraint: with
probability at least 1 − α, a new formula graph contains no incorrect certificate. The decision-level endpoint is the
number of certified test edges at α = 0.05, reported together with the number of incorrect certificates and the
empirical graph coverage.

### 3.1 Dataset

MultiXC-QM9 [@nandi2023] was inner-joined with the QM9-G4(MP2) data [@narayanan2019chemsci] on the QM9 index, giving
133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (no molecule dropped). Isomers are molecules with the
same formula and different RDKit canonical SMILES strings. These strings are written by RDKit with its default settings (isomeric
SMILES), which keep the stereochemical marks of the input SMILES, so the comparison is stereo-aware: two molecules whose
SMILES differ only in stereochemical marks are treated as different isomers. A formula enters the certification graphs if it
has at least five molecules. In each graph at most ten anchor molecules are drawn (seeded by the formula), each anchor
is paired with its most similar isomer by Morgan-2 Tanimoto similarity, and duplicate pairs are removed. The test set
therefore contains a similarity-selected sample of isomer pairs, not all isomer pairs (Table 1).

### 3.2 Molecular graph representation

For each molecule x, the RDKit heavy-atom graph is built from its SMILES. Nodes are heavy atoms labelled by element and
attached-hydrogen count (explicit hydrogens are folded into this count); edges are bonds weighted by bond order,
w_uv = 1, 1.5, 2 or 3 for single, aromatic, double and triple bonds. **Each molecule receives its own representation;
no pair-level representation is used.** Pair quantities are formed only afterwards, as differences of per-molecule
predictions (Section 3.8).

### 3.3 Reference electronic-structure calculations

No new electronic-structure calculation was performed; all energies come from the published data sets. The reference
is an electronic G4(MP2) atomisation energy, AE_ref = [AE_G4(MP2),0K + 0.9854 · ZPE] × 627.5095 kcal/mol: the 0 K
G4(MP2) atomisation energy [@curtiss2007g4mp2; @narayanan2019chemsci] with the scaled B3LYP zero-point energy added
back. All statements about correct orderings are relative to this electronic G4(MP2) reference, not to experiment. For
the external set X2 the reference is W1-F12 [@karton2012c8h8; @karton2012w1f12].

### 3.4 GFN2-xTB error target

The primary low-cost level is GFN2-xTB [@bannwarth2019] as distributed in MultiXC-QM9 (eV × 23.0605 = kcal/mol).
Secondary levels are PBE/SZ, PBE/DZP and B3LYP/TZP from the same source. For each molecule x the low-cost error is
b(x) = AE_level(x) − AE_ref(x). A linear correction ĉᵀz(x), with z(x) containing atom counts, bond counts by order and
the ring count, is fitted on TRAIN molecules; the Δ-learning target is the bond-corrected error r(x) = b(x) − ĉᵀz(x).

As a check that the stored GFN2-xTB values correspond to the intended method, an earlier classical analysis of the same
data compared an independent GFN2-xTB recomputation (tblite) with the MultiXC values on 34,593 TRAIN-formula molecules.
After centring the energies within each formula, the median absolute per-molecule difference is 0.0016 kcal/mol (RMS
0.021 kcal/mol). This is a per-molecule, within-formula-centred statistic, not a pair-gap statistic.

### 3.5 QGD representation

One qubit is assigned to each heavy atom (1–9 qubits on QM9; up to 14 for the external set X1). The qubit state |1⟩ of
atom u is read as an excitation with occupation operator n_u = (1 − Z_u)/2. The initial state is |0…0⟩. All quantum
quantities were obtained by exact classical state-vector simulation; no quantum hardware and no hardware noise model
were used. QGD-Δ is a quantum-derived feature map followed by a classical learner; nothing quantum is trained.

### 3.6 Hamiltonian and dynamics

The Hamiltonian of molecule x is

H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_(u,v)∈E w_uv n_u n_v,

with atom-dependent detuning δ_u = δ_el(u) + η · nH(u), δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, drive
Ω = 1 and interaction strength U = 1. These constants are fixed in the analysis protocol and were not tuned on data.
For up to ten qubits the state is evolved exactly by dense diagonalisation of H (complex128); for larger graphs (X1
only) a sparse Krylov matrix exponential is used. The state is read out in the Z basis at eight times
t ∈ {0.5, 1.0, …, 4.0}.

### 3.7 Feature extraction

At each time t the feature vector contains (i) the excitation-number distribution P_t(N = k), k = 0, …, 9, with
N = Σ_u n_u; (ii) the element-resolved mean excitation ⟨n_u⟩ averaged over the atoms of each element C, N, O and F (0 if
the element is absent); and (iii) the bond-order-resolved mean ⟨n_u n_v⟩ averaged over the bonds of each order 1, 1.5, 2
and 3 (0 if absent). This gives 18 features per time and 144 features per molecule. In the noiseless analyses these
quantities are computed from the exact Born distribution; in the finite-shot analyses they are computed from sampled
bit strings (Section 3.15).

### 3.8 Δ-learning

All kernel models (QGD-Δ, mean-field, Weisfeiler–Lehman, fingerprint) are kernel ridge regressions of r(x) trained on
the same seeded subsample of 8,000 TRAIN molecules (seed 20260929). Features are standardised with training statistics;
for RBF kernels K(x, x′) = exp(−γ ‖φ̃(x) − φ̃(x′)‖²) with γ = m / (median squared training distance). A separate Δ-model is
fitted for the error target of each low-cost level. The pair correction for edge e = (i, k) is the difference of
per-molecule predictions, Δĝ_e = g(i) − g(k).

### 3.9 Mean-field control

The matched control (MF) is a mean-field (product-state) approximation of the dynamics generated by the same
Hamiltonian. Each atom's qubit is represented by a Bloch vector S_u that evolves as dS_u/dt = B_u × S_u with
B_u = (Ω, 0, h_u) and self-consistent local field h_u = δ_u − U Σ_v w_uv ⟨n_v⟩, where ⟨n_v⟩ = (1 − S_v,z)/2 are the
current neighbour occupations; the equations are integrated with a fourth-order Runge–Kutta scheme (dt = 0.005) from
S_u = (0, 0, 1). The same 144 features are computed from the product state: P_t(N = k) is the Poisson-binomial
distribution of the single-qubit occupations, and ⟨n_u n_v⟩ is factorised as ⟨n_u⟩⟨n_v⟩. Graph, parameters, times,
feature definitions, kernel, training subsample, hyper-parameter grid and decision layer are identical to QGD-Δ.
Mean-field and exact dynamics coincide at U = 0, which is checked by a unit test. Within this feature map, the
difference between QGD-Δ and MF therefore isolates the effect of correlations beyond the product-state approximation.

Further controls address the interaction term and the dynamics: QGD with the interaction switched off (U0, U = 0);
descriptor models without dynamics (C11, composition and bond-count descriptors; in Stage 2 also a 24-feature
no-dynamics descriptor set ND24 and the hybrids C11 ⊕ Q, C11 ⊕ MF and C11 ⊕ U0, where ⊕ denotes feature concatenation);
and shuffled-label and random-feature controls, which use the QGD-Δ pipeline with permuted training targets or
graph-independent features.

### 3.10 Classical baselines

* **B0** — the frozen certification procedure without a Δ-model (g ≡ 0).
* **WL** — Weisfeiler–Lehman subtree features (h = 3) [@shervashidze2011] of the same labelled weighted graph,
  restricted to labels present in at least five subsample molecules (a computational deviation recorded before any model
  was fitted), with an RBF kernel and the same grid.
* **Fingerprint kernel** — Morgan-2 fingerprints [@rogers2010] (2,048 bits) with the kernel K = Tᵖ, where T is the
  Tanimoto similarity and the exponent p ∈ {1, 2, 3, 4, 6} plays the role of the bandwidth; same subsample and ridge
  grid.
* **Gradient boosting** — histogram gradient boosting [@pedregosa2011] on 217 RDKit 2-D descriptors and 1,024 Morgan count
  features with fixed settings (600 iterations, learning rate 0.1, 63 leaves, early stopping on a random 10% split),
  trained on all 34,610 TRAIN molecules, i.e. about 4.3 times more training data than the 8,000-molecule subsample of
  every kernel model. The protocol chose this so as not to weaken the strongest classical baseline; it is not a
  data-matched comparison, and its settings were not tuned.

### 3.11 Conformal certification

The certification layer is the frozen procedure B0, applied unchanged to the Δ-corrected gaps. For an edge e = (i, k):

1. bond-corrected low-cost gap d̂⁰_e = [AE_level(i) − AE_level(k)] − ĉᵀ[z(i) − z(k)];
2. corrected gap d̂_e = d̂⁰_e − Δĝ_e and residual ε_e = d̂_e − d_ref,e;
3. scale σ_e = exp(θ̂ᵀψ_e) from ten pair descriptors ψ_e, with θ̂ fitted on TRAIN edges by least squares of
   log(|ε_e| + 0.1), using five-fold cross-fitted Δ-predictions (no in-sample residuals);
4. graph score R_G = max_(e∈G) |ε_e| / σ_e and calibration quantile q̂ = the ⌈(n + 1)(1 − α)⌉ = 137th smallest score of
   the n = 143 CAL graphs (α = 0.05);
5. bound b_e = q̂ σ_e; **certify e if and only if |d̂_e| > b_e**. The decision uses no reference value of a TEST
   molecule.

If the CAL graphs and a new graph are exchangeable and ĉ, g and θ̂ depend only on TRAIN data, then P(R_G ≤ q̂) ≥ 137/144.
On that event every edge of the new graph satisfies |ε_e| ≤ b_e, so every certificate in the graph is correct; hence the
probability that a new graph contains an incorrect certificate is at most 7/144 ≈ 0.049 [@lei2018; @angelopoulos2023].
The guarantee is marginal over the calibration draw and holds for any Δ-model g. Graph coverage is the fraction of TEST
graphs in which all edges satisfy |ε_e| ≤ b_e, with an exact Clopper–Pearson interval [@clopper1934]. Figure 2b shows the certification rule on the QGD-Δ test pairs.

### 3.12 Data splitting

Formulas were assigned to TRAIN, CAL and TEST by a seeded formula-level split (seed 20260928): 127 formulas / 34,610
molecules (TRAIN), 219 / 52,532 (CAL) and 271 / 45,913 (TEST). This gives 143 CAL graphs (1,197 pairs), 181 TEST graphs
(1,534 pairs over 2,749 distinct molecules) and 742 TRAIN pairs in 88 graphs, which are used only to fit the scale model
and, in Stage 2, for decision-aligned model selection. Because the split is at the formula level, no molecule, formula
or isomer pair occurs in more than one partition (Figure 2a). The TEST split had been used by earlier stages of the project
(Section 9).

### 3.13 Hyperparameter selection

In the frozen evaluation, the bandwidth multiplier m ∈ {0.25, 0.5, 1, 2, 4} (fingerprint kernel: exponent p) and the
ridge λ ∈ {10⁻³, 10⁻², 10⁻¹, 1} were selected by five-fold formula-grouped cross-validation of the per-molecule
mean-squared error (MSE-CV). At GFN2-xTB, QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and
the fingerprint kernel (p, λ) = (1, 0.001); every selected bandwidth parameter lies on the lower edge of its grid
(Section 9). The grid is small, and gradient boosting was not tuned.

In Stage 2 (repeated training draws, Section 5), eight representations (Q, MF, U0, ND24, C11 and the three C11 hybrids)
were tuned on a common extended grid (m ∈ {2⁻⁶, …, 2¹}, λ ∈ {10⁻⁵, …, 1}) with the same folds, under two selection
criteria computed from the same fold fits: validation-loss selection (MSE-CV, the frozen criterion; primary) and
decision-aligned selection (PD-CV; secondary), which minimises the pooled squared error of the pair-residual
differences on the 742 TRAIN isomer pairs whose formula is held out. PD-CV targets the quantity on which certification
depends, the within-pair difference g(i) − g(k), and uses TRAIN data only. A validity gate required mean graph coverage
≥ 0.93 and a pooled incorrect-certificate rate ≤ 1%.

### 3.14 Statistical analysis

Paired comparisons use the formula graph as the unit. For graph g let d_g be the difference in the numbers of
certificates of two models; the statistic is Σ_g d_g over the 181 graphs, and the p-value comes from a two-sided
sign-flip (randomisation) test of symmetry of d_g about zero. Holm adjustment [@holm1979] covers the five comparators
{B0, WL, fingerprint kernel, gradient boosting, MF} at each energy level. Confidence intervals are graph-cluster
percentile bootstrap intervals (10⁴ resamples).

*p-value provenance.* The original analysis used 10⁴ random sign vectors with an add-one estimate, whose smallest
attainable value is 1/10,001; with Holm adjustment over five comparators this gives 0.0005, the value reported in the
historical conference-abstract draft. For this paper the null distribution was enumerated exactly over all 2^m sign
patterns of the m graphs with d_g ≠ 0. For QGD-Δ − B0 the exact raw p-value is 2.2 × 10⁻⁶ and the Holm-adjusted value
is 4.39 × 10⁻⁶. Both values come from the same test statistic and the same data; the historical value is the
Monte-Carlo resolution limit and therefore an upper bound, and the exact value replaces it. The conclusion is unchanged.
Tables 2 and 6 report both values, labelled.

All frozen-evaluation inference is conditional on the training subsample and the split. Stage-2 contrasts are paired
over draws (draw-bootstrap intervals, Wilcoxon signed-rank tests, Holm over eight pre-specified contrasts, equivalence
margin δ = 15 certificates). The difference between 0 and 2 incorrect certificates is reported descriptively (exact
binomial p = 0.5) and carries no inferential weight.

**Protocol status.** The analysis protocol of the frozen evaluation and the protocol of the repeated-draw study (Stage 2)
each state that they were written before the corresponding runs. The repository history available to us is a single
squashed commit, so the order of writing cannot be independently verified, and the study is not described as formally
preregistered. Analyses designed after the frozen result was known — the seven training-subsample redraws, the 200
CAL/TEST re-splits, the calibration bootstrap, the C11 and interaction-off diagnostics and finite-shot setup A — are
labelled post hoc. The Stage-2 analyses (repeated draws, setup C, low-data regime, strata, instability diagnostics) are
pre-specified in the Stage-2 protocol, subject to the same verification caveat.

### 3.15 Finite-shot evaluation

Finite-shot features were obtained by multinomial sampling of S shots per evolution time from the exact Born
distribution of the noiseless state; no hardware noise model was used. Three setups answer different questions and are
reported separately; their numbers are never pooled.

* **Setup A — trained and deployed on shot-estimated features (post hoc).** The 8,000 training molecules and all
  certification-edge molecules receive shot-estimated features (S = 1,000); the kernel model is refitted on these
  features with the hyper-parameters of the noiseless model; 10 seeded realisations (seed policy
  [20260929, i, 7000 + r, S], i = molecule index, r = realisation). This is a seeded re-run of the protocol behind the
  single historical value of 246 certificates in the conference-abstract draft, whose sampler seed depended on Python's
  salted string hash and cannot be regenerated.
* **Setup B — frozen model trained on exact features, deployed on shot-estimated features.** The recorded frozen QGD-Δ
  model is applied to shot-estimated features of the edge molecules; S = 1,000 (20 realisations) and S = 10,000 (10
  realisations); seed policy [20261001, 3, S, r, i].
* **Setup C — each Stage-2 training draw's exact-feature model deployed on shot-estimated features (pre-specified
  Stage-2 experiment FS2).** For each of the 20 training draws j, that draw's model trained on exact features is applied
  to one realisation of 1,000-shot features of the edge molecules; seed policy [20261001, 3, 1000, 1000 + j, i]. QGD-Δ
  and C11 ⊕ Q are evaluated under both selection criteria.

In setups B and C only model training uses exact features: the kernel model is fitted on exact features of the 8,000
training molecules. Every certification-edge molecule receives shot-estimated features of the same realisation —
TRAIN-edge molecules for the cross-fitted scale model, CAL-edge molecules for calibration and TEST-edge molecules for
deployment — so calibration and deployment both use sampled features. Calibration and
deployment are therefore treated identically, and the exchangeability assumption of Section 3.11 holds in setups B
and C under the same conditions as in the noiseless evaluation: g, ĉ and θ̂ depend only on TRAIN data (θ̂ on the
shot features of TRAIN-edge molecules); each molecule's shot features come from its own seeded stream indexed by the
molecule, so the sampling noise is generated identically and independently for CAL and TEST molecules; and CAL and
TEST graphs come from the same formula-level split. The mismatch between exact training features and sampled
features is a shift between TRAIN and CAL ∪ TEST, which the guarantee allows because it holds for any Δ-model g; it
reduces the number of certificates, not the validity of the bound. The guarantee bounds the probability that a TEST
graph contains an incorrect certificate, not the fraction of certificates that are incorrect, so the high
incorrect-certificate rates of Section 6 do not contradict it; the mean graph coverages (setup B 0.946 at 1,000 and
0.967 at 10,000 shots; setup C 0.951–0.960, Table 5c) are consistent with the nominal 137/144 ≈ 0.951.

## 4. Results

### 4.1 Primary certification results

Table 2 and Figure 3 give the frozen evaluation at GFN2-xTB. The original certification procedure B0 certified 287 of
1,534 pairs with 2 incorrect certificates. With the QGD-Δ correction the same procedure certified 352 pairs with no
incorrect certificate: +65 certificates (95% CI [39, 92]; more certificates in 67 graphs, fewer in 23; exact raw
p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶; historical Monte-Carlo Holm p = 0.0005). Graph coverage was 0.934 for B0
and 0.961 for QGD-Δ. The number of TEST molecules still requiring a reference calculation fell from 2,256 to 2,155 of
2,749 and the pair-residual MAE from 3.39 to 2.72 kcal/mol, while the median bound rose from 10.56 to 11.49 kcal/mol.
The bound scales with the fitted per-pair scale σ_e, whereas the Δ-correction raises |d̂_e| by more, so certificates
increase although the median bound also rises. This is an improvement of the original pipeline in the frozen
evaluation, conditional on one training subsample and one split (Sections 5 and 7).

### 4.2 Matched mean-field result and quantum-attribution controls

Table 3 compares QGD-Δ with the controls. The mean-field approximation of the same Hamiltonian certified 358 pairs (0
incorrect; graph coverage 0.928), six more than QGD-Δ (QGD-Δ − MF = −6, 95% CI [−26, 14], exact Holm p = 0.622). The
per-molecule predictions of the two models correlated at r = 0.85 (molecule level, 2,749 molecules), and their pair
differences at r = 0.73 (pair level, 1,534 pairs).

QGD with the interaction switched off (U = 0) certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]),
with graph coverage 0.928; in Stage 2 the interaction-off model failed the coverage gate (Table 4). Removing the
interaction therefore did not reduce the certificate count, but the interaction-off count is not a comparison at the
nominal validity level. The composition and bond-count model C11 certified 353 (2 incorrect). The shuffled-label and
random-feature controls certified 200 (3 incorrect) and 208 (2 incorrect), below B0, so the gain requires informative
features. A kernel–target alignment audit gave 0.041 for QGD-Δ, 0.043 for MF, 0.044 for WL and 0.089 for the fingerprint
kernel. No gain attributable to the quantum component was detected. The non-significant difference from MF is not
evidence of equivalence.

### 4.3 Classical controls and methodological asymmetries

The classical baselines certified more pairs than QGD-Δ: WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and
gradient boosting 615 (0 incorrect); the differences from QGD-Δ were 171 [141, 201], 153 [124, 181] and 263 [229, 298]
certificates, with exact Holm p < 10⁻¹⁹ in each case. These comparisons carry the following documented asymmetries:

* **Validity.** The fingerprint kernel under-covered on this split (graph coverage 0.906, Clopper–Pearson interval
  [0.854, 0.944], upper limit below 0.95; mean over 200 CAL/TEST re-splits 0.952), so its count is not a comparison at
  the nominal validity level on this split.
* **Training-data size.** Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel
  models, with untuned fixed settings.
* **Hyper-parameter grid.** All kernel models used the same small grid, and every selected bandwidth parameter lay on
  its lower edge (Section 3.13).
* **Feature coverage.** WL features were restricted to labels present in at least five subsample molecules; the
  fingerprint uses 2,048 folded bits.
* **Draw coverage.** The classical baselines were evaluated on the frozen training draw and over 200 CAL/TEST re-splits
  with the frozen models, but not over the 20 Stage-2 training draws.

WL is data-matched and valid on this split (coverage 0.961) and still certified 171 more pairs than QGD-Δ. Over the 200
CAL/TEST re-splits it certified 536.6 pairs on average with a mean of 0.005 incorrect certificates per split; gradient
boosting and the fingerprint kernel certified 614.1 and 482.6 on average.

### 4.4 Feature-block ablations

In single-block ablations (Table 6, panel B and Supplementary S3), QGD-Δ certified 76 pairs with the excitation-number
block only, 349 with the element block only and 307 with the bond-order block only; the corresponding mean-field values
were 230, 302 and 299. QGD-Δ exceeded its mean-field counterpart with the element and bond-order blocks and fell well
below it with the excitation-number block. These are single-split comparisons without an inferential test.

## 5. Training-draw analysis

Four analyses of training-draw dependence are distinguished (Table 4, Table 4b, Figure 4):

1. **Original (frozen) evaluation.** One training subsample (seed 20260929), frozen grid, MSE-CV selection: QGD-Δ 352,
   MF 358 (Section 4).
2. **Seven post-hoc training redraws (frozen grid, MSE-CV).** QGD-Δ certified 352, 335, 272, 233, 136, 257 and 252
   (mean 262.4 ± 71.1; above B0 in 2 of 7) with 0, 0, 5, 2, 1, 0 and 1 incorrect certificates; MF certified 358, 319,
   316, 328, 376, 366 and 200 (above B0 in 6 of 7). All seven draws are reported.
3. **Stage 2, validation-loss selection (primary).** Over 20 pre-specified draws (seeds [20261001, 1, j], j = 0, …, 19;
   the subsamples overlap; CAL/TEST split fixed), QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in
   only 5 of 20 draws; the frozen count of 352 lies above the whole Stage-2 range. MF certified 275.3 ± 75.4.
4. **Stage 2, decision-aligned selection (secondary).** QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of
   20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9]). The same rule raised MF to
   377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922), and also raised the C11 ⊕ Q and C11 ⊕ MF
   hybrids (403.4 ± 57.8 and 418.8 ± 59.2).

The paired QGD-Δ − MF contrast was inconclusive under both criteria (−17.8 under validation-loss and +4.95 under
decision-aligned selection). Interaction-off models certified more pairs than QGD-Δ (Q − U0: −180.25 and −46.2;
C11 ⊕ Q − C11 ⊕ U0: −120.35 and −53.9), although the U0 model itself failed the coverage gate under both criteria. Under
validation-loss selection QGD-Δ certified fewer pairs than C11 (−67.10); under decision-aligned selection it certified
more (+54.75), but the mean-field features gave a comparable result. The pre-specified Stage-2 decision rule returned
status E (evidence insufficient for a quantum-specific contribution).

**The decision-aligned result is a property of the model-selection rule**, applied identically to all representations;
it is not evidence of a quantum-specific improvement. Under this rule the QGD-Δ bandwidth lay on the lower edge of the
extended grid in 95% of draws (0% under validation-loss selection).

**Variability diagnostics (Table 4b).** Fixing the hyper-parameters at their modal values barely reduced the
between-draw standard deviation (ratio 0.91 [0.73, 1.03]); the test certificate count varied by 359 on average across
the six ridge values at the selected bandwidth (diagnostic only, never used for selection); and the within-draw standard
deviation from resampling the 143 calibration graphs (53.4) was at least as large as the across-draw standard deviation
(40.3). The variability is therefore not explained by hyper-parameter selection alone, and the size of the calibration
set contributes at least as much variance as the training draw.

Combining the two stored variance sources as if independent (draw variability from the 20 draws; the
calibration-resampling distribution from its stored moments), the approximate joint distribution of QGD-Δ − B0 is
centred near zero with about half of its mass at or below zero under validation-loss selection. This is a sensitivity
approximation, not a nested inference (limitation 12).

## 6. Finite-shot analysis

Table 5, Table 5c and Figure 5 report the three setups separately. All values below are at 1,000 shots per evolution
time unless stated otherwise; the noiseless frozen reference is 352 certificates and B0 is 287.

*Setup A (trained and deployed on shot-estimated features; post hoc; 10 seeded realisations).* QGD-Δ certified
242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10
realisations. The historical single value of 246 in the conference-abstract draft is not regenerable because its
sampler seed depended on Python's salted string hash; it lies within the setup-A range and is reported only as a
historical value, not as a result of this paper.

*Setup B (frozen exact-feature model deployed on shot-estimated features; seeded).* QGD-Δ certified 19.15 ± 7.8 pairs
over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%), and 39.9 ± 15.4 over 10
realisations at 10,000 shots (24 incorrect, 6.0%). As an engineering check outside the protocol, a single realisation
with 100,000 shots in the same code path gave 131 certificates (1 incorrect).

*Setup C (each Stage-2 draw's exact-feature model deployed on one 1,000-shot realisation; pre-specified; 20 draws).*
QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss
selection and 19.6 ± 9.7 (range 5–34; 48 incorrect, 12.2%) under decision-aligned selection; C11 ⊕ Q certified
11.7 ± 6.1 (20.2% incorrect) and 16.8 ± 7.4 (14.6%). All 20 draws fell below B0 in every arm.

A model trained on exact features does not transfer to shot-estimated features at these shot counts (setups B and C),
and its certificates then have incorrect-certificate rates far above the 1% gate. Retraining on shot-estimated features
(setup A) kept the incorrect-certificate rate low but did not restore the certificate count.

## 7. Robustness and secondary analyses

### 7.1 Reference-method dependence: secondary low-cost levels

Table 6 (panel A) applies the same representations, training subsample, grid and split to the secondary levels, with
the Δ-model fitted to each level's error target. The QGD-Δ − B0 difference was +25 [9, 42] at PBE/SZ (exact Holm
p = 0.0093) and +52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵), but reversed at B3LYP/TZP: −24 [−45, −3] (p = 0.037), with
QGD-Δ certifying 806 pairs against 830 for B0. The mean-field control certified at least as many pairs as QGD-Δ at every
level (QGD-Δ − MF: −8, −19 and −45 at PBE/SZ, PBE/DZP and B3LYP/TZP). The pipeline improvement therefore depends on the
low-cost method and is not a general property of the representation. All four analyses use the same electronic G4(MP2)
reference; dependence on the choice of reference method was not assessed on the main data.

### 7.2 Split and calibration resampling and external sets

Over 200 CAL/TEST re-splits with the frozen models, QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF 338 ± 37 (QGD-Δ − MF
mean +41.7, 2.5–97.5% range [−35.1, 110.1]); this analysis is post hoc and conditional on the frozen training subsample,
on which QGD-Δ had its most favourable count, and it is not reproduced across training draws (Section 5). A
calibration-graph bootstrap gave QGD-Δ − B0 +93 [−25, 244] and QGD-Δ − MF −2 [−118, 115]. These intervals measure
different uncertainty sources from the graph-cluster bootstrap of Section 4.1 ([39, 92], which resamples formula graphs
within the frozen TEST set): the calibration-graph bootstrap resamples CAL graphs with replacement and propagates
calibration-sample uncertainty, while the 200 CAL/TEST re-splits above propagate split-allocation uncertainty; none of
them invalidates or replaces the others. On external set X1 (40
graphs, 79 pairs, 10–14 heavy atoms), QGD-Δ certified 3 pairs and B0 4 (MF 17 with 2 incorrect and coverage 0.75; WL 8;
fingerprint 7; gradient boosting 11), too few for a conclusion. On X2, a single C8H8 graph with W1-F12 reference, QGD-Δ
certified 211 (1 incorrect) and B0 180 (2 incorrect), with MF 403 (8 incorrect), WL 552, fingerprint 535 and gradient
boosting 531.

### 7.3 Low-data regime and molecular strata (pre-specified)

In the low-data experiment (Table 6c; 20 nested subsets of 800, 2,000 and 4,000 training molecules), the QGD-Δ − MF
contrast was never supported: it was inconclusive at five of the six size × criterion combinations and negative at
n = 4,000 under validation-loss selection (−59.8 [−97, −22], Holm p = 0.032). QGD-Δ − C11 was supported at all three
sizes under decision-aligned selection, but because QGD-Δ − MF was not, the pre-specified criterion for a
quantum-specific low-data benefit was not met. Across five molecular-class strata (Table 6d; validation-loss
selection), the QGD-Δ − MF point estimate was negative in every stratum and no stratum met the pre-specified support
criterion.

### 7.4 Dataset and feature-map scope

QM9 molecules have at most nine heavy atoms (C, H, N, O, F), so every QGD feature on the main data is exactly
computable on a classical computer; the feature-map constants were fixed a priori and not varied; and the readout is
limited to Z-basis statistics at eight times. These choices bound what the study can say about other molecules, other
Hamiltonians or regimes that are hard to simulate classically (Section 9).

## 8. Discussion

**1. What does the study establish?** In the frozen evaluation, adding the QGD-Δ correction to the original
certification procedure increased the number of certified pairs from 287 to 352 without incorrect certificates and
reduced the number of test molecules requiring a reference calculation from 2,256 to 2,155. This is a pipeline
improvement over the original certification framework on one training subsample and one split, at GFN2-xTB.

**2. What does it not establish?** It does not establish a quantum-specific contribution, an improvement that holds
across training draws under the pre-specified selection rule, an improvement at every low-cost level, usefulness under
finite-shot measurement, or any statement about quantum hardware or quantum computational advantage. The quantum
features of these molecules were computed exactly on a classical computer.

**3. What does the mean-field comparison imply?** A mean-field approximation of the same Hamiltonian, passed through
the identical pipeline, certified as many or more pairs at every level (358 versus 352 at GFN2-xTB), the two models'
predictions were strongly correlated (r = 0.85 per molecule), and the Stage-2 contrasts, the low-data experiment and the
strata found no supported QGD-Δ − MF difference. Within this feature map, correlations beyond the product-state
approximation did not contribute detectably to certification. Because the frozen difference is not significant and
equivalence was not established, a small effect in either direction cannot be excluded; the post-hoc CAL/TEST re-splits
of the frozen models, for example, gave a positive mean QGD-Δ − MF difference whose range included zero.

**4. What do the broader classical controls imply?** A data-matched, valid classical graph kernel (WL) certified 523
pairs, and gradient boosting with about 4.3 times more data certified 615. For the resource-allocation question posed
here, the classical Δ-models evaluated certified more pairs on this data set, subject to the asymmetries in
Section 4.3; the fingerprint kernel's count must be read together with its under-coverage on this split. Removing the
interaction term or the dynamics did not reduce the certificate count either, although those models did not all meet
the validity gate.

**5. What does training variability imply?** The frozen count of 352 was favourable: under the pre-specified
validation-loss selection, typical draws certified fewer pairs than B0, and calibration resampling contributed at least
as much variance as the training draw. Decision-aligned selection reduced the variability and raised all
representations; this is a methodological observation about matching hyper-parameter selection to the decision-level
endpoint, and it applies to classical representations as well.

**6. What does finite-shot behaviour imply?** All three finite-shot setups fell below B0 at 1,000 shots per time.
Exactly trained models deployed on sampled features produced high incorrect-certificate rates (15.1% in setup B, 12.2%
to 30.2% for QGD-Δ in setup C), and retraining on sampled features (setup A) gave 242.9 ± 26.0. Any hardware
implementation of this representation would face at least this sampling sensitivity, before hardware noise; no hardware
experiment was performed.

**7. What is the useful scientific contribution?** The evaluation template — a decision-level endpoint, an unchanged
certification layer, and matched mean-field and interaction-off controls passed through the identical pipeline, with
repeated training draws and separate finite-shot setups — separates "improves the pipeline" from "is
quantum-specifically useful". On this task the first holds in the frozen evaluation and the second is not supported.
This negative attribution result, together with its controls, is the main finding.

**8. What experiment would be required to establish a quantum-specific benefit more convincingly?** At minimum: a
pre-specified positive QGD-Δ − MF (and QGD-Δ − U0) contrast with an equivalence margin, in a protocol registered with an
external time stamp; replication over repeated training draws and repeated CAL/TEST splits (nested), with the classical
baselines re-drawn in the same way and data-matched; a regime in which the features are hard to compute classically,
together with evidence that the contrast persists there; and evaluation at realistic shot budgets and hardware noise,
with calibration performed on the same kind of features that are deployed. None of these was part of this study.

## 9. Limitations

1. **Single frozen draw.** The headline numbers come from one training subsample and one split; under validation-loss
   selection only 5 of 20 repeated draws, and 2 of 7 post-hoc redraws, exceeded B0.
2. **Selection-rule dependence and grid edges.** The decision-aligned result is a pipeline-selection effect, not a
   quantum-specific improvement. Every frozen bandwidth selection lay on the lower edge of the frozen grid, and under
   decision-aligned selection the QGD-Δ bandwidth lay on the lower edge of the extended grid in 95% of draws.
3. **Calibration variance.** Resampling the 143 calibration graphs produced at least as much variance in the certificate
   count as the training draw.
4. **No quantum-specific attribution.** MF, interaction-off and descriptor controls matched or exceeded QGD-Δ;
   equivalence with MF was not established; the interaction-off control did not meet the coverage gate in Stage 2.
5. **Classical baselines.** Stronger classical learners certified more pairs; the fingerprint kernel under-covered on
   this split (0.906); gradient boosting used about 4.3 times more training data with untuned settings; the classical
   baselines were not re-run over repeated training draws.
6. **Secondary-level reversal.** At B3LYP/TZP the gain over B0 reversed (−24).
7. **Reference dependence.** Correctness is defined relative to the electronic G4(MP2) reference; orderings relative to
   experiment or to higher-level theory were not assessed on the main data.
8. **Dataset.** QM9 molecules have at most nine heavy atoms (C, H, N, O, F); the test pairs are similarity-selected; the
   external sets are small.
9. **Simulation only; fixed feature map.** All quantum features were computed by exact classical simulation of at most
   9 qubits (14 for X1); no hardware experiment and no hardware noise model were studied; the Hamiltonian constants were
   fixed and not varied. The study does not address regimes that are hard to simulate classically.
10. **Finite shots.** Performance fell below B0 at 1,000 shots in all three setups; exactly trained models had high
    incorrect-certificate rates when deployed on sampled features.
11. **Protocol verification.** The protocols state that they were written before the runs, but this cannot be verified
    from the repository history; the study is not described as formally preregistered.
12. **Conditional inference and test reuse.** p-values and intervals of the frozen evaluation are conditional on the draw
    and split; no nested draw × split analysis was performed. The test split had also been used by earlier stages of
    the project.
13. **Historical values.** The conference-abstract draft's p = 0.0005 (a Monte-Carlo resolution bound) and its
    finite-shot value of 246 (not regenerable) are retained only as historical values; the exact p-value and the seeded
    setup-A runs are reported as results.

The complete list, with evidence and consequences, is in 06_FINAL_LIMITATIONS.md.

## 10. Reproducibility

The accompanying package (QGD_Delta_Reproducibility/) reproduces or verifies the reported numerical results from the
provided scripts and stored result artifacts. Most values are re-derived by package scripts from the stored data, the
original analysis code and the original run records; four reported values (the descriptive exact binomial p of §3.14,
the Weisfeiler–Lehman re-split means of §4.3 and the external-set results X1 and X2 of §7.2) are read from stored result
files and are not regenerated by a package script. The package records seeds and pinned software versions (Python
3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6), and checks the re-derived values
against the frozen record. An evidence registry
reads each reported value from the package result files and, where one exists, from the original run record, and stops
the manuscript build on any disagreement. Deeper re-executions — refitting the Δ-models, regenerating features from
SMILES, re-running one Stage-2 draw and finite-shot realisations — reproduced the recorded outputs. The RDKit version
was not recorded by the original runs; the pinned version regenerates the cached features identically in a 200-molecule
check. The single historical finite-shot value (246) cannot be regenerated. Details are in
05_FINAL_REPRODUCIBILITY_SUMMARY.md.

## 11. Conclusion

Inside an unchanged split-conformal certification procedure for isomer energy ordering, a quantum-derived
graph-dynamics Δ-model increased the number of certified orderings in the frozen evaluation (352 versus 287, no
incorrect certificate). The increase was not attributable to the quantum interaction component, depended on the
training draw, on the selection rule and on the low-cost level, did not survive finite-shot estimation, and was exceeded
by classical baselines. On this task the study therefore does not support using this quantum representation for
selective escalation, and it shows why matched classical controls are needed to separate pipeline improvements from
quantum-specific contributions.

## 12. Data and code availability

The QM9-derived data are available from the original public sources (MultiXC-QM9, figshare article 20936530;
QM9-G4(MP2), DOI 10.6084/m9.figshare.7951892; C8H8 W1-F12 data, DOI 10.6084/m9.figshare.22976018) under their
publishers' terms. Scripts to regenerate all derived tables and figures, a data manifest with SHA-256 checksums and the
complete analysis code are in the reproducibility package. A software licence has not yet been chosen by the authors.
[Repository URL / archive DOI to be added.]

## 13. References

<!-- REFERENCES -->

*The verification level of each reference (full text of an openly available version, metadata only, or not
verifiable) and the places where it is cited are listed in 07_FINAL_REFERENCE_AUDIT.md.*

## Tables

<!-- TABLES -->

## Figures

![Figure 1](../QGD_Delta_Reproducibility/figures/fig1_workflow.png)

**Figure 1. QGD-Δ workflow.** Each molecule's heavy-atom graph defines a Hamiltonian; exact classical simulation of its
dynamics gives 144 per-molecule features; a kernel ridge Δ-model predicts the bond-corrected GFN2-xTB error; pair
corrections are differences of per-molecule predictions; the unchanged split-conformal procedure (B0) certifies a pair
when its corrected gap exceeds its graph-calibrated bound. The mean-field control replaces only the dynamics.
Script: QGD_Delta_Reproducibility/scripts/generate_figures.py. Location: Sections 1 and 3.

![Figure 2](../QGD_Delta_Reproducibility/figures/fig2_split_certification.png)

**Figure 2. Dataset and certification pipeline.** (a) Formula-disjoint TRAIN/CAL/TEST partition with the numbers of
formulas, molecules, graphs and pairs. (b) QGD-Δ test pairs: absolute corrected gap against calibrated bound; pairs
above the diagonal are certified. Data: results/main_results/main_results.json,
results/main_results/test_edge_certificates.csv. Script: scripts/generate_figures.py. Location: Sections 3.1, 3.11
and 3.12.

![Figure 3](../QGD_Delta_Reproducibility/figures/fig3_main_certificates.png)

**Figure 3. Primary certification and control comparison (frozen evaluation, GFN2-xTB → electronic G4(MP2)).**
Certified pairs (of 1,534) with the number of incorrect certificates. The bracket gives the QGD-Δ − B0 difference with
its graph-cluster bootstrap CI and exact Holm-adjusted p-value. † The fingerprint kernel under-covers on this split.
‡ Gradient boosting was trained on about 4.3 times more molecules. Data: results/main_results/main_results.json,
results/controls/controls.json, results/statistics/main_tests.json. Script: scripts/generate_figures.py. Location:
Sections 4.1–4.3.

![Figure 4](../QGD_Delta_Reproducibility/figures/fig4_stage2_draws.png)

**Figure 4. Training-draw variability (Stage 2).** Certified pairs over 20 training draws for QGD-Δ, the mean-field
control and the C11 descriptor model under validation-loss and decision-aligned selection (boxes, individual draws,
mean ± SD and number of draws above B0). Dashed line: B0; dotted line: the frozen QGD-Δ draw. * Fails the coverage gate.
The decision-aligned rule is a model-selection effect, not a quantum-specific improvement. Data:
results/stage2/stage2_summary.json. Script: scripts/generate_figures.py. Location: Section 5.

![Figure 5](../QGD_Delta_Reproducibility/figures/fig5_finite_shot_three_setups.png)

**Figure 5. Finite-shot behaviour in three separate setups.** (a) Setup A: trained and deployed on shot-estimated
features (1,000 shots per time, 10 seeded realisations). (b) Setup B: frozen exact-feature model deployed on
shot-estimated features (1,000 shots, 20 realisations; 10,000 shots, 10 realisations) with incorrect-certificate rates.
(c) Setup C: each Stage-2 training draw's exact-feature QGD-Δ model deployed on one 1,000-shot realisation, under
validation-loss and decision-aligned selection. The setups answer different questions and are not pooled. Reference
lines: noiseless frozen QGD-Δ (352) and B0 (287). Data: results/finite_shot/finite_shot_setupA.json,
results/finite_shot/finite_shot_setupB.json, results/stage2/stage2_supplementary.json. Script:
scripts/generate_manuscript_supplement.py. Location: Section 6.

## Supplementary Information (outline)

* **S1. Data provenance** — sources, join, checksums, regeneration (data/README.md, data/checksums.txt).
* **S2. Certification layer** — pair descriptors ψ_e, scale model, derivation of the graph-level guarantee.
* **S3. Feature definitions and feature-block ablations** (results/controls/controls.json).
* **S4. Hyper-parameter grids and selected values** — frozen grid, exploratory extended grid, Stage-2 grid, grid-edge
  rates.
* **S5. Complete statistics** — all paired tests with Monte-Carlo and exact p-values (docs/STATISTICS_REGISTRY.md).
* **S6. Stage-2 per-draw results, contrasts, low-data and strata analyses** (results/stage2/stage2_summary.json,
  results/stage2/stage2_supplementary.json).
* **S7. Finite-shot per-realisation results, setups A, B and C** (docs/FINITE_SHOT_REGISTRY.md,
  results/stage2/stage2_supplementary.json).
* **S8. External sets X1 and X2.**
* **S9. Values removed from the record and the reasons** (docs/EXPERIMENT_REGISTRY.md).
* **S10. Evidence registry and claim–evidence map** (04_FINAL_CLAIM_EVIDENCE_MAP.md).
