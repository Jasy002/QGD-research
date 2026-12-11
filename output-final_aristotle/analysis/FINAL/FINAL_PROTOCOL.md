# FINAL stage — pre-registered protocol for the last external validation of the frozen Certification Graph

This file was written and committed **before** any final-stage outcome statistic was computed on the new external
data: no score, bound, coverage, certification or approximate-method error. The git commit of this file is the
pre-registration time stamp. Deviations are listed in `FINAL_RESULTS.md` §Deviations.

E0, E1, Stage 1 and Stage 2 are frozen. No earlier script, threshold, split, graph rule, correction, scale model,
multiplier, decision rule or result file is changed. The final stage reuses the **Stage-1 GFN2-xTB calibration as
fitted on QM9**, exactly as Stage 2 did. It executes the frozen Stage-1 code and the Stage-2 external-evaluation
functions.

## 0. Full disclosure: what was known before this protocol was written

### 0.1 Reproduction of the frozen stages (done before this protocol)
* `analysis/S2/scripts/s2_main.py` was re-run unchanged in a scratch copy of `analysis/`. The environment was
  the one recorded in `analysis/S2/results/s2_final.json → env`: Python 3.11.14, numpy 2.4.6, pandas 3.0.6,
  RDKit 2026.03.6, scipy 1.17.1, tblite 0.7.0, PySCF 2.14.0.
  * It reproduced `s2_final.json` **byte for byte** (sha256 `9c27a315…83de`). The run includes the Stage-1
    consistency gate, so Stage 1 is also reproduced.
  * Under the package versions quoted in `S2_REPORT.md` §V (numpy 2.4.1, pandas 3.0.3, RDKit 2026.03.1,
    tblite 0.5.0), the edge CSVs are identical. The JSON differs in four ablation-D `median_R` values and some
    descriptive quantiles. The version line in `S2_REPORT.md` is therefore a documentation error; the JSON `env`
    is authoritative. This is recorded and not corrected in the frozen report.
* The frozen Lean development builds (`lake build`, 8053 jobs, no errors).

### 0.2 Data search (the 180-graph requirement)
The requirement is ≥ 180 independent formula graphs of molecules outside the QM9 size range (≥ 10 heavy
atoms). It also requires C/H/N/O/F elements (the frozen correction and features are defined only for these),
G4(MP2)-or-better reference energies, and geometries so that GFN2-xTB can be recomputed.

Searches: DataCite ("G4MP2", "G4(MP2) energies", "GDB-13 G4MP2", "G4 enthalpies of formation database", "CCSD(T)
isomerization energies dataset", "isomer energies coupled cluster benchmark database", creator "Karton, Amir"
datasets), figshare API ("G4MP2", "G4(MP2) database", "W1-F12 isomers", "W1-F12 database", "isomerization energies
G4(MP2)", "CCSD(T)/CBS isomers database", "polycyclic aromatic hydrocarbons isomerization energies benchmark",
"helicenes relative energies", "strained hydrocarbons CCSD(T) benchmark"), OpenAlex abstracts of candidate
papers, and GitHub (COMP6). Zenodo's API returned HTTP 403 from this environment.

| candidate | reference | ≥ 10 heavy atoms? | isomer sets | status |
|---|---|---|---|---|
| **PAF64 database** (Karton et al., figshare 10.6084/m9.figshare.28147052, 2025) | G4(MP2) ΔE_iso | yes (C12–C22) | 9 PAH + 9 PAF formulas, 128 molecules | **included** |
| PDS(10-14) (Stage-2 X1) | G4(MP2) | yes | 40 | excluded: already evaluated in Stage 2 |
| C8H8 (Stage-2 X2) | W1-F12 | no (8) | 1 | excluded: already evaluated, QM9 size range |
| GDB9-W1-F12 (figshare 27908607) | W1-F12 | no (GDB-9) | – | excluded (B) |
| MSR-ACC/TAE25 (Zenodo 15387279) | W1-F12 | no (≤ 5 non-H atoms, per its description) | – | excluded (B) |
| DIE60 dienes (figshare 23008151) | Wn-F12 | no (5–7 heavy atoms, counted from its xyz files) | – | excluded (B) |
| HxCyOz isomers (figshare 22977878) | W2-F12 | no (3–5 heavy atoms, counted) | – | excluded (B) |
| [n]helicenes (figshare 23802882) | G4(MP2) | yes | reaction energies, not isomer sets | excluded (no formula graphs) |
| Alexandria library G4 thermochemistry (Zenodo 1004711) | G2/G3/G4/CBS-QB3 | mixed | unknown | **not accessible** (Zenodo 403); eligibility not assessed |
| G4MP2A 10–14 set (JPCA 2022, 10.1021/acs.jpca.2c01327) | G4MP2 | yes | unknown | SI not retrieved; described as the 10–14 heavy-atom set, likely overlapping X1; not used |
| GDB-10to13 / ANI-1ccx | CCSD(T)*/CBS on non-equilibrium conformations | yes | – | excluded: not equilibrium geometries (calibration uses equilibrium geometries); not retrieved |
| cyclic hydrocarbons/oxygenates (JPCA 2021, 10.1021/acs.jpca.1c01956) | CBS-QB3 | – | – | excluded (C: below G4(MP2)) |
| QM9-G4MP2, MultiXC-QM9, GDB-9-G4(MP2)/VQM24 | G4(MP2) | no | – | calibration population / QM9 range |

**Consequence, stated before any result:** no accessible public data set satisfies requirement A (≥ 180 graphs).
The largest eligible set gives at most 18 formula graphs (fewer after the independence exclusion of §1). The
power criterion is therefore **FAILED by construction**. The final experiment is run on the eligible set and
reported with its actual size, as the brief requires. It is **not** described as a powered validation.

### 0.3 What was seen of PAF64 before this protocol
* File list: `GEOMS_SI/PAH64_Geoms_SI/*.xyz`, `GEOMS_SI/PAF64_Geoms_SI/*.xyz`, the concatenated `*_Geoms_SI.txt`
  (header "B3LYP/6-31G(2df,p) optimized structures") and `G4MP2_Ref_PAF64_Database.pdf`.
  * Caution: the PAH directory's files are also named `CnF…`; the atoms are read from the files.
* The dataset description (figshare), which gives the isomer counts per formula and says the database contains
  "CCSD(T) isomerization energies … using the G4(MP2) composite ab initio method" (kJ/mol, relative to the most
  stable isomer of each formula, separately for X = H and X = F).
* The first ~15 printed rows of the reference PDF were seen while identifying its column layout (C12X8, C14X10,
  C16X10 and a few C17X12/C19X12/C20X12 values). No statistic was computed, and no approximate energy had been
  computed at that time.
* An overlap check by formula against X1 found that X1 contains acenaphthylene and biphenylene (C12H8) and
  anthracene and phenanthrene (C14H10). These are PAH isomers of the PAF64 C12X8/C14X10 sets.
* No GFN2-xTB energy, score or bound of any PAF64 molecule has been computed.

## 1. Final external population X3 = PAF64 (test only)

* Molecules: all 128 PAF64 geometries (64 PAH, 64 PAF), B3LYP/6-31G(2df,p). This is the same geometry level as
  QM9.
* Reference: ref_i = −ΔE_iso,i / 4.184 kcal/mol (G4(MP2), relative within formula; only within-formula
  differences are used). The quantity is taken to be the vibrationless isomerization energy of the source. That is
  an **assumption** (the source PDF calls it the CCSD(T) isomerization energy from G4(MP2)). ZPVE
  differences are not added.
* **Independence exclusion (primary):** a PAF64 molecule is removed if its RDKit canonical SMILES occurs in QM9
  (`analysis/E0/data/qm9_molecules.csv`), X1 or X2. A formula needs ≥ 2 remaining molecules to form a graph.
  Expected consequence: the PAH C12H8 and C14H10 sets vanish.
* Approximate level: GFN2-xTB, tblite 0.7.0 (the version in the frozen S2 run environment), neutral, closed
  shell, no solvent, single point on the published geometry. This is the same call (`s2_common.xtb_energy`) as
  for X1 and QM9.
  * **Software gate:** the prep script recomputes all 191 X1 GFN2-xTB energies and must reproduce
    `analysis/S2/data/x1_molecules.csv` to ≤ 1e-7 Eh. Otherwise the final stage is void.
* Bonds and descriptors: `s2_common.mol_from_xyz` and `s2_common.descriptors`, unchanged. A molecule whose bond
  perception fails, or whose perceived formula disagrees with the xyz atoms, is reported and excluded. Every such
  exclusion is listed; there is no silent removal.

## 2. Frozen method (identical to S2 §1)

Bond correction f fitted on QM9 TRAIN; σ̂_e = exp(θᵀφ_e) with the S1 θ; q_GM = the S1 GFN2-xTB graph-max
multiplier from the 143 QM9 CAL graphs; d_e = σ̂_e·q_GM; B = the S1 CAL value. δ̂_e = Ê′_i − Ê′_j (approximate
only); certified iff |δ̂_e| > d_e; the certified order is sign(δ̂_e). α = 0.05.

Baselines with the same calibration data, unchanged from S2:
* 2B (independent bound);
* PE (pairwise normalized conformal);
* CL (one edge per graph);
* BF (Bonferroni with the test graph's own edge count);
* GM (maximum-score simultaneous graph calibration, the proposed method).

## 3. Graphs (frozen S1 rule; S2 thresholds)

* **X3-A (primary):** the S2 X1-A rule, i.e. the S1 P1 rule with anchor tag "X3", minimum isomer set 2 and
  graphs with ≥ 1 edge.
* **X3-P:** the literal S1 thresholds (≥ 5 isomers, ≥ 2 edges).
* **X3-4 (adaptive):** P4 partners (smallest |δ̂|) with the protocol-matched S1 P4 calibration, as S2 X1-4. Also
  evaluated with the P1 calibration (mismatch, descriptive).
* **X3-ALL (graph density sensitivity, descriptive only):** all within-formula pairs. The graph rule differs
  from calibration, so no coverage claim is made.
* **Pooled secondary:** X1-A ∪ X3-A, descriptive, because X1 was already evaluated.

## 4. Metrics (all from machine-readable output)

For each method on X3-A, and for GM on X3-P, X3-4 and X3-ALL:
* graph and edge coverage;
* the number of graphs and edges;
* the number of certified edges, newly certified edges relative to 2B, and false certificates;
* the false-certification rate (wrong / certified) and the share of graphs with a wrong certificate;
* the median and mean d/(2B);
* expensive evaluations (distinct molecules incident to unresolved edges), gross savings vs 2B and vs uniform
  refinement, and net savings (§6).

Intervals:
* Clopper–Pearson 95 % for graph coverage, graph false-certification share and edge FCR;
* for edge coverage and median d/(2B), a graph-cluster percentile bootstrap: 2000 resamples of graphs,
  `numpy.random.default_rng(20260928 + 900)`.

## 5. Power (prespecified; the S2 test, unchanged)

* H0: graph coverage ≥ 0.95. H1: coverage = 0.90. α = 0.05.
* Test: exact one-sided binomial test on the number of covered X3-A graphs. Reject if the count is ≤ c, where c
  is the largest value with P(X ≤ c | 0.95) ≤ 0.05.
* Report: n, c, the power at 0.90, 0.93 and 0.85, and the minimum detectable coverage. The minimum detectable
  coverage is the largest p on a 0.001 grid below 0.95 with power ≥ 0.8. The minimum detectable deviation is
  0.95 minus it.
* The test is also applied to the observed count (p-value) and reported with the CP interval.

## 6. Computational utility

Per graph, the expensive evaluations are N(d) = distinct molecules incident to unresolved edges. N_all is the
number of molecules in the graph (uniform refinement).

**Gross saving** = (N(2B) − N(GM))/N(2B) and (N_all − N(GM))/N_all, pooled over graphs.

**Net saving** subtracts the X3 overhead, converted into reference-evaluation units:
* the overhead is measured wall-clock time for GFN2-xTB, descriptors, fingerprints, graph building, features and
  certification;
* the unit is the **S2 measured lower bound** of one reference evaluation: the PySCF CCSD(T)/6-31G(d) step for
  one X1 molecule, from `analysis/S2/results/s2_refcost.json`. X3 molecules are larger, so this under-states
  the reference cost and is conservative for net savings.

Calibration cost (one-time): the QM9 CAL-graph molecules plus the QM9 TRAIN molecules used for the correction and
scale fits, counted in reference evaluations. It is reported with and without the assumption that the public QM9
G4(MP2) data are free.

Sensitivity: the net saving is recomputed over a grid:
* calibration cost counted as 0 or at 100 %, amortized over 1, 10, 100 and 1000 deployments of X3's size;
* reference cost multiplier ×1, ×10 and ×100 of the lower bound;
* graph density (X3-A vs X3-ALL);
* certification rate: an analytic curve of net saving vs certified fraction.

**Computational utility is claimed only if the net saving vs 2B is > 0** under the stated assumptions.

## 7. Chemistry strata (structure-only, deterministic; an edge belongs to a stratum if either molecule does)

* strained: contains a 3- or 4-membered ring, **or** is non-planar. Non-planar means the maximum distance of a
  heavy atom from the heavy-atom least-squares plane is > 0.5 Å (from the given geometry).
* polycyclic: ≥ 3 SSSR rings.
* unusual π: contains a ring of size ≠ 6 whose atoms are all sp2 carbons (non-benzenoid conjugated ring).
* conjugated: ≥ 50 % of heavy atoms are sp2 or sp.
* hydrocarbon: element class CH (PAH half).
* aromatic: ≥ 1 aromatic ring.
* perfluorinated: element class F (PAF half).

**Failure clusters.** Every uncovered edge (s > d) and every wrong certificate is listed with its molecules,
formula, strata, s (the approximate-method differential error after correction), d, whether the bound failed
(s > d), and whether the approximate energy produced the wrong order (sign δ̂ ≠ sign δ). Whether the reference is
responsible cannot be assessed, because X3 has no higher-level reference; this is reported as NOT ASSESSABLE.

## 8. Distribution shift (X3 vs QM9 CAL)

The comparison covers:
* heavy-atom distribution;
* mean element counts and element fractions;
* nearest-neighbour Morgan Tanimoto to the QM9 CAL molecules;
* the family composition and its total-variation distance;
* standardized mean differences of the edge features and edges per graph;
* σ̂, |δ̂| and s (descriptive).

Classification rule (fixed now):
* **A (in-domain):** the heavy-atom range lies inside the QM9 range and the median nearest-neighbour Tanimoto
  is ≥ 0.7.
* **C (strong shift):** the heavy-atom ranges are disjoint **and** (the median NN Tanimoto is < 0.5 **or** the
  family TV is > 0.5).
* **B (moderate shift):** otherwise.

## 9. Reference validity

X3 has no higher-level reference, so no new G4(MP2) vs higher-level comparison can be made. The S2 W1-F12 vs
G4(MP2) audit (15 C8H8 pairs) is quoted from the frozen `s2_final.json`, not recomputed. The published G4(MP2)
RMSD vs W1-F12 for the 45 C8H8 isomers is also quoted. Reference uncertainty is **not** added to d. The robust
count |δ̂| > d + u* (u* = the frozen 1.686 kcal/mol) is reported descriptively only.

## 10. Adaptive and deployment safety checks (automated assertions)

* δ̂ is recomputed directly from GFN2-xTB energies and structure;
* certification decisions are invariant to a random permutation of X3 reference values within the test set;
* calibration rows are QM9 CAL only;
* no X3 formula occurs in QM9, and no X3 molecule (canonical SMILES) occurs in QM9, X1 or X2 after exclusion;
* q_GM and B equal the frozen S1 values;
* the P4 selection reads only corrected approximate energies.

## 11. Pre-registered final decision (the S2 rule, unchanged)

The final status is `s2Status` of `RequestProject/S2Rule.lean` (≡ S2_PROTOCOL §7), applied to a `S2Input` whose
external fields come from **X3-A**:
* gcov and gcovHi, ecov, gwrong, medianR, fracNew, nNew, nWrongNew;
* adaptCov (X3-4 matched);
* medianD;
* power090;
* leakageOk, rerunIdentical and gateOk from the final runs.

X3 has no higher-level reference, so the higher-reference fields (nCertHigher, nRevHigher, nRobustRev), uStar and
x2EdgeCov are **inherited unchanged from the frozen Stage-2 record**. The S2 X-H failure therefore stands.

Consequences fixed now:
* status C is unreachable (X-P fails by construction, and X-H is inherited as failed);
* status D is unreachable (the S2 rule never gives D);
* the result is **A** if external coverage fails materially (K1) **and** graph safety fails (X-C), otherwise
  **B**.
* The Lean files `RequestProject/FinalData.lean` (generated) and `RequestProject/FinalDecision.lean` evaluate this
  rule on the recorded numbers.

**Max-score vs Bonferroni (fixed now).** On X3-A, a "meaningful empirical advantage of GM over BF" is declared
only if all of the following hold:
* GM certifies strictly more edges than BF;
* GM has no more wrong certificates than BF;
* GM's median d is smaller than BF's;
* GM's graph coverage is no lower than BF's.

Otherwise the report states that no advantage is established. The S2 QM9 and X1 comparisons are quoted from the
frozen record.

## 12. Test discipline

The external evaluation script is run once for results and once more from a clean state for the reproducibility
check. Both runs are logged in `results/run_log.txt`, and byte-identical JSON is required. Development runs use
only structure-level X3 information (bond perception, formula counts, overlap checks, the xTB software gate)
and never X3 scores or reference-based quantities. All tables are generated by `scripts/make_final_tables.py`
from `results/`.
