# FINAL STAGE 2 — Certification-Graph research validation (hostile audit)

Protocol: `S2_PROTOCOL.md` (committed before any external outcome statistic). Numbers: `S2_TABLES.md` (generated
from `results/s2_final.json`, `results/s2_timing.json`, `results/s2_refcost.json` and the frozen Stage-1 result file).
Lean: `RequestProject/S2Theory.lean`, `S2Rule.lean`, `S2Data.lean` (generated), `S2Decision.lean`.
All energies in kcal/mol; α = 0.05 throughout.

---

## A. EXECUTIVE FINAL VERDICT

**Final research status: B — RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD.**
**Central question: PARTIALLY — ONLY A NARROWER CLAIM IS ESTABLISHED.**
The pre-registered rule gives this outcome, and Lean checks the rule's evaluation on the recorded numbers
(`DRQR.S2.s2_status_observed`, `s2_central_answer`).

What survived independent external testing:
* The frozen QM9 calibration was applied unchanged to a data set never inspected before: PDS(10-14), 191 named
  organic molecules with 10–14 heavy atoms and G4(MP2) reference energies. At GFN2-xTB the graph-level bound kept
  **38/40 graphs fully covered (0.950, CP 95 % [0.831, 0.994])**, with edge coverage 0.975 and **no wrong
  certificate**. That holds against G4(MP2) and against the experimental enthalpies, where available.
* Adaptive (energy-selected) graphs gave the same result: 38/40 covered, 0 wrong.
* The median bound was 0.30 × 2B.

What did not survive or was not established:
1. **Utility on the external set is small.** Only 4 of 79 external edges were certified and 3 were newly
   certified relative to 2B (3.8 %, below the pre-registered 5 %). That saves 3.2 % of reference calculations vs
   2B and 4.8 % vs refining everything.
2. **The external test is underpowered.** 40 graphs give power 0.37 to detect 0.90 vs 0.95 coverage.
3. **The adversarial higher-level set (45 C8H8 isomers, W1-F12 reference) failed.** All-pairs edge coverage was
   0.866, and 2 of 180 certificates were wrong. Both involve strained cages and benzocyclopropenes where GFN2-xTB
   errors (25–35 kcal/mol) exceed the bound. The wrong orders do not come from the reference.
4. **The max-score calibration has no unique practical advantage.**
   * On the small external graphs, Bonferroni certified more (7 vs 4, both with 0 wrong).
   * On QM9, graph-max beats Bonferroni at 3 of 4 levels, but only moderately.
   * Calibration on random pseudo-graphs that ignore formulas works about as well on QM9.
5. **Only one approximate level could be validated externally (GFN2-xTB).**
6. **The one-time calibration needs 36,801 reference energies.** That cost pays back only because a public
   calibration set already exists.
7. **Novelty is at the application level.** Every statistical ingredient is established.

The Certification Graph remains a **safe, conservative, classical decision filter** for G4(MP2)-relative isomer
comparisons. Its guarantee is proved within the QM9 population. It was empirically non-violated on one
independent population outside the size range, at one level. It is not a validated tool for general molecular
energy certification.

## B. FROZEN E0/E1/STAGE-1 EVIDENCE

Unchanged historical evidence:
* E0 = CONDITIONAL PASS;
* E1 = REFORMULATE (PARTIALLY);
* Stage 1 = SURVIVES under a narrow conditional claim.

The Stage-2 script runs the Stage-1 code verbatim (everything before its `RESULT` block). A **consistency gate**
requires exact reproduction of the stored S1 values of `q_GM`, `B`, GM/BF graph coverage and certification
counts at all four levels. The gate **passed** (`consistency_gate_pass = true`). The Stage-1 numbers in `S2_TABLES.md`
T8 are therefore the frozen ones, including:
* graph coverage 0.923–0.967;
* per-edge conformal graph coverage 0.65–0.75;
* median d/2B 0.31–0.54;
* ≤ 2/181 graphs with a wrong certificate.

No E0/E1/S1 file was modified.

## C. FINAL SCIENTIFIC HYPOTHESIS

H: For isomer pairs chosen by the fixed similarity rule inside a molecular formula, the normalized differential
error max_{e∈G} |b′_i − b′_j| / σ̂_e of the approximate method against the G4(MP2) reference admits a
formula-level simultaneous conformal bound. That bound:
1. holds for new formulas;
2. survives deployment-time edge selection;
3. is materially tighter than 2B;
4. certifies additional orderings that 2B cannot;
5. reduces the number of reference calculations.

Stage-2 finding:
* Parts (1)–(3) are supported inside QM9 by theorem plus experiment. They are supported empirically, but not by
  theorem, on one external population at one level.
* Parts (4)–(5) are supported on QM9. They are weak on the external population.

## D. FINAL DOMAIN AND ASSUMPTIONS

* **Reference:** G4(MP2), electronic energies (0 K G4(MP2) minus 0.9854 × B3LYP ZPE). Certification is
  **relative to G4(MP2)**.
* **Approximate levels:**
  * calibrated on QM9: GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP (MultiXC-QM9 definitions);
  * externally validated: **GFN2-xTB only**.
* **Elements and size:** C/H/N/O/F.
  * Theorem-backed domain: ≤ 9 heavy atoms, QM9-like formulas.
  * Empirically supported but not theorem-backed: 10–14 heavy-atom named organic molecules (PDS(10-14)) at GFN2-xTB.
* **Graph construction:** the S1 rule. It takes up to 10 anchors per formula (hash-seeded) and joins each to its
  most Morgan-similar isomer; the multiplier is calibrated on graphs of 2–10 edges. X1-A graphs have 1–5 edges
  (median 2), which is a different graph-size law.
* **Exchangeability unit:** the molecular formula (design-based within QM9 via the formula hash). It is not
  satisfied for the external data (see S).
* **Domain classes** (heavy atoms): IN ≤ 9, NEAR 10–11, OUT 12–14.
  * X1: 0 IN, 22 NEAR, 18 OUT graphs.
  * X2 (C8H8): IN by size, but chemically far from QM9. Its median nearest-neighbour Tanimoto to QM9 CAL is 0.33,
    and 38 of its 44 isomers are absent from QM9.
* **Known failure families:**
  * highly strained polycycles/cages and benzocyclopropenes (X2);
  * aromatic holdout (S1: 0.667 at PBE/SZ);
  * hydrocarbons (S1: 0.71–0.86);
  * conjugated triple-bond chains (S1). In X2, pairs with triple bonds were **not** worse than others (edge
    coverage 0.863 vs 0.869).

## E. INDEPENDENT DATASET AUDIT

* **X1 = PDS(10-14)** (Dandu et al., J. Phys. Chem. A 2020, SI `jp0c01777_si_002.xls`, figshare file 23623235,
  sha256 `4990d0c2…abd00`).
  * **When it entered:** after Stage 1, before this protocol.
  * **Why it was chosen:** it was the only non-QM9 G4(MP2) set found by a DataCite/figshare query that lies
    outside the QM9 size range and has geometries. No candidate set was evaluated for performance.
  * **Known before evaluation:** only counts and columns (S2_PROTOCOL §0).
  * **Contents:** 191 molecules; heavy atoms 10/11/12/13/14 = 80/43/31/24/13; 105 formulas, none in QM9.
  * **Isomer sets:** 40 formulas have ≥ 2 molecules (126 molecules) and 6 have ≥ 5.
  * **Families:** mainly CHO acyclic (24 %), CH aromatic (18 %), CHO aromatic (13 %) and CH ring (13 %).
    Family TV distance to QM9 CAL is 0.754.
  * **Candidate pairs:** 79 (X1-A), 26 (X1-P), 78 (X1-4).
  * **Graphs:** 40 (X1-A), 6 (X1-P).
  * One geometry needed a bond-order template ("Dinitromethyl benzene", whose geometry is
    4-methyl-1,2-dinitrobenzene); its connectivity was verified against the geometry.
* **Approximate level:** GFN2-xTB (tblite 0.5, verified identical to MultiXC-QM9 within formula: median
  0.0016 kcal/mol, RMS 0.021 over 34,593 QM9 molecules).
  * The "B3LYP" column of X1 is B3LYP/6-31G(d); this was verified to 5·10⁻⁵ Eh by PySCF. That level is absent
    from QM9.
  * PySCF B3LYP/6-31G(2df,p) does not reproduce the QM9 Gaussian values (up to 0.42 kcal/mol within formula), so
    no DFT level could be validated.
* **X2 = C8H8** (Karton & Martin, Mol. Phys. 2012; figshare 22976018): 44 distinct isomers with W1-F12 ΔEe and
  B3LYP/A′VTZ geometries.
  * The formula C8H8 lies in the QM9 TRAIN portion. The 6 isomers present in QM9 therefore entered the Stage-1
    correction and scale fits, but not calibration.
* **Verdict:** EXTERNAL VALIDATION PERFORMED, but NARROW: one population, one level, 40 graphs, UNDERPOWERED.

## F. HIGHER-LEVEL REFERENCE AUDIT

* **G4(MP2) vs W1-F12** (15 pairs of the 6 QM9-matched C8H8 isomers):
  * |differential error| median 0.753, q90 1.605, q95 = 1.686, max 1.826;
  * **no order reversal**.
  * The geometries differ (QM9 B3LYP/6-31G(2df,p) vs B3LYP/A′VTZ); this is a stated limitation.
  * Published statistics (Karton & Martin, 45 isomers relative to styrene): G4(MP2) RMSD 0.83, MAD 0.67, largest
    deviation −2.19.
* **G4(MP2) vs experiment** (X1-A, 77 edges with both ΔHf(298 K)):
  * |Exp − G4(MP2)| differential median 0.76, q95 2.65;
  * **13 of 77** pairs have opposite G4(MP2) and experimental orders.
  * Experimental uncertainties are not given in the source, and ΔHf includes thermal/ZPE terms. This comparison is
    descriptive.
* **Survival of certificates:**
  * X1: all 4 graph certificates agree with G4(MP2) and with experiment.
  * X2: 178 of 180 GM certificates agree with W1-F12. The 2 reversals are GFN2-xTB model failures (s = 24.8 and
    35.3 vs d = 16.4 and 12.7), not reference failures.
* **The W1-F12 reference is not exact either:** it is non-relativistic and vibrationless as used, and CCSD(T)
  based. For these isomers its own uncertainty is below the G4(MP2) discrepancy.
* **Reference-resolution margin:** u* = 1.686 kcal/mol. It is a **fixed, empirically derived** margin (15 dependent
  pairs of one formula). It is **not** statistically calibrated, and it is not shown to be pair- or
  family-dependent.
* **Frozen interpretation: CERTIFICATION RELATIVE TO THE SPECIFIED REFERENCE MODEL (G4(MP2)).** Exact-energy
  claims need the margin (`certify_sound_with_reference_margin`), and the margin is not calibrated.

## G. COMPLETE ALGORITHM

Inputs: candidate molecules with geometries; approximate level L; frozen calibration artefacts
(β_L, θ_L, q_L, B_L).

1. **Approximate energies.** Ê_i = −E_L(i)·627.5095, a single point at level L on the geometry.
2. **Structure descriptors.** x_i = counts of C, H, N, O, F, single/double/triple/aromatic bonds and rings.
   Also Morgan fingerprint (r = 2, 2048 bits), rotatable bonds, HBD/HBA, fsp3 and generic Murcko scaffold (RDKit).
3. **Composition/bond correction.** Ê′_i = Ê_i − β_Lᵀx_i. β_L is least squares on TRAIN reference errors,
   fitted once and frozen.
4. **Formula grouping.** S_f = {i : formula(i) = f}.
5. **Fixed graph construction.**
   * Take anchors A_f ⊂ S_f with |A_f| = min(10, |S_f|), drawn by numpy `default_rng(sha256(seed|S1G|f|tag))`.
   * Join each anchor a to argmax_{j∈S_f, can(j)≠can(a)} Tanimoto(a, j), with ties broken by the lowest index.
   * Remove duplicate edges. G_f is the resulting edge set.
6. **Structure-dependent scale.** σ̂_e = exp(θ_Lᵀφ_e), where φ_e = (1, Tanimoto, mean heavy atoms, |Δrings|,
   |Δaromatic rings|, Σ|Δbond counts|, |Δrotatable bonds|, |ΔHBD|+|ΔHBA|, |Δfsp3|, same scaffold).
7. **Simultaneous calibration** (one-time, on calibration formulas):
   * R_G = max_{e∈G} |b′_i − b′_j|/σ̂_e;
   * q_L = the ⌈(n+1)(1−α)⌉-th smallest of the n calibration R_G.
8. **Graph edge bound.** d_e = σ̂_e · q_L.
9. **Deployment-time selection.** Any sub-family of G_f's edges, chosen from approximate information (e.g.
   P4 = smallest |δ̂|, or the edges a user cares about). A graph rule that uses energies must be calibrated with
   the same rule.
10. **Certification.** For e = (i, j), δ̂_e = Ê′_i − Ê′_j. If |δ̂_e| > d_e, declare sign(E_i^ref − E_j^ref) =
    sign(δ̂_e). Optionally, with margin, require |δ̂_e| > d_e + u*.
11. **Optional expensive evaluation.** For every unresolved edge, compute the reference energy of both endpoints
    (each molecule once).
12. **Final order decision.** Each edge takes the certified sign if certified, otherwise the reference sign. This
    is `pipelineSign` in `S2Theory.lean`. The global ranking inside a formula is the transitive closure. Direct
    certificates cannot form cycles (`gap_certified_acyclic`).

| input | at deployment? | depends on reference? | calibrated? | learned? | fixed? |
|---|---|---|---|---|---|
| geometry, Ê_i | yes | no | no | no | per molecule |
| x_i, fingerprints, φ_e | yes | no | no | no | deterministic |
| β_L (correction) | yes (frozen) | fitted on TRAIN reference | no | yes (least squares) | frozen |
| θ_L (scale) | yes (frozen) | fitted on TRAIN reference | no | yes (least squares) | frozen |
| graph rule (anchors, partner) | yes | no | no | no | fixed |
| q_L | yes (frozen) | CAL reference | **yes** | no | frozen |
| B_L (baseline 2B) | yes (frozen) | CAL reference | yes | no | frozen |
| u* (optional margin) | yes (frozen) | higher-level reference | no | no | fixed |
| δ̂_e, d_e, certification decision | yes | **no** | – | – | computed |
| reference energies of unresolved molecules | after decision | yes | – | – | fallback only |

## H. DEPLOYMENT INFORMATION AUDIT

Every quantity in step 10 is **AVAILABLE BEFORE REFERENCE EVALUATION**. The automated checks all passed
(`leakage_all_pass = true`):
* `dhat_uses_approx_only`: δ̂ was recomputed directly from GFN2-xTB energies and structure, and matches to 10⁻⁶;
* reference permutation leaves every decision unchanged (X1 and X2);
* calibration rows are QM9 CAL only;
* no X1 formula occurs in QM9;
* q_GM equals the frozen value.

Reference information enters only through frozen artefacts fitted on other molecules (β, θ, q, B).
**Deployment pipeline: VALID.**

## I. BASELINE COMPARISON

Methods compared:
* A: independent 2B;
* A′: simultaneous absolute 2B_G;
* B: pairwise normalized conformal;
* C: one edge per graph;
* D: Bonferroni with the test graph's own edge count;
* E: graph-max, the proposed method.

All six receive the same data, reference, α, candidates and deployment information. Tables T1–T8 give the
results. A literature-motivated alternative to Bonferroni, max-rank (Max-Rank, arXiv 2311.10900), is a
permutation-based FWER correction. On a single maximum statistic per unit it coincides with E, so it was not run
separately.

## J. PRIMARY PERFORMANCE RESULTS

**X1-A (external, GFN2-xTB, 40 graphs, 79 edges):**

| method | graph coverage | edge coverage | graph false-cert. | certified (correct/wrong) | new vs 2B | unresolved | median d/2B |
|---|---|---|---|---|---|---|---|
| 2B | 1.000 | 1.000 | 0 | 1 (1/0) | 0 | 78 | 1.000 |
| pairwise conformal | 0.900 | 0.937 | 0 | 12 (12/0) | 11 | 67 | 0.152 |
| one-edge-per-graph | 0.900 | 0.937 | 0 | 10 (10/0) | 9 | 69 | 0.182 |
| Bonferroni | 0.925 | 0.962 | 0 | 7 (7/0) | 6 | 72 | 0.254 |
| **graph-max** | **0.950** | **0.975** | **0** | **4 (4/0)** | **3** | **75** | **0.304** |

**QM9 TEST (frozen, 181 graphs, 1534 edges)**, graph-max vs Bonferroni:

| level | coverage (graph-max / Bonferroni) | certified (graph-max / Bonferroni) | wrong (graph-max / Bonferroni) |
|---|---|---|---|
| B3LYP/TZP | 0.923 / 0.934 | 830 / 736 | 0 / 0 |
| GFN2-xTB | 0.934 / 0.961 | 287 / 185 | 2 / 0 |
| PBE/DZP | 0.967 / 0.956 | 679 / 666 | 0 / 0 |
| PBE/SZ | 0.945 / 0.945 | 41 / 41 | 0 / 0 |

Distributions (IQR, q95) of d/2B are in T1–T8. Expensive evaluations and cost are in O. Runtime of the whole
Stage-2 run was about 25 s after QM9 fingerprinting; `s2_timing.json` has the details.

## K. GRAPH-LEVEL SAFETY

P(all graph edges valid):

| setting | per-edge conformal | Bonferroni | graph-max |
|---|---|---|---|
| X1-A | 0.900 | 0.925 | 0.950 |
| X1-P | 0.833 | 1.000 | 1.000 |
| QM9, over the 4 levels | 0.65–0.75 | 0.934–0.961 | 0.923–0.967 |

Graphs with ≥ 1 wrong certificate:
* X1: 0/40 for every method.
* QM9 graph-max: 0–2/181.
* X2 all-pairs (one graph): 1 of 1 contains wrong certificates (2 edges).

Per-edge conformal is **not** graph-safe (QM9). Bonferroni and graph-max are both graph-safe on QM9 and on X1.

## L. ADAPTIVE SELECTION SAFETY

`graph_max_selection_safe` assumes three things:
1. exchangeable graph units;
2. a graph score that is a measurable function of one unit, with σ̂ and the corrections fitted elsewhere;
3. selected edges ⊆ the unit's edge set.

The implementation satisfies them as follows:
* **Selection:** certification selects edges inside the deployed graph, so (3) holds.
* **P4 graphs:** they are built from approximate energies of the unit's own molecules, so they are still a function
  of the unit, and (2) holds. The protocol-matched calibration (P4 CAL graphs) keeps the theorem's same-rule
  requirement.
* **Mismatch:** evaluating P4 graphs with the P1 multiplier is **not** covered by the theorem.

Experiment:
* X1-4 protocol-matched: 38/40, 0 wrong.
* X1-4 with the P1 multiplier: 38/40, 0 wrong.
* QM9 (S1): 0.950–0.983.

`pipeline_correct_prob` (new, `S2Theory.lean`) extends the guarantee to the whole decision procedure. Under (1)–(3)
the certified-or-fallback output equals the reference order on every edge with probability ≥ k/N.

**Mismatch flagged:** the external units are not exchangeable with QM9 formulas (S). For X1 the theorem therefore
gives no guarantee; the X1 safety result is empirical only. **K10: not triggered inside QM9; not applicable
externally.**

## M. TIGHTNESS VS 2B

Median d/2B:
* X1-A: 0.304 (IQR 0.284–0.557; q95 3.31);
* QM9: 0.31–0.54.

For dissimilar pairs the bound is **looser than 2B**. X2 all-pairs median d/2B is 1.53, so 2B certified 384 pairs
there, against 180 for graph-max. The tightness is a property of the similarity-graph design, not of arbitrary
pairs. **K5 not triggered for P1 graphs. It is triggered for arbitrary pairs**, which lie outside the method.

## N. CERTIFICATION GAIN

Newly certified pairs (d < |δ̂| ≤ 2B):
* **X1-A:** 3/79 (3.8 %), 0 wrong. This fails X-G (≥ 5 %).
* **QM9 TEST:** 17.1 % at GFN2-xTB, 2.3 % at PBE/SZ, 14.1 % at PBE/DZP and 22.9 % at B3LYP/TZP, with 0–2 wrong.
* **X2 P1 graph:** 1/9.

External isomer pairs selected by similarity mostly have small approximate gaps: median |δ̂| is 2.6 vs 4.5 in QM9
CAL, while the GFN2-xTB bound is about 10 kcal/mol. **K6: partially triggered externally.** New valid
certifications nearly disappear at GFN2-xTB on X1.

## O. COMPUTATIONAL UTILITY

N = molecules that must be sent to the reference (endpoints of unresolved edges), pooled over graphs (T10).

| population | N_all | N(2B) | N(graph-max) | gross saving vs 2B | gross saving vs all |
|---|---|---|---|---|---|
| X1-A | 126 | 124 | 120 | 3.2 % | 4.8 % |
| QM9 B3LYP/TZP | 2749 | 1944 | 1340 | 31.1 % | 51.3 % |
| QM9 GFN2-xTB | 2749 | 2688 | 2256 | 16.1 % | 17.9 % |
| QM9 PBE/DZP | 2749 | 1949 | 1614 | 17.2 % | 41.3 % |
| QM9 PBE/SZ | 2749 | 2729 | 2680 | 1.8 % | 2.5 % |

Measured costs on this machine:
* **Per-deployment overhead (X1, 191 molecules):** 6.0 s in total, almost all of it the GFN2-xTB single points
  (≈ 0.03 s per molecule); graph, features and certification take < 0.1 s. Memory is negligible.
* **Reference lower bound:** the CCSD(T)/6-31G(d) step alone takes 224 s (9 heavy atoms) and 607 s (1-decene).
  One G4(MP2) calculation therefore costs > 10³–10⁴ × the approximate calculation.
* **Net saving on X1-A:** 3.2 % vs 2B and 4.75 % vs all (overhead 0.0099 reference units).

**One-time calibration cost: 36,801 reference energies.** Of these, 34,610 are TRAIN molecules for β and θ, and
2,191 are CAL-graph molecules. Break-even points:
* at the X1-A saving rate: ≈ 3.7·10⁵ graphs vs 2B;
* at the QM9 saving rate: ≈ 1.1–2.0·10⁴ graphs (B3LYP/TZP, GFN2-xTB, PBE/DZP).

The net benefit therefore exists only when a calibration set already exists (as QM9–G4(MP2) does) or when
deployment volumes are very large. **K16: triggered if calibration must be generated; not triggered when a public
calibration set exists.**

## P. DECISION QUALITY

Certified-correct / certified-incorrect / unresolved (T13):

| set | reference | graph-max | 2B |
|---|---|---|---|
| X1-A | G4(MP2) | 4/0/75 | 1/0/78 |
| X1-A | experiment | 4/0/73 | – |
| X2 all pairs | W1-F12 | 178/2/766 | 384/0/562 |
| X2 P1 graph | W1-F12 | 1/0/8 | – |

The approximate order alone agreed with G4(MP2) on 69/79 X1 edges, so uncertified use would be wrong on about
13 %. Every edge's final decision equals the reference decision whenever its bound holds (`pipeline_all_correct_of_covered`).

## Q. ABLATION STUDY (QM9 TEST; T9) — causal attribution

Causes of the tightness and gain relative to 2B:
* **Similarity graph (I vs J).** Median d(P1)/median d(P2) is 0.35–0.63; random-isomer graphs give d/2B
  0.76–0.87 and newly certify 5.7–8.9 %. **This is the main source of tightness.**
* **Structure-dependent scale (C vs K).** Without σ̂, median d/2B is 0.51 vs 0.31 (GFN2-xTB) and 0.46 vs 0.40
  (B3LYP/TZP); it is neutral at PBE/DZP (0.535 vs 0.542) and PBE/SZ (0.48 vs 0.44). It is helpful but
  level-dependent.
* **Composition correction (E vs F).** The raw 2B is inflated by composition: median d/2B_raw is 0.007–0.028,
  an artifact. Graph coverage is unchanged (0.92–0.95). The bond correction is needed to make 2B and the ratio
  meaningful, not to obtain coverage.

Causes of graph-level validity:
* **Simultaneous calibration (B vs D/E).** Per-edge conformal has graph coverage 0.65–0.75. Any simultaneous
  method restores 0.92–0.97. This step is what makes graph-level certificates safe.
* **Formula clustering in the calibration score (D vs K).** Pseudo-graphs that ignore formula give graph
  coverage 0.94–0.965 and similar d/2B. What matters is that TEST formulas are disjoint from TRAIN/CAL (the
  exchangeability design), not the grouping inside the calibration statistic.
* **Max-score vs Bonferroni:** see §19 and K8.

Selection:
* **Adaptive selection (G vs H).** P4 remains valid (0.95–0.98), but P4 edges are near-degenerate pairs, so they
  are rarely certifiable (0.4–2.1 % new). Adaptive selection is safe but not a source of gain.

Accidental properties: external X1 graphs are small (median 2 edges), which makes graph-max conservative there.

## R. CHEMICAL ROBUSTNESS

All subgroup results are UNDERPOWERED (power ≤ 0.24).

X1-A subgroups (T11):

| subgroup | graphs | graph coverage |
|---|---|---|
| aromatic | 20 | 0.900 |
| non-aromatic | 21 | 1.000 |
| hydrocarbons | 19 | 0.947 |
| heteroatom | 21 | 0.952 |
| ring systems | 25 | 0.920 |
| acyclic | 15 | 1.000 |
| C≡C/C≡N-containing | 2 | 1.000 |
| fluorinated | 0 | – |
| NEAR (10–11 heavy atoms) | 22 | 0.955 |
| OUT (12–14 heavy atoms) | 18 | 0.944 |

**Adversarial X2 (C8H8, W1-F12):**
* The P1 graph has 8 of 9 edges covered.
* All pairs: edge coverage 0.866; 127 violations concentrated on benzocyclobutene, benzocyclopropenes, xylylenes
  and styrene.
* Pairs with vs without triple bonds: 0.863 vs 0.869.

The Stage-1 class "conjugated triple-bond chains" is therefore **not** the specific failure here. The failure is
broader: **strained or unusual π-systems far from QM9** (median nearest-neighbour Tanimoto 0.33). Cubane vs
pentacyclo-octane has Tanimoto 1.0, which shows that Morgan fingerprints cannot separate cage isomers. **K13:
triggered for this class.** **K12:** not triggered. X1 results are not driven by one family, although X1 has no
fluorinated isomer sets.

## S. DISTRIBUTION SHIFT (T14)

X1 vs QM9 CAL:
* heavy atoms: median 11 vs 9;
* mean C: 9.55 vs 6.43; N: 0.33 vs 0.97; F: 0.23 vs 0.02;
* family TV distance 0.754;
* nearest-neighbour Tanimoto to CAL: median 0.478;
* edges per graph: median 2 vs 9;
* σ̂ feature SMD: heavy +2.44, rotatable bonds +0.60;
* σ̂: median equal, but the q95 is 14.8 vs 5.7.

**The external units are not exchangeable with the calibration units.** Ordinary conformal validity is **NOT
claimed** for X1.

Two routes were considered:
* **(A) Distribution-shift method.** `coverage_transfer` states the only formal route: coverage ≥ k/N − δ for a
  total-variation-type distance δ. δ is not estimated, so this route is not used for a claim.
* **(B) Domain restriction (adopted).** The theorem-backed domain stays QM9-like. The X1 result is recorded as
  empirical transfer.

**K9: triggered** for any theorem-level external claim.

## T. REFERENCE UNCERTAINTY

Total error accounting for an edge:
* exact order ⇐ |δ̂| > d + u;
* d covers the model error relative to G4(MP2) (calibrated);
* u bounds the G4(MP2) differential error relative to exact (not calibrated).

Values of u:
* empirical estimates: u95 = 1.69 (W1-F12, 15 pairs), experimental q95 2.65 (77 pairs; this also includes
  experimental and thermal error);
* published: RMSD 0.83, max 2.19 for 45 isomers.

Classification: the margin is **fixed**, not calibrated; possibly family-dependent (untested).

Resolution relative to the bound:
* At GFN2-xTB the median d (10.5) ≫ u*, so reference uncertainty does not dominate (**K4 not triggered at
  GFN2-xTB**).
* At the DFT levels the S1 median d was 3.9–5.4. With u* = 1.69 that is a 31–43 % inflation, and S1 already
  showed that a 1 kcal/mol margin cuts graph coverage to 0.85–0.94. **K4 is partially triggered for DFT levels**,
  which were not externally tested.

Final interpretation: **relative-to-reference certification.**

## U. STATISTICAL POWER

Exact one-sided binomial test of H0: coverage ≥ 0.95.

| sample | graphs | power, true 0.90 | power, true 0.93 | power, true 0.85 |
|---|---|---|---|---|
| X1-A | 40 | 0.37 | 0.15 | 0.74 |
| X1-P | 6 | 0.11 | – | – |
| QM9 TEST | 181 | 0.81 | 0.29 | – |

Distinguishing 0.95 from 0.90 at power 0.8 needs about 180 graphs; distinguishing 0.95 from 0.93 needs more than
600. The external result can only exclude gross failure (coverage ≲ 0.8). **All external and subgroup conclusions
are UNDERPOWERED. K14: triggered.**

## V. REPRODUCIBILITY

**Recorded artefacts:**
* **Data:**
  * `analysis/E0/data/qm9_molecules.csv` (sha256 in `s2_final.json`);
  * X1 xls and SI PDF, and the C8H8 xyz/Readme (sha256 in `data/raw_sha256.json`; downloaded by
    `s2_prep_external.py`, not committed);
  * derived tables `data/x1_molecules.csv`, `x2_molecules.csv`, `x1_experiment.csv` and
    `qm9_xtb_tblite.csv` (from `s2_xtb_qm9.py`; needs the QM9 xyz archive, figshare file 3195389, sha256
    `3a63848a…360c`).
* **Identifiers:** molecule IDs (`X1-nnn`, `X2-nn`, QM9 index), graph IDs (`X1A|P1|formula`) and per-edge
  records in `results/s2_x1_edges.csv`, `s2_x2_edges.csv` and `s2_x2_reference_pairs.csv`.
* **Seeds and splits:** seed 20260928, salts S1/S1G, formula hash split (frozen S1).
* **Method settings:** α = 0.05; rank ⌈(n+1)(1−α)⌉; correction and feature definitions as in G.
* **Software:** Python 3.11.14, numpy 2.4.1, pandas 3.0.3, RDKit 2026.03.1, scipy 1.17.1, tblite 0.5.0,
  PySCF 2.14.0. The package versions come from `results/s2_final.json` → `env`.

**Checks:**
* Two final runs gave **byte-identical** JSON (sha256 `9c27a315…83de`, `results/run_log.txt`).
* The first run completed without error; no development run touched external reference energies.

**Deviations from the protocol:**
1. The bond-order template for one molecule.
2. `u*` = u95 because u95 (1.686) > 2 × RMSD (1.66). This was pre-registered as a max.
3. The C8H8 formula lies in QM9 TRAIN (disclosed).
4. The GFN2-xTB timing in the X1 table is from the final prep run; timings are excluded from the hashed JSON.

**Status:** PASS, conditional on public data availability.

## W. FORMAL VERIFICATION

Everything below builds with no `sorry` and only the standard axioms (propext, Classical.choice, Quot.sound).

| theorem | statement (exact content) | assumptions | implementation correspondence | empirical relevance |
|---|---|---|---|---|
| `E0.certify_sound` | \|b_i−b_k\| ≤ D and D < y_i−y_k ⇒ μ_k < μ_i | none beyond reals | cert rule `\|δ̂\|>d` | soundness of every certificate given coverage |
| `E0.indep_cannot_certify` | gap ≤ 2B ⇒ admissible reversal with \|b\| ≤ B | B ≥ 0 | 2B baseline | why 2B certifies few pairs |
| `E0.edge_certifies_beyond_indep` | d < gap ≤ 2B ⇒ 2B cannot, edge can | B ≥ 0 | "new vs 2B" | definition of gain |
| `E0.violated_edge_misleads` | violated edge ⇒ wrong certificate possible | d ≥ 0 | wrong certificates (X2) | explains the X2 reversals |
| `E0.conformal_coverage` | exchangeable scores ⇒ P(covered at rank k) ≥ k/N | exchangeability | rank rule | basis of all conformal claims |
| `E0.all_edges_hold_prob` | union bound over edges | per-edge bound | Bonferroni | – |
| `E1.split_conformal_edge_coverage` | threshold with ≥ k calibration scores ≤ D ⇒ coverage ≥ k/N | exchangeability | `conf_quantile` | per-edge method B |
| `E1.coverage_fails_without_exchangeability` | a non-exchangeable law gives coverage 0 | k+1 ≤ N | – | why X1 has no theorem-level guarantee |
| `E1.wrong_cert_prob_le`, `conditional_fcr_le` | P(wrong cert) ≤ P(miscoverage); conditional ratio | none | FCR metrics | edge FCR |
| `E1.selection_breaks_coverage` | marginal coverage compatible with 0 among certified pairs | N ≥ 1 | – | motivates graph-level calibration |
| `E1.bonferroni_graph` | per-edge α/M ⇒ graph failure ≤ α | per-edge bounds | method D | Bonferroni validity |
| `E1.gap_certified_acyclic` | direct certificates never form a cycle | d ≥ 0 | step 12 | ranking consistency |
| `S1.graph_max_simultaneous_coverage` | all edges of the test graph covered w.p. ≥ k/N | exchangeable graph units; measurable score dominating edge scores; rank threshold | method E exactly (rank, ties, σ̂·q) | QM9 TEST; not X1 |
| `S1.graph_max_selection_safe` | the same for any selected sub-family | the above plus selection ⊆ graph | certification / P4 | L |
| `S1.graph_false_certification_le` | P(any wrong cert in graph) ≤ 1−k/N | as above, σ > 0 | graph false-cert. metric | K |
| `S1.certify_sound_with_reference_margin` | \|b\| ≤ d, \|e\| ≤ u, gap > d+u ⇒ exact order | margin u known | robust certificates | T |
| `S1.reference_margin_needed` | without the margin a reference-valid certificate can be wrong | d ≥ 0, u > 0 | – | T |
| **`S2.pipeline_edge_correct`** (new) | \|δ̂−δ\| ≤ d, δ ≠ 0 ⇒ pipeline sign = reference sign | none | `pipelineSign` = step 12 | P |
| **`S2.pipeline_all_correct_of_covered`** (new) | all edges covered ⇒ pipeline correct on every edge | none | step 12 | P |
| **`S2.pipeline_correct_prob`** (new) | P(pipeline correct on all edges of the test graph) ≥ k/N | S1 assumptions | complete algorithm | QM9 domain |
| **`S2.evaluations_mono`, `card_evaluations_mono`** (new) | pointwise tighter bound ⇒ subset of reference evaluations | d ≤ d′ on E | N(d) of O | utility |
| **`S2.evaluations_not_mono_in_general`** (new) | without pointwise dominance, neither evaluation set contains the other | – | graph-max vs 2B (d/2B > 1 on some edges) | saving is empirical |
| **`S2.coverage_transfer`** (new) | P-coverage ≥ k/N and P ≤ Q + δ ⇒ Q-coverage ≥ k/N − δ | δ known | – | S (δ not estimated) |
| `S2.s2_status_observed` etc. | the pre-registered rule on recorded numbers gives B / PARTIALLY; failing criteria = [G, H, P, 2] | recorded statistics | `s2_main.py` rule twin | A, AF |

A paper may claim these theorems only in these exact conditional forms. No theorem covers the external
population.

## X. FORMAL–CODE–EXPERIMENT MATRIX

| Claim | Mathematical statement | Lean theorem | Code implementation | Experiment | Status |
|---|---|---|---|---|---|
| Certificates are sound when edges hold | \|b_i−b_j\| ≤ d, \|δ̂\| > d ⇒ correct sign | `certify_sound`, `pipeline_edge_correct` | `cert_wrong`, `pipelineSign` | 0 wrong on every covered edge | VERIFIED |
| Graph-level simultaneous coverage for new formulas | P(∀e: s_e ≤ d_e) ≥ 1−α | `graph_max_simultaneous_coverage` | `evaluate()` GM | QM9 0.923–0.967 | VERIFIED (QM9 domain) |
| Same on external molecules | – | none (not exchangeable) | same code | X1-A 0.950 [0.831, 0.994], underpowered | EMPIRICAL ONLY |
| Selection safety | any subset of graph edges | `graph_max_selection_safe` | certification, P4 | X1-4 0.950, QM9 0.95–0.98 | VERIFIED (QM9) / EMPIRICAL (X1) |
| Pipeline returns the reference order | P(all edges correct) ≥ k/N | `pipeline_correct_prob` | step 12 | X1 4/0/75, QM9 ≤ 2 wrong | VERIFIED (QM9) |
| Tighter than 2B | median d/2B ≤ 0.6 | – | – | QM9 0.31–0.54; X1 0.30; X2 all-pairs 1.53 | SUPPORTED (similarity graphs only) |
| Useful new certifications | ≥ 5 % new | `edge_certifies_beyond_indep` (definition) | – | QM9 2.3–22.9 %; X1 3.8 % | PARTIALLY VERIFIED (QM9 yes; X1 no) |
| Fewer reference evaluations | N_graph < N_baseline | `evaluations_mono` (conditional) | `utility()` | QM9 1.8–31 %; X1 3.2 % | EMPIRICAL ONLY |
| Max-score beats Bonferroni | – | – | – | QM9 3/4 levels more certs; X1 fewer | CONTRADICTED as a general claim |
| Formula clustering needed in the calibration statistic | – | – | ablation D | pseudo-graphs equally valid on QM9 | CONTRADICTED |
| Exact-energy certification | \|δ̂\| > d + u | `certify_sound_with_reference_margin` | robust counts | u not calibrated; 2 X2 reversals beyond d+u* (model error) | HYPOTHESIS |
| Valid on strained/unusual isomers | – | – | – | X2 edge coverage 0.866 | CONTRADICTED |
| Quantum advantage | – | – | – | – | UNSUPPORTED (not claimed) |

## Y. DEEP PRIOR-ART AUDIT

**Search performed.** `literature/s2_search.py` ran 44 mechanism-level queries on arXiv (with abstracts), OpenAlex
(with abstracts) and Crossref. `s2_targeted.py` ran 14 targeted queries. Together they returned 1,144 unique
records, 779 with abstracts; titles are in `literature/s2_titles.txt`, screening in `s2_screened.json`. Earlier
stages added about 1,050 (S1) and more than 1,200 (Stage 4) records. About 20 abstracts were read in Stage 2 and
no full texts. Google Scholar, Scopus, Web of Science and patents were **not** searched. **Coverage is not
exhaustive.**

| closest work (as retrieved) | same problem? | same uncertainty object? | same calibration unit? | same graph-level guarantee? | same certification decision? | adaptive selection? | molecular energy? | class |
|---|---|---|---|---|---|---|---|---|
| Diquigiovanni, Fontana, Vantini — conformal bands for multivariate functional data (max-type score); "The importance of being a band" | no | no (function values) | observation | yes, simultaneous via max score | no | no | no | SUBSTANTIAL (mechanism of step 7) |
| Dunn, Wasserman, Ramdas — prediction sets for two-layer hierarchical models (new groups); Lee, Barber, Willett — distribution-free inference with hierarchical data | no | no | **group** | no | no | no | no | SUBSTANTIAL (calibration unit) |
| Max-Rank: efficient multiple testing for conformal prediction (arXiv 2311.10900) | no | no | – | FWER over simultaneous conformal tests, beats Bonferroni under dependence | no | no | no | SUBSTANTIAL (max vs Bonferroni) |
| Jin & Candès — selection by prediction with conformal p-values; Bai et al. — conformal selection for compound screening | screening decisions | no (outcomes, not differential errors) | molecule | FDR, not simultaneous | yes (selection) | yes | no (bioactivity) | PARTIAL |
| Transductive conformal inference for full ranking (arXiv 2501.11384) | ranking | ranks | item | FCP control | ranking | no | no | PARTIAL |
| Tynes et al. — pairwise difference regression (JCIM 2021) | chemical search | property **differences** | pair | no | no | no | property prediction | PARTIAL |
| Simm & Reiher — systematic error estimation for reaction energies (JCTC 2016) | energy differences | error of **energy differences** | reaction | no (Bayesian) | no | no | yes | PARTIAL |
| Karton & Martin — C8H8 isomer benchmark; GMTKN55; error-cancellation literature | benchmarking | reference and differential errors | – | no | no | no | yes | CONCEPTUAL |
| Stage-4 hits: Decision Kernels for QEM (2607.02888); FEP-network shared-error preprints | decision-relevant gaps / pairwise networks | partly | – | no | partly | no | partly | CONCEPTUAL |
| ICRanks (simultaneous CIs for ranks) | ranking | ranks | – | simultaneous | no | no | no | CONCEPTUAL |

No retrieved work combines all of the following:
1. calibrated bounds on the **differential error of an approximate quantum-chemical method against a reference**;
2. formula-level exchangeable units;
3. a simultaneous graph-level guarantee over similarity-selected isomer edges;
4. certification decisions with reference fallback.

Absence from this search is **not** evidence of priority. No "first" claim is made.

## Z. NOVELTY CLASSIFICATION

* **A.** A known method applied to a new dataset: no. The problem formulation is also new relative to the
  retrieved work.
* **B.** A known statistical method applied to a new scientific problem: **YES — this is the classification.**
  The statistical mechanism (max-score simultaneous conformal, new-group units, Bonferroni/max-rank) is
  established. The problem (G4(MP2)-relative differential-error certification of isomer orderings with reference
  fallback) was not found in the retrieved literature.
* **C.** A new integration producing a new technical property: not supported. The properties (simultaneous
  coverage, selection safety) follow from the established mechanisms. The ablations show that the formula grouping
  inside the statistic and the max-score choice are not what produce the practical benefit.
* **D.** A genuinely new theorem: no. The S1/S2 theorems are formalizations and compositions of standard
  arguments. They are useful, machine-checked, and not new mathematics.
* **E.** A new certification mechanism: no.

## AA. QUANTUM ROLE

* **Status: ancillary / optional.** No quantum computation is used anywhere in E0–S2.
* The pipeline is entirely classical: GFN2-xTB or DFT as the approximate level, G4(MP2) as the reference.
* In the original research question the expensive level was quantum refinement. The Certification Graph is
  agnostic to what the expensive level is, and it would apply to any expensive oracle.
* **No quantum advantage is claimed or supported.**

## AB. FINAL CONTRIBUTION AUDIT

| contribution | mathematically new | statistically new | algorithmically new | scientifically useful | empirically supported | in prior literature |
|---|---|---|---|---|---|---|
| C1. Formulation: certify isomer orderings from calibrated **differential**-error bounds relative to a stated reference, with reference fallback, on a fixed similarity graph | no | no | modest (problem-specific pipeline) | yes, conditionally (QM9: 16–31 % fewer G4(MP2) calculations vs 2B at 3 levels; X1: 3 %) | yes in QM9; weak externally | ingredients yes; combination not found |
| C2. Empirical evidence that similarity-selected isomer pairs have much smaller calibrated differential errors than 2B (error cancellation made operational) | no | no | no | yes | yes (QM9 and X1: d/2B ≈ 0.3) | error cancellation itself is well known |
| C3. Machine-checked guarantee chain (coverage → selection safety → pipeline correctness → evaluation monotonicity), with exact assumptions | no | no | no | yes (transparency) | n/a | standard arguments; the formalization is not in the retrieved literature |
| C4. Negative results: per-edge conformal is not graph-safe; certification is reference-relative; failure on strained/unusual isomers; max-score ≈ Bonferroni | no | no | no | yes | yes | partly |

Surviving contribution: **C1 as an application-level framework**, supported by C2–C4. C1 is not a statistical
method contribution.

## AC. CLAIM-EVIDENCE MATRIX

| Paper Claim | Evidence | Strength | Limitation |
|---|---|---|---|
| Graph-level bounds hold simultaneously for new QM9 formulas | S1 theorem + QM9 TEST 0.923–0.967 | strong (theorem + 181 graphs) | QM9-like formulas; power 0.81 for 0.90 only |
| The bounds transferred to 10–14 heavy-atom named organics at GFN2-xTB | X1-A 38/40, edge 0.975, 0 wrong | weak–moderate | 40 graphs, power 0.37, one level, no theorem |
| Certificates are decision-safe | 0 wrong (X1), ≤ 2/181 graphs (QM9), pipeline theorem | moderate | 2/180 wrong on adversarial C8H8 |
| Adaptive selection does not break validity | S1 theorem; X1-4 38/40; QM9 0.95–0.98 | moderate | protocol-matched calibration needed for the theorem |
| Bounds are ≈ 0.3–0.5 × 2B | QM9 and X1 medians | strong for similarity graphs | > 2B for dissimilar pairs |
| The method avoids reference calculations | QM9: 16–31 % vs 2B (3 levels); X1: 3.2 % | moderate (QM9) / weak (X1) | calibration costs 36,801 reference energies |
| Certification is relative to G4(MP2) | margin theorem; u95 = 1.69; 13/77 G4(MP2)–experiment order disagreements | strong as a caveat | u not calibrated |
| Contribution is an application of established conformal mechanisms | prior-art audit Y | moderate | search not exhaustive |

## AD. KILL-SWITCH TABLE

| # | kill switch | outcome | evidence |
|---|---|---|---|
| K1 | external coverage fails materially | **not triggered** | X1-A 0.950 / 0.975 |
| K2 | formula/scaffold/family generalization fails | **partially** | X1 subgroups fine but underpowered; S1 aromatic holdout 0.667; X2 0.866 |
| K3 | higher reference invalidates certification | **not triggered** | 0 flips G4(MP2)↔W1-F12; X2 reversals are model errors |
| K4 | reference uncertainty dominates the bound | **not at GFN2-xTB; partially at DFT** | d 10.5 vs u* 1.69; DFT d 3.9–5.4 |
| K5 | simultaneous bound ≈ 2B | **not for similarity graphs; yes for arbitrary pairs** | 0.30 vs 1.53 |
| K6 | new valid certifications disappear | **partially (external)** | X1 3.8 %; QM9 2.3–22.9 % |
| K7 | false certifications unacceptable | **not triggered in domain; triggered on adversarial set** | X1 0; X2 2/180 |
| K8 | Bonferroni gives the same utility | **triggered (partially)** | X1: Bonferroni 7 vs 4 certs; QM9: graph-max ahead at 3/4 levels |
| K9 | external shift violates assumptions | **triggered** | size, graph size, families |
| K10 | adaptive selection violates the guarantee | not triggered (QM9); n/a externally | L |
| K11 | implementation ≠ theory | **not triggered** | exact rank rule; gate; `pipelineSign` = step 12 |
| K12 | results driven by one family | not triggered | – |
| K13 | adversarial cases systematically fail | **triggered** | strained/unusual C8H8 |
| K14 | insufficient power | **triggered** | 40 external graphs |
| K15 | prior art contains the contribution | **partially** (mechanism yes, combination not found) | Y |
| K16 | cost eliminates the benefit | **conditional** | overhead tiny; calibration cost large unless pre-existing |
| K17 | reproducibility fails | not triggered | byte-identical reruns, gate passed |

## AE. FINAL DECISION LAYERS

| layer | status | reason |
|---|---|---|
| 1 Mathematical validity | **PASS** | all theorems proved, with exact conditional statements; implementation matches (K11) |
| 2 Statistical validity | **CONDITIONAL** | valid under the within-QM9 formula-exchangeability design; external validity empirical and underpowered |
| 3 Certification safety | **CONDITIONAL** | 0 wrong certificates in domain and on X1; 2 wrong on adversarial strained isomers |
| 4 Chemical generalization | **CONDITIONAL** | transfer to 10–14 heavy-atom organics at one level; failure on strained/unusual π-systems; aromatic weakness in S1 |
| 5 Computational utility | **CONDITIONAL** | QM9 16–31 % fewer references at 3 levels; X1 3 %; calibration cost only amortized with existing data |
| 6 Novelty | **CONDITIONAL** | application-level (B); no mechanism, theorem or statistical novelty |
| 7 Reproducibility | **PASS** | byte-identical reruns, exact S1 reproduction, hashes; depends on public downloads |

## AF. FINAL RESEARCH STATUS

**B. RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD.**

Final central question: **PARTIALLY — ONLY A NARROWER CLAIM IS ESTABLISHED.**

**Freeze condition (§35):**
* external validation was performed but is underpowered and single-level;
* domain, reference interpretation, safety, utility, baselines, ablations, formal/code consistency, novelty
  audit (to the stated extent) and limitations are complete.

The **complete methodology is NOT declared frozen.** The **narrow claim below is frozen.**

## AG. ABSTRACT FACT SHEET (verified facts only)

* **Problem:** decide the energy order of isomer pairs (same formula) from a cheap approximate method, calling the
  expensive reference only when the order is not certified.
* **Gap:** independent absolute error bounds imply |b_i−b_j| ≤ 2B and certify few pairs. Per-edge calibrated bounds
  are not simultaneously valid over a graph (graph coverage 0.65–0.75 on QM9).
* **Method:**
  1. bond/composition correction;
  2. fixed Morgan-similarity isomer graph per formula;
  3. structure-dependent scale σ̂;
  4. formula-level conformal calibration of the graph-max normalized differential error (d = σ̂·q);
  5. certify if |δ̂| > d, else evaluate the reference.
* **Theory (Lean-verified):** simultaneous graph coverage ≥ k/N and selection safety under formula-unit
  exchangeability; pipeline-correctness probability ≥ k/N; reference margin needed for exact-energy claims;
  evaluation monotonicity under pointwise tighter bounds.
* **Guarantee:** relative to G4(MP2), for QM9-like formulas (C/H/N/O/F, ≤ 9 heavy atoms), same graph rule,
  α = 0.05.
* **External data:** PDS(10-14) (191 molecules, 10–14 heavy atoms, G4(MP2); 40 isomer graphs) at GFN2-xTB. C8H8
  isomers (W1-F12) as the higher-level/adversarial set.
* **Main numbers:**
  * QM9 TEST: graph coverage 0.923–0.967; median d/2B 0.31–0.54; 2.3–22.9 % new certifications; ≤ 2/181 graphs
    with a wrong certificate.
  * X1: graph coverage 0.950 [0.831, 0.994]; edge coverage 0.975; 0 wrong; median d/2B 0.30; 3/79 new.
  * X2: edge coverage 0.866; 2/180 wrong.
  * G4(MP2) vs W1-F12: isomer differential |u| median 0.75, max 1.83, no order flips.
* **Utility:** 16–31 % fewer reference calculations than 2B on QM9 at GFN2-xTB, PBE/DZP and B3LYP/TZP (1.8 % at
  PBE/SZ); 3.2 % on X1. Per-deployment overhead is < 1 % of one reference calculation. The one-time calibration
  used 36,801 existing reference energies.
* **Limitations:** one external level; 40 external graphs (underpowered); not exchangeable externally; fails on
  strained/unusual isomers; certification is reference-relative; max-score ≈ Bonferroni; calibration data are
  required.
* **Novelty level:** established statistical mechanisms applied to a new decision problem (application-level).
* **No abstract is written** because the full evidence is not complete (§35).

## AH. FINAL CLAIM FREEZE

**Frozen terminology:**
* **Certification Graph:** the fixed similarity isomer graph with calibrated edge bounds.
* **Differential error:** b′_i − b′_j.
* **Graph-max calibration:** step 7 of G.
* **Reference-relative certification.**

**Frozen methodology:** section G, steps 1–12, with the S1 hyperparameters (α = 0.05, CAP = 10, P1 rule, bond
correction, 10 σ̂ features).

**Frozen main claim (narrow):** *For C/H/N/O/F isomer pairs chosen by a fixed similarity rule within QM9-like
formulas:*
* *formula-level graph-max conformal bounds on the approximate-vs-G4(MP2) differential error hold simultaneously
  over each graph with probability ≥ 1−α (proved; observed 0.92–0.97);*
* *they remain valid under approximate-energy edge selection;*
* *they are about 0.3–0.5 × 2B;*
* *with reference fallback they reproduce the G4(MP2) order while avoiding 16–31 % of reference calculations
  relative to independent bounds at three of four levels.*

*One independent population of 10–14 heavy-atom organic molecules showed no coverage failure at GFN2-xTB (0.95,
underpowered) but little utility.*

**Frozen scope:** as in D.

**Frozen assumptions:** formula-unit exchangeability, same graph rule, frozen β/θ/q, G4(MP2) reference.

**Frozen limitations:** as in AG.

Any later change must be traceable to an identified factual error.

## AI. EXACTLY ONE NEXT ACTION

**Run the frozen Stage-2 protocol unchanged on an adequately powered independent external isomer benchmark:**
* at least 180 formula graphs, so that power ≥ 0.8 to detect 0.90 vs 0.95;
* a G4(MP2)-or-better reference;
* molecules outside QM9;
* the approximate levels recomputed with identical software on both QM9 and the external set;
* including strained/polycyclic families.

This is the single validation that decides whether the narrow claim can be widened beyond QM9.
