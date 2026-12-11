# QGD-Δ reproducibility package

Reproduces or verifies the reported numerical results of the manuscript from the provided scripts and stored result
artifacts, and generates its tables and figures, for the manuscript
**"Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation"**
(working title; see `../QGD_Delta_Manuscript/03_FINAL_ABSTRACT.md` for the open question about the submitted title wording).
Section, table and figure numbers below refer to the final manuscript `../QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`.

The package does **not** contain a second implementation of the science. It drives the original, validated research
code that lives in the enclosing repository (`../analysis/`), re-derives the reported statistics from the original
outputs (or regenerates them), and checks the re-derived values against the frozen record. Four reported values are
read from stored result files without package regeneration or an independent re-check (see §6). The thin wrappers in `src/` re-export
the original functions so that the call path is explicit. Each script writes a JSON file with an explicit list of checks
(`observed`, `expected`, `match`).

## 1. Environment

```bash
# Python 3.11.14 (the version used for the original runs)
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # exact pins; full freeze of the audit environment in requirements-lock.txt
# or: conda env create -f environment.yml && conda activate qgd-delta-repro
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1   # needed for the parallel re-runs
```

Scientific stack: numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1 (as recorded by the original runs), rdkit
2026.3.6 (not recorded originally; regenerates the cached features identically in a 200-molecule check).
Tooling only (not used by the original analyses): matplotlib 3.11.2, PyYAML 6.0.3, tabulate 0.10.0, pytest 9.1.1,
python-docx 1.2.0. Reference verification additionally needs `pdfminer.six` and network access.

## 2. Data

The package reads the files listed in `data/data_manifest.csv` (paths relative to the repository root). Check them
with `python scripts/make_data_manifest.py --verify` (SHA-256, `data/checksums.txt`). How to regenerate the raw QM9
table from the public sources is described in `data/README.md`.

## 3. Execution order (run from this directory)

| Step | Command | Time (1 CPU core) | Output | Manuscript items |
|---|---|---|---|---|
| 0 | `python scripts/make_data_manifest.py --verify` | ~1 min | console | data integrity |
| 1 | `python scripts/reproduce_main_result.py` | ~2 min | `results/main_results/main_results.json`, `test_edge_certificates.csv`, `results/statistics/main_tests.json` | Tables 2, 3, 6a; Fig. 3; §4.1, §4.2, §4.3, §7.1 |
| 2 | `python scripts/reproduce_controls.py` | seconds | `results/controls/controls.json` | Tables 3, 6b; §4.2, §4.3, §4.4, §5 (Stage-1 redraws), §7.2 |
| 3 | `python scripts/reproduce_stage2.py` | seconds | `results/stage2/stage2_summary.json` | Table 4; Fig. 4; §5 |
| 4 | `python scripts/reproduce_finite_shot.py` | seconds | `results/finite_shot/finite_shot_setupA.json`, `finite_shot_setupB.json` | Table 5 (setups A and B); §3.15, §6 (Figure 5 of the final manuscript: step 13) |
| 5 | `python scripts/exact_signflip_check.py` | seconds | `results/statistics/exact_signflip.json` | p-value provenance (§3.14, §4.1) |
| 6 | `python scripts/trace_xtb_level_check.py` | ~1 min | `results/provenance/xtb_level_check.json` | §3.4 (0.0016 kcal/mol check) |
| 7 | `python scripts/generate_tables.py` | seconds | `tables/table1…table7` (.md, .csv) | Tables 1–7 |
| 8 | `python scripts/generate_figures.py` | seconds | `figures/fig1…fig4`, `fig5_finite_shot` (.png, .pdf) | Figures 1–4; `fig5_finite_shot` (two panels, setups A and B) is **not** used in the final manuscript, whose Figure 5 comes from step 13 |
| 9 | `python -m pytest -p no:cacheprovider tests` | ~20 s | console (`results/provenance/pytest.log`) | 42 tests |
| (opt.) | `python scripts/verify_references.py` | ~5 min, network | `results/references/` | reference check |
| 10 | `python scripts/build_final_documents.py` | seconds | `../QGD_Delta_Final/01…11` (+ `.docx`) | manuscript assembly (tables injected, references numbered from the verification file) |
| 11 | `python scripts/consistency_audit.py` | seconds | `results/provenance/consistency_audit.json` | final claim/number/wording audit (65 checks) |
| 12 | `python scripts/extract_stage2_supplementary.py` | seconds | `results/stage2/stage2_supplementary.json` | setup C, low-data, strata, instability (§5 and Table 4b; §6 and Table 5c; §7.3 and Tables 6c, 6d) |
| 13 | `python scripts/generate_manuscript_supplement.py` | seconds | `tables/table4b…6d` (.md, .csv), `figures/fig5_finite_shot_three_setups` | Tables 4b, 5c, 6c, 6d; Figure 5 (`fig5_finite_shot_three_setups`, setups A, B and C) |
| 14 | `python scripts/build_evidence_registry.py` | seconds | `results/provenance/evidence_registry.{json,md}` | CLAIM / VALUE / SOURCE / STATUS for every reported number; exits 1 on any discrepancy |
| 15 | `python scripts/build_manuscript_package.py` | seconds | `../QGD_Delta_Manuscript/01…07` (+ `.docx`) | **final manuscript package**; refuses to run on registry discrepancies |
| 16 | `python scripts/manuscript_consistency_audit.py` | seconds | `results/provenance/manuscript_consistency_audit.{json,md}` | final manuscript audit (numbers, tables, figures, setups, p-values, terminology, claim-discipline scan) |

Steps 2–11 read the outputs of step 1; run step 1 first. Step 10 needs steps 7–8; step 11 needs step 10.

### Deeper re-execution (regenerates results instead of re-deriving them)

| Command | Time | What it regenerates |
|---|---|---|
| `python scripts/reproduce_main_result.py --refit` | ~4 min | re-tunes and refits the QGD-Δ and mean-field Δ-models (frozen grid, folds and seeds) and re-certifies (recorded: max prediction difference 1.6e-10 / 2.1e-9 kcal/mol; identical certificate counts) |
| `python scripts/reproduce_main_result.py --regen-features 200` | ~1 min | recomputes QGD and mean-field features from SMILES for 200 random molecules and compares them with the cache |
| `python scripts/reproduce_stage2.py --rerun-draw 0` | ~4 min/draw | re-runs Stage-2 training draw j for the QGD-Δ representation, both selection arms |
| `python scripts/reproduce_finite_shot.py --rerun-a 0 --rerun-b 0` | ~2 min | regenerates seeded finite-shot realisations of setups A and B |
| `bash ../analysis/STAGE1_AUDIT/scripts/run_pipeline_clean_clone.sh` | ~2 h | the complete original pipeline from the raw QM9 table (features, all models, evaluation) in a clean clone |

Logs of the deeper re-executions performed during the close-out audit are in `results/provenance/`.

## 4. Main result in one command

```bash
python scripts/reproduce_main_result.py && python -c "import json;d=json.load(open('results/main_results/main_results.json'));print(d['all_checks_pass'], {m:(d['models'][m]['GFN2-xTB']['n_cert'], d['models'][m]['GFN2-xTB']['n_wrong']) for m in ['B0','Q1','B5MF','B5WL','B4','B3']})"
```
Expected: `True {'B0': (287, 2), 'Q1': (352, 0), 'B5MF': (358, 0), 'B5WL': (523, 0), 'B4': (505, 1), 'B3': (615, 0)}`.

## 5. Layout

```
config/      main_config.yaml (paths, frozen settings), seeds.yaml (every seed), experiment_registry.yaml
data/        README.md (sources, licences, regeneration), checksums.txt, data_manifest.csv
src/         thin wrappers over the original code: data_loading, preprocessing, qgd_features, mean_field,
             classical_baselines, certification, statistics, finite_shot, utilities
scripts/     reproduction, statistics, provenance, table, figure, manifest and reference-check scripts
results/     JSON outputs with embedded checks; provenance logs; reference verification
tables/      Tables 1–7 (.md and .csv), generated
figures/     Figures 1–5 (.png and .pdf), generated (Figure 5 = fig5_finite_shot_three_setups, step 13)
tests/       pytest suite (split/leakage, certification, statistics, reproducibility)
docs/        experiment, statistics and finite-shot registries, claim–evidence map, code audit, limitations,
             reviewer-attack record, reproducibility report (copied to ../QGD_Delta_Final/04–11)
```

## 6. Known reproducibility limits (see docs/REPRODUCIBILITY_REPORT.md)

* Four reported values are read from stored result files and are not regenerated or independently re-checked by a
  package script: the descriptive exact binomial p = 0.5 (§3.14; `analysis/STAGE1_AUDIT/results/a3_statistics.json`),
  the WL means over 200 CAL/TEST re-splits (§4.3; `analysis/STAGE1_AUDIT/results/a3b_resplit.json`), and the external-set
  results X1 and X2 (§7.2; `analysis/QML/results/qml_external.json`, written by `analysis/QML/scripts/qml_external.py`).
  `scripts/generate_tables.py` only reads `qml_external.json`. Their provenance is documented in
  `../QGD_Delta_Traceability/DATA_PROVENANCE.md`.
* The historical single finite-shot value **246** (submitted abstract) used a sampler seed derived from Python's salted
  `hash()`; it cannot be regenerated. The seeded re-run of the same protocol (setup A, 10 runs) is reported instead.
* The historical abstract p-value **0.0005** is the resolution floor of a 10⁴-permutation Monte-Carlo test; the exact
  enumeration gives a raw p = 2.2 × 10⁻⁶ and a Holm-adjusted p = 4.39 × 10⁻⁶ (`scripts/exact_signflip_check.py`).
* The protocols were written before the runs according to their own text, but the repository history is a single
  squashed commit, so the timestamps cannot be independently verified.
* The original scripts write into `../analysis/` when run in the deeper modes; the default modes write only into this
  package.
* No licence has been chosen yet (`LICENSE`); third-party data licences apply (`data/README.md`).
