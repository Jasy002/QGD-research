# ABSTRACT_VALIDATION_REPORT.md — submitted QGD-Δ abstract checked against the evidence

The submitted abstract was treated as frozen, and nothing in it was rewritten. Each statement is classified as
**VERIFIED**, **PARTIALLY VERIFIED**, **UNVERIFIED**, **INCORRECT** or **OVERSTATED**. The "safe final wording" column is a
proposal for the *manuscript*, not an edit of the abstract.

Evidence keys: `R` = recorded package (`analysis/QML/results/*.json`); `RR1` = clean-clone rerun 1
(`analysis/STAGE1_AUDIT/results/rerun1/`, `a7_rerun_compare_run1.json`); `RR2` = clean-clone rerun 2 (`a7_rerun_compare_run2.json`);
`a0`–`a6` = audit scripts/results in `analysis/STAGE1_AUDIT/`. Unless stated otherwise, every number refers to GFN2-xTB,
the frozen QM9 TEST split, α = 0.05, and the graph-max (GM) decision layer.

## 1. Abstract-to-evidence matrix

| # | CLAIM (abstract wording, abridged) | TYPE | SOURCE / EVIDENCE | CODE LOCATION | DATASET | EXPERIMENT | VERIFICATION STATUS | POTENTIAL ISSUE | SAFE FINAL WORDING |
|---|---|---|---|---|---|---|---|---|---|
| 1 | QGD-Δ "uses simulated interacting quantum dynamics on molecular graphs" | methodological | code; independent Kronecker/expm re-implementation agrees to ≤ 1.8e-15 (`a6`) | `QML/scripts/qgd.py` (`hamiltonian`, `probs_exact`) | QM9 SMILES | feature generation | **VERIFIED** | the dynamics is an exact *classical* state-vector simulation (dense `eigh`); no quantum device, circuit or Qiskit; 2-D graph only | "classically simulated (exact state-vector) interacting spin dynamics defined on the heavy-atom graph" |
| 2 | "one qubit per heavy atom" | methodological | `nq == heavy` for all 64,315 featurised molecules (`a6`) | `qgd.mol_graph` | QM9 (1–9 heavy atoms) | — | **VERIFIED** | hydrogens enter only through the on-site field δ_u; max 9 qubits on QM9 (not the 14 of the external set) | as written, plus "(1–9 qubits on QM9)" |
| 3 | quantum dynamics "derive[s] molecular-pair representations" | methodological | code: the representation is **per molecule** (144-d); pairs enter only through the difference g(i) − g(k); the pair scale model uses classical descriptors | `qgd.features_from_probs`; `s1_qm9.py: evaluate` | — | — | **INCORRECT (as worded)** | there is no pair representation | "per-molecule representations whose predicted errors are differenced within each isomer pair" |
| 4 | representations "used to predict GFN2-xTB error relative to G4(MP2) for each isomer pair" | methodological | target = TRAIN-bond-count-corrected per-molecule atomisation-energy error, r = b − cᵀz; pair differential error = r_i − r_k; rebuilt from raw data (`a0`) | `s1_qm9.py: correct`; `qml_main.py: Ymat` | MultiXC-QM9 + QM9-G4(MP2) | — | **PARTIALLY VERIFIED** | (i) per-molecule, not per-pair; (ii) the target is the *residual after a TRAIN-fitted linear bond-count correction*, not the raw GFN2-xTB error (raw mean offset 586 kcal/mol); (iii) the reference is the G4(MP2) 0 K atomisation energy with 0.9854·ZPE added back, i.e. electronic | "predict, for each molecule, the residual GFN2-xTB atomisation-energy error relative to G4(MP2) after a linear bond-count correction; the pairwise differential error is the difference of two predictions" |
| 5 | predicted errors "incorporated into a classical certification framework" | methodological | code: the frozen S1 `evaluate` is executed unmodified with bc − g | `frozen_b0.py`, `qml_eval.py: assess` | — | — | **VERIFIED** | — | as written |
| 6 | "constructs simultaneous uncertainty bounds over molecular formula groups using split conformal calibration" | methodological / statistical | graph-max split-conformal quantile over 143 CAL formula graphs; rank ⌈144·0.95⌉ = 137; independently re-implemented (`a2`); abstract guarantee formalised in `RequestProject/S1Theory.lean` | `s1_qm9.py: evaluate`; `e1_common.conf_quantile` | CAL P1 graphs | — | **VERIFIED** (with qualification) | bounds are simultaneous **within** each formula graph (≤ 10 sampled pairs per formula), not across all graphs; the guarantee is marginal over calibration draws and requires exchangeable formula graphs | "simultaneous bounds within each formula-level graph (≤ 10 sampled isomer pairs), calibrated by split conformal prediction on the graph-maximum normalised residual" |
| 7 | "certified when its predicted energy gap exceeds a calibrated bound; otherwise … referred" | decision rule | `cert = |dhat| > σ·q`; the gap is computable without the reference (identity checked to 5e-13, `a2`) | `s1_qm9.py: cert_wrong` | — | — | **VERIFIED** | "wrong" is defined relative to G4(MP2), and ties (d_ref = 0) count as wrong | as written; add "correctness relative to G4(MP2)" |
| 8 | held-out QM9 set: 181 formula groups, 1,534 isomer pairs | numerical | independent re-implementation of split + P1 rule gives 181 / 1,534 / 2,749 molecules (`a1`); R, RR1, RR2 | `s1_qm9.py: build`; `a1_dataset_recount.py` | QM9 TEST portion (271 formulas; 181 with ≥ 5 molecules) | — | **VERIFIED** | the 1,534 pairs are *anchor → most-similar-isomer* edges (≤ 10 anchors per formula), not all isomer pairs (0.0035 % of the 43.3 M within-formula pairs); the TEST split had been used by earlier stages of the classical study | "181 held-out formula graphs comprising 1,534 anchor–nearest-isomer pairs" |
| 9 | classical framework: 287 certified, 2 incorrect | numerical | R; RR1; RR2; independent decision layer (`a2`) | frozen S1 | TEST | B0 | **VERIFIED** | across 200 random CAL/TEST re-splits B0 averages 255 ± 53 certificates (`a3b`): 287 is one realisation | as written, "on the frozen split" |
| 10 | QGD-Δ: 352 certified, 0 incorrect | numerical | R; RR1; RR2; `a2`; re-tuned from features (`a5`, max pred. diff 2e-10) | `qml_main.py`, `qml_eval.py` | TEST | Q1 | **VERIFIED** | "0 incorrect" versus "2" carries no statistical weight (exact binomial p = 0.5); across re-splits Q1 issues ≥ 1 wrong certificate in 48 % of splits (B0: 52 %) (`a3b`); with six other random 8,000-molecule training subsamples Q1 gives 335/0, **272/5**, 233/2, 136/1, 257/0, 252/1 (`a5`, `a5b`, `a5c`) | "352 (0 wrong) with the frozen training subsample"; do not present 0 vs 2 as evidence of higher reliability |
| 11a | +65 additional certificates | numerical | R; RR1; RR2; `a3` | `qml_eval.paired_test` | TEST | Q1 vs B0 | **VERIFIED** (for the frozen subsample and split) | conditional on one CAL draw and one training subsample. Six other subsamples give +48, **−15, −54, −151, −30, −35**: QGD-Δ exceeds B0 in only 2 of 7, and the frozen subsample is the most favourable (`a5`, `a5b`, `a5c`) | "+65 with the frozen training subsample; across seven random training subsamples the mean difference was −25 (positive in 2 of 7)" |
| 11b | 95 % CI [39, 92] | statistical | graph-cluster percentile bootstrap, 10,000 resamples; reproduced exactly with the same seed; 100,000 resamples give [39, 91] (`a3`) | same | — | — | **PARTIALLY VERIFIED** | the upper limit depends on Monte-Carlo noise; the CI covers only TEST-graph sampling. With calibration resampling the difference is +93 (95 % range [−25, 244]); over CAL/TEST re-splits +125 (range [17, 229]) | "+65 (graph-cluster bootstrap 95 % CI 39–92, conditional on the calibration set)" |
| 11c | Holm-adjusted p = 0.0005 | statistical | sign-flip permutation, 10,000 permutations; raw p = 1/10,001 is the **minimum attainable**; Holm × 5 = 0.0005 is therefore a resolution floor; 10⁶ permutations give raw p ≤ 1e-6, Holm ≤ 5e-6; Wilcoxon on graph differences p = 3.3e-6 (`a3`) | same | — | — | **PARTIALLY VERIFIED** | reported as a point value although it is a bound | "Holm-adjusted p < 0.001 (sign-flip permutation test over formula graphs)" |
| 12a | mean-field model: 358 certified | numerical | R; RR1; RR2; `a2`; `a5` | `qgd.meanfield`, `features_from_marginals` | TEST | B5-MF | **VERIFIED** | — | as written |
| 12b | "matched classical mean-field model using the same dynamics" | methodological | code: same Hamiltonian, parameters, time grid, 144-d readout layout, kernel family, grid, subsample, target, split and decision layer; **different dynamics** (product-state/Gutzwiller Bloch equations) and a product-distribution readout | `qgd.meanfield` | — | — | **INCORRECT (as worded)** | it is the mean-field *approximation* of the same Hamiltonian, not the same dynamics | "a matched classical control that replaces the exact many-body dynamics of the same Hamiltonian by its product-state (mean-field) approximation" |
| 12c | difference −6 | numerical | R; RR1; RR2; `a3` | `qml_eval` | TEST | Q1 vs B5-MF | **VERIFIED** | not robust (see 12e) | as written, "on the frozen split" |
| 12d | p = 0.62 | statistical | sign-flip permutation; raw = Holm (the largest p in the family); 10⁶ permutations 0.622; Wilcoxon 0.614 | same | — | — | **VERIFIED** | CI [−26, 14]; a non-significant test is not evidence of equivalence | "p = 0.62 (Holm-adjusted; 95 % CI −26 to 14)" |
| 12e | "showing that the improvement over the classical framework was not attributable to the quantum component" | interpretive | on the frozen split B5-MF − B0 = +71, so the mean-field control reproduces the gain. **But** the Q1 − B5-MF sign is unstable: re-splits give mean +42, positive in 89.5 % of 200 splits (`a3b`); t_max = 1 gives +35, t_max = 2 gives +90, n = 500 gives +26, n = 2,000 gives −27, extended grid gives −44 (R, `qml_secondary_tests.json`); feature blocks: P(N) −154, element block +47, bond block −8 (`a5`); six new random 8,000-molecule training subsamples give Q1 − B5-MF = +16, −44, −95, −240, −109, +52 (`a5`, `a5b`). Stronger evidence against a quantum-specific role: an RBF model on **11 composition/bond-count descriptors** certifies 353 (`a5`), and switching the interaction off (U = 0, no quantum correlations) certifies **418**, i.e. +66 over Q1 (`a5`) | `qml_secondary.py`; audit `a3b`, `a5` | TEST (+ re-splits) | — | **OVERSTATED** | the pre-registered test cannot "show" absence of a quantum contribution; the direction depends on split and specification | "The matched mean-field control certified as many pairs (358; difference −6, p = 0.62), so no quantum-specific contribution was detected; exploratory analyses showed that the sign of this difference depends on the evolution time, training-set size and data split." Diagnostic evidence (composition-only model, U = 0) can be added once it is confirmed in Stage 2 |
| 13 | Weisfeiler–Lehman graph kernel: 523 | numerical | R; RR1; RR2; `a2` | `compute_features.wl_labels`; `qml_main REPS` | TEST | B5-WL | **VERIFIED** | WL labels filtered to those present in ≥ 5 subsample molecules (deviation D1) | as written |
| 14 | fingerprint kernel: 505 | numerical | R; RR1; RR2; `a2` | `krr.Rep('tanimoto')` | TEST | B4 | **VERIFIED** | B4 has 1 wrong certificate and **under-covers** (graph coverage 0.906, CP [0.854, 0.944]); the abstract omits this | "505 (1 wrong; graph coverage 0.906, below the 0.95 target on this split)" |
| 15 | gradient boosting: 615 | numerical | R; RR1; RR2; `a2` | `qml_main.run_b3` | TEST | B3 | **VERIFIED** | B3 trains on all 34,610 TRAIN molecules with 1,241 RDKit descriptors + Morgan counts, fixed hyper-parameters; the kernel models use 8,000 molecules. This favours B3 by design (strongest classical baseline not weakened) | as written, stating B3's larger training set |
| 16 | QGD-Δ predictions correlate at 0.85 with mean-field | numerical | Pearson r = 0.8546 over the per-molecule predictions for the 2,749 TEST-edge molecules (R; RR1; RR2; `a3`) | `qml_kernel_audit.py` | TEST-edge molecules | — | **VERIFIED** (with qualification) | molecule-level; at the decision-relevant pair level (predicted differential errors) r = 0.73; Spearman 0.84; certificate sets overlap with Jaccard 0.79 | "per-molecule predictions correlated with r = 0.85 (pairwise predicted differential errors: r = 0.73)" |
| 17a | finite shots, 1,000 shots per time point | methodological | multinomial sampling of 1,000 bitstrings at each of 8 times (8,000 samples per molecule) for the 13,974 training/edge molecules | `qgd.sample_probs`; `compute_features.f_noise` | — | — | **VERIFIED** | model hyper-parameters are reused from the ideal model (not re-tuned); CAL molecules outside edges keep ideal features | as written |
| 17b | 246 certified pairs | numerical | recorded value reproduced **from the stored noisy features** (`a4`); **not reproduced from scratch**: the sampler seed includes `hash(mode)`, which Python salts per process. Rerun 1 gives 265 and rerun 2 gives 277, and 10 fully seeded audit realisations give mean 242.9, SD 26.0, range 196–281 (95 % CI of the mean 224–261); all 12 regenerated values are < 287 | `compute_features.py: f_noise` | — | — | **PARTIALLY VERIFIED** | a single unseeded realisation, reported as if deterministic | "about 240 certificates (mean 243, SD 26 over 10 independent 1,000-shot realisations), below the classical framework in every realisation" |
| 17c | "below the classical framework" | comparative | all 12 realisations < 287 (`a4`, RR1) | — | — | — | **VERIFIED** | — | as written |
| 18 | "does not establish a quantum-specific performance advantage" | interpretive | Q1 < B5-WL, B4, B3 (all p < 1e-5); Q1 ≈ B5-MF; U = 0 and the composition-only model are ≥ Q1 | — | — | — | **VERIFIED** | — | as written |
| 19 | "an improvement over the existing certification approach under noiseless simulation" | interpretive | GFN2-xTB +65, PBE/SZ +25, PBE/DZP +52, but **B3LYP/TZP −24** (Holm p = 0.036, R); re-splits: Q1 > B0 in 98.5 % | `qml_eval` | TEST, 4 levels | — | **OVERSTATED** (scope and robustness) | holds for 3 of 4 approximate levels; reversed at B3LYP/TZP; not robust to the training subsample (Q1 − B0 = +65, +48, −15, −54, −151, −30, −35 over seven subsamples); the gain is reproduced by the classical mean-field and composition-only controls | "an improvement for GFN2-xTB (and for PBE/SZ and PBE/DZP, but not B3LYP/TZP) under noiseless simulation, which is equally obtained by classical controls" |
| 20 | "Can QML improve selective certification…" / keyword "Quantum machine learning" | framing | the learner is classical KRR on features from a classical simulation of quantum dynamics; no trainable quantum parameters; no quantum hardware | — | — | — | **PARTIALLY VERIFIED** | "QML" is defensible only as "quantum-inspired / simulated quantum feature map" | "a simulated quantum-dynamics feature map combined with classical kernel ridge regression" |
| 21 | the approach "is benchmarked against … established classical learning methods" | methodological | B3, B4, B5-WL use the same split, target and decision layer | `qml_main.py` | — | — | **VERIFIED** | — | as written |

## 2. Classification of the statements flagged in the brief

| Item | Classification | One-line reason |
|---|---|---|
| "one qubit per heavy atom" | VERIFIED | checked for all 64,315 molecules |
| "quantum machine learning" | PARTIALLY VERIFIED / framing risk | classical simulation of quantum dynamics + classical KRR |
| "predict GFN2-xTB error" | PARTIALLY VERIFIED | per-molecule residual after bond-count correction; not per pair |
| "split conformal calibration" | VERIFIED | graph-max split conformal, rank 137 of 143 |
| 181 groups | VERIFIED | independent recount |
| 1,534 pairs | VERIFIED | independent recount (anchor–nearest-isomer edges) |
| 287 (2 wrong) | VERIFIED | reruns plus independent decision layer |
| 352 (0 wrong) | VERIFIED | reruns plus independent decision layer |
| 358 | VERIFIED | same |
| 523 | VERIFIED | same |
| 505 | VERIFIED (omits under-coverage and 1 wrong) | same |
| 615 | VERIFIED | same |
| +65 | VERIFIED | same |
| CI [39, 92] | PARTIALLY VERIFIED | Monte-Carlo upper limit; conditional on one calibration draw |
| Holm p = 0.0005 | PARTIALLY VERIFIED | permutation resolution floor, not a point estimate |
| −6 | VERIFIED | frozen split only |
| p = 0.62 | VERIFIED | — |
| "not attributable to the quantum component" | **OVERSTATED** | absence of evidence; sign unstable across splits and specifications |
| "same dynamics" | **INCORRECT** | mean-field approximation, not the same dynamics |
| "molecular-pair representations" | **INCORRECT** | per-molecule representation |
| 0.85 correlation | VERIFIED (molecule level) | pair level 0.73 |
| 1,000 shots | VERIFIED | — |
| 246 | PARTIALLY VERIFIED | unseeded single realisation; regenerated mean 243 ± 26 |
| "improvement over the existing certification approach" | OVERSTATED (scope and robustness) | reversed at B3LYP/TZP; below B0 in 5 of 7 training subsamples; matched by classical controls |

## 3. Verdict on the abstract

The abstract has **no numerical fabrication**. All 13 certificate counts, the paired differences and p = 0.62 reproduce
exactly from a clean clone, and they are reproduced again by independent decision-layer code. Three problems remain:

* **Two methodological descriptions are incorrect as worded:** "molecular-pair representations" and "mean-field model
  using the same dynamics".
* **Two interpretive sentences are overstated:** "showing that the improvement … was not attributable to the quantum
  component", and the unscoped "improvement over the existing certification approach".
* **Two statistical quantities are reported with false precision:** p = 0.0005, which is a floor, and 246, which is an
  unseeded single draw.

The abstract's final conclusion, that the study "does not establish a quantum-specific performance advantage", is
supported by the evidence, and the audit evidence actually strengthens it.
