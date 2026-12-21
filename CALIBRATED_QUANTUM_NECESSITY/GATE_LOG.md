# CQN gate log (proposal §9) — dated evidence lines

| Gate | Date | Verdict | Evidence |
|---|---|---|---|
| G0 prior art | 2026-12-21 | **PROVISIONAL** | `docs/G0_POSITIONING_DOSSIER.md` (pilot audit 2026-10-01: 16 works full/partial text, 134+3 forward-citation titles; bottleneck search 2026-10-02; title clearance 2026-12-08). Outstanding: Scholar/Scopus/WoS/patents, 5 full-text reads — listed as remaining work. No precedent found in searched indexes. |
| G1 formal | 2026-12-21 | **PENDING CI** (updated after run) | `AdvantageEligibility.lean` committed b84fc50/298fad9 line; GitHub Actions run for `.github/workflows/cqn-lean.yml` on branch `thesis/cqn-midterm` — verdict + run URL appended here when collected. Axiom audit step in same workflow. |
| G2 calibration | 2026-12-21 | **PARTIAL** | `census/scripts/census.py` → `census/results/census_results.json`: LOO cov0.95 quantum coverage 0.95 (CP95 [0.75,1.00]); nested-resplit mean coverage 0.933 (cov0.90 protocol); family transfer dia→hyd 0.64. Wording downgrade: floor is empirically calibrated per population, not distribution-free. H2 "CP lower ≥0.95" criterion unattainable at n=20 (logged in PROTOCOL.md §6). |
| S0 eligibility | 2026-12-21 | **FIRES (negative)** | Primary φ_lo = φ_hi = 0/20, two-sided CP95 upper 0.168 (one-sided 0.139); all sensitivities 0 (`census/results/tables.md`). Stage 2 / Aim 3 stopped per stop rule. |
| S1 resources | 2026-12-21 | **FAIL (by design)** | No QPU/HPC resource assumed (proposal §11). Aim 3 not attempted; resource-requirement note = §7 of midterm report. |
| S2 superiority | — | Not attempted | Gated by S0+S1. |

Protocol freeze: `PROTOCOL.md` committed before `census/results/` (git history
on this branch is the timestamp evidence).
