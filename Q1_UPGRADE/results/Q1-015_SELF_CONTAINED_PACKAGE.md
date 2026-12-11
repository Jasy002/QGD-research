# Q1-015 - Self-contained reproduction package

**Date:** 2026-12-11
**Status:** PARTIAL - byte-preservation fixed and verified in a fresh clone; three data files over
GitHub's 100 MiB limit still block a full clean-checkout run.
**Target package:** `output-final_aristotle/QGD_Delta_Reproducibility/` (the in-repo package with data,
tests, scripts and docs).

## What was tested

A fresh `git clone` of Jasy002/QGD-research, then:
`python scripts/make_data_manifest.py --verify` (SHA-256 of every manifest file) and
`python scripts/reproduce_main_result.py` (step 1 of the package README).

## Findings and fixes

| Finding | Evidence | Action |
|---|---|---|
| Line-ending conversion corrupted the data manifest on a fresh Windows clone | Clone with default `core.autocrlf=true`: 11 MISMATCH (all JSON), 3 OK. The original tree hashes match the manifest exactly. | Added `.gitattributes` with `* -text` (commit 6bc518e). Re-clone with autocrlf=true now gives **23 OK, 0 MISMATCH**. |
| QML prediction caches were gitignored upstream (`analysis/QML/.gitignore: data/*.npz`) but are needed by the package | 12 manifest entries MISSING in the first clone; `src/data_loading.py` loads `preds_{name}.npz` | Force-added 27 `preds_*.npz` + `features_noise.npz` (~52 MB total) in commit 6bc518e. |
| Three files exceed GitHub's 100 MiB per-file limit | `analysis/QML/data/features_ideal.npz` (~106 MB), `analysis/STAGE2/cache/features_s2.npz` (~161 MB), `analysis/STAGE2/cache/exactP_edge.npy` (~196 MB) | Not pushed. Documented below. |

## Clean-clone status after the fixes

- `make_data_manifest.py --verify`: **23 OK, 0 MISMATCH, 3 MISSING** (the three files above).
- `reproduce_main_result.py` stops at `features_ideal.npz` (`FileNotFoundError`), so step 1 cannot complete
  from a fresh clone yet. Everything before that point (frozen B0 setup, fingerprints, 19,991 graphs) runs.

## Options to close the remaining gap

1. **Git LFS** for the three files (~458 MB total): needs the account's LFS storage/bandwidth quota confirmed
   (GitHub free tier is 1 GB storage / 1 GB bandwidth per month). `git-lfs 3.7.1` is installed on this machine.
2. **GitHub Release assets** (up to 2 GB each): upload the three files to a release and document download paths
   in the package README.
3. **Regenerate** `features_ideal.npz` from the pipeline (`--regen-features` mode exists) - slower and the
   bit-identity would need to be checked.

## Environment caveat

The package pins Python 3.11.14 with numpy 2.4.6 / scipy 1.17.1 / pandas 3.0.6 / scikit-learn 1.9.1. This machine
has Python 3.15.2, so newer versions were used (numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, scikit-learn 1.10.0,
rdkit 2026.09.3). A version-exact environment was not reproduced here; the package's pinned environment remains the
documented target.

## Verdict

The package is materially closer to self-contained, and the byte-integrity problem is fixed at the repository
level. It is not yet runnable end-to-end from a fresh clone: one decision is needed - LFS, release assets, or
regeneration for the three large files.

## Update 2026-12-12 - clean-checkout reproduction run

A fresh clone at HEAD (`f44de8b`) was made, the locally available `analysis/QML/data/features_ideal.npz` was
copied in (it cannot be pushed: > 100 MiB), and the package's own commands were run:

| Command | Result |
|---|---|
| `make_data_manifest.py --verify` | **24 OK, 2 MISSING** (only the Stage-2 caches `features_s2.npz`, `exactP_edge.npy`) |
| `reproduce_main_result.py` | **193 / 193 checks ALL PASS**; B0 (287, 2), Q1 (352, 0), B5MF (358, 0), B5WL (523, 0), B4 (505, 1), B3 (615, 0); Q1−B0 diff 65, CI [39, 92], exact p 2.1954587318174498e-06, Holm 4.3909174636348996e-06 |
| `pytest tests` | **40 passed, 2 failed** (see below) |

The headline numbers reproduce exactly from a clean checkout. Environment caveat: Python 3.15 with newer
package versions than the pins (see above).

### The two pytest failures

1. `test_data_checksums` - expected in this clone: it fails only because the two Stage-2 cache files are not
   in the repository (same > 100 MiB limit).
2. `test_main_results_all_checks_pass` - **a genuine package defect**: the test asserts
   `M["n_checks"] >= 200`, but the committed `main_results.json` has exactly **193** checks (all passing).
   The threshold and the artifact disagree, independent of the clone. Decision needed: either the test is
   stale or checks were lost from the pipeline - it must not be silently loosened.
