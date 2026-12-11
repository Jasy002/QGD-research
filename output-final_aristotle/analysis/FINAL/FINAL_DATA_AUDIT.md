# FINAL_DATA_AUDIT — external benchmark X3 (PAF64): identity, integrity, independence

All numbers come from `data/x3_molecules.csv`, `data/x3_prep_audit.json` and `FINAL_TABLES.md` §F1 (generated).
The prep script is `scripts/final_prep.py`.

## 1. Dataset identity
* **Name:** PAF64 database. CCSD(T)-quality isomerization energies of 64 perfluorinated polycyclic aromatic
  hydrocarbons (PAF) and the 64 corresponding PAHs, computed with G4(MP2).
* **Source:** figshare 10.6084/m9.figshare.28147052 (Karton group, published 2025-01-06). File `GEOMS_SI.tar.gz`,
  sha256 `508877b6…e1d0` (full hashes of every extracted file in `data/raw_sha256.json`).
* **Reference energies:** `GEOMS_SI/G4MP2_Ref_PAF64_Database.pdf`, "CCSD(T) isomerization energies (ΔE_iso) … obtained
  from G4(MP2) theory". Values are in kJ/mol, relative to the most stable isomer of each formula, with separate
  columns for X = H and X = F. 64 rows were parsed and none was left unused.
  * Converted as ref = −ΔE_iso/4.184 kcal/mol.
  * **Assumption (not verifiable from the files):** ΔE_iso is vibrationless. No ZPVE is added.
  * **Resolution:** 0.1 kJ/mol (0.024 kcal/mol).
* **Geometries:** B3LYP/6-31G(2df,p), as stated in the header of `PAH64_Geoms_SI.txt`. This is the QM9 geometry
  level.
  * The PAH directory's file names read `CnF…`, but the atoms were read from the files. Every file matched its
    expected C/H or C/F composition (0 parse problems).
* **Molecule identifiers:** `X3-{H|F}-C{n}X{m}_{k}` (column `xid`), with source file, canonical SMILES
  (`can`, `can_std`), formula (`chemformula`) and strata columns (`data/x3_molecules.csv`).

## 2. Approximate-energy software and settings
* GFN2-xTB via `tblite` 0.7.0: neutral, closed shell, no solvent, single point on the published geometry. The
  call is `s2_common.xtb_energy`, the frozen Stage-2 function.
* **Software gate:** all 191 X1 GFN2-xTB energies were recomputed and reproduced the frozen
  `S2/data/x1_molecules.csv` to 4.98·10⁻¹¹ Eh (tolerance 10⁻⁷). The frozen `s2_final.json` records tblite 0.7.0
  for the Stage-2 run; the version line in `S2_REPORT.md` §V (tblite 0.5.0) is a documentation error
  (FINAL_PROTOCOL §0.1).
* QM9 side: the frozen MultiXC-QM9 GFN2-xTB values. S2 showed they are the same level as tblite within formula.
* Bonds and descriptors: `s2_common.mol_from_xyz` / `descriptors`, unchanged. No bond-order template was needed.

## 3. Counts
| quantity | value |
|---|---|
| geometries | 128 (64 PAH + 64 PAF) |
| excluded for independence | 4 (all PAH: C12H8 ×2, C14H10 ×2; identical canonical SMILES in X1 = acenaphthylene, biphenylene, phenanthrene, anthracene) |
| molecules used | 124 (60 PAH, 64 PAF) |
| unique formulas = formula graphs (X3-A rule) | **16** (7 PAH, 9 PAF) |
| X3-P graphs (≥ 5 isomers, ≥ 2 edges) | 10 |
| edges X3-A / X3-P / X3-4 / X3-ALL | 72 / 64 / 68 / 722 |
| heavy atoms (C + F for PAF) | 16–35, median 23 (QM9: 1–9; X1: 10–14) |
| missing values | 0 approximate energies, 0 reference values; no silent removal |
| duplicate molecules within X3 | 0 |
| duplicate formulas | each formula is one graph by construction; PAH and PAF formulas are distinct |

Isomers per formula: C12F8 2, C14F10 2, C16F10 2, C16H10 2, C17X12 11 (both halves), C18X12 5, C19X12 12,
C20X12 21, C21X14 3, C22X12 6. The PAH C12H8 and C14H10 sets vanish after the exclusion.

## 4. Chemical families (structure-only strata of FINAL_PROTOCOL §7; molecule counts in FINAL_TABLES §F1)
* All 124 molecules are polycyclic aromatic and conjugated.
* **strained:** 49 molecules, all PAF. Non-planarity > 0.5 Å from F···F repulsion; no PAH passes the 0.5 Å
  threshold.
* **unusual π:** 50 molecules with non-benzenoid all-sp2 rings (5-membered rings in fluoranthene-,
  cyclopenta-fused and C20/C22 frameworks).
* **hydrocarbon:** 60 (PAH). **perfluorinated:** 64 (PAF).
* Not represented: nitrogen/oxygen chemistry, small strained rings (3/4-membered), non-aromatic molecules and
  drug-like scaffolds.

## 5. Independence and leakage
* **QM9:** no X3 formula occurs in QM9 (heavy-atom ranges are disjoint). No canonical SMILES overlap.
* **E0 / E1 / Stage 1 calibration:** all used QM9 only, so there is no overlap.
* **Stage 2:** X1 (PDS 10–14) shares 4 molecules, which are **excluded** (pre-registered). X2 (C8H8) shares none.
* **Calibration vs final test:** calibration rows are QM9 CAL only (assertion `cal_is_qm9_only`); the CAL and
  test graphs are disjoint.
* **Reference leakage:** certification decisions are identical after a random permutation of X3 reference values
  (`ref_perm_invariance_X3A`, `…_X34`). δ̂ is recomputed from GFN2-xTB and structure only
  (`dhat_uses_approx_only`). The P4 selection is identical when built from directly computed approximate energies
  (`p4_selection_uses_approx_only`). All pass (FINAL_TABLES §F14).
* **Manual inspection before the protocol:**
  * the file list;
  * the figshare description;
  * the first ~15 printed rows of the reference PDF (column layout);
  * a formula-level overlap check with X1.
  No approximate energy, score or bound of any X3 molecule existed before the protocol commit (`fd3027b`).
  Disclosed in FINAL_PROTOCOL §0.3.

## 6. Requirement check (brief §3)
| requirement | status |
|---|---|
| A. ≥ 180 independent formula graphs | **FAILED: 16 graphs.** No accessible public data set satisfies A (FINAL_PROTOCOL §0.2). |
| B. outside QM9 size range | met (16–35 heavy atoms) |
| C. G4(MP2) or better | met (G4(MP2)) |
| D. same approximate software/settings | met (software gate passed) |
| E. strained / polycyclic / unusual π | met for polycyclic and unusual π. "Strained" here means non-planar PAFs; there are no 3/4-membered rings. |
| F. not used for tuning | met (protocol committed before any X3 score; nothing fitted on X3) |
| G–J. frozen calibration, graph rule, threshold, evaluation | met (the gate reproduces S1; q_GM and B equal frozen values; the builder reproduces S1 graphs) |

**Verdict:** independence is established for the 124 retained molecules, so the final validation was run. It is
an external test at **n = 16 graphs**, not the powered 180-graph validation that was required.
