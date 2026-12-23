# Calibrated Quantum Necessity — MTech midterm thesis (Stage 1)

Implements the refined research proposal
(`output-final_aristotle/REFINED_RESEARCH_PROPOSAL.md`) as an MTech midterm
thesis on branch `thesis/cqn-midterm`. Stage 1 = Aim 1 (Lean formal theory)
+ Aim 2 (SOTA-relative census). Aim 3 is gated off (no hardware resource).

## Contents

| Path | What |
|---|---|
| `INPUTS.md` | Step-0 author/institute fields (TBD placeholders — author to fill) |
| `PROTOCOL.md` | Frozen census protocol (commit-timestamped before computation; deviations §9) |
| `docs/G0_POSITIONING_DOSSIER.md` | Gate G0 literature dossier (PROVISIONAL) |
| `docs/BLOG.md` | **Start here:** plain-language blog + physical interpretation, then guided path into thesis/paper |
| `thesis/MIDTERM_REPORT.md` | Midterm report (main deliverable) |
| `thesis/SLIDES_OUTLINE.md` | Presentation outline + backup/viva preparation |
| `GATE_LOG.md` | Dated gate verdicts G0–S2 with evidence |
| `census/data/` | Frozen datasets (Track A primary n=20; SSE17/Track C secondary) + SHA-256 manifest |
| `census/scripts/` | `build_dataset.py` → `census.py` → `make_figures.py` (stdlib Python, seeded) |
| `census/results/`, `census/figures/` | Census JSON/CSV/tables; SVG figures |
| `journal/` | Q1 submission package (manuscript, bib, TIFFs, cover letter, checklists, expansion protocol, red team) |
| `../output-final_aristotle/RequestProject/AdvantageEligibility.lean` | Aim 1 formalization (band/sharpness/monotonicity/P7) |
| `../.github/workflows/cqn-lean.yml` | CI: elan install, Mathlib cache, target build + axiom audit, full-corpus build |

## Reproduce (no dependencies beyond Python 3 stdlib)

```bash
python3 census/scripts/build_dataset.py   # frozen CSVs + SHA256SUMS from pilot outputs
python3 census/scripts/census.py          # census_results.json + tables (asserts pilot floors)
python3 census/scripts/make_figures.py    # SVGs
cd census/data && sha256sum -c SHA256SUMS.txt
```

## Headline result

Primary census (LOO conformal floors cov0.95, NEVPT2 comparator):
**A*_lo = A* = A*_hi = 0/20**; φ upper 95% bound 0.168 (two-sided) /
0.139 (one-sided). Quantum floor 6.65 vs SOTA floors 2.16–2.75 kcal/mol —
by the Lean-proved floor-ordering theorem (P7), SOTA-relative advantage is
excluded in this population. See `thesis/MIDTERM_REPORT.md` §6.
