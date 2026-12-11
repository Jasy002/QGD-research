# 04 — Results structure, attribution, robustness, finite shots, figures, tables, discussion, limitations, future work

## 1. Main results structure (§9 of the paper)

**Table 2** goes in the main text, not the supplement. It uses the frozen evaluation (GFN2-xTB; 181 graphs; 1,534 edges).

| Block | Model | Certified (rate) | Wrong (error rate among certified) | Graph coverage [CP] | Median bound | Q1 − model [CI]; exact Holm p |
|---|---|---|---|---|---|---|
| BASELINE | B0, certification graph | 287 (18.7 %) | 2 (0.70 %) | 0.934 [0.887, 0.965] | 10.56 | +65 [39, 92]; 4.4 × 10⁻⁶ |
| QGD-Δ | Q1 | 352 (22.9 %) | 0 (0 %) | 0.961 [0.922, 0.984] | 11.49 | — |
| MATCHED MEAN FIELD | B5-MF | 358 (23.3 %) | 0 (0 %) | 0.928 [0.880, 0.961] | 10.47 | −6 [−26, 14]; 0.62 |
| WL | B5-WL | 523 (34.1 %) | 0 (0 %) | 0.961 [0.922, 0.984] | 8.45 | −171 [−201, −141]; < 10⁻²² |
| FINGERPRINT | B4 | 505 (32.9 %) | 1 (0.20 %) | **0.906 [0.854, 0.944]**† | 8.68 | −153 [−181, −124]; < 10⁻¹⁹ |
| GRADIENT BOOSTING | B3‡ | 615 (40.1 %) | 0 (0 %) | 0.956 [0.915, 0.981] | 6.63 | −263 [−298, −229]; < 10⁻³⁴ |

† Under-covers on this realisation; mean coverage over 200 re-splits is 0.952.
‡ Trained on 34,610 molecules (4.3× the kernel models) with 1,241 descriptors.

The caption must state:
* every CI and p-value is conditional on one training subsample and one CAL/TEST split;
* 0 vs 2 wrong certificates carries no inferential weight (exact binomial p = 0.5);
* the percentages are computed directly from the counts.

## 2. Quantum attribution analysis (major section)

| Question | Evidence | Answer |
|---|---|---|
| 1. QGD-Δ vs original certification: is there an improvement? | +65 on the frozen draw; 98.5 % positive over 200 re-splits of the frozen models; but 2/7 (Stage 1) and 5/20 (Stage 2 MSE) training draws above B0; 20/20 under PD-CV; reversed at B3LYP/TZP | **Yes, in the frozen evaluation.** It is draw- and criterion-dependent |
| 2. QGD-Δ vs matched mean field: is there quantum-specific evidence? | −6 (p = 0.62); 7 Stage 1 draws: −240 … +52; Stage 2 P5: −17.8 / +5.0, inconclusive; P2 (hybrids): −56 / −15; molecule-level r = 0.85 | **No quantum-specific evidence. Equivalence not shown** |
| 2b. Does the interaction (the only correlation source) help? | U0 418 vs 352 (coverage 0.928); Stage 2 P6 −180 / −46 (U0 fails the gate); P3 C11⊕Q < C11⊕U0 (−120 / −54, both pass the gate) | **No.** Removing it does not hurt and in valid comparisons helps |
| 2c. Where does Q1's performance sit? | element-occupation block alone 349 ≈ 352; P(N = k) block, the most direct many-body carrier, 76; C11 alone 353 | **Consistent with** a nonlinear composition/occupation descriptor. Interpretation only |
| 3. QGD-Δ vs stronger classical learners | −153 to −263 (frozen draw); below them in 99–100 % of re-splits; Q's best Stage 2 draw (423) < fingerprint re-split mean (483) | **No.** Strong classical learners win |
| 4. Ideal vs finite-shot QGD-Δ | 242.9 ± 26.0 (protocol i) and 19.1 ± 7.8 (protocol ii) at 1,000 shots; both below B0 | **Not robust** to measurement estimation |
| 5. Across training draws | 257.5 ± 40.3 (MSE); 382.9 ± 25.8 (PD) | **Unstable under the original criterion.** Stabilised by a non-quantum selection change |

**Required closing paragraph of the section.** QGD-Δ is *quantum-derived*: its features are statistics of a simulated
interacting quantum dynamics. It is not shown to be *quantum-advantageous*: no comparison isolates a benefit from the
quantum correlations. The two terms must never be used interchangeably.

## 3. Robustness section

| Analysis | Result | Label |
|---|---|---|
| 20 training draws, MSE-CV | 257.5 ± 40.3; 5/20 > B0 | PRE-SPECIFIED (PS-S2; reported as an estimate) |
| 20 training draws, PD-CV | 382.9 ± 25.8; 20/20 > B0 | PRE-SPECIFIED (secondary arm) |
| 7 Stage 1 draws | 262.4 ± 71.1; 2/7 > B0 | POST-HOC (audit) |
| Hyper-parameter selection mechanism (λ-profile, FIX arm, ρ(cert, q̂)) | ridge level misaligned with pair differences; calibration-quantile variance | PRE-SPECIFIED diagnostics (D1–D6); the λ-profile is a labelled diagnostic, never used for selection |
| Interaction ablation (U0, P3, P6, P8) | negative | Stage 1 U0: POST-HOC. Stage 2: PRE-SPECIFIED |
| Representation controls (C11, ND24, MF, hybrids) | C11 353 (Stage 1); ND24/U0 higher but below gate | Stage 1 C11: POST-HOC. Stage 2: PRE-SPECIFIED |
| Feature-block ablation | element block carries the performance | POST-HOC (Stage 1 a5) |
| Evolution time (T = 2/4/8) and extended grid | Q − MF sign flips (+35, +90, −6, −44) | PS-QML failure-first (depth); grid D2 POST-HOC. EXPLORATORY |
| Training-data size | Q − MF never supported (Stage 2); 369 / 338 / 352 (Stage 1) | PS-S2 (H8); PS-QML (500 / 2,000) |
| Molecule- vs pair-level correlation | 0.85 vs 0.73 | POST-HOC (pair level, Stage 1) |
| CAL/TEST re-splits (200) | ranking B3 > WL > B4 > {Q1, MF} > B0 stable; Q1 vs MF not | POST-HOC (Stage 1) |
| Calibration bootstrap | within-draw SD ≥ across-draw SD | PS-S2 (D3) and POST-HOC (Stage 1) |
| Formula-group split | formula-disjoint; graph-level unit | PRE-SPECIFIED (frozen) |
| Leakage tests | none found; note that the frozen "reference-permutation invariance" check is tautological and must not be cited as a leakage test | POST-HOC audit |
| Element-class holdout | Q1 best only in CHNO; descriptive | PS-QML (failure-first), no paired test |
| External X1 / X2 | underpowered; no advantage | PS-QML |
| Analog noise model | 307 recorded → 203 / 262 in reruns (unseeded) | PS-QML; **NOT REPRODUCIBLE**, supplement only with the caveat |

## 4. Finite-shot section

* **Question.** What happens when the representation is *estimated from measurements* rather than evaluated exactly?
* **Why it matters.** On any physical device, features are frequencies from finite samples. A representation whose value
  depends on exact probabilities has not shown operational relevance. Shot noise is also amplified by feature
  standardisation.
* **Ideal vs finite-shot must not be mixed.** Every ideal number (352, 257.5, 382.9) is an exact-simulation number.

| Version | Protocol | Shots per time point | Seed / realisations | Result | Reproducibility status | Use in the paper |
|---|---|---|---|---|---|---|
| Recorded (QML stage) | train and deploy on shot features | 1,000 | `hash()`-salted, 1 draw | 246 / 1 | NOT exactly reproducible; stored features reproduce 246 | historical (abstract) value only |
| Stage 1 a4 | same as the recorded protocol, seeded | 1,000 | [20260929, i, 7000 + r, 1000], 10 | **242.9 ± 26.0** (196–281); 10/10 < B0; 6 wrong | VERIFIED | **main finite-shot result, protocol (i)** |
| Stage 1 reruns | recorded code, unseeded | 1,000 | 2 | 265, 277 | in distribution only | do not cite as values |
| Stage 2 FS1 | exact-trained recorded model, shot deployment | 1,000 / 10,000 | [20261001, 3, S, r, i], 20 / 10 | **19.1 ± 7.8** (15.2 % wrong); 39.9 ± 15.4 | VERIFIED | **main result, protocol (ii)** |
| Stage 2 FS2 | each draw's model, shot deployment | 1,000 | r = 1000 + j, 20 × 1 | MSE 11.6 ± 5.0; PD 19.6 ± 9.7 | VERIFIED | supplement |
| Engineering check | FS1 model | 100,000 | — | 131 / 1 | VERIFIED (not a protocol experiment) | supplement (convergence) |
| Recorded 100 / 10,000 shots, analog noise | protocol (i), unseeded | 100 / 10,000 / 1,000 + noise | 1 | 228 / 321 / 307 | NOT reproducible (reruns 148 or 233 / 311 or 332 / 203 or 262) | supplement with caveat, or omit |

Allowed statement: *"Under finite-shot estimation (1,000 shots per time point), certification fell below the baseline
certifier in every realisation: 242.9 ± 26.0 when the model was trained on shot-estimated features, and 19.1 ± 7.8 (with a
15 % wrong-certificate rate among the few certificates) when a model trained on exact features was deployed on
shot-estimated features."*

Interpretation (supported by the Stage 2 engineering check, labelled as interpretation): standardisation divides
low-variance features, especially the P(N = k) block, by tiny training SDs, so shot noise moves molecules by about 0.83×
the typical squared inter-molecule distance.

## 5. Figures (only those needed)

Figures 1, 2, 3 and 4 below are needed; Figure 5 is recommended. The brief's Figure 6 ("decision-level certification
concept") is merged into Figure 1 to avoid duplication. **The QML stage generated no figures; all of them must be
produced from the committed result files.**

| Figure | x-axis | y-axis (unit) | Groups | Statistical annotation | Expected interpretation | Possible misreading |
|---|---|---|---|---|---|---|
| **1. Workflow and certification concept** | schematic | — | SMILES → graph → H(x) → exact simulation → 144 features → KRR g → corrected gap d̂ vs bound q̂σ → certify or refer | the inequality \|d̂_e\| > q̂σ_e; the CAL/TEST/TRAIN roles | where the quantum part sits: the feature stage only | that the certification layer is quantum |
| **2. Certification outcomes, frozen evaluation** | model (B0, Q1, MF, WL, FP, GB) | certified pairs (count of 1,534); wrong as an overlay marker | six bars | paired CI of Q1 − model; coverage label per bar; B4 under-coverage flagged; B3 data budget flagged | Q1 > B0; Q1 ≈ MF; strong learners ≫ Q1 | reading the bars as accuracy; reading 0 vs 2 wrong as reliability |
| **3. Quantum vs matched mean field (attribution)** | (a) per-molecule MF prediction; (b) setting (frozen, 7 draws, 20 draws MSE/PD, T, n, blocks) | (a) Q1 prediction (kcal/mol); (b) Q − MF difference (certificates) | (a) scatter, 2,749 molecules; (b) forest plot | r = 0.85 (molecule) with pair-level 0.73 in the caption; CIs; ±15 equivalence band; exploratory rows shaded | the difference straddles 0 and changes sign; no quantum-specific signal | "r = 0.85 shows they are the same model"; the exploratory +90 read as a finding |
| **4. Twenty-draw robustness** | representation × arm | certified pairs per draw | Q, MF, C11, U0, ND24, hybrids; MSE vs PD; B0 = 287 line; frozen 352 marker | per-draw dots, box/violin; gate failures hatched | 352 lies above the whole MSE distribution; PD lifts Q; MF/U0/ND24 comparable or higher | PD gain read as quantum; below-gate ND24/U0 counts read as equal-coverage wins |
| **5. Finite-shot degradation** | shots per time point (log; 10³, 10⁴, 10⁵, ∞) | certified pairs | protocol (i) and protocol (ii) as separate series; B0 line | mean ± SD, all realisations shown; wrong-rate labels | both protocols fall below B0 at 1,000 shots; slow recovery with S | mixing the two protocols; extrapolating to hardware |

## 6. Tables

| Table | Content | Placement |
|---|---|---|
| **1. Dataset and split** | sources, counts (133,055; 617 formulas; TRAIN/CAL/TEST formulas and molecules; 143/181 graphs; 1,534 edges; 2,749 molecules); P1 rule; reference definition | main |
| **2. Main certification results** | §1 above | main |
| **3. Matched and classical controls** | combined with Table 2 (avoids duplication): MF, WL, FP, GB are in Table 2; C11 (353), U0 (418) and the shuffled/random controls go to the Table 6 ablation block | merged |
| **4. Twenty-draw robustness** | 8 representations × 2 arms: mean, SD, range, # > B0, coverage, wrong rate, gate; P1–P8 contrasts | main |
| **5. Finite-shot analysis** | §4 table (verified rows only in main) | main |
| **6. Ablations** | Stage 1 (C11, U0, blocks, T, n, shuffled, random; POST-HOC/EXPLORATORY labels) and Stage 2 ladder ND24 → U0 → MF → Q | main or supplement |
| **7. Claim/evidence audit for reviewers** | condensed `05_CLAIM_LEDGER_AND_STRESS_TEST.md` | supplement |
| S1. Secondary levels (PBE/SZ, PBE/DZP, B3LYP/TZP) | including the B3LYP/TZP reversal | supplement, **referenced in the main text** |
| S2. External X1/X2, element-class holdout, low data, strata | descriptive | supplement |
| S3. Statistics provenance (p-value versions) | `06_STATISTICS_AUDIT.md` §2 | supplement |

## 7. Results narrative order

1. RQ1: Table 2 / Fig. 2, stating A.
2. RQ3: Fig. 4 / Table 4 immediately after, so that A is never read alone.
3. RQ2: Fig. 3, Table 6, stating C.
4. Strong baselines, stating B.
5. RQ4: Fig. 5 / Table 5.

## 8. Discussion: answers to the brief's questions

* **Why did QGD-Δ improve over B0 on the frozen draw?** Because any reasonable TRAIN-fitted Δ-correction of the
  per-molecule residual narrows differential errors (MAE 3.39 → 2.72 kcal/mol). C11 (353), MF (358) and U0 (418)
  reproduce the gain. Stage 2 diagnostics indicate that its size depends on the ridge level chosen by an MSE criterion
  that does not target pair differences, and on the extreme-value calibration quantile. *Supported by experiment.*
* **What the mean-field result implies.** It leaves no detectable room for a quantum-correlation contribution on this
  task. It does not prove there is none: equivalence within ±15 certificates failed because the paired SD across draws is
  65–76.
* **What the stronger baselines imply.** The limiting factor is the information the representation carries about the
  differential error, not the learning machinery: WL uses the same graph, kernel family and data budget and gains 171.
* **Why finite-shot degradation matters.** Any operational version of the representation is shot-estimated. At
  realistic budgets the method falls below the baseline it improved on, so even the frozen-draw gain does not transfer to
  measured features.
* **Lesson for evaluating QML.** An improvement over a fixed baseline is not evidence for a quantum contribution. Matched
  classical limits of the same Hamiltonian, multi-draw designs and decision-level endpoints change the conclusion. A
  single favourable draw can produce a highly significant but conditional p-value (4.4 × 10⁻⁶ on a draw that is at the top
  of its distribution).
* **What can be concluded about quantum computation.** Nothing positive. Within this study, simulated quantum
  correlations were not shown to contribute to certification efficiency.
* **What cannot be concluded.**
  * That quantum dynamics is useless for molecules in general.
  * Anything about hardware, larger molecules (> 9 qubits on QM9; X1 only to 14), other chemistries, other references, or
    other feature maps.
  * That the gain is *proven* classical (equivalence not shown).
* **Forbidden mechanistic language.** "captures higher-order correlations", "entanglement encodes bonding". Allowed:
  "the performance is consistent with a nonlinear composition/occupation descriptor (element-block ablation 349 of
  352)", labelled as interpretation.

## 9. Limitations (all required)

1. Classical simulation only; exact state vectors with ≤ 9 qubits (QM9), ≤ 14 (X1). No quantum hardware.
2. No quantum advantage demonstrated, and none is possible at this scale (exactly simulable in about 0.036 CPU-s per
   molecule).
3. Fixed feature map; Hamiltonian constants not tuned; no learned quantum parameters.
4. Classical downstream learner (RBF-KRR) and classical certification layer.
5. QM9 scope: C/H/N/O/F, ≤ 9 heavy atoms, 2-D graphs (no stereochemistry or conformers), similarity-selected edges.
6. Reference limitations: correctness is relative to electronic G4(MP2), not experiment.
7. Stronger classical baselines win. B3 had a larger data budget; B4 under-covers on the frozen split; strong baselines
   were not re-run over the 20 draws.
8. Training-draw sensitivity of the headline; a single fixed CAL/TEST split in Stage 2; calibration variance as large as
   draw variance.
9. Finite-shot degradation under both protocols; the analog-noise and the 100- and 10,000-shot recorded values are not
   reproducible.
10. Novelty search limits: no Scholar, Scopus, WoS or patent databases; mostly abstract-level screening; overlap 4–5
    with the closest representation work.
11. Generalisation: external X1 underpowered (power 0.37); X2 a single graph; validity not claimed under distribution
    shift.
12. Computational scaling: exact simulation is exponential in qubits, so molecules > ~20–30 heavy atoms cannot be
    simulated. The Trotter estimate (mean ~750 two-qubit gates) is not a hardware result.
13. Protocol timestamps not independently verifiable; the TEST split was reused by earlier classical stages of the
    programme.
14. PD-CV selects the grid-edge bandwidth in 95 % of draws.
15. The cost accounting omits the calibration and training references.

## 10. Future work (only what follows from the evidence; no advantage claims)

* A variance-reduced equivalence test of Q − MF (re-split averaging or cross-conformal; TOST δ = 15), as pre-specified in
  `ST2/STAGE2_DECISION.md`.
* Independent G4(MP2)-level isomer benchmarks of adequate size for an external confirmatory test.
* A shot-aware feature standardisation, applied identically to MF and U0 controls; this would repair a deployment
  defect, not create an advantage.
* Hardware-aware evaluation, only together with matched classical limits and stated shot budgets.
* Applying the same attribution template (mean-field, non-interacting and no-dynamics limits, multi-draw) to other
  quantum-derived representations.
