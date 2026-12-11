# Stage 2 pre-registered protocol — independent external validation of the frozen Certification Graph

Written and committed **before** any Stage-2 outcome statistic (score, bound, coverage, certification, error)
was computed on the external populations. The git commit of this file is the pre-registration time stamp.
Deviations are listed in `S2_REPORT.md` §V.

E0, E1 and Stage 1 are frozen. No E0/E1/S1 script, threshold, split, graph rule, correction, scale model,
multiplier or result file is changed. Stage 2 **reuses the Stage-1 calibration as fitted on QM9** and applies it
to data that were not inspected in E0, E1 or Stage 1.

## 0. What was known before this protocol was written (full disclosure)

1. **External population X1 = PDS(10-14)** (Dandu, Ward, Assary, Redfern, Narayanan, Foster, Curtiss,
   *J. Phys. Chem. A* 2020, doi 10.1021/acs.jpca.0c01777), supporting file `jp0c01777_si_002.xls`,
   figshare file 23623235, sha256 `4990d0c2d2468fb22bf29f9bb87563ee744961741660d72c1415a9a3155abd00`.
   Chosen because it is the only G4(MP2) data set found (DataCite/figshare query "G4MP2") that (a) is not QM9,
   (b) lies outside the QM9 size range (10–14 heavy atoms), (c) contains named, experimentally known molecules
   rather than enumerated GDB structures, and (d) gives geometries so that an approximate level can be computed.
   It was **not** chosen by looking at Certification-Graph performance; no candidate data set was evaluated.
   Known structure only: 191 molecules; heavy atoms 10/11/12/13/14 = 80/43/31/24/13; elements C,H,N,O,F;
   105 formulas, 6 with ≥ 5 molecules (38 molecules), 40 with ≥ 2 molecules (126 molecules).
   Columns: B3LYP geometry, G4MP2 0 K energy, unscaled B3LYP ZPE, "B3LYP energy", ωB97X-D energy.
   One PySCF single point showed that the "B3LYP energy" column is B3LYP/6-31G(d) (Cartesian d), a level that
   does not exist for QM9, so it cannot be used with a QM9 calibration. The SI PDF (figshare 23623232) lists
   experimental ΔHf(298 K) and Experiment − G4MP2 per molecule; its first rows were seen while locating the
   level definitions (no statistic computed).
2. **Level transfer checks (no reference energy of X1 used):**
   * GFN2-xTB with `tblite` on the QM9 B3LYP geometries reproduces the MultiXC-QM9 GFN2-xTB values
     within formula: median |difference of demeaned values| 0.0016 kcal/mol, RMS 0.021 kcal/mol over 34,593
     TRAIN-formula molecules. **GFN2-xTB is therefore the same level**, and the frozen Stage-1 GFN2-xTB
     calibration applies unchanged.
   * PySCF B3LYP/6-31G(2df,p) (spherical) does **not** reproduce the Kim et al. Gaussian values within formula
     (deviations up to 0.42 kcal/mol on 4 isomers). The B3LYP/6-31G(2df,p) level is therefore not used.
   * PBE/SZ, PBE/DZP, B3LYP/TZP are ADF Slater-basis levels that cannot be recomputed here.
   ⇒ **Stage-2 external validation is at one level: GFN2-xTB.** This is a stated limitation.
3. **Higher-level population X2 = C8H8 isomers** (Karton & Martin, *Mol. Phys.* 110, 2477 (2012), figshare
   10.6084/m9.figshare.22976018): 45 C8H8 isomers (44 distinct energies) with W1-F12 (CCSD(T)/CBS,
   all-electron, non-relativistic, vibrationless) isomerization energies ΔEe and B3LYP/A'VTZ geometries. The
   paper's aggregate statistics were read: G4(MP2) vs W1-F12 RMSD 0.83, MAD 0.67, largest deviation −2.19
   kcal/mol (isomer 38). The set is rich in polyynes, cumulenes and strained rings, i.e. it contains the Stage-1
   adversarial class (conjugated triple-bond chains). Which X2 isomers occur in QM9 was **not** checked yet.

## 1. Frozen method applied (identical to S1 §1, §3, §4; GFN2-xTB, `bond` correction, P1 graphs)

* `b'_i = b_i − f(x_i)`, f = the S1 least-squares `bond` correction fitted on QM9 TRAIN (unchanged).
  For an external molecule only differences inside one formula are used, so atomic reference energies and the
  atom-count part of f cancel exactly; δ̂_e = Ê'_i − Ê'_j with Ê' = −E_xTB·627.5095 − f(x) (deployable).
* `σ̂_e = exp(θᵀφ_e)` with the S1 θ (QM9 TRAIN P1 edges) and the S1 features computed with the S1 code path
  (RDKit Morgan r=2/2048, descriptors of `prep_qm9.py`); bonds of external molecules from the geometry
  (RDKit `DetermineBonds`, charge 0).
* `q_GM` = the S1 graph-max multiplier from the 143 QM9 CAL graphs; `d_e = σ̂_e q_GM`; B = the S1 CAL value.
* Reference for external scores: G4(MP2) electronic energy `E_G4MP2(0 K) − 0.9854·ZPE` (same convention as the
  QM9 `ref_AE`, which was verified to be electronic). s_e = |b'_i − b'_j|, δ_e = reference difference.
* Baselines with the same calibration data: M0 (2B), M0sim (2B_G), PE (per-edge), CL (one edge per graph),
  BF (Bonferroni with the test graph's own edge count), GM (proposed).
* **Consistency gate:** the Stage-2 re-implementation must reproduce the stored S1 numbers
  (`q_GM`, `B`, TEST graph coverage for all four levels) exactly; otherwise Stage 2 is void.

## 2. External graphs (one graph per formula; identical S1 rule except where stated)

* **X1-P (frozen rule):** formulas with ≥ 5 molecules; anchors = min(10, |S|) drawn with the S1 seed rule
  (tag "X1"); P1 partner; graphs with ≥ 2 edges. Expected ≈ 6 graphs — **UNDERPOWERED by construction**.
* **X1-A (all isomer sets, primary external analysis):** the same rule with the minimum set size lowered to 2 and
  graphs with ≥ 1 edge kept. This changes the graph-size distribution relative to calibration (a stated
  deviation from the theorem's same-rule assumption; smaller graphs contain fewer edges).
* **X1-R (random isomer control):** P2 partners on the same sets (ablation J).
* **X1-4 (energy-adaptive):** P4 partners (smallest |δ̂|), evaluated with the P1 calibration (mismatch) and with
  the S1 protocol-matched P4 calibration (recomputed from QM9 CAL P4 graphs by the frozen code).
* **Domain classes** (per graph, by heavy atoms): IN ≤ 9, NEAR 10–11, OUT 12–14. X1 has no IN graphs.
* **X2:** GFN2-xTB single points on the published geometries; one C8H8 graph by the frozen rule (anchors 10,
  tag "X2"); in addition **all 946 pairs** of the 44 distinct isomers (descriptive, dependent).
  Reference 1 = W1-F12 ΔEe; Reference 2 = QM9 G4(MP2) where the isomer is matched to QM9 by canonical SMILES.

## 3. Higher-level reference audit

* R1 (X2 ∩ QM9): for every pair of matched isomers, G4(MP2) differential error vs W1-F12
  `u_e = (ΔE_G4MP2 − ΔE_W1F12)`; report |u| distribution, and u_95 = 95th percentile of |u|.
* R2 (X1, experiment): for isomer pairs in X1 whose two molecules have an experimental ΔHf in SI Table S2,
  differential (Experiment − G4MP2). Experimental uncertainties are not given there; this is descriptive.
* Certification survival: for GM certifications at GFN2-xTB (G4(MP2)-relative in X1; W1-F12 in X2), the
  fraction whose order is reversed by the higher reference.
* Reference-resolution margin: u* := max(u_95 from R1, published G4(MP2) C8H8 RMSD·2). Robust certificates:
  `|δ̂| > d + u*`. Classification of the margin (fixed / pair- / family-dependent / calibrated) is reported;
  no statistically calibrated margin is claimed from ≤ 45 isomers.

## 4. Internal (QM9, already inspected) completion: baselines, ablations, utility

On the S1 TEST graphs (all four levels): baselines of §1 plus ablations
A 2B only; B per-edge conformal; C graph-max with σ̂ ≡ 1 (no structure scale); D graph-max calibrated on
**pseudo-graphs** (CAL edges randomly regrouped ignoring formula, same size distribution), tested on formula
graphs; E raw / atoms correction; F bond correction; G fixed P1 graphs; H adaptive P4 graphs; I P1 similarity
graphs; J P2 random graphs; K complete method (GM, bond, P1, σ̂). Seeds: numpy default_rng(20260928+500+t).

## 5. Computational utility (per graph; deployment = decide the order of every graph edge)

For bound d: unresolved edges U(d) = {e : |δ̂_e| ≤ d_e}; expensive evaluations N(d) = number of distinct molecules
incident to U(d) (each needs one reference calculation; certified edges need none).
N_all = molecules in the graph (uniform refinement). N_baseline = N(2B). N_graph = N(d_GM).
Gross saving = (N_baseline − N_graph)/N_baseline (pooled over graphs) and vs N_all.
Net saving: overhead (GFN2-xTB, fingerprints, graph building, σ̂) measured in wall-clock seconds and
converted to reference-evaluation units with a **measured lower bound** on one reference evaluation: the
wall-clock of the CCSD(T)/6-31G(d) step alone (one ingredient of G4(MP2)) in PySCF on this machine for one
QM9 molecule with 9 heavy atoms and one X1 molecule. Calibration cost is reported separately as the number of
reference evaluations in the QM9 calibration graphs (a one-time cost) and the break-even deployment volume.

## 6. Pre-registered external criteria (X1-A unless stated; GFN2-xTB; GM; α = 0.05)

| id | criterion | holds if |
|---|---|---|
| X-A validity | graph coverage | point ≥ 0.85 **and** CP 95 % upper ≥ 0.95 |
| X-E edge validity | edge coverage | point ≥ 0.90 |
| X-C safety | graphs with ≥ 1 wrong certified edge | point ≤ 0.10 |
| X-D tightness | median d/(2B) | ≤ 0.6 |
| X-G gain | graph-only certifications | ≥ 0.05 of edges and wrong among them ≤ 0.05 (0 wrong if < 20 new) |
| X-S adaptive | X1-4 protocol-matched graph coverage | point ≥ 0.85 |
| X-H reference | certification survival (X2 W1-F12 and R2) | ≤ 5 % of GM certificates reversed by the higher reference, and no reversal with |δ̂| > d + u* |
| X-U resolution | median d (X1-A) vs u* | median d > u* (otherwise reference uncertainty dominates: K4) |
| X-B leakage | assertions | all pass (reference permutation leaves decisions unchanged; only X1 G4(MP2) enters evaluation) |
| X-R reproducibility | rerun | byte-identical result JSON |
| X-P power | n graphs X1-A | power(0.95 vs 0.90) ≥ 0.8 — expected to FAIL (n ≈ 40): external claims then carry "UNDERPOWERED" |
| X-2 adversarial | X2 all-pairs edge coverage vs W1-F12 | ≥ 0.90 (descriptive; dependent pairs; one formula) |

## 7. Decision mapping (applied mechanically)

* Void if X-B or X-R or the consistency gate fails.
* **K1 (external coverage fails materially)** ⇔ not X-A or not X-E.
* **Final status:** A (abandon) if K1 and X-C fails; B (narrow conditional) if K1, or if X-P fails, or if
  X-H/X-U fail; C (robust, limited domain) if X-A, X-E, X-C, X-D, X-G, X-S, X-H, X-U, X-P hold;
  D (broad) never on one external data set at one level.
* **Final central question:** status C → YES; status B → PARTIALLY; status A → NO.
* The seven decision layers are assigned in the report from the evidence; the rule above only fixes the
  overall status.

## 8. Test discipline

The external evaluation script is run once for results and once for the reproducibility check; every final run
is logged in `results/run_log.txt`. Development uses only QM9 (the consistency gate) and X1/X2 **structure**
(parsing, bond perception, formula counts), never X1/X2 reference energies.
