# FINAL_REPRODUCIBILITY — two clean runs, environment, code audit

## 1. Runs
| run | state | command | result JSON sha256 |
|---|---|---|---|
| 1 | working tree at commit `24d5706` (after prep) | `cd analysis/FINAL && python3 scripts/final_main.py` | `a6416b7759ea53c0ccdef30e21f907b09dc1785311244ab7525cc80256e344b2` |
| 2 | fresh `git clone` into an empty directory; S2 raw files absent; PAF64 re-downloaded and `final_prep.py` re-run; then `final_main.py` on the committed `data/x3_molecules.csv` | same | `a6416b7759ea53c0ccdef30e21f907b09dc1785311244ab7525cc80256e344b2` |

Both runs are logged in `results/run_log.txt`.

**Compared outputs:**
* `results/final.json`: **byte-identical**.
* `final_x3_edges.csv`, `final_x3all_edges.csv`, `final_x34_edges.csv`, `final_failures.csv`,
  `final_x3_graphs.csv`, `final_method_metrics.csv`: **byte-identical**.
* Clean re-run of `final_prep.py`: every non-timing column of `data/x3_molecules.csv` is identical (GFN2-xTB
  energies, descriptors, SMILES, strata, references, independence flags), and `data/x3_prep_audit.json` is
  identical.
* **Differences, all explained:**
  * the wall-clock timing columns (`t_xtb_s`, `t_desc_s`) and `results/final_timing*.json`;
  * the derived net-utility values in `final_utility_sensitivity*.csv`, which differ in the 5th significant
    digit (e.g. overhead 0.019899 vs 0.019901 reference units).
  These come from measured seconds and are kept outside the hashed JSON by design.
* **Figures:** none are produced; all results are tables.
* **Random seeds:**
  * SEED = 20260928 (frozen);
  * graph anchors via `hseed(f"{SEED}|S1G|{formula}|X3")`;
  * reference-permutation check `default_rng(SEED+11)`;
  * CL draw `default_rng(SEED+7)`;
  * final bootstrap `default_rng(SEED+900)`.

## 2. Frozen-stage reproduction (before the protocol)
* `analysis/S2/scripts/s2_main.py` (which contains the Stage-1 consistency gate) was re-run in a scratch copy
  with the environment recorded in `s2_final.json → env`. It reproduced sha256 `9c27a315…83de` byte for byte.
* With the package versions printed in `S2_REPORT.md` §V, the JSON differs in the ablation-D `median_R` and some
  descriptive quantiles. The edge CSVs are identical. This is recorded as a documentation error in the frozen
  report (not edited).
* Stage-1 reproduction is covered by the gate inside both S2 and FINAL runs: q_GM, B, GM and BF coverage and
  certification counts are equal at all four levels (`consistency_gate_pass = true`).

## 3. Environment
| item | value |
|---|---|
| Python | 3.11.14 |
| numpy / pandas / scipy | 2.4.6 / 3.0.6 / 1.17.1 |
| RDKit | 2026.03.6 |
| tblite (GFN2-xTB) | 0.7.0 |
| PySCF (only for the frozen S2 reproduction and reference-cost file) | 2.14.0 |
| OS | Linux 4.19 (gVisor sandbox), Debian GNU/Linux 13, x86_64, glibc 2.41 |
| hardware | 8 vCPU (model not exposed), 64 GB RAM |
| Lean / Mathlib | Lean 4.28.0, Mathlib v4.28.0 (`lean-toolchain`, `lake-manifest.json`) |
| configuration | FINAL_PROTOCOL.md; constants in `scripts/final_main.py` (α = 0.05 and seeds from the frozen S1 code) |
| data hashes | `results/final.json → data_sha256`; `data/raw_sha256.json` |

## 4. Rebuilding from scratch
```
pip install numpy==2.4.6 pandas==3.0.6 rdkit==2026.3.6 scipy==1.17.1 tblite==0.7.0 pypdf xlrd
cd analysis/FINAL
python3 scripts/final_prep.py         # downloads PAF64 (+ X1 xls for the software gate), GFN2-xTB, descriptors
python3 scripts/final_main.py         # results/final.json etc.
python3 scripts/make_final_tables.py  # FINAL_TABLES.md
python3 scripts/export_lean_final.py  # RequestProject/FinalData.lean
python3 scripts/check_fact_sheet.py   # every number of FINAL_ABSTRACT_FACT_SHEET.md against results/
cd ../.. && lake build
```
Network access to figshare is needed for the PAF64 and X1 source files. QM9 inputs are in the repository.

## 5. Code audit (brief §17) — `final_prep.py`, `final_main.py`, `make_final_tables.py`, `export_lean_final.py`
| risk | finding |
|---|---|
| data leakage | calibration rows are QM9 CAL only (assert); the X3 formulas and molecules do not occur in QM9/X1/X2 (assert); CAL and test graphs are disjoint (assert) |
| hard-coded results | none. Constants are unit conversions (627.5095, 4.184), frozen thresholds from the protocols and the source's file hashes. S2 values are read from `s2_final.json`, not typed. |
| post-hoc thresholds | none. Every threshold (0.85/0.95/0.90/0.10/0.6/0.05/0.8, the strata definitions, the shift classes and the GM-vs-BF rule) is in FINAL_PROTOCOL.md, committed before the first run |
| accidental test-set calibration | none. q_GM and B are asserted equal to the frozen S1 values, and the corrected QM9 errors are asserted equal to the frozen ones; `evaluate` is called with the QM9 CAL/TRAIN masks (θ is refitted on QM9 TRAIN edges only, as in S2) |
| hidden filtering | only the pre-registered overlap exclusion (4 molecules, listed); 0 parse or bond-perception failures |
| silent missing-value removal | none; 0 missing energies or references (FINAL_TABLES §F1) |
| confidence intervals | CP from the frozen `e1_common.clopper_pearson`; bootstrap resamples graphs, not edges |
| denominators | graph coverage / graphs; edge coverage / edges; FCR / certified edges; savings / N(2B) or N_all; power / X3-A graphs |
| duplicate counting | edges de-duplicated by the frozen builder; expensive evaluations count distinct molecules per graph, and each molecule belongs to one formula graph |
| graph-selection leakage | P4 graphs rebuilt from directly computed approximate energies are identical (`p4_selection_uses_approx_only`) |
| reference-energy leakage | certification unchanged under reference permutation (X3-A, X3-4); δ̂ recomputed from xTB and structure only |
| inconsistent units | all energies in kcal/mol; references relative within formula (only differences used); xTB Eh × 627.5095 |
| audit note | `edge_table` for X1-A reuses the method keys of X3-A (the bounds themselves are recomputed per set); verified by the equality of X1-A GM counts with the frozen S2 values (4 certified, 0 wrong) |

Tables are generated from `results/` by `make_final_tables.py`. Narrative documents quote these tables, and
`check_fact_sheet.py` asserts every number of the fact sheet against the result files.
