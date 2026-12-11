> **SUPERSEDED.** This folder holds an earlier version of the paper package. It still contains wording that was later
> corrected (isomer definition, finite-shot calibration features and exchangeability, X1 heavy-atom range, "regenerates
> every number"). The current manuscript is `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`; see
> `FINAL_TRACEABILITY_REPAIR_REPORT.md` at the project root.

# Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation

[Author Name(s)] · [Affiliation(s)] · Corresponding author: [e-mail address]

*Section 1 (title). This is the working title of the frozen scientific record. The closest stored draft of the
conference abstract uses "Ranking" instead of "Ordering"; the exact submitted wording has not been verified
(see 03_FINAL_ABSTRACT.md).*

## 2. Abstract

In hybrid quantum–classical screening, an expensive reference calculation is only needed for molecules whose energies
could change a downstream decision. We study one such decision, the energy ordering of two isomers, and ask whether a
quantum-derived molecular representation lets a fixed certification procedure settle more orderings without the
reference calculation, and whether any gain can be attributed to its quantum component. In QGD-Δ, each molecule is
represented by measurement statistics of simulated interacting dynamics on its heavy-atom graph (one qubit per heavy
atom); a kernel Δ-model trained on these per-molecule features predicts the GFN2-xTB error relative to an electronic
G4(MP2) reference, and pair corrections are formed as differences of per-molecule predictions. The predictions enter an
unchanged split-conformal certification procedure (B0) that bounds all pair residuals of a formula graph simultaneously
and certifies a pair only when its corrected gap exceeds its bound. On a held-out QM9 test split of 181 formula groups
and 1,534 isomer pairs, with all quantum features computed by exact classical simulation and no quantum hardware, B0
certified 287 pairs (2 incorrect) and QGD-Δ 352 (0 incorrect): +65 certificates (95% graph-cluster bootstrap CI [39, 92];
exact sign-flip test, Holm-adjusted p = 4.4 × 10⁻⁶). This gain was not attributable to the quantum component: a
mean-field approximation of the same Hamiltonian certified 358 pairs (difference −6, p = 0.62), the molecule-level
correlation of the two models' predictions was 0.85, and switching the interaction off did not reduce performance.
Classical learners certified more pairs (Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615);
the fingerprint kernel under-covered on this split and gradient boosting used about 4.3 times more training data. The
frozen result depended on the training draw: over 20 repeated draws QGD-Δ certified 257.5 ± 40.3 pairs under
validation-loss model selection (above B0 in 5 of 20) and 382.9 ± 25.8 under a decision-aligned selection rule that
improved the matched controls similarly. At 1,000 shots per evolution time, certification fell below B0 in two separately
reported settings: 242.9 ± 26.0 when training and deployment both used shot-estimated features, and 19.15 ± 7.8 with a
15% incorrect-certificate rate when an exactly trained model was deployed on shot-estimated features. With B3LYP/TZP as
the low-cost level the gain over B0 reversed (−24). QGD-Δ improved the original certification pipeline in the frozen
evaluation, but the study provides no evidence of a quantum-specific contribution, and classical baselines remain
preferable for this task.

**Keywords:** quantum machine learning; matched classical control; Δ-learning; split conformal prediction; isomer energy
ordering; selective escalation

## 3. Introduction

High-accuracy electronic-structure methods are often too expensive to apply uniformly across a screening library. A
downstream decision, however, rarely depends on every energy. When the decision is which of two isomers is lower in
energy, a low-cost method is sufficient whenever its predicted energy gap is reliably larger than its possible error;
only the remaining pairs need an expensive reference calculation. Selective escalation of this kind turns an
uncertainty-quantification problem into a resource-allocation problem: the number of pairs whose ordering can be
certified without escalation measures how many expensive comparisons are avoided.

Quantum machine learning (QML) has been proposed as a source of molecular representations for such tasks. This study
evaluates one concrete proposal. A molecule's heavy-atom graph defines a Hamiltonian of interacting two-level systems;
the measurement statistics of the simulated time evolution serve as a feature vector for that molecule; and a classical
kernel Δ-model learns from these features the error of a low-cost method relative to a reference [@ramakrishnan2015].
The per-molecule predictions are then fed into an existing, frozen certification procedure. We call the method QGD-Δ
(quantum graph-dynamics Δ-learning).

Two questions must be kept apart when such a method is evaluated. The first is whether it improves the certification
pipeline it was added to. The second is whether any improvement is due to the quantum component, that is, whether a
classical model given the same molecular graph and the same Hamiltonian would obtain the same gain. Benchmarks in which
tuned classical baselines match or exceed QML models [@bowles2024], and theory showing that classical learners with data
can emulate quantum models [@huang2021power], show why the distinction matters.

This paper is a matched-control empirical evaluation. Its contributions are:

1. a decision-level evaluation of a quantum-derived graph-dynamics representation inside an unchanged split-conformal
   certification procedure for isomer energy ordering, with correctness defined relative to an electronic G4(MP2)
   reference;
2. a matched classical control — a mean-field approximation of the same Hamiltonian with identical features, kernel,
   training data and decision layer — together with interaction-off, descriptor and established classical baselines;
3. a separation of four claims — improvement over the original pipeline, standing relative to classical baselines,
   quantum-specific attribution, and robustness — each with its own evidence;
4. a reproducibility package that regenerates every number, table and figure and records the provenance of each value.

The study makes no claim that the quantum representation outperforms classical computation, no claim about quantum
hardware, and no claim of superiority over classical methods. Its main
finding is that the frozen-evaluation gain over the original pipeline is real but draw-dependent, level-dependent and
not attributable to the quantum component.

## 4. Related work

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
same data and is not a contribution of this paper.

**Graph-dynamics quantum feature maps.** Graph-dependent Hamiltonian evolution with measured observables has been used
to build graph kernels [@henry2021qek] and executed on a neutral-atom processor [@albrecht2023]; node attributes have been
encoded as local detunings [@rydbergattr2025]; and fixed quantum dynamics have been used as a molecular representation
with a classical read-out [@qrc2024]. More generally, quantum states can serve as feature maps for kernel methods
[@schuld2019; @havlicek2019]. Projected quantum kernels can be matched by classical learners given data
[@huang2021power], quantum kernel values can concentrate [@thanasilp2024], and systematic benchmarks find that tuned
classical baselines are generally not outperformed [@bowles2024]. A quantum-kernel Δ-learning correction of a
semiempirical method has also been reported [@kautish2026].

**Positioning.** QGD-Δ combines known components: a graph-dynamics feature map of the kind above, a classical kernel
ridge Δ-model and an existing conformal certification layer. The novelty claimed here is limited to the evaluation
design — the decision-level endpoint, the matched mean-field and interaction-off controls passed through an identical
pipeline, and the separation of pipeline improvement from quantum attribution — and not to the feature map, the learner
or the certification procedure. The literature comparison rests on the references listed; no systematic review was
performed.

## 5. Problem formulation

Let 𝒢 be a set of formula graphs. The nodes of a graph G are molecules with the same molecular formula; its edges
e = (i, k) are isomer pairs. Energies are atomisation energies (AE), so a larger AE means a more stable isomer. For every
edge the reference gap is d_ref,e = AE_ref(i) − AE_ref(k), where AE_ref is the electronic G4(MP2) atomisation energy. A
predicted ordering is correct when sign(d̂_e) = sign(d_ref,e) and d_ref,e ≠ 0.

A certification procedure observes only low-cost information and outputs, for every edge, either "certify" (the
low-cost ordering is declared correct) or "escalate" (a reference calculation is required). The resource-allocation
objective is to maximise the number of certified edges subject to a validity constraint: with probability at least
1 − α, a new formula graph contains no incorrect certificate. Every certified edge is a reference comparison that is not
needed. The decision-level endpoint of this study is therefore the number of certified test edges at α = 0.05, reported
together with the number of incorrect certificates and the empirical graph coverage.

The question is not whether a representation predicts energies more accurately, but whether it changes which decisions
can be certified, and whether that change is attributable to its quantum component.

## 6. Methods

### 6.1 Molecular dataset

MultiXC-QM9 [@nandi2023] was inner-joined with the QM9-G4(MP2) data [@narayanan2019chemsci] on the QM9 index, giving
133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (no molecule dropped). Isomers are molecules with the
same formula and different RDKit canonical SMILES (stereo-agnostic). Formulas were assigned to TRAIN, CAL and TEST by a
seeded formula-level split (seed 20260928): 127 formulas / 34,610 molecules (TRAIN), 219 / 52,532 (CAL) and
271 / 45,913 (TEST). A formula enters the certification graphs if it has at least five molecules, giving 143 CAL graphs
(1,197 pairs) and 181 TEST graphs. In each graph at most ten anchor molecules are drawn (seeded by the formula), each
anchor is paired with its most similar isomer by Morgan-2 Tanimoto similarity, and duplicate pairs are removed. The TEST
set contains 1,534 pairs over 2,749 distinct molecules; the pairs are a similarity-selected sample, not all isomer
pairs. Because the split is at the formula level, no molecule, formula or isomer pair occurs in more than one partition.

### 6.2 Reference energies

The reference is an electronic G4(MP2) atomisation energy, AE_ref = [AE_G4(MP2),0K + 0.9854 · ZPE] × 627.5095 kcal/mol:
the 0 K G4(MP2) atomisation energy with the scaled B3LYP zero-point energy added back. All statements about correct
orderings are relative to this electronic G4(MP2) reference, not to experiment.

### 6.3 GFN2-xTB error target

The primary low-cost level is GFN2-xTB [@bannwarth2019] as distributed in MultiXC-QM9 (eV × 23.0605 = kcal/mol).
Secondary levels are PBE/SZ, PBE/DZP and B3LYP/TZP from the same source. For each molecule x the low-cost error is
b(x) = AE_level(x) − AE_ref(x). A linear correction ĉᵀz(x), with z(x) containing atom counts, bond counts by order and
the ring count, is fitted on TRAIN molecules; the Δ-learning target is the bond-corrected error r(x) = b(x) − ĉᵀz(x).

As a check that the stored GFN2-xTB values correspond to the intended method, the earlier classical analysis of the same
data compared an independent GFN2-xTB recomputation (tblite) with the MultiXC values on 34,593 TRAIN-formula molecules.
After centring the energies within each formula, the median absolute per-molecule difference is 0.0016 kcal/mol (RMS
0.021 kcal/mol). This is a per-molecule, within-formula-centred statistic from that classical analysis, not a pair-gap
statistic.

### 6.4 QGD representation

Each molecule has its own representation; no pair-level representation is used. For the RDKit heavy-atom graph of x
(node labels: element and attached-hydrogen count; edge weights w_uv = 1, 1.5, 2, 3 for single, aromatic, double and
triple bonds) one qubit is assigned to each heavy atom (1–9 qubits on QM9). The Hamiltonian is

H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_(u,v)∈E w_uv n_u n_v,  with n_u = (1 − Z_u)/2,

δ_u = δ_el(u) + η · nH(u), δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, Ω = 1 and U = 1. These constants are
fixed in the analysis protocol and were not tuned. Starting from |0…0⟩, the state is evolved exactly (dense
diagonalisation, complex128) and read out in the Z basis at eight times t ∈ {0.5, 1.0, …, 4.0}. At each time the feature
vector contains the excitation-number distribution P_t(N = k), k = 0, …, 9 (N = Σ_u n_u), the element-resolved mean
excitation for C, N, O and F, and the bond-order-resolved mean ⟨n_u n_v⟩ for the four bond orders: 18 features per time,
144 per molecule. All quantum quantities were obtained by exact classical state-vector simulation. QGD-Δ is a
quantum-derived feature map followed by a classical learner; nothing quantum is trained.

### 6.5 Classical mean-field control

The matched control (MF) is a mean-field approximation of the same Hamiltonian: the state is restricted to a product of
single-qubit states, each evolving under Bloch equations in the self-consistent field of its graph neighbours
(fourth-order Runge–Kutta, dt = 0.005). The same 144 features are computed from the product state (Poisson-binomial
P_t(N = k); factorised ⟨n_u n_v⟩). Graph, parameters, times, feature definitions, kernel, training subsample,
hyper-parameter grid and decision layer are identical to QGD-Δ. Mean-field and exact dynamics coincide at U = 0, which is
checked by a unit test. Within this feature map, the difference between QGD-Δ and MF therefore isolates the effect of
quantum correlations in the dynamics.

Further controls address the interaction term and the dynamics: QGD with the interaction switched off (U0, U = 0) and
descriptor models without dynamics (C11, composition and bond-count descriptors; in Stage 2 also a 24-feature
no-dynamics descriptor set ND24 and the hybrids C11 ⊕ Q, C11 ⊕ MF and C11 ⊕ U0).

### 6.6 Classical baseline models

* **B0** — the frozen certification procedure without a Δ-model (g ≡ 0).
* **WL** — Weisfeiler–Lehman subtree features (h = 3) [@shervashidze2011] of the same labelled weighted graph,
  restricted to labels present in at least five subsample molecules (a computational deviation recorded before any model
  was fitted), with an RBF kernel and the same grid.
* **Fingerprint kernel** — Morgan-2 fingerprints [@rogers2010] (2,048 bits) with a Tanimoto-type kernel, same subsample
  and grid.
* **Gradient boosting** — histogram gradient boosting [@pedregosa2011] on 217 RDKit 2-D descriptors and 1,024 Morgan count
  features with fixed settings (600 iterations, learning rate 0.1, 63 leaves, early stopping on a random 10% split),
  trained on all 34,610 TRAIN molecules. It thus used about 4.3 times more training data than the 8,000-molecule
  subsample of every kernel model. The protocol chose this so as not to weaken the strongest classical baseline; it is
  not a data-matched comparison.

Shuffled-label and random-feature controls use the QGD-Δ pipeline with permuted training targets or graph-independent
features.

### 6.7 Δ-learning

All kernel models (QGD-Δ, MF, WL, fingerprint) are kernel ridge regressions of r(x) trained on the same seeded subsample
of 8,000 TRAIN molecules (seed 20260929). Features are standardised with training statistics; for RBF kernels
K(x, x′) = exp(−γ ‖φ̃(x) − φ̃(x′)‖²) with γ = m / (median squared distance). The multiplier m ∈ {0.25, 0.5, 1, 2, 4} and
the ridge λ ∈ {10⁻³, 10⁻², 10⁻¹, 1} are selected by five-fold formula-grouped cross-validation of the per-molecule
mean-squared error (MSE-CV). QGD-Δ selected (m, λ) = (0.25, 0.01) and MF (0.25, 0.001); m = 0.25 is the lower edge of the
grid (Section 9). The pair correction is the difference of per-molecule predictions, Δĝ_e = g(i) − g(k).

### 6.8 Conformal certification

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
graphs in which all edges satisfy |ε_e| ≤ b_e, with an exact Clopper–Pearson interval [@clopper1934].

### 6.9 Evaluation protocol

**Frozen evaluation (primary).** The primary endpoint is the number of certified TEST edges at GFN2-xTB for one training
subsample and one CAL/TEST split, reported with incorrect certificates and graph coverage. Secondary endpoints are the
same quantities at PBE/SZ, PBE/DZP and B3LYP/TZP, the pair-residual mean absolute error, the median bound, and the number
of TEST molecules that still require a reference calculation (molecules occurring in at least one uncertified edge);
this count excludes the reference calculations used for training and calibration. Two small external sets — X1 (40
graphs, 79 pairs, 8–14 heavy atoms, G4(MP2)) and X2 (one C8H8 graph with W1-F12 reference energies
[@karton2012c8h8; @karton2012w1f12]) — were evaluated with the frozen models.

**Protocol status.** The analysis protocol of the frozen evaluation and the protocol of the repeated-draw study (Stage 2)
each state that they were written before the corresponding runs. The repository history available to us is a single
squashed commit, so the order of writing cannot be independently verified, and the study is not described as formally
preregistered. Analyses designed after the frozen result was known — training-subsample redraws, CAL/TEST re-splits,
the calibration bootstrap, the C11 and interaction-off diagnostics and finite-shot setup A — are labelled post hoc.

**Stage 2 (repeated training draws).** Twenty training subsamples of 8,000 molecules were drawn from the TRAIN pool
(seeds [20261001, 1, j], j = 0, …, 19; the subsamples overlap) with the CAL/TEST split fixed. For each draw, eight
representations (Q, MF, U0, ND24, C11 and the three C11 hybrids) were tuned on a common extended grid
(m ∈ {2⁻⁶, …, 2¹}, λ ∈ {10⁻⁵, …, 1}) with the same folds, under two selection criteria computed from the same fold fits:
validation-loss selection (MSE-CV, the frozen criterion; primary) and decision-aligned selection (PD-CV; secondary),
which minimises the pooled squared error of the pair-residual differences on the 742 TRAIN isomer pairs whose formula is
held out. PD-CV targets the quantity on which certification depends, the within-pair difference g(i) − g(k), and uses
TRAIN data only. A validity gate required mean graph coverage ≥ 0.93 and a pooled incorrect-certificate rate ≤ 1%.

### 6.10 Statistical analysis

Paired comparisons use the formula graph as the unit. For graph g let d_g be the difference in the numbers of
certificates of two models; the statistic is Σ_g d_g over the 181 graphs, and the p-value comes from a two-sided
sign-flip (randomisation) test of symmetry of d_g about zero. The analysis originally used 10⁴ random sign vectors with
an add-one estimate, whose smallest attainable value is 1/10,001; with Holm adjustment [@holm1979] over five comparators
this gives 0.0005, the value reported in the conference abstract. For this paper the null distribution was enumerated
exactly over all 2^m sign patterns of the m graphs with d_g ≠ 0. For QGD-Δ − B0 the exact raw p-value is 2.2 × 10⁻⁶ and
the Holm-adjusted value is 4.39 × 10⁻⁶. The historical value was therefore a resolution-limited upper bound, and the
conclusion is unchanged. Holm adjustment covers the comparators {B0, WL, fingerprint kernel, gradient boosting, MF} at
each energy level. Confidence intervals are graph-cluster percentile bootstrap intervals (10⁴ resamples). All
frozen-evaluation inference is conditional on the training subsample and the split. Stage-2 contrasts are paired over
draws (draw-bootstrap intervals, Wilcoxon signed-rank tests, Holm over eight pre-specified contrasts, equivalence margin
δ = 15 certificates). The difference between 0 and 2 incorrect certificates is reported descriptively and carries no
inferential weight.

### 6.11 Finite-shot analysis

Finite-shot features were obtained by multinomial sampling of S shots per evolution time from the exact Born
distribution of the noiseless state; no hardware noise model was used. Two setups answer different questions and are
reported separately; their numbers are never pooled.

* **Setup A — trained and deployed on shot-estimated features.** The 8,000 training molecules and all
  certification-edge molecules receive shot-estimated features (S = 1,000); the kernel model is refitted on these
  features with the hyper-parameters of the noiseless model; 10 seeded realisations (seeds [20260929, i, 7000 + r, S]).
  This is a seeded re-run of the protocol behind the single historical value of 246 certificates in the conference
  abstract, whose sampler seed depended on Python's salted string hash and cannot be regenerated.
* **Setup B — trained on exact features, deployed on shot-estimated features.** The recorded QGD-Δ model trained on
  exact features is applied to shot-estimated features of the edge molecules; S = 1,000 (20 realisations) and
  S = 10,000 (10 realisations); seeds [20261001, 3, S, r, i].

## 7. Results

### 7.1 Frozen main evaluation

Table 2 and Figure 3 give the frozen evaluation at GFN2-xTB. The original certification procedure B0 certified 287 of
1,534 pairs with 2 incorrect certificates. With the QGD-Δ correction the same procedure certified 352 pairs with no
incorrect certificate: +65 certificates (95% CI [39, 92]; more certificates in 67 graphs, fewer in 23; exact raw
p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶). Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ. The number of TEST
molecules still requiring a reference calculation fell from 2,256 to 2,155 of 2,749 and the pair-residual MAE from 3.39
to 2.72 kcal/mol, while the median bound rose from 10.56 to 11.49 kcal/mol. This is an improvement of the original
pipeline in the frozen evaluation, conditional on one training subsample and one split (Sections 7.3 and 7.5).

### 7.2 Matched-control comparison

Table 3 compares QGD-Δ with the controls. The mean-field approximation of the same Hamiltonian certified 358 pairs (0
incorrect), six more than QGD-Δ (QGD-Δ − MF = −6, 95% CI [−26, 14], exact Holm p = 0.622). The per-molecule predictions of
the two models correlated at r = 0.85 (2,749 molecules), their pair differences at r = 0.73 (1,534 pairs). QGD with the
interaction switched off (U = 0) certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]); the composition
and bond-count model C11 certified 353 (2 incorrect). The shuffled-label and random-feature controls certified 200 (3
incorrect) and 208 (2 incorrect), below B0, so the gain requires informative features. A kernel audit found no better
kernel–target alignment for QGD-Δ (0.041) than for MF (0.043) or WL (0.044).

The classical baselines certified substantially more pairs: WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect)
and gradient boosting 615 (0 incorrect); each difference from QGD-Δ had an exact Holm p < 10⁻¹⁹. Two caveats apply. The
fingerprint kernel under-covered on this split (graph coverage 0.906, Clopper–Pearson upper limit 0.944 < 0.95; mean
over 200 CAL/TEST re-splits 0.952), so its count is not a comparison at the nominal validity level on this split.
Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel models. WL is data-matched and
valid (coverage 0.961) and still certified 171 more pairs than QGD-Δ.

No gain attributable to the quantum component was detected. The non-significant difference from MF is not evidence of
equivalence.

### 7.3 Stage-2 repeated-draw analysis

Table 4 and Figure 4 report 20 training draws. Under the primary validation-loss selection QGD-Δ certified
257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws; the frozen draw (352) lies above this
distribution. Under decision-aligned selection QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired
difference +125.4, 95% CI [103.9, 146.9]). The decision-aligned rule also raised the matched control (MF 275.3 ± 75.4
→ 377.9 ± 58.6, the latter failing the coverage gate with mean coverage 0.922) and the C11 ⊕ Q and C11 ⊕ MF hybrids. The paired QGD-Δ − MF
contrast was inconclusive under both criteria (−17.8 [−50.4, 15.0] and +4.95 [−22.7, 33.2]); interaction-off models were
better than QGD-Δ (Q − U0: −180.25 and −46.2; C11 ⊕ Q − C11 ⊕ U0: −120.35 and −53.9). Under decision-aligned selection
QGD-Δ exceeded C11 (+54.75, 95% CI [42.85, 67.8]), but the mean-field features gave a comparable result. The
pre-specified Stage-2 decision rule returned status E (evidence insufficient for a quantum-specific contribution).

The decision-aligned result is a property of the model-selection rule, applied identically to all representations; it
is not evidence of a quantum-specific improvement. Under this rule the QGD-Δ bandwidth lay on the lower edge of the
extended grid in 95% of draws.

### 7.4 Finite-shot results

Table 5 and Figure 5 report the two setups separately.

*Setup A (trained and deployed on shot-estimated features, 1,000 shots per time).* QGD-Δ certified 242.9 ± 26.0 pairs
over 10 seeded realisations (range 196–281; 6 incorrect certificates in total), below B0 in all 10. The historical single
value of 246 lies within this range.

*Setup B (exactly trained model deployed on shot-estimated features).* QGD-Δ certified 19.15 ± 7.8 pairs at 1,000 shots
(range 3–34) with 58 incorrect of 383 pooled certificates (15.1%), and 39.9 ± 15.4 at 10,000 shots (6.0% incorrect).
A model trained on exact features does not transfer to shot-estimated features; because calibration used exact features
and deployment used sampled ones, the exchangeability assumption behind the guarantee does not hold in this setup.

### 7.5 Robustness analysis

Table 6 (panel B) collects the post-hoc robustness analyses. Seven training-subsample redraws on the frozen grid gave
QGD-Δ 352, 335, 272, 233, 136, 257 and 252 certificates (above B0 in 2 of 7) and MF 358, 319, 316, 328, 376, 366 and 200
(above B0 in 6 of 7). Over 200 CAL/TEST re-splits with the frozen models, QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF
338 ± 37; this analysis is conditional on the frozen training subsample. A calibration-graph bootstrap gave QGD-Δ − B0
+93 [−25, 244] and QGD-Δ − MF −2 [−118, 115]. On external set X1, QGD-Δ certified 3 pairs and B0 4 (MF 17 with 2 incorrect
and coverage 0.75; WL 8; fingerprint 7; gradient boosting 11), too few for a conclusion. On X2, a single C8H8 graph,
QGD-Δ certified 211 (1 incorrect) and B0 180 (2 incorrect), with MF 403 (8 incorrect), WL 552, fingerprint 535 and
gradient boosting 531. In single-block ablations, QGD-Δ certified 76 pairs with the excitation-number block only, 349
with the element block only and 307 with the bond-order block only (MF: 230, 302 and 299).

### 7.6 Secondary energy-level analysis

Table 6 (panel A) applies the same Δ-models and split to the secondary levels. The QGD-Δ − B0 difference was +25 [9, 42]
at PBE/SZ (exact Holm p = 0.009) and +52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵), but reversed at B3LYP/TZP: −24 [−45, −3]
(p = 0.037), with QGD-Δ certifying 806 pairs against 830 for B0. The mean-field control certified at least as many pairs
as QGD-Δ at every level (QGD-Δ − MF: −8, −19 and −45 at PBE/SZ, PBE/DZP and B3LYP/TZP). The pipeline improvement is
therefore specific to the low-cost level and is not a general property of the representation.

## 8. Discussion

**Pipeline improvement.** In the frozen evaluation, adding the QGD-Δ correction to the original certification procedure
increased the number of certified pairs from 287 to 352 without incorrect certificates and reduced the number of test
molecules requiring a reference calculation. This is the narrow claim the data support.

**Relative to classical baselines.** A data-matched, valid classical graph kernel (WL) certified 523 pairs, and gradient
boosting with more data certified 615. For the resource-allocation question posed here, a classical Δ-model is the
better choice. The fingerprint kernel's count must be read together with its under-coverage on this split.

**Quantum attribution.** Three observations argue against attributing the gain to the quantum component: the mean-field
approximation of the same Hamiltonian performed as well or better at every level and across repeated draws; the two
models' predictions were strongly correlated; and switching the interaction off improved certification. The quantum
representation behaves as a useful graph descriptor rather than as a source of quantum-specific information. Because
the non-significant QGD-Δ − MF difference does not establish equivalence, a small quantum-specific effect in either
direction cannot be excluded.

**Robustness.** The frozen count of 352 was favourable: under the pre-specified validation-loss selection, typical
draws certified fewer pairs than B0. The decision-aligned selection rule raised all representations; this is a
methodological observation about matching hyper-parameter selection to the decision-level endpoint, and it applies to
classical representations as well. The reversal at B3LYP/TZP shows that the benefit depends on the error structure of
the low-cost method.

**Measurement cost.** Both finite-shot setups fell below B0 at 1,000 shots per time, and an exactly trained model failed
when deployed on sampled features. A hardware implementation would have to overcome this sensitivity before the
representation could be useful; no hardware experiment was performed.

**What the study contributes.** The evaluation template — a decision-level endpoint, an unchanged certification layer,
and matched mean-field and interaction-off controls passed through the identical pipeline — separates "improves the
pipeline" from "is quantum-specifically useful". On this task, the first holds in the frozen evaluation and the second
is not supported.

## 9. Limitations

1. **Single frozen draw.** The headline numbers come from one training subsample and one split; under validation-loss
   selection only 5 of 20 repeated draws exceeded B0.
2. **Selection-rule dependence and grid edges.** The decision-aligned result is a pipeline-selection effect, not a
   quantum-specific improvement. The frozen QGD-Δ and MF selections lay on the lower bandwidth edge of the frozen grid,
   and under decision-aligned selection the QGD-Δ bandwidth lay on the lower edge of the extended grid in 95% of draws.
3. **No quantum-specific attribution.** MF, interaction-off and descriptor controls matched or exceeded QGD-Δ;
   equivalence with MF was not established.
4. **Classical baselines.** Stronger classical learners certified more pairs; the fingerprint kernel under-covered on
   this split (0.906); gradient boosting used about 4.3 times more training data; the classical baselines were not
   re-run over repeated training draws.
5. **Secondary-level reversal.** At B3LYP/TZP the gain over B0 reversed (−24).
6. **Reference dependence.** Correctness is defined relative to the electronic G4(MP2) reference; orderings relative to
   experiment or to higher-level theory were not assessed.
7. **Dataset.** QM9 molecules have at most nine heavy atoms (C, H, N, O, F); the test pairs are similarity-selected; the
   external sets are small.
8. **Simulation only.** All quantum features were computed by exact classical simulation of at most 9 qubits (14 for
   X1); no hardware experiment and no hardware noise model were studied. Because the features are classically simulable
   at this size, the study does not address regimes that are hard to simulate classically.
9. **Finite shots.** Performance fell below B0 at 1,000 shots in both setups.
10. **Protocol verification.** The protocols state that they were written before the runs, but this cannot be verified
    from the repository history; the study is not described as formally preregistered.
11. **Conditional inference and test reuse.** p-values and intervals of the frozen evaluation are conditional on the draw
    and split; no nested draw × split analysis was performed. The test split had also been used by earlier stages of
    the project.
12. **Historical values.** The conference abstract's p = 0.0005 (a Monte-Carlo resolution bound) and its finite-shot
    value of 246 (not regenerable) are superseded by the exact p-value and the seeded setup-A runs.

## 10. Reproducibility

The accompanying package (QGD_Delta_Reproducibility/) regenerates every number, table and figure from the stored data
and the original analysis code, records seeds and pinned software versions (Python 3.11.14, numpy 2.4.6, scipy 1.17.1,
pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6), and checks each value against the frozen record (294 automated
checks). Deeper re-executions — refitting the Δ-models, regenerating features from SMILES, re-running one Stage-2 draw
and finite-shot realisations — reproduced the recorded outputs. The RDKit version was not recorded by the original runs;
the pinned version regenerates the cached features identically in a 200-molecule check. The single historical
finite-shot value (246) cannot be regenerated. The main result is reproduced by
`python scripts/reproduce_main_result.py`.

## 11. Conclusion

Inside an unchanged split-conformal certification procedure for isomer energy ordering, a quantum-derived
graph-dynamics Δ-model increased the number of certified orderings in the frozen evaluation (352 versus 287, no
incorrect certificate). The increase was not attributable to the quantum component, depended on the training draw and
on the low-cost level, did not survive finite-shot estimation, and was exceeded by classical baselines. The study
therefore does not support using this quantum representation for selective escalation on this task, and it shows why
matched classical controls are needed to separate pipeline improvements from quantum-specific contributions.

## 12. Data and code availability

The QM9-derived data are available from the original public sources (MultiXC-QM9, figshare article 20936530;
QM9-G4(MP2), DOI 10.6084/m9.figshare.7951892; C8H8 W1-F12 data, DOI 10.6084/m9.figshare.22976018) under their
publishers' terms. Scripts to regenerate all derived tables, a data manifest with SHA-256 checksums and the complete
analysis code are in the reproducibility package. A software licence has not yet been chosen by the authors.
[Repository URL / archive DOI to be added.]

## 13. References

<!-- REFERENCES -->

*The verification status of each reference (full text, metadata only, or not verified) is listed in
QGD_Delta_Reproducibility/results/references/reference_verification.md.*

## Tables

<!-- TABLES -->

## Figures

![Figure 1](../QGD_Delta_Reproducibility/figures/fig1_workflow.png)

**Figure 1. QGD-Δ workflow.** Each molecule's heavy-atom graph defines a Hamiltonian; exact classical simulation of its
dynamics gives 144 per-molecule features; a kernel ridge Δ-model predicts the bond-corrected GFN2-xTB error; pair
corrections are differences of per-molecule predictions; the unchanged split-conformal procedure (B0) certifies a pair
when its corrected gap exceeds its graph-calibrated bound. The mean-field control replaces only the dynamics.
Script: scripts/generate_figures.py.

![Figure 2](../QGD_Delta_Reproducibility/figures/fig2_split_certification.png)

**Figure 2. Formula-level split and certification.** (a) Formula-disjoint TRAIN/CAL/TEST partition with the numbers of
formulas, molecules, graphs and pairs. (b) QGD-Δ test pairs: absolute corrected gap against calibrated bound; pairs
above the diagonal are certified. Data: results/main_results/test_edge_certificates.csv. Script:
scripts/generate_figures.py.

![Figure 3](../QGD_Delta_Reproducibility/figures/fig3_main_certificates.png)

**Figure 3. Main certificate counts (frozen evaluation, GFN2-xTB → electronic G4(MP2)).** Certified pairs (of 1,534)
with the number of incorrect certificates. The bracket gives the QGD-Δ − B0 difference with its graph-cluster bootstrap
CI and exact Holm-adjusted p-value. † The fingerprint kernel under-covers on this split. ‡ Gradient boosting was trained
on about 4.3 times more molecules. Data: results/main_results/main_results.json, results/controls/controls.json,
results/statistics/main_tests.json. Script: scripts/generate_figures.py.

![Figure 4](../QGD_Delta_Reproducibility/figures/fig4_stage2_draws.png)

**Figure 4. Stage-2 training-draw distribution.** Certified pairs over 20 training draws for QGD-Δ, the mean-field
control and the C11 descriptor model under validation-loss and decision-aligned selection (boxes, individual draws,
mean ± SD and number of draws above B0). Dashed line: B0; dotted line: the frozen QGD-Δ draw. * Fails the coverage gate.
The decision-aligned rule is a model-selection effect, not a quantum-specific improvement. Data:
results/stage2/stage2_summary.json. Script: scripts/generate_figures.py.

![Figure 5](../QGD_Delta_Reproducibility/figures/fig5_finite_shot.png)

**Figure 5. Finite-shot performance in two separate setups.** (a) Setup A: trained and deployed on shot-estimated
features (1,000 shots per time, 10 seeded realisations). (b) Setup B: exactly trained model deployed on shot-estimated
features (1,000 and 10,000 shots) with incorrect-certificate rates. The setups answer different questions and are not
pooled. Reference lines: noiseless QGD-Δ (352) and B0 (287). Data: results/finite_shot/finite_shot_setupA.json,
results/finite_shot/finite_shot_setupB.json. Script: scripts/generate_figures.py.

## 14. Supplementary Information (outline)

* **S1. Data provenance** — sources, join, checksums, regeneration (data/README.md, data/checksums.txt).
* **S2. Certification layer** — pair descriptors ψ_e, scale model, derivation of the graph-level guarantee.
* **S3. Feature definitions and feature-block ablations** (results/controls/controls.json).
* **S4. Hyper-parameter grids and selected values** — frozen grid, exploratory extended grid, Stage-2 grid, grid-edge
  rates.
* **S5. Complete statistics** — all paired tests with Monte-Carlo and exact p-values (docs/STATISTICS_REGISTRY.md).
* **S6. Stage-2 per-draw results and contrasts P1–P8** (results/stage2/stage2_summary.json).
* **S7. Finite-shot per-realisation results** (docs/FINITE_SHOT_REGISTRY.md).
* **S8. External sets X1 and X2.**
* **S9. Values removed from the record and the reasons** (docs/EXPERIMENT_REGISTRY.md).
* **S10. Claim–evidence map** (docs/CLAIM_EVIDENCE_MAP.md).
