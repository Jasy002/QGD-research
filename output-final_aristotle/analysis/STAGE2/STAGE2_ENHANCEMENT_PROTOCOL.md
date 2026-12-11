# STAGE 2 — QGD-Δ Scientific Strengthening & Enhancement: PRE-SPECIFIED PROTOCOL

**Status of this document.** It was written and committed to git **before** any Stage-2 experiment was run on the
test set. The commit that adds this file is the pre-registration timestamp. The only computation that came before it was
engineering validation (§7.0): feature caching, plus re-running four already-known frozen or Stage-1 numbers to check
the new code path. Any change after that commit is listed in §15 (Deviations) with its reason. Experiments that are not
listed here are not run, except the conditional experiments CE1–CE3, whose triggers are fixed below.

All paths are relative to `analysis/STAGE2/`. The scripts are in `scripts/`, the outputs in `results/`, and the
regenerable caches in `cache/` (git-ignored).

---

## 1. Frozen Stage 1 evidence

Stage 1 is **frozen evidence**. It is not re-run, and nothing below revises it.

**Recorded primary result (submitted abstract).** QGD-Δ ran as a simulated interacting quantum dynamics on the
molecular graph, with one qubit per heavy atom. Its features fed a Δ-model of the GFN2-xTB error relative to G4(MP2),
followed by split-conformal graph certification. On held-out QM9 (181 formula graphs, 1,534 isomer pairs):

| Model | Certificates | Incorrect |
|---|---|---|
| classical framework (B0) | 287 | 2 |
| QGD-Δ (Q1) | 352 | 0 |
| matched mean-field (B5-MF) | 358 | – |
| WL kernel | 523 | – |
| fingerprint kernel | 505 | – |
| gradient boosting | 615 | – |

Further recorded values: QGD-Δ − B0 = +65; QGD-Δ − MF = −6 (p = 0.62); QGD-Δ/MF correlation 0.85 at molecule level
(0.73 at pair level, Stage 1); 246 certificates at 1,000 shots per time point. The abstract does not claim a quantum
advantage.

**Stage-1 findings (as supplied in the Stage-2 brief; frozen).**

1. Fixed-seed reproduction succeeded.
2. The recorded numbers reproduce.
3. The re-implementation of certification matches.
4. No leakage was found.
5. The GFN2-xTB values were independently checked.
6. Training-draw variability is substantial.
7. 352 is not a representative performance level.
8. Six training draws gave 352, 291, 277, 232, 347 and 253.
9. Interaction-off gave 418.
10. A no-dynamics 24-number classical representation gave 392.
11. QGD-Δ is a fixed feature map, simulated classically, followed by classical KRR.
12. No quantum parameter is learned.
13. The 246 is not reproducible (seeding via `hash()`).
14. The pair-level correlation is 0.73.
15. Stronger classical methods outperform QGD-Δ.
16. Kernel hyper-parameters hit the grid edge.
17. The Stage-1 ablations were exploratory.

**Discrepancy note (recorded, not resolved by editing).** The Stage-1 files stored in this repository
(`analysis/STAGE1_AUDIT/`) record a different set of re-draws than item 8: seven subsamples giving
352, 335, 272, 233, 136, 257 and 252 (`a5c_subsample_summary.json`). They also contain **no** 24-number no-dynamics run
(item 10). The closest runs are an 11-descriptor composition/bond-count RBF model (353 / 2 wrong) and U = 0 (418 / 1). Both
versions are kept exactly as reported. The Stage-2 no-dynamics control ND24 (§5) is **defined independently here**, and
it is **not** claimed to be the representation that produced 392.

**Other Stage-1 repository evidence used as frozen input (not re-run).**
* Feature-block ablations on the frozen draw: P(N = k) only, Q1 76 / MF 230; element block only, 349 / 302; bond block
  only, 307 / 299.
* Time-point reductions: T = 2 / 4 / 8 give Q1 420 / 425 / 352 and MF 385 / 335 / 358.
* 200 CAL/TEST re-splits: Q1 380 ± 37, B0 255 ± 53, MF 338 ± 37, WL 537 ± 43, fingerprint 483 ± 29, GB 614 ± 35.
* Ten seeded 1,000-shot repeats (train **and** deploy on shot features): 242.9 ± 26.0, range 196–281.
* Element-class holdout and X1: no QGD-Δ advantage.
* Fingerprint-kernel coverage 0.906 (under-covers).

## 2. What does NOT need to be repeated

* The reproduction of any recorded number, the certification re-implementation, the dataset recount, the leakage audit,
  the GFN2-xTB provenance and the feature-map re-implementation.
* The Stage-1 finite-shot repeats in the "train and deploy on shot features" setting (242.9 ± 26).
* The single-draw feature-block and time-point ablations, the 200 CAL/TEST re-splits, the element-class holdout, X1 and
  the DFT levels.
* The strong classical baselines (WL, fingerprint, gradient boosting). They are cited from Stage 1 as single-draw or
  re-split evidence. They are re-run only under conditional experiment CE1.

The only Stage-1 numbers recomputed in Stage 2 are the four in §7.0. They serve as an **engineering check** of the new
code path, not as a scientific repetition.

## 3. Scientific questions

**Central question.** Does the QGD representation contain decision-relevant information for differential-error
certification that a better-controlled or hybrid formulation can extract?

* **Q-a (contribution).** What does the quantum representation add beyond simple classical descriptors?
* **Q-b (mechanism).** Which component of the feature map carries the information: the Hamiltonian parameters, the
  single-site dynamics, the interaction at mean-field level, or the correlations beyond mean field?
* **Q-c (robustness).** Where does the training-draw instability come from, and can a pre-specified,
  scientifically motivated protocol change reduce it for **all** models?
* **Q-d (hardware realism).** Does any conclusion survive 1,000-shot deployment?
* **Q-e (regime).** Is there a pre-specified conditional regime (low data, molecular class) with a supported
  quantum-specific benefit?

## 4. Candidate hypotheses (falsifiable)

"Supported" and "equivalent" are defined in §7.6. δ = 15 certificates (≈ 1 % of the 1,534 test pairs) is the smallest
effect of interest. It was fixed before any Stage-2 result was seen.

| ID | Hypothesis | Primary contrast (paired over 20 draws) |
|---|---|---|
| H1 | The QGD representation carries information complementary to classical composition/bond descriptors | P1: C11⊕Q − C11 > 0 |
| H2 | That complementary information is quantum-specific (not reproduced by the matched classical dynamics or by the non-interacting dynamics) | P2: C11⊕Q − C11⊕MF > 0 **and** P3: C11⊕Q − C11⊕U0 > 0 |
| H3 | Ablation ladder: each stage of the map changes robust certification | P6: Q − U0 (total interaction effect); P5: Q − MF (beyond mean field); P8: MF − U0 (mean-field interaction); P7: U0 − ND24 (single-site dynamics vs static parameters). All two-sided |
| H4 | QGD-Δ alone beats the simple classical descriptor model | P4: Q − C11 > 0 |
| H5 | The training-draw instability is driven mainly by hyper-parameter selection | SD(FIX arm) < SD(MSE arm) for Q; diagnostics D1–D6 (§8) |
| H6 | A decision-aligned selection criterion (PD-CV) stabilises certification for all models without loss of mean certification or validity | SD ratio PD/MSE < 1 for Q, with the mean change > −δ and the validity gate passed |
| H7 | The conclusions of H1–H4 survive 1,000-shot deployment | FS1 distribution; FS2 paired degradation |
| H8 | Quantum features give useful inductive bias at low data | Q − C11 and Q − MF at n = 800 / 2,000 / 4,000 |
| H9 | A molecular regime exists where the quantum features help | per element-class stratum (§7.8) |

No hypothesis presumes its outcome. H1 and H2 are separate so that "complementary information exists" can be accepted
while "it is quantum-specific" is rejected, or the other way round.

## 5. Candidate experiments: representations (inspected from `analysis/QML/scripts/qgd.py`)

The feature map is H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_(u,v)∈E w_uv n_u n_v, with δ_u = δ_el(u) + 0.25 h_u, Ω = U = 1.
The state |0…0⟩ is evolved and read out in Z at t = 0.5, …, 4.0. The readout per time point is P(N = k) (k = 0…9), the
element-mean ⟨n_u⟩ (C/N/O/F) and the bond-order-mean ⟨n_u n_v⟩ (orders 1/1.5/2/3), giving 144 numbers in total.

The scientifically distinct components are therefore:
(i) the Hamiltonian parameters (graph, elements, H counts);
(ii) the coherent single-site evolution, which the drive and detunings generate even at U = 0;
(iii) the bond interaction at the product-state (mean-field) level;
(iv) the correlations beyond mean field, the only genuinely quantum-many-body ingredient.

| Name | Representation | Dim | Quantum? |
|---|---|---|---|
| **C11** | classical descriptors nC, nH, nN, nO, nF, b1, b2, b3, ba, rings, heavy (the Stage-1 "COMP" model) | 11 | no |
| **ND24** | no-dynamics descriptor of the Hamiltonian parameters, grouped like the readout (no time evolution; defined in `s2_common.nd24`): element counts (4); attached-H sums per element (4); bond counts per order (4); Σ(δ_u+δ_v) per bond order (4); heavy-degree counts 1/2/3/≥4 (4); Σw; cyclomatic number; Σδ; Σ w\|δ_u−δ_v\| | 24 | no |
| **U0** | the same map with U = 0: independent single-qubit Rabi oscillations, classically trivial | 144 | no (product state) |
| **MF** | the frozen matched mean-field (product-state) dynamics of the same H (B5-MF) | 144 | no |
| **Q** | the frozen QGD-Δ features (exact Born probabilities) | 144 | yes (simulated) |
| **C11⊕Q** | hybrid, block-equalised concatenation | 155 | hybrid |
| **C11⊕MF** | matched hybrid control | 155 | no |
| **C11⊕U0** | non-interacting hybrid control | 155 | no |

**Block equalisation (fixed a priori).** Every column is standardised with statistics from the training draw, and each
block is then multiplied by 1/√(d_block). As a result each block contributes the same expected squared distance to the
RBF kernel, so the 144 quantum columns cannot swamp the 11 classical ones by count alone. A single block is not rescaled,
which keeps the learner bit-identical to the frozen one. Feature dimension is thus controlled at 155; nothing
beyond these 11 + 144 numbers is concatenated.

**Why this is the minimum ablation set (Objective 3).** The ladder ND24 → U0 → MF → Q isolates components (i)–(iv)
one at a time, with the readout held fixed. The readout-block and time-point ablations already exist from Stage 1
(frozen, single draw) and are not repeated. The remaining candidate ablations are **conditional**:

* **CE3 (topology).** An interaction on a degree-preserving randomised graph is run **only if** P6 (Q − U0) is supported
  positive, i.e. only if the interaction helps at all.
* **Initial state and observables.** No ablation is run. The initial state is the only product state that the uniform
  drive treats symmetrically, and the observable blocks were already ablated in Stage 1.
* **Reduced qubit number.** Not a meaningful intervention, since qubits equal heavy atoms.

## 6. Required controls

* The same frozen split, test set (181 graphs / 1,534 pairs), target (bond-corrected GFN2-xTB − G4(MP2)), CAL set,
  scale model and graph-maximum split-conformal certification (α = 0.05). The certification is the independent Stage-1
  re-implementation, which matches the frozen layer exactly.
* The same learner for every representation: RBF-KRR with the median heuristic, identical to the frozen `krr.py`.
* The same training draws, folds, grid, selection rules and computational budget for every representation (§11).
* No test-set quantity is used for any selection. The λ-profile (§8, D2) evaluates test outcomes across λ **as a
  labelled diagnostic only**, and it never feeds back into a model.
* The negative controls from Stage 1 (shuffled labels, random features) remain valid as frozen evidence and are not
  re-run.

## 7. Statistical protocol

### 7.0 Engineering validation (stop condition SC1)
On the frozen subsample, with the frozen 5 × 4 grid and MSE-CV, the Stage-2 code must reproduce four results:
* Q 352/0, selected (0.25, 0.01);
* MF 358/0, selected (0.25, 0.001);
* C11 353/2;
* U0 418/1.

Output: `results/s2_validation.json`.

### 7.1 Training draws
There are 20 draws, j = 0…19. Each is sub_j = sort(default_rng([20261001, 1, j]).choice(TRAIN molecules, 8000, replace =
False)), drawn from the 34,610 TRAIN-portion molecules only. The seeds are stored in every result file. All 20 draws are
reported: no draw is dropped and none is selected.

### 7.2 Unit of replication and test
The unit is the training draw, with the test set fixed. For each contrast, the paired per-draw difference in certificates
is analysed as follows:
* two-sided exact Wilcoxon signed-rank test;
* mean difference with a percentile-bootstrap 95 % CI over draws (10,000 resamples, seed [20261001, 5]);
* a two-level bootstrap over draws × test graphs as a sensitivity CI, which also reflects test-set sampling.

### 7.3 Primary family (MSE-CV arm, n = 8,000)
P1–P8 as in §4. Holm correction is applied across the eight tests at family-wise α = 0.05.

### 7.4 Secondary families (each Holm-corrected separately)
* P1–P8 in the PD-CV arm.
* The FS2 shot contrasts (§10).
* Low data (6 tests).
* Strata (15 tests).

### 7.5 Endpoints reported for every representation and arm (Objective 7)
Each of the following is reported as mean, median, SD, IQR, min and max over the draws:
* certificates and certification rate (out of 1,534);
* incorrect certificates, and the pooled wrong-certificate rate (wrong / certified);
* graph coverage (target 0.95) and edge coverage;
* median bound (kcal/mol) and median bound / 2B_frozen, with 2B_frozen = 34.54 kcal/mol;
* median |d̂|/bound (a pair is certified when this exceeds 1);
* test MAE of the pair residual;
* expensive evaluations avoided, counted both as certified pairs and as test molecules that need no G4(MP2);
* selected hyper-parameters and the grid-edge rate.

Also reported: training stability (SD and IQR), quantum resource cost (qubits, shots and circuit estimate from Stage 1),
simulation cost (CPU-s per molecule, measured) and shot sensitivity (§10).

Pareto plots, as tables, are produced for certificates vs coverage, certificates vs bound width, certificates vs SD, and
certificates vs cost.

### 7.6 Decision thresholds for a single contrast
* **Supported (positive):** Holm-adjusted p < 0.05, mean ≥ +δ, and a bootstrap CI whose lower bound is > 0.
* **Negative:** Holm-adjusted p < 0.05, mean ≤ −δ, and a CI whose upper bound is < 0.
* **Equivalent (no meaningful effect):** the whole 95 % bootstrap CI lies within [−δ, +δ].
* **Inconclusive:** anything else.

**Validity gate** for a representation in a given arm:
* mean graph coverage over draws ≥ 0.93, where the target is 0.95 and the binomial SD with 181 graphs is ≈ 0.016;
* pooled wrong-certificate rate ≤ 1 % of certificates.

A representation that fails the gate cannot be retained as an enhancement.

### 7.7 Low-data regime (Objective 9)
Nested subsets of each draw are used: n = 800, 2,000 and 4,000, taken as the first n of default_rng([20261001, 2, j]).permutation(sub_j).
n = 8,000 is the main run. All 8 representations and both arms are run, with the same folds (formula-grouped, so there is
no formula leakage between folds), the same grid and the same test set.

H8 is supported only if Q − C11 **and** Q − MF are both supported at **≥ 2 of the 3** sizes (Holm over the 6 tests). A
single favourable point is not enough.

### 7.8 Molecular regime (Objective 8)
Test graphs are assigned to strata by the elements in their formula: CH only; CHN; CHO; CHNO; any F.

In each stratum, three per-draw paired contrasts are tested: Q − MF, Q − C11 and C11⊕Q − C11 (15 tests, Holm).

A stratum counts as a supported regime if the contrast is Holm-significant, its mean is ≥ max(5, 5 % of the comparator's
stratum mean), and the CI excludes 0.

## 8. Training-resampling protocol (Objective 4): instability diagnostics

The robustness estimate itself is §7.1 (20 draws). The sources of the instability are probed with the following
pre-specified diagnostics.

* **D1 — hyper-parameter selection.**
  * The **FIX arm** fixes each representation's (m, λ) to the modal MSE-CV selection over the 20 draws (training-fold
    information only; ties go to the larger λ, then the larger m) and refits every draw.
  * If SD(FIX) < SD(MSE), selection contributes to the instability. The SD ratio is reported with a bootstrap CI.
  * Also reported: the grid-edge rate, and the Spearman correlation of certificates with log λ.
* **D2 — ridge sensitivity (λ-profile; diagnostic only).** At the selected m, test certification is computed for all six λ
  values of every draw and representation. The range over λ is reported. **It is never used for selection.**
* **D3 — calibration-sample size.** In each draw, the 143 CAL graphs are bootstrapped (500 resamples, seed
  [20261001, 4, j]) and the within-draw SD of certificates is recorded. The within-draw calibration variance is compared
  with the across-draw variance.
* **D4 — representation / prediction variance.** Spearman correlations of certificates with the test MAE of the pair
  residual, with q̂, and with the CV loss.
* **D5 — molecular-family composition of the draw.** Spearman correlations of certificates with the fraction of draw
  molecules containing N, O and F, and with the fraction of draw molecules whose formula has a TRAIN isomer edge.
* **D6 — training sample size.** The across-draw SD at n = 800, 2,000, 4,000 and 8,000 (from §7.7).
* **Model capacity** is covered by D1 and D2, since (m, λ) is the capacity control.
* **Target noise.** The reference is deterministic per molecule, so its noise cannot be manipulated. It is not tested,
  and this is stated as a limitation.

## 9. Ablation protocol
The ladder in §5 (ND24 → U0 → MF → Q) and the hybrids, with the primary contrasts P5–P8. The conditional CE3 is described
in §5. No blind combinatorial ablation is run.

## 10. Finite-shot protocol (Objective 6)

* **Seed fix.** Molecule i in realisation r at S shots uses `numpy.random.default_rng([20261001, 3, S, r, i])`.
  `hash()` is never used. Multinomial sampling draws S shots per time point from the exact Born distribution, via the
  unchanged `qgd.sample_probs`.
* **Sampled molecules.** Every edge molecule (TRAIN-edge cross-fits, CAL edges, TEST edges; 6,283 molecules).
* **Training.** The model is trained on exact features, which represents classically simulated training followed by
  shot-limited deployment. This differs from the Stage-1 setting, which trained on shot features, so it is **not** a
  repetition. The 246 is **not** reproduced or targeted.
* **FS1: the recorded model.** The frozen subsample and the recorded hyper-parameters (0.25, 0.01) are used, i.e. the
  same trained model. It is run at 1,000 shots × 20 realisations (r = 0…19) and at 10,000 shots × 10 realisations
  (r = 0…9), with the noiseless reference (352) recomputed by the same code. Reported: the full distribution, the fraction
  of realisations below B0 = 287 and below C11 = 353, and the coverage.
* **FS2: training draw × shots.** For every draw j, the MSE-arm and PD-arm Q and C11⊕Q models are deployed with one
  1,000-shot realisation (r = 1000 + j). Reported: the paired degradation (noiseless − shot) per draw, and the secondary
  contrasts C11⊕Q(shot) − C11 and Q(shot) − C11 (Holm over the four tests: two contrasts × two arms). The degradations of
  Q and C11⊕Q are compared with a Wilcoxon test, which bears on robustness outcome G.
* **No cherry-picking.** Every realisation is reported.

## 11. Hyper-parameter protocol (Objective 5)

* **Common grid for every RBF representation.** m ∈ {2⁻⁶, …, 2¹} (8 values) and λ ∈ {10⁻⁵, …, 10⁰} (6 values). γ = m /
  median squared distance over 4,000 random pairs of the training draw. The grid extends the frozen grid
  (m ≥ 0.25, λ ≥ 10⁻³), downward in both directions, because Stage 1 found selections at the lower edges.
* **Folds.** The frozen formula-grouped fold assignment (5 folds, sha256 of "20260929|fold|formula"). The tuning pass
  is the same for every model.
* **Two selection arms, computed from the same fold fits.**
  * **MSE-CV (primary; the frozen criterion):** pooled molecule-level squared error on the held-out folds.
  * **PD-CV (candidate enhancement E1):** pooled squared error of the pair residual difference on the 742 TRAIN P1
    isomer edges whose formula is held out. *Motivation:* certification depends on g only through the differences
    g_i − g_k within isomer pairs (§19 of the Stage-1 pipeline), whereas MSE-CV scores per-molecule errors, including
    the formula-level offsets that cancel within pairs. Stage 1 diagnosed exactly this mismatch as a likely driver of the
    instability. PD-CV uses TRAIN molecules only, so it cannot leak.
* **Tie rule.** The first minimum in grid order.
* **Budget.** Identical for every representation: 8 × 6 grid points × 5 folds = 240 Cholesky factorisations per fit, plus
  final fits. Wall-clock time is recorded per fit.
* **Edge reporting.** The fraction of draws whose selection lies on the grid boundary is reported. **The grid is not
  extended after results are seen.** If a model is at the edge in more than 25 % of draws, this is reported as a
  limitation.
* **Frozen baselines.** WL, fingerprint and GB are not re-tuned: they are Stage-1 evidence. A tuning-fairness caveat is
  stated.

## 12. Literature novelty audit plan

This is a title/abstract-level screen using the arXiv API and Crossref (script `scripts/s2_literature.py`, log in
`results/s2_literature.json`). It covers:
* quantum graph representations;
* quantum graph neural networks;
* quantum molecular representations;
* quantum-dynamics molecular descriptors (quantum evolution kernels, quantum reservoirs);
* quantum kernel molecular learning;
* quantum Δ-learning;
* hybrid quantum–classical molecular ML;
* molecular error correction (Δ-ML);
* molecular energy-difference prediction;
* conformal prediction with molecular ML;
* QML uncertainty quantification;
* QML selective prediction.

Two further items are screened for the specific enhancements:
* E1 — model / hyper-parameter selection aligned with conformal efficiency or pairwise losses;
* E2 — hybrid (concatenated or product) classical ⊕ quantum-feature kernels.

Each close paper is scored on the Stage-1 overlap scale (0–6). Novelty is **not** claimed merely because an exact
combination was not found. Methodological overlap is assessed and stated.

## 13. Success / failure criteria

An enhancement is **retained** only if all applicable conditions hold:
1. It is motivated (§11 / §5).
2. It is reproducible (seeds stored, scripts committed).
3. There is no leakage (TRAIN-only selection).
4. The classical comparison is fair (identical pipeline for all representations).
5. The evaluation was pre-specified (this document).
6. It is statistically defensible (§7.6).
7. It is stable across draws (SD not increased).
8. It passes the validity gate.
9. The quantum contribution is interpretable (ladder).
10. It is decision-relevant: certificates or bound width at equal coverage, stability, or shot robustness.

A raw increase in certificate count is insufficient.

**Final status mapping (applied in this order).**
* **A — robustly strengthened.** Q or C11⊕Q is supported positive against **every** one of C11, ND24, U0, MF, C11⊕MF
  and C11⊕U0 in the primary arm. The validity gate passes. In FS2, the mean 1,000-shot certification stays above C11.
* **B — conditional regime.** A is not met, but H8 (low data) or an H9 stratum is supported for a quantum-specific
  contrast (vs MF **and** vs C11 or U0).
* **C — complementary but no standalone advantage.** P1 is supported, **and** P2 or P3 is supported, with no classical
  hybrid control significantly better than C11⊕Q.
* **D — no reproducible quantum-specific decision-relevant information.** A–C are not met, **and** the quantum-specific
  contrasts are equivalent to zero or negative:
  * P2 or P5 is equivalent or negative (vs the matched mean-field);
  * P3 or P6 is equivalent or negative (vs the non-interacting dynamics).

  If P1 is supported but P2 and P3 are not, D is still the status. In that case the text will state that the
  dynamics-derived *feature map* adds information over C11, but that the *quantum* component does not.
* **E — insufficient evidence.** None of the above applies, because the key contrasts are inconclusive.

## 14. Stop conditions

* **SC1.** A §7.0 validation mismatch stops everything until it is fixed. The fix is documented in §15.
* **SC2.** No experiment outside this protocol is run. The conditional experiments are:
  * **CE1:** WL⊕Q vs WL over 20 draws, run only if P1 **and** (P2 or P3) are supported;
  * **CE2:** none;
  * **CE3:** the topology control, run only if P6 is supported positive.
* **SC3.** Compute cap of 24 h wall-clock time. If it is hit, all completed draws are reported, and primary inference
  requires ≥ 15 complete draws for every representation.
* **SC4.** No new QML architecture is implemented in Stage 2. If the evidence identifies a specific limitation, a new
  architecture is only *proposed*, with a motivation, a novelty audit, a hypothesis and controls, for a future
  pre-registered stage.
* **SC5.** If Q fails the validity gate in both arms, no Q-based enhancement is retained.
* **SC6.** The final model is not chosen from test results. The final status follows mechanically from §13.

## 15. Deviations log
(Empty at registration. Any later change is recorded here with its date and reason.)

* **Deviation 1 (numerical feasibility; 2026-09-29, during draw 0 of the main run, before any summary
  statistic was computed).**
  * *What happened.* With the extended grid, the Cholesky factorisation of K + λI failed at λ = 10⁻⁵ for
    representation U0 in draw 0. The matrix was not numerically positive definite, because the features are stored in
    float32 and the U0 feature columns are highly collinear. The run stopped.
  * *Rule adopted for all representations and all runs.* A grid point at which any fold fit fails the Cholesky
    factorisation is infeasible: its CV loss is set to +∞ and it is never selected. If the full-data fit at the selected
    point fails, the next-best feasible grid point is used; `selection_rank` is recorded. In the λ-profile and FIX-arm
    diagnostics, infeasible fits are recorded as infeasible and excluded.
  * *Effect on completed runs.* None. The rule changes nothing where every factorisation succeeds. The completed
    fits (draw 0: Q, MF; the first 136 low-data files) had no failures, so they were kept. No test-set result
    influenced this rule. The failure was a crash, not a result.
* **Deviation 2 (execution only; 2026-09-30).**
  * The main run slowed from about 170 s to about 330 s per fit because host throughput varied. To stay within the
    compute cap, the low-data script was run **concurrently** with the tail of the main run, with 3 BLAS threads instead
    of 8.
  * Scientific content, seeds and data are unchanged. The only possible effect is the floating-point summation order
    inside BLAS. This can change the last bits of the predictions, which could in principle flip a certificate that sits
    exactly on its bound. Bitwise reproduction of the low-data files therefore requires the same thread count.
* **Note (no deviation).** The analysis script was smoke-tested once on draws 0–1, before the other draws had finished,
  to check that it ran. No protocol element, threshold or selection was changed afterwards.
* **Note (pre-registration engineering).** Before registration, the first validation attempt gave MF 359 (recorded 358).
  The cause was the 1/√d block rescaling applied to a single-block representation in float32. Single blocks are
  therefore no longer rescaled, which makes them bit-identical to the frozen learner, and the second attempt matched
  all four targets. The episode is itself informative: at λ = 10⁻³ a float32-level perturbation of the features
  changes one certificate.

* **Note (documentation only; added after all Stage-2 experiments were run).** A source-level reconciliation of the two
  Stage-1 discrepancies flagged in §1 is recorded in `STAGE1_SOURCE_RECONCILIATION.md`. Finding 10 (392) is UNVERIFIED.
  The brief's six-draw list (finding 8) is UNRESOLVED, while the seven recorded draws are VERIFIED. No pre-registered
  element, experiment, gate or decision of this protocol depended on either value, so nothing in §§2–14 changes.
