# Supplementary Information index (CQN journal draft)

| Item | Location in repo | Description |
|---|---|---|
| S1 | `../PROTOCOL.md` | Frozen pilot-census protocol + deviations log |
| S2 | `../census/data/census_trackA.csv` | Track-A decisions (truth, quantum, classical gaps/errors) |
| S3 | `../census/data/census_sse17_secondary.csv`, `census_trackC_secondary.csv` | Secondary published decisions (no φ) |
| S4 | `../census/results/census_results.json`, `per_decision_primary.csv`, `tables.md` | Full census record (primary + sensitivities + Mondrian + SSE17) |
| S5 | `../census/scripts/` | `build_dataset.py`, `census.py`, `make_figures.py` (stdlib, seeded) |
| S6 | `../../output-final_aristotle/RequestProject/AdvantageEligibility.lean` | Lean formalization (CI-verified) |
| S7 | `../../output-final_aristotle/THEOREM_MAP.md` (CQN section) | Theorem-to-declaration map incl. reused P1/P4/P5/P6 |
| S8 | `../docs/LITERATURE_REVIEW.md` + `../docs/review/` | Rigorous review: search logs, verified seeds (37/38), reading log (33 FULL) |
| S9 | `../docs/G0_POSITIONING_DOSSIER.md`, `../GATE_LOG.md` | Gate G0 dossier; dated gate verdicts |
| S10 | `figures_tiff/` | Fig. 1–2 at 300 dpi TIFF (builders: `make_tiff_figures.py`) |

Reproduction: `python3 census/scripts/build_dataset.py && python3 census/scripts/census.py`
(asserts pilot floor cross-checks; deterministic under seed 20261221).
Lean: GitHub Actions workflow `.github/workflows/cqn-lean.yml`.
