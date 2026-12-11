# STAGE 2 — RESULTS

Protocol: `STAGE2_ENHANCEMENT_PROTOCOL.md`, pre-registered in the git commit *"Stage 2: pre-registered enhancement
protocol …"*. That commit came before any Stage-2 test-set experiment. Deviations are listed in §15 of the protocol:
one numerical-feasibility rule and one execution-only change.

Sources for the numbers below:
* complete machine-generated tables: `results/s2_tables.md`;
* all statistics: `results/s2_summary.json`;
* every individual fit: `results/main/`, `results/lowdata/`, `results/s2_fixhp.json` and `results/s2_fs1_*.json`.

To regenerate, run the following from the repository root, in this order:
1. `scripts/s2_features.py`
2. `s2_validate.py`
3. `s2_shots_fs1.py`
4. `s2_main.py`
5. `s2_fixhp.py`
6. `s2_lowdata.py`
7. `s2_analysis.py`
8. `s2_report.py`

---

## 0. Overview of experiments and decisions

| # | Experiment | Hypothesis | Result (one line) | Decision |
|---|---|---|---|---|
| E0 | Engineering validation | – | Q 352/0, MF 358/0, C11 353/2, U0 418/1 reproduced exactly | pass (SC1 not triggered) |
| E1 | 20-draw robustness protocol (8 representations × 2 selection arms) | robustness estimate | QGD-Δ, frozen criterion: **257.5 ± 40.3** (range 173–315); PD criterion: **382.9 ± 25.8** (329–423) | reported (not a test) |
| E2 | Complementarity: C11⊕Q vs C11 | H1 | MSE arm +20.4 [−18.6, 53.5], inconclusive; PD arm +75.3 [49.9, 100.5], supported | **H1 not supported in the primary arm** (supported only in the secondary arm) |
| E2 | Quantum-specific complementarity: C11⊕Q vs C11⊕MF and C11⊕U0 | H2 | vs MF: −56.0 [−109, −6] (MSE), −15.3 [−46, 14] (PD), inconclusive; vs U0: −120.3 / −53.9, **negative** | **H2 rejected** |
| E2 | Ablation ladder ND24 → U0 → MF → Q | H3 | every step that adds dynamics or interaction *lowers* certification. Q−MF is inconclusive (−17.8 / +5.0) | no stage of the quantum dynamics adds certificates |
| E2 | QGD-Δ alone vs C11 | H4 | MSE −67.1, **negative**; PD +54.8, supported | arm-dependent; **not supported in the primary arm** |
| E3 | Decision-aligned hyper-parameter selection (PD-CV) | H6 | Q: mean +125.4 [103.9, 146.9]; SD ratio 0.64 [0.42, 0.99]; coverage 0.946; wrong rate 0.33 % | **accepted for QGD-Δ and the Q-hybrid** as a *pipeline* enhancement; not uniform (MF fails the validity gate under PD) |
| E4 | Instability diagnostics D1–D6 | H5 | at the MSE-chosen ridge, certification is extremely λ-sensitive (λ-profile range 359 certificates for Q); fixing hp barely reduces SD (0.91 [0.73, 1.03]); calibration-bootstrap SD (53) ≥ across-draw SD (40) | **H5 partly supported**: the dominant driver is the ridge *level* chosen by the misaligned criterion, plus calibration-quantile variance, not selection jumping between draws |
| E5 | Finite shots FS1 (recorded model, trained on exact features, deployed with shots) | H7 | 1,000 shots: **19.1 ± 7.8** (3–34); 10,000 shots: 39.9 ± 15.4; wrong rate 15 % at 1,000 shots | **H7 rejected**: catastrophic |
| E5 | Finite shots FS2 (20 draws × 1 realisation) | H7, G | Q 11.6 ± 5.0 (MSE) and 19.6 ± 9.7 (PD); the hybrid is no more robust | **H7 rejected; G rejected** |
| E6 | Low data (n = 800 / 2,000 / 4,000) | H8 | Q−MF never supported at any n in either arm; Q−C11 negative (MSE, 4,000) or supported (PD, all n) | **H8 rejected** (no quantum-specific inductive bias) |
| E7 | Molecular-class strata | H9 | no stratum supported; Q ≤ MF in all 5 strata | **H9 rejected** |
| CE1 / CE3 | Strong-kernel complementarity; topology control | conditional | triggers not met (P1 & (P2 or P3) not supported; P6 negative) | not run, as pre-specified |
| — | Mechanical §13 status | – | P2 and P5 are inconclusive, not equivalent | **Status E** (see `STAGE2_DECISION.md`) |

---

## 1. Common configuration (all experiments)

* **Dataset.** QM9 molecules joined with G4(MP2), as in the frozen `analysis/E0/data/qm9_molecules.csv` (133,055
  molecules).
* **Split.** Frozen formula-level S1 split (TRAIN / CAL / TEST). **Test set: 181 formula graphs, 1,534 isomer pairs,
  unchanged. No molecule was removed.** CAL: 143 graphs / 1,197 pairs. TRAIN P1 edges: 88 graphs / 742 pairs.
* **Target.** Bond-count-corrected GFN2-xTB − G4(MP2) atomisation-energy error. The correction is fitted on TRAIN
  molecules only, as frozen.
* **Certification.** The frozen graph-maximum split-conformal layer (α = 0.05; q̂ is the 137th of 143 CAL graph maxima),
  computed with the independent Stage-1 re-implementation, which is identical to the frozen one. The scale model is
  refitted on TRAIN edges for every fit, with cross-fitted TRAIN-edge predictions, as frozen.
* **Learner.** RBF-KRR identical to the frozen `krr.py` (standardisation and median-heuristic γ from the training draw).
  Hybrids use block-equalised concatenation (1/√d per block).
* **Grid** (common to all representations). m ∈ {1/64, …, 2}, λ ∈ {10⁻⁵, …, 1}: 48 points × 5 formula-grouped folds (the
  frozen fold hash).
* **Selection arms.**
  * **MSE-CV** (frozen criterion, primary).
  * **PD-CV** (pair-difference error on the held-out TRAIN P1 edges, secondary).
  * **FIX** (modal MSE selection, used as a diagnostic).
* **Seeds, fixed and stored in every result file.**
  * Training draw j: `default_rng([20261001, 1, j])`, j = 0…19.
  * Low-data subsets: `default_rng([20261001, 2, j])`.
  * Shots: `default_rng([20261001, 3, S, r, molecule_index])`.
  * Bootstraps: `[20261001, 4, j]` (calibration), `[20261001, 5]` (draws), `[20261001, 6]` (draws × graphs),
    `[20261001, 7]` (SD ratios).
  * The median-heuristic subsample uses `default_rng(0)`, as frozen.
  * **Python `hash()` is never used.**
* **Environment.** Python 3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6 (the
  versions recorded in Stage 1). 8 CPU cores; no GPU; no quantum hardware.
* **Quantum features.** Exact classical simulation of the unchanged QGD map (≤ 9 qubits for QM9). No quantum parameter is
  learned.

---

## 2. E0 — Engineering validation (`results/s2_validation.json`)

The frozen subsample was run with the frozen 5 × 4 grid and MSE-CV. Results:
* Q: 352/0 at (0.25, 0.01);
* MF: 358/0 at (0.25, 0.001);
* C11: 353/2 at (0.25, 0.01);
* U0: 418/1 at (0.25, 0.1).

All four match the recorded / Stage-1 values. **Pass.** The pre-registration attempt that gave MF 359 is discussed in
protocol §15.

---

## 3. E1 — 20-draw robustness protocol (Objective 4 statistics)

Training size is 8,000 molecules per draw, over 20 draws. The coverage target is 0.95. The validity gate requires mean
graph coverage ≥ 0.93 and a pooled wrong-certificate rate ≤ 1 %.

### MSE-CV arm (frozen selection criterion, extended common grid) — PRIMARY

| Representation | mean | median | SD | IQR | min | max | cert. rate | wrong total (rate) | graph cov. mean [min] | median bound kcal/mol (/2B) | gate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C11 (classical) | 324.6 | 332.0 | 23.9 | 323–338 | 257 | 352 | 0.212 | 34 (0.52 %) | 0.940 [0.923] | 10.10 (0.29) | pass |
| ND24 (no dynamics) | 494.6 | 502.5 | 46.2 | 487–523 | 328 | 537 | 0.322 | 4 (0.04 %) | **0.882** [0.851] | 7.93 (0.23) | **FAIL** |
| U0 (interaction off) | 437.8 | 435.5 | 21.5 | 425–461 | 395 | 471 | 0.285 | 4 (0.05 %) | **0.904** [0.878] | 8.01 (0.23) | **FAIL** |
| MF (mean field) | 275.3 | 282.0 | 75.4 | 215–318 | 159 | 408 | 0.179 | 29 (0.53 %) | 0.943 [0.884] | 13.63 (0.39) | pass |
| **Q (QGD-Δ)** | **257.5** | 253.5 | 40.3 | 237–290 | 173 | 315 | 0.168 | 29 (0.56 %) | 0.959 [0.939] | 14.42 (0.42) | pass |
| C11⊕Q | 344.9 | 361.5 | 81.9 | 316–390 | 94 | 479 | 0.225 | 63 (0.91 %) | 0.951 [0.912] | 12.48 (0.36) | pass |
| C11⊕MF | 400.9 | 421.0 | 91.2 | 348–468 | 219 | 517 | 0.261 | 4 (0.05 %) | 0.945 [0.884] | 10.36 (0.30) | pass |
| C11⊕U0 | 465.3 | 468.0 | 37.2 | 439–484 | 370 | 523 | 0.303 | 6 (0.06 %) | 0.932 [0.890] | 8.39 (0.24) | pass |

### PD-CV arm (decision-aligned criterion) — SECONDARY

| Representation | mean | median | SD | IQR | min | max | wrong total (rate) | graph cov. mean [min] | median bound (/2B) | gate |
|---|---|---|---|---|---|---|---|---|---|---|
| C11 | 328.1 | 327.0 | 17.1 | 317–344 | 293 | 352 | 34 (0.52 %) | 0.939 [0.917] | 10.10 (0.29) | pass |
| ND24 | 480.4 | 482.0 | 30.5 | 457–509 | 429 | 523 | 6 (0.06 %) | **0.907** | 7.79 (0.23) | **FAIL** |
| U0 | 429.1 | 429.0 | 24.4 | 416–442 | 382 | 470 | 6 (0.07 %) | **0.905** | 8.34 (0.24) | **FAIL** |
| MF | 377.9 | 392.5 | 58.6 | 340–426 | 244 | 450 | 12 (0.16 %) | **0.922** | 10.05 (0.29) | **FAIL** |
| **Q (QGD-Δ)** | **382.9** | 381.5 | **25.8** | 368–401 | **329** | 423 | 25 (0.33 %) | 0.946 [0.923] | 10.51 (0.30) | pass |
| C11⊕Q | 403.4 | 404.5 | 57.8 | 367–436 | 296 | 506 | 27 (0.33 %) | 0.950 [0.890] | 10.37 (0.30) | pass |
| C11⊕MF | 418.8 | 432.0 | 59.2 | 386–460 | 294 | 517 | 3 (0.04 %) | 0.951 [0.917] | 9.80 (0.28) | pass |
| C11⊕U0 | 457.4 | 473.0 | 40.5 | 434–484 | 364 | 520 | 10 (0.11 %) | 0.936 [0.890] | 8.54 (0.25) | pass |

Per-draw values, selected hyper-parameters, edge coverage, median |d̂|/bound, test MAE and molecules avoided are in
`results/s2_tables.md`.

**Relation to the recorded result.** Under the frozen criterion on the extended grid, QGD-Δ exceeds B0 = 287 in only
**5/20** draws, and never reaches 352 (maximum 315). Under PD-CV it exceeds B0 in **20/20** draws and reaches ≥ 352 in
18/20, with a mean of 382.9, i.e. 95.9 above B0. The recorded 352 therefore lies:
* above the whole MSE-arm distribution, which confirms Stage-1 finding 7;
* but **below** the PD-arm mean.

The Stage-1 six-draw values (352, 291, 277, 232, 347, 253) and the repository's seven-draw values are frozen and are not
replaced. After source reconciliation (`STAGE1_SOURCE_RECONCILIATION.md`), the seven recorded draws are VERIFIED and the
brief's six-draw set is UNRESOLVED: only 352 traces to a training draw. Stage 2 used 20 new, pre-specified draws and a different (extended) grid, so the numbers are not directly
interchangeable.

**Hyper-parameter edges (Objective 5).**
* **MSE arm.** Q is never at a grid edge (it selects (0.125, 10⁻³) in 18/20 draws), so the extended grid resolved the
  Stage-1 edge problem for QGD-Δ under the frozen criterion. Other representations still touch an edge in some draws:
  * m edge: C11 20 %, U0 30 %, MF 35 %;
  * λ edge: C11 15 %, MF 25 %, ND24 45 %.

  ND24 and MF exceed the 25 % limitation threshold.
* **PD arm.** Q selects the **smallest bandwidth multiplier m = 1/64 in 19/20 draws (95 %)**, above the pre-specified
  25 % limitation threshold, as is C11 (λ edge 60 %, m edge 55 %). **Limitation:** the PD-optimal kernel for QGD-Δ may lie
  beyond the grid, which was not extended after the results (protocol §11).

---

## 4. E2 — Primary contrasts (H1–H4, ablation ladder)

Differences are paired over 20 draws. The test is a two-sided Wilcoxon signed-rank test, with Holm correction over the
eight contrasts. δ = 15.

| ID | Contrast | MSE arm: mean [95 % CI draws] [CI draws × graphs] +/− p_Holm → decision | PD arm: mean [CI] p_Holm → decision |
|---|---|---|---|
| P1 | C11⊕Q − C11 | +20.4 [−18.6, 53.5] [−25.7, 63.4] 14/6, 0.19 → **inconclusive** | +75.3 [49.9, 100.5], 0.0013 → **supported** |
| P2 | C11⊕Q − C11⊕MF | −56.0 [−109.0, −6.1] [−110.1, −4.7] 6/14, 0.18 → **inconclusive** | −15.3 [−45.7, 13.9], 0.70 → **inconclusive** |
| P3 | C11⊕Q − C11⊕U0 | −120.3 [−151.8, −93.4] 1/19, 0.0006 → **negative** | −53.9 [−86.2, −19.4], 0.040 → **negative** |
| P4 | Q − C11 | −67.1 [−84.5, −50.0] 1/19, 0.0006 → **negative** | +54.8 [42.9, 67.8] 20/0, 0.0006 → **supported** |
| P5 | Q − MF | −17.8 [−50.4, 15.0] 9/11, 0.29 → **inconclusive** | +5.0 [−22.7, 33.2] 11/9, 0.82 → **inconclusive** |
| P6 | Q − U0 | −180.2 [−199.3, −161.9] 0/20, 0.0006 → **negative** | −46.2 [−61.2, −30.6] 3/17, 0.0005 → **negative** |
| P7 | U0 − ND24 | −56.9 [−75.7, −32.3] 1/19, 0.006 → **negative** | −51.2 [−64.7, −37.6], 0.0008 → **negative** |
| P8 | MF − U0 | −162.4 [−197.3, −127.7] 0/20, 1.5e-5 → **negative** | −51.1 [−80.6, −21.9], 0.040 → **negative** |

**Interpretation.**

* **H1 (complementarity).**
  * *Not supported in the primary arm.* Adding QGD features to C11 gives +20 certificates on average, but the draws
    disagree: the effect is positive in 14 draws, negative in 6, and one draw collapses to 94.
  * In the decision-aligned arm the gain is +75 and supported. However, adding **MF** (+91 vs C11) or **U0** (+129)
    features gives a gain as large or larger. Whatever the dynamics-derived features add to C11 is therefore not
    specific to the quantum simulation.
* **H2 (quantum-specific complementarity): rejected.**
  * The quantum hybrid is **worse** than the non-interacting hybrid in both arms (P3 negative).
  * The non-interacting hybrid passes the validity gate (coverage 0.932 / 0.936), so this is a valid comparison.
  * The quantum hybrid is never better than the mean-field hybrid (P2 point estimates −56 and −15).
* **H3 (ablation ladder).**
  * Every added dynamical ingredient reduces robust certification: static parameters (ND24) > single-site dynamics (U0) >
    interacting dynamics (MF, Q).
  * The only rung that is not significantly negative is the genuinely quantum one, **beyond mean field (P5)**. Its effect
    is small in mean (−17.8 / +5.0) but too variable to be declared equivalent within ±15.
* **Caveat on ND24 and U0.** Both fail the coverage gate in both arms (graph coverage 0.88–0.91). Their higher
  certificate counts are obtained **below the 0.95 coverage target**, so they are not equal-coverage wins. This qualifies
  Stage-1 finding 9 (interaction-off 418, coverage 0.928 on the frozen draw). It would also qualify finding 10
  (no-dynamics 392), but that value is UNVERIFIED because it traces to no recorded run (`STAGE1_SOURCE_RECONCILIATION.md`).
  Part of the apparent advantage of simpler representations is under-coverage on this fixed CAL/TEST split.

  Even so, the gate-passing **C11⊕U0** hybrid beats C11⊕Q in both arms. The conclusion "the interaction does not help"
  therefore does not rest on the under-covering controls.
* **H4 (standalone).** The sign depends on the selection criterion. Under the frozen criterion, QGD-Δ is significantly
  *below* the 11-descriptor classical model (−67). Under PD-CV it is significantly above it (+55, 20/20 draws).

---

## 5. E3 — Decision-aligned hyper-parameter selection (H6; Objectives 4/5 enhancement candidate E1)

| Representation | mean PD − MSE [95 % CI] | SD ratio PD/MSE [95 % CI] | gate under PD |
|---|---|---|---|
| **Q** | **+125.4 [103.9, 146.9]** | **0.64 [0.42, 0.99]** | pass |
| C11⊕Q | +58.5 [11.6, 112.5] | 0.71 [0.45, 1.31] | pass |
| C11 | +3.5 [−9.6, 17.9] | 0.71 [0.46, 1.59] | pass |
| C11⊕MF | +17.9 [−21.0, 59.3] | 0.65 [0.41, 1.03] | pass |
| MF | +102.7 [74.5, 130.3] | 0.78 [0.53, 1.12] | **fail** (0.922) |
| C11⊕U0 | −8.0 [−27.4, 11.8] | 1.09 [0.61, 1.80] | pass |
| U0 | −8.7 [−18.4, 0.9] | 1.14 [0.84, 1.54] | fail (both arms) |
| ND24 | −14.3 [−34.0, 6.4] | 0.66 [0.42, 1.60] | fail (both arms) |

**Mechanism.** The certification layer depends on g only through within-pair differences g_i − g_k.
* MSE-CV rewards fitting per-molecule offsets, which cancel within pairs. For the 144-dimensional dynamics features it
  selects small ridges (λ = 10⁻³ for Q).
* At that ridge, the pair residuals have heavy tails that inflate the graph-maximum quantile q̂.
* PD-CV selects wider kernels and larger ridges (Q: m = 1/64, λ = 10⁻²). This lowers the median bound from 14.4 to
  10.5 kcal/mol at unchanged coverage (0.959 → 0.946, still above the gate).

**Decision (pre-specified H6 criteria: SD ratio < 1, mean change > −δ, validity gate).**
* **Accepted for QGD-Δ.** The SD ratio CI excludes 1, though narrowly (upper bound 0.99). The mean gain is +125, and
  coverage and the wrong-certificate rate (0.33 %) pass.
* **Not universal.** It is neutral for C11 and the U0 family, and it pushes MF below the coverage gate.
* **Status of E1.** PD-CV is therefore retained as a **pipeline-level enhancement of QGD-Δ's training protocol**. It is
  **not** a quantum contribution, since it helps classical dynamics features as much. Literature overlap is 3–4
  (`STAGE2_LITERATURE_AUDIT.md`), so it is not claimed as novel. Limitation: m sits at the grid edge (§3).

---

## 6. E4 — Sources of the training-draw instability (H5; Objective 4)

| Diagnostic | QGD-Δ (Q) | Other representations | Reading |
|---|---|---|---|
| D1 FIX arm (modal hp (0.125, 10⁻³), no re-tuning) | mean 257.1, SD 36.5; SD ratio FIX/MSE **0.91 [0.73, 1.03]** | C11⊕MF 0.39 [0.25, 0.61]; C11 0.58; others ≈ 0.8–1.0 | For Q, re-selection between draws is **not** the main variance source. The variance persists at a fixed hp |
| D1 ρ(certificates, log λ) | 0.36 | C11 0.63, C11⊕MF 0.60 | Larger selected ridges go with more certificates |
| D2 λ-profile (diagnostic only; test outcomes at the selected m for all λ) | λ = 10⁻⁵ / 10⁻⁴ / 10⁻³ / 10⁻² / 10⁻¹ / 1 → **26 / 99 / 254 / 333 / 378 / 368**; mean within-draw range **359** | C11 range 77; U0 248; MF 225 | Certification by QGD-Δ is **extremely ridge-sensitive**, and the frozen criterion picks a ridge 100× too small for certification. **Not used for any selection** |
| D3 calibration bootstrap (143 CAL graphs, 500 resamples per draw) | within-draw SD **53.4** vs across-draw SD **40.3** | every representation: within-draw SD ≥ across-draw SD (e.g. C11 64 vs 24) | The count of certificates is itself a noisy statistic of the fixed calibration set. The rank-137-of-143 graph maximum is an extreme order statistic, so a single draw is uninformative at the ±50 level |
| D4 correlations | ρ(cert, q̂) = **−0.93**; ρ(cert, test MAE) = −0.17; ρ(cert, CV-MSE) = 0.31 | ρ(cert, q̂) between −0.82 and −0.98 for all | Draw-to-draw variation acts almost entirely through the calibration quantile (tail behaviour), not through average accuracy |
| D5 draw composition | \|ρ\| ≤ 0.34 | max \|ρ\| 0.55 (C11 vs fraction of O-containing molecules) | No consistent composition driver |
| D6 training size | SD 87 / 60 / 58 / 40 at n = 800 / 2,000 / 4,000 / 8,000 (MSE); 35 / 26 / 26 / 26 (PD) | – | Variance shrinks with n, and PD-CV removes most of the small-n excess |
| Target noise | not testable (deterministic reference) | – | limitation |

**H5 decision: partly supported.** Hyper-parameter selection matters, but through the **level** at which the frozen
criterion places the ridge, not through selection jumping between draws. Combined with the extreme-value calibration
quantile, this explains most of the instability. The capacity or conditioning regime (small λ with 144 collinear
columns; Cholesky failures at λ = 10⁻⁵, Deviation 1) is where QGD-Δ is fragile.

---

## 7. E5 — Finite-shot experiments (H7; Objective 6)

The seed bug is fixed with explicit per-molecule seeds. The 246 is **not** reproduced.

**FS1: the recorded model** (frozen subsample, hp (0.25, 0.01), exact-feature training), deployed with sampled features
on all 6,283 edge molecules:

| Shots / time point | Realisations | mean ± SD | median | min–max | wrong (total) | pooled wrong rate | coverage mean | < B0 (287) |
|---|---|---|---|---|---|---|---|---|
| ∞ (noiseless reference, same code) | – | 352 | – | – | 0 | 0 | 0.961 | – |
| 1,000 | 20 | **19.1 ± 7.8** | 17.5 | 3–34 | 58 | **15.2 %** | 0.946 | 20/20 |
| 10,000 | 10 | 39.9 ± 15.4 | 36.0 | 21–74 | 24 | 6.0 % | 0.967 | 10/10 |

**Engineering check** (not a protocol experiment; `results/s2_fs1_engineering_check.json`). Its purpose was to rule out
an implementation error:
* 100,000 shots gives 131 / 1 wrong, so the count recovers towards 352 as the number of shots grows.
* At 1,000 shots the RMS shot error per standardised feature has a median of 0.23 training-SDs and a maximum of 64
  (the P(N = k) block has a median of 0.39).
* The expected squared displacement of a molecule in the kernel metric is **0.83 × the median squared distance between
  two training molecules**.

**FS2: draw × shots** (each draw's own model, 1 realisation at 1,000 shots, r = 1000 + j):

| Model | noiseless → 1,000-shot mean ± SD (min–max) | wrong / draw | coverage |
|---|---|---|---|
| Q, MSE arm | 257.5 → **11.6 ± 5.0** (3–21) | 3.5 | 0.951 |
| C11⊕Q, MSE arm | 344.9 → 11.7 ± 6.1 (4–26) | 2.35 | 0.960 |
| Q, PD arm | 382.9 → **19.6 ± 9.7** (5–34) | 2.4 | 0.954 |
| C11⊕Q, PD arm | 403.4 → 16.8 ± 7.4 (6–35) | 2.45 | 0.951 |

Contrasts with Holm correction over four tests:
* Q(shot) − C11 is −313 (MSE) and −309 (PD); both **negative**.
* C11⊕Q(shot) − C11 is −313 and −311; both **negative**.
* Degradation(Q) − degradation(C11⊕Q) is −87 [−117, −52] (MSE) and −23 [−44, −3] (PD). The hybrid loses *more*,
  because it starts higher; in absolute terms it ends at the same level.

**Interpretation (a new insight).**
* When QGD-Δ is trained on classically simulated exact features and deployed on shot-limited measurements, it
  **collapses** to about 5 % of its noiseless certification (FS1 5.4 %; FS2 4.5 % in the MSE arm and 5.1 % in the PD arm).
* The wrong-certificate rate among the few certificates is high: 15 % at 1,000 shots, although graph coverage stays
  around 0.95.
* The cause is structural. Standardisation divides low-variance features by their tiny training SD, so shot noise is
  amplified to the scale of typical inter-molecule distances. The P(N = k) block has the largest noise-to-signal ratios;
  which individual columns dominate was not analysed further.
* The Stage-1 setting, which trained and deployed on shot features, gave 242.9 ± 26. It is less bad because the model sees
  noise of the same kind in training.
* Neither setting beats B0.
* **H7 rejected. Robustness outcome G rejected** (the hybrid gives no shot robustness).
* **Limitation identified:** the readout / standardisation is not shot-robust. §9 of `STAGE2_DECISION.md` gives this as a
  motivated target for a future pre-registered stage. It was *not* implemented here (SC2 / SC4).

---

## 8. E6 — Low-data regime (H8; Objective 9)

Mean certificates (SD) over 20 nested subsets per size, using the same test set and formula-grouped CV.

| n | arm | C11 | ND24 | U0 | MF | Q | C11⊕Q | Q − C11 [CI] p_Holm | Q − MF [CI] p_Holm |
|---|---|---|---|---|---|---|---|---|---|
| 800 | MSE | 286.8 (53) | 451.9 (41) | 369.4 (52) | 314.6 (75) | 255.3 (87) | 295.9 (104) | −31.5 [−80, 16] 0.24 inconcl. | −59.2 [−109, −7] 0.078 inconcl. |
| 2,000 | MSE | 307.8 (42) | 471.1 (46) | 411.1 (31) | 287.4 (69) | 265.8 (60) | 314.7 (79) | −42.0 [−71, −14] 0.078 inconcl. | −21.6 [−48, 8] 0.14 inconcl. |
| 4,000 | MSE | 313.8 (34) | 496.7 (33) | 430.4 (31) | 291.9 (66) | 232.2 (58) | 312.9 (78) | −81.5 [−111, −52] 0.003 **negative** | −59.8 [−97, −22] 0.032 **negative** |
| 800 | PD | 296.4 (41) | 460.4 (62) | 369.6 (44) | 339.2 (19) | 343.7 (35) | 364.8 (42) | +47.3 [26, 71] 0.004 **supported** | +4.5 [−12, 21] 1.0 inconcl. |
| 2,000 | PD | 307.9 (21) | 480.8 (32) | 414.6 (29) | 363.2 (29) | 367.4 (26) | 366.9 (55) | +59.5 [45, 75] 0.0005 **supported** | +4.2 [−12, 19] 1.0 inconcl. |
| 4,000 | PD | 321.8 (21) | 473.8 (37) | 427.9 (27) | 380.1 (51) | 375.4 (26) | 364.8 (68) | +53.6 [38, 69] 0.0009 **supported** | −4.8 [−32, 23] 1.0 inconcl. |

Coverage and wrong rates are in `results/s2_tables.md`. ND24 is below 0.93 at every size, and U0 at n ≥ 2,000.

**H8 decision: rejected.** The pre-specified criterion requires Q to beat both C11 **and** MF at ≥ 2 sizes. Q − MF is
never supported, with point estimates between −60 and +5. Under PD-CV the dynamics-feature models (Q and MF) beat C11 at
every size by about 50 certificates, but equally, so there is no quantum-specific inductive bias. The relative
data-efficiency claim of quantum reservoirs in the literature (arXiv 2412.06758) does not transfer to this task.

---

## 9. E7 — Molecular regime (H9; Objective 8)

This uses the MSE arm with Holm correction over 15 tests. A regime counts as supported only if it passes the Holm test,
its mean is ≥ max(5, 5 % of the comparator) and its CI excludes 0.

| Stratum (pairs) | Q / MF / C11 / C11⊕Q mean cert. | Q − MF | Q − C11 | C11⊕Q − C11 |
|---|---|---|---|---|
| CH (115) | 22.7 / 26.4 / 36.9 / 27.4 | −3.8 [−6.0, −1.5] | −14.2, p_H 0.001 | −9.5, p_H 0.001 |
| CHN (317) | 55.6 / 58.8 / 61.0 / 65.1 | −3.1 [−8.2, 2.5] | −5.3 | +4.2 [−2.3, 9.4] |
| CHO (359) | 51.0 / 54.0 / 69.7 / 83.5 | −3.0 [−13.0, 7.0] | −18.7, p_H 0.001 | +13.8 [3.7, 22.4], p_H 0.057 |
| CHNO (525) | 104.8 / 109.5 / 120.5 / 138.8 | −4.7 [−18.6, 9.0] | −15.7, p_H 0.013 | +18.3 [2.8, 31.9], p_H 0.096 |
| F-containing (218) | 23.4 / 26.6 / 36.6 / 30.2 | −3.2 [−5.8, −0.5] | −13.2, p_H 0.001 | −6.4 |

**H9 decision: rejected.** No stratum shows a supported benefit. Q − MF is negative in point estimate in all five strata.

The hybrid gain over C11 is concentrated in oxygen-containing molecules (CHO, CHNO; +14 and +18). It does not survive
Holm correction, and it is negative in CH-only and F-containing molecules. This is descriptive only.

---

## 10. Objective 7 — Decision-level metrics and Pareto comparison

Gate-passing models, PD arm (the arm in which QGD-Δ performs best). WL, fingerprint and GB are Stage-1 single-draw,
frozen numbers; they were not re-run.

| Model | cert. mean (rate) | SD | cov. | wrong rate | median bound (/2B) | test molecules avoiding G4(MP2) (of 2,749) | quantum resource per molecule | simulation CPU-s / molecule |
|---|---|---|---|---|---|---|---|---|
| B0 (frozen) | 287 (0.187) | 0 (deterministic) | 0.934 | 0.70 % | – | – | none | 0 |
| C11 | 328.1 (0.214) | 17.1 | 0.939 | 0.52 % | 10.10 (0.29) | 560 | none | ≈ 0 |
| **Q (QGD-Δ)** | 382.9 (0.250) | 25.8 | 0.946 | 0.33 % | 10.51 (0.30) | 643 | ≤ 9 qubits; 8 × S shots (S ≥ 10⁵ needed to approach noiseless); about 749 two-qubit gates per circuit (Stage-1 Trotter estimate) | 0.036 (exact simulation) |
| C11⊕Q | 403.4 (0.263) | 57.8 | 0.950 | 0.33 % | 10.37 (0.30) | 672 | as Q | 0.036 |
| C11⊕MF | 418.8 (0.273) | 59.2 | 0.951 | 0.04 % | 9.80 (0.28) | 703 | none | 0.078 (unoptimised ODE) |
| C11⊕U0 | 457.4 (0.298) | 40.5 | 0.936 | 0.11 % | 8.54 (0.25) | 762 | none (closed-form single-spin) | 0.031 |
| WL / fingerprint / GB (Stage 1, 1 draw) | 523 / 505 / 615 | – | – / 0.906 / – | – | – | – | none | – |

**Pareto reading.**
* On certificates vs coverage, C11⊕MF (418.8, 0.951) dominates both C11⊕Q (403.4, 0.950) and Q (382.9, 0.946).
  C11⊕U0 gives more certificates (457.4) at a slightly lower coverage, 0.936, which still passes the gate.
* On certificates vs cost, C11⊕U0 dominates every Q-based model, since it needs no quantum resource and has a lower
  simulation cost.
* On certificates vs stability, Q (383, SD 26) is not dominated: it lies between C11 (328, SD 17) and C11⊕U0 (457,
  SD 40).
* Under shot noise, every Q-based model falls to about 12–20 certificates, far below every classical model.
* **No Q-based model is Pareto-optimal once cost or shot sensitivity is included.**

In the MSE arm, Q (257.5) is dominated by C11 on certificates and bound width. The strong Stage-1 baselines (WL, GB)
remain well above everything evaluated in Stage 2.

---

## 11. Objective 8 — Quantum-specific contribution test

Can quantum-derived information explain a reproducible improvement beyond each of the following?

1. **Classical certification (B0).** QGD-Δ beats B0 in 20/20 draws **only under PD-CV** (+96), and in 5/20 under the
   frozen criterion. The improvement is real but produced by Δ-learning with dynamics features, not by quantum
   correlations: MF, U0 and ND24 all do as well or better.
2. **Matched mean field.** No. P5 is −17.8 [−50, 15] (MSE) and +5.0 [−23, 33] (PD); P2 is −56 and −15; there is no
   supported low-data or molecular-class advantage.
3. **No-dynamics descriptors (ND24).** No. ND24 certifies more, though at sub-target coverage (0.88–0.91).
4. **Strong classical kernels / gradient boosting.** No. The CE1 trigger was not met, and Stage-1 single-draw evidence
   (523 / 505 / 615) far exceeds any Stage-2 model.
5. **Survives resampling, finite shots, justified cost.** No quantum-specific effect exists to survive. All Q models
   collapse at 1,000 and 10,000 shots.

**Answer: NO quantum-specific claim is supported.** The Stage-2 data cannot formally establish *equivalence* with the
mean-field control within ±15 certificates. The paired SD of P5 is 65–76, so a pre-specified equivalence test would need
about 72–99 draws, or a variance-reduced calibration design (§6, D3). This is why the pre-registered mapping yields
status **E** rather than D.

---

## 12. Conditional experiments

* **CE1 (WL⊕Q vs WL).** Not run: its trigger required P1 **and** (P2 or P3) to be supported.
* **CE3 (topology-randomised interaction).** Not run: P6 is negative, so the interaction does not help at all.
* **CE2.** None.

No new QML architecture was implemented (SC4).

## 13. Literature

See `STAGE2_LITERATURE_AUDIT.md`. Key new finding: quantum-kernel Δ-learning of semiempirical errors is already
published (J. Chem. Phys. 2026, Crossref 10.1063/5.0336022), and the QGD feature map is closely related to
local-detuning quantum-evolution kernels (arXiv 2509.09421). Neither the representation, the Δ-learning use nor the
Stage-2 enhancements are claimed as novel.

## 14. Limitations

1. Only one fixed CAL/TEST split, which is frozen by design. D3 shows that calibration-set variance is as large as the
   training-draw variance.
2. ND24, U0 and (under PD) MF under-cover on this split. The cause was not investigated, as it was not pre-specified.
3. PD-CV selects the bandwidth at the grid edge for QGD-Δ in 95 % of draws.
4. The ND24 used here is not the Stage-1 "24-number" representation (see the discrepancy note in protocol §1).
5. Strong classical baselines were not re-run over the 20 draws.
6. Classical simulation only; no hardware noise model beyond multinomial shots.
7. The 20 training draws overlap, since each takes 8,000 of 34,610 molecules; draw-level inference is conditional on
   the TRAIN pool.
8. Bitwise reproduction of the low-data files depends on the BLAS thread count (Deviation 2).
