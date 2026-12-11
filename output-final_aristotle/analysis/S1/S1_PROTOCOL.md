# Stage 1 pre-registered protocol — formula-cluster simultaneous (graph-level) calibration

Written and committed **before** any Stage-1 statistic was computed. The git commit of this file is the
pre-registration time stamp. Every later deviation is listed in `S1_REPORT.md` section W as a deviation.

E0 and E1 are frozen historical evidence. Nothing here changes an E0/E1 threshold, rule, dataset, script,
result file or verdict. E1 is not rerun.

## 0. Honest status of the data before Stage 1

* **No pristine QM9 data remains.** E0 inspected both halves of MultiXC-QM9 descriptively and E1 evaluated
  pairwise conformal edges on the E0 test half, including formula graphs (Bonferroni, per-edge α). The
  graph-level maximum-score method was itself suggested by E1's graph-level failure on that data. Stage 1
  therefore is a **post-E1 re-analysis with a new, pre-registered split and method**, not an independent
  confirmation on untouched data. This is a stated limitation of every Stage-1 number.
* Before writing this protocol only the following were looked at: E0/E1 protocols, reports, tables and
  scripts, and **structural counts** of QM9 (617 formulas, 412 with ≥ 5 molecules, element-class and
  family sizes). No error, gap, score or coverage statistic was computed for Stage 1.

## 1. Quantities (kcal/mol; identical to E1 §1 unless stated)

* `b_i = Ê_i − E_i^ref` (approximate minus G4(MP2) atomization energy).
* Corrections, each fitted by least squares on **TRAIN molecules only**, per level, no intercept:
  * `raw`: none.
  * `atoms` (composition-only): counts of C, H, N, O, F.
  * `bond` (**primary**, the E1 correction): counts of C, H, N, O, F, single/double/triple/aromatic bonds, rings.
  Corrected `b'_i = b_i − f(x_i)`, `Ê'_i = Ê_i − f(x_i)` (deployable: structure only).
* Edge `e = (i, j)`: `s_e = |b'_i − b'_j|`, `δ̂_e = Ê'_i − Ê'_j`, `Δ̂_e = |δ̂_e|`, `δ_e = E_i^ref − E_j^ref`.
* Scale `σ̂_e = exp(θᵀφ_e)`, φ = the E1 structural features (const, Tanimoto, mean heavy atoms, |Δ rings|,
  |Δ aromatic rings|, Σ|Δ bond counts|, |Δ rotatable bonds|, |Δ HBD|+|Δ HBA|, |Δ fsp3|, same generic
  scaffold); θ by least squares of `log(s + 0.1)` on TRAIN edges of the same graph type.
  Normalized edge score `r_e = s_e / σ̂_e`. The approximate gap is **not** a feature.
* Certification of edge `e` by bound `D_e`: declare `sign(δ) = sign(δ̂)` iff `Δ̂_e > D_e`; correct iff
  signs agree and `δ_e ≠ 0`.

## 2. Exchangeability unit and splits (seed 20260928, salt "S1")

* **Unit = molecular formula.** Every formula of QM9 is assigned by `sha256("20260928|S1|" + formula)[0] mod 8`:
  0–1 → **TRAIN** (1/4), 2–4 → **CAL** (3/8), 5–7 → **TEST** (3/8). All molecules of a formula go to its
  portion (both E0 halves). TRAIN, CAL and TEST are therefore **formula-disjoint**; this is split **B (PRIMARY)**.
  Because the assignment is a fixed hash that does not look at any outcome, CAL and TEST formulas are a random
  partition of the non-TRAIN formulas, which is the design-based exchangeability the theorem needs
  (for a new formula drawn like the QM9 formulas; not for other chemistry).
* **A (random / formula-shared, secondary reference):** every non-TRAIN formula with ≥ 10 molecules has its
  molecules split into two halves by `sha256(seed|S1A|index)` parity; one graph is built in each half; half-0
  graphs calibrate, half-1 graphs are tested. Calibration and test graphs share formulas.
* **C (family-disjoint):** leave-one-element-class-out (classes CH, CHN, CHO, CHNO, F; a function of the
  formula). For held-out class c: corrections and σ̂ refitted on TRAIN without c, calibration on CAL graphs
  without c, test on TEST graphs of class c. Eligible if ≥ 20 TEST graphs.
* **D (aromatic holdout):** molecules with ≥ 1 aromatic ring vs none. Corrections and σ̂ fitted on
  non-aromatic TRAIN molecules/edges; calibration on non-aromatic CAL graphs; test on **aromatic** TEST graphs
  (graphs built only from aromatic molecules of a TEST formula). Control: non-aromatic TEST graphs.
* **E (unrelated / random controls):** graph types P2 and P3 below, calibrated the same way.
* **Scaffold-group-disjoint subset (descriptive):** TEST edges whose two molecules' E0 `group_key` occurs in no
  TRAIN/CAL molecule; graphs = those edges per TEST formula (≥ 2 edges).
* **Repeated splits (secondary):** TRAIN fixed; the non-TRAIN formulas are re-partitioned 200 times into
  CAL/TEST halves (numpy default_rng(seed+100+t)); mean and spread of the graph coverage of M-GM.

## 3. Graphs (one graph per formula and portion; identical rule everywhere)

For a formula `f` with molecule set `S` (in a portion or sub-population) and `|S| ≥ 5`:
anchors = `min(10, |S|)` molecules drawn without replacement with numpy default_rng(int(sha256(seed|S1G|f
|tag)[:8], 16)); per anchor one partner:
* **P1 (primary)**: the most Morgan-similar molecule of `S` (r=2, 2048 bit; ties → lowest index; identical
  canonical SMILES excluded).
* **P2 (random isomer)**: uniform random molecule of `S` (control: similarity beyond composition).
* **P3 (unrelated)**: uniform random molecule of the same portion with a different formula.
* **P4 (energy-adaptive, selection test)**: the molecule of `S` with the smallest `|Ê'_a − Ê'_j|`
  (deployment-available approximate gap; the decision-relevant nearest competitor). Built per level.
Unordered duplicate edges are removed within a graph. Graphs with < 2 edges are discarded. `M_G` = edge count.

## 4. Methods (α = 0.05; each graph type calibrated separately; CAL = calibration graphs)

* **M0 independent**: `B` = ⌈(n+1)(1−α/2)⌉-th smallest `|b'|` over all CAL molecules; bound `2B`.
  **M0-sim** (sensitivity): `B_G` = conformal (1−α) quantile over CAL graphs of `max_{i∈G} |b'_i|`; bound `2B_G`.
* **M-PE per-edge (E1 M2 analog)**: `q_PE` = ⌈(n+1)(1−α)⌉-th smallest of all CAL edge scores `r`; `d = σ̂ q_PE`.
* **M-BF Bonferroni**: per test graph, `q` = ⌈(n+1)(1−α/M_G)⌉-th smallest of all CAL edge scores (∞ if rank > n).
* **M-CL cluster-subsampled per-edge**: one edge per CAL graph (uniform, default_rng(seed+7)); conformal
  (1−α) quantile. Per-edge marginal validity under unit exchangeability only; not simultaneous.
* **M-GM graph-max (proposed)**: `R_G = max_{e∈G} r_e`; `q_GM` = ⌈(n+1)(1−α)⌉-th smallest of the `n` CAL
  values `R_G` (∞ if rank > n); `d_e^graph = σ̂_e q_GM`. Claimed guarantee: `P(∀ e ∈ G_test: s_e ≤ d_e^graph)
  ≥ 1 − α` if the n + 1 graph units are exchangeable and σ̂, corrections are fitted on independent data.
  This requires the **same graph-construction rule** on calibration and test units.
* **Adaptive-selection test:** P4 test graphs evaluated (i) with `q_GM` calibrated on P1 graphs and P1 σ̂
  (protocol mismatch) and (ii) with `q_GM` calibrated on P4 CAL graphs (protocol-matched).

## 5. Statistics (TEST graphs of split B unless stated)

* Graph coverage `mean_G 1{∀e: s_e ≤ d_e}`; Clopper–Pearson 95 % CI over graphs (graphs = independent units
  by the design of §2). Edge coverage with a cluster bootstrap over graphs (2,000 resamples).
* False certification: graphs with ≥ 1 wrong certified edge; certified edges; violated certified edges
  (`s > d`); wrong certified edges; graph-level and edge-level false-certification rates (CP / cluster CIs).
* Tightness `R_e = d_e/(2B)` for M-PE, M-BF, M-GM (median, quartiles, q90, q95, fractions < 1, < 0.6),
  by family; also vs `2B_G`; ratio `q_GM/q_PE`.
* Certification gain: independent (`Δ̂ > 2B`), graph (`Δ̂ > d^graph`), graph-only (`d^graph < Δ̂ ≤ 2B`):
  counts, fractions of TEST edges, correct/incorrect, unresolved (`Δ̂ ≤ d^graph`).
* Composition artifact: all of the above for `raw`, `atoms`, `bond`; median `d^graph`(P1) / median `d^graph`(P2).
* Reference uncertainty: with margin `u ∈ {0.5, 1.0, 2.0}` kcal/mol: graph coverage of `s ≤ d − u`,
  robust graph-only certifications `d + u < Δ̂ ≤ 2B`, fraction of graph-only certificates with `|δ| < u`.
* Adversarial: TEST P1 edges with Tanimoto ≥ 0.7 and `s > d^graph`; the 15 largest `s/d^graph` with SMILES.
* Shift: CAL vs TEST graphs — heavy atoms, atom counts, family shares, Tanimoto, `M_G`, formula size,
  `|b'|` scale (descriptive only), reference AE scale (descriptive only).
* Dependence: molecule participation within/between graphs; P3 cross-formula partners.
* Power: exact one-sided binomial test of H0 coverage ≥ 0.95 at level 0.05 with n = number of TEST graphs;
  power at true coverage 0.90 and 0.85. A comparison with power < 0.8 is NOT ESTABLISHED.
* Training-conditional view: with `n` CAL graphs and rank `k`, coverage given CAL ~ Beta(k, n+1−k) (continuous
  scores); report its 5 % quantile.
* GMTKN55 (descriptive, not decision-bearing): leave-one-subset-out graph-max over the 55 subsets using E1's
  P1 pairs and features (unit = subset).

## 6. Pre-registered criteria (split B, P1, `bond`, M-GM, α = 0.05; majority = ≥ 3 of 4 levels
GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP)

| id | criterion | holds if |
|---|---|---|
| S1-A graph validity | graph coverage | point ≥ 0.92 and CP upper ≥ 0.95 on a majority |
| S1-B leakage | automated assertions | all pass |
| S1-C graph safety | graphs with ≥ 1 wrong certified edge | point ≤ 0.05 and CP upper ≤ 0.10 on a majority |
| S1-D tightness | median `d^graph/(2B)` | ≤ 0.6 on a majority |
| S1-E gain | graph-only certifications | ≥ 0.05 of TEST edges on a majority, with wrong fraction among them ≤ 0.05 |
| S1-F generalization | C and D | on a majority: every eligible leave-one-element-class-out graph coverage ≥ 0.85 **and** aromatic-holdout graph coverage ≥ 0.85 |
| S1-G adaptive selection | P4, protocol-matched | graph coverage point ≥ 0.92 and CP upper ≥ 0.95 on a majority |
| S1-H artifact | beyond composition | median `d^graph`(P1) < 0.85 · median `d^graph`(P2) **and** median `d^graph/(2B_atoms)` ≤ 0.6 (composition-only baseline) on a majority |
| S1-I reference | robust gain | robust graph-only certifications with `u = 1` kcal/mol ≥ 0.02 of TEST edges on a majority |
| S1-J reproducibility | rerun | a second final run gives a byte-identical result JSON |
| S1-K formal | theorem | a Lean theorem for graph-max calibration (exchangeable units, arbitrary in-graph selection) builds without `sorry` and matches §4 (rank, ties, threshold) |
| S1-P power | power | power to reject 0.95 when true graph coverage is 0.90 ≥ 0.8 |

## 7. Three-layer decision and overall status (applied mechanically)

* **Layer 1 statistical validity:** PASS if A, F, P; CONDITIONAL if A but not (F and P); FAIL if not A.
* **Layer 2 certification safety:** PASS if C and G; CONDITIONAL if C but not G (deployment restricted to
  graphs built by a pre-fixed, gap-independent rule); FAIL if not C.
* **Layer 3 scientific utility:** PASS if D, E, H, I; CONDITIONAL if D and E but not (H and I); FAIL if not
  (D and E).
* **Overall:** B or J or K fails → FAILS (evidence void or theory mismatch). Any layer FAIL → FAILS. All three
  layers PASS → SURVIVES. Otherwise → NARROWED.
* Final question: SURVIVES → YES; NARROWED → PARTIALLY; FAILS → NO.
* Interpretation labels: Layers 1–2 not FAIL and D fails → "STATISTICALLY VALID BUT PRACTICALLY
  NON-INFORMATIVE". D holds and A fails → "STATISTICALLY INTERESTING BUT NOT A SAFE CERTIFICATION METHOD".

## 8. Test-set discipline

`--dev` mode: TEST formulas are dropped before anything else; CAL formulas are re-split by a second hash into
pseudo-CAL / pseudo-TEST. The final mode is run once for results plus once for the reproducibility check;
every final run is logged in `results/run_log.txt`.
