# CQN gate log (proposal §9) — dated evidence lines

| Gate | Date | Verdict | Evidence |
|---|---|---|---|
| G0 prior art | 2026-12-21 | **PROVISIONAL** | `docs/G0_POSITIONING_DOSSIER.md` (pilot audit 2026-10-01: 16 works full/partial text, 134+3 forward-citation titles; bottleneck search 2026-10-02; title clearance 2026-12-08). Outstanding: Scholar/Scopus/WoS/patents, 5 full-text reads — listed as remaining work. No precedent found in searched indexes. **2026-12-21 addendum:** rigorous review `docs/LITERATURE_REVIEW.md` (14 queries, 517 arXiv hits, 37/38 seeds verified, 30 full texts targeted-read) upgrades most TODO full-text reads; verdict remains PROVISIONAL only for Scholar/Scopus/WoS/patents + Poiani-2022 proceedings text. **Enhancement addendum 2026-12-21:** Poiani-2024 (arXiv:2406.03033), Kalyanakrishnan (Michigan PDF) and Gabillon (HAL) retrieved and targeted-read; tiers upgraded to FULL in LITERATURE_REVIEW.md. |
| G1 formal | 2026-12-21 | **PASS** | GitHub Actions run [50794354529](https://github.com/Jasy002/QGD-research/actions/runs/50794354529) (head `5fa8162`): `lake build RequestProject.AdvantageEligibility` success; axiom audit lists only `[propext, Classical.choice, Quot.sound]` for all six audited declarations; full-corpus `lake build` job also success. (Earlier run 50793456970's axiom step passed vacuously — `#print axioms` inside a `module` file errors and the pipe masked it; fixed in `5fa8162` with non-module check file + pipefail + output assertions, then re-verified above.) |
| G2 calibration | 2026-12-21 | **PARTIAL** | `census/scripts/census.py` → `census/results/census_results.json`: LOO cov0.95 quantum coverage 0.95 (CP95 [0.75,1.00]); nested-resplit mean coverage 0.933 (cov0.90 protocol); family transfer dia→hyd 0.64. Wording downgrade: floor is empirically calibrated per population, not distribution-free. H2 "CP lower ≥0.95" criterion unattainable at n=20 (logged in PROTOCOL.md §6). |
| S0 eligibility | 2026-12-21 | **FIRES (negative)** | Primary φ_lo = φ_hi = 0/20, two-sided CP95 upper 0.168 (one-sided 0.139); all sensitivities 0 (`census/results/tables.md`). Stage 2 / Aim 3 stopped per stop rule. |
| S1 resources | 2026-12-21 | **FAIL (by design)** | No QPU/HPC resource assumed (proposal §11). Aim 3 not attempted; resource-requirement note = §7 of midterm report. |
| S2 superiority | — | Not attempted | Gated by S0+S1. |

Protocol freeze: `PROTOCOL.md` committed before `census/results/` (git history
on this branch is the timestamp evidence).
