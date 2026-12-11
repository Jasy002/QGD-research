# EXTENSION_REPRODUCIBILITY

## 1. Order of work (git history)

| commit | content |
|---|---|
| `d3645bf` | **pre-registration**: `EXTENSION_PROTOCOL.md` §§0–6, `config/ext_config.json`, the literature script and `RequestProject/ExtensionTheory.lean`. Committed **before** `scripts/ext_main.py` existed. |
| `ba92d1d` | experiment + table scripts; first ("dev") run; deviations D0–D3 appended as protocol §7 |
| `26e5645` | wording fix in D1 (no code or number change) |
| `d67ac1c` | the two reproducibility runs, hash log, Lean axiom audit |

## 2. Configuration and environment

* **Versioned configuration:** `config/ext_config.json` (version `EXT-1.0`).
* **Seed:** `20260928` (inherited from Stage 1; all splits are hash-based and deterministic).
* **Software** (recorded in `results/ext_results.json → software`): Python 3.11.14, numpy 2.4.6, pandas 3.0.6,
  RDKit 2026.03.6, scipy 1.17.1, matplotlib (figures only). These versions differ from the ones used in the frozen
  stages. The consistency gates confirm that the frozen numbers are nevertheless reproduced exactly
  (Stage-1 gate, X3 14/16 with `q_GM` = 7.7015, X2 per-edge match, X2 all-pairs 180/2).
* **Lean:** v4.28.0, Mathlib v4.28.0.
* `PYTHONDONTWRITEBYTECODE=1` is used, so no byte-code file in the frozen directories is rewritten.

## 3. Commands

```
cd analysis/EXTENSION
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/ext_main.py --tag run1      # ~16 s; writes results/*
python3 scripts/make_ext_tables.py          # EXTENSION_TABLES.md + figures/*.png
python3 scripts/ext_literature.py           # network; results change with the indexes
cd ../.. && lake build RequestProject.ExtensionTheory
lake env lean analysis/EXTENSION/results/ExtAxiomAudit.lean
```

## 4. Two independent runs

* **run1:** working tree. **run2:** fresh `git clone` of commit `26e5645` into a temporary directory, with
  `results/` emptied before running.
* SHA-256 (`results/rerun_hashes.txt`), identical in both runs:

| file | SHA-256 |
|---|---|
| ext_results.json | `ab367dae024b932f7dc839f49d6e3fbf1b46dced701ee102c904bbd2f59573bf` |
| ext_edges.csv | `dea22a08d12a4af2b73a24505347b65d077838e09ef19b0db84c817b7840a591` |
| ext_method_metrics.csv | `e3fd09258cadfaf0d8b64781a3f8a4fc6ae80005ed5112fe27595b202ad56812` |
| ext_group_metrics.csv | `72f347e490abc69a37c68943b23449175519b0a75e1f7a359a046241a2e0b2bb` |
| ext_slices.csv | `6143d66b245e09246a5d192e248103c75a08d5b37c5b54092d04fd2a5789aede` |

**No discrepancy.** Only the timing files (`results/ext_timing_run1.json`, `ext_timing_run2.json`: 16.3 s and
16.2 s) differ, and they are excluded from hashing by design.

## 5. Frozen-state integrity

`git status` after both runs showed no modified file outside `analysis/EXTENSION/` and `RequestProject/ExtensionTheory.lean`.
A byte-code file in `analysis/E1/scripts/__pycache__/` rewritten by the first dev run was restored with
`git checkout`; later runs avoid this (deviation D0c). The frozen E0/E1/S1/S2/FINAL results, data, scripts and Lean
files are unchanged.

## 6. Non-reproducible parts

The literature script queries live indexes. Its outputs (`literature/*`) record what was returned on 2026-09-28 and
may differ on another date.
