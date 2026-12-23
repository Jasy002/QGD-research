# Midterm presentation outline (15–20 min; 18 slides + backup)

1. **Title** — Calibrated Quantum Necessity … · author/guide placeholders from INPUTS.md
2. **Decisions, not energies** — sign(gap) decides; escalate only when error bound > margin
3. **Two errors** — shot noise (reducible) vs systematic floor (irreducible); diagram
4. **Research questions** — RQ1 screen / RQ2 formal / RQ3 gated (proposal §0)
5. **Why SOTA-relative?** — weak-baseline wins ≠ advantage; QGD-Δ lesson (352 vs MF 358, classical 505–615) in one line
6. **Literature gap table** — Lee/Chan/Goings/2026 classical frontier vs what thesis supplies (Ch. 2)
7. **Formal model** — g, b̂, b^SOTA, A* = {2b̂ < |g| ≤ 2b^SOTA}; band A*_lo ⊆ A* ⊆ A*_hi (Ch. 3)
8. **Aim 1 formal theory** — band + sharpness, monotonicity, P7 floor-ordering (theorems/proofs, Ch. 4; mechanized check supplementary)
9. **Aim 2 census design** — Track A 20 decisions (FCI truth), quarantined protocol, LOO conformal floors, δ=0.05 (Ch. 5)
10. **Floors figure** — quantum 6.65 vs NEVPT2 2.16 / CCSD(T) 2.75 kcal/mol (cov0.95)
11. **Margins figure** — per-decision margins vs 2×floors; A* interval empty (P7 visual)
12. **Census headline** — A*_lo = A* = A*_hi = 0/20; φ = 0 [0, 0.168]; all sensitivities 0
13. **Calibration honesty** — LOO coverage 0.95; transfer hyd→dia 1.00 vs dia→hyd 0.64; n=20 limits
14. **Preliminary pilot synthesis** — 0/20 quantum-only in 49/54 variants; bigger active space ≠ smaller error; NEVPT2 correction beats exact diagonalization
15. **Gates dashboard** — G0 provisional · G1 CI · G2 partial · S0 fires (negative) · S1 no resources ⇒ Aim 3 stopped
16. **Contribution** — formal SOTA-relative boundary + calibrated census template; negative result is the result
17. **Remaining work** — G0 full texts + Scholar search · mechanized verification green · census expansion rules · final manuscript (M1–M7 table)
18. **Hunting where advantage exists** — 11 literature candidates screened: SSE17 adiabatic gaps pass inequality at stat-only floor (A2 survives +basis), cost gate fails today; CpdI/Lin fail; Bellonzi/Ru/Fe4S4 insufficient data (journal/hunt/HUNT.md)
19. **Next phase: beyond the active-space floor** — extended SES (floor decomposition + cost), literature/resource census, hybrid SQD-TCC vs CASPT2 calibration, hardware gate + kill criteria
20. **Limitations & thanks** — curated population, same-basis truth (basis error excluded), small n; questions

## Backup slides
- B1 Per-decision table (id, margin, floors, flags) — `census/results/per_decision_primary.csv`
- B2 Sensitivity grid (cov90 / CCSD(T) / resplits / family-LOO) — `census/results/tables.md`
- B3 Protocol deviations (LOO vs single split; H2 criterion unattainable at n=20) — `PROTOCOL.md` §3/§6
- B4 SSE17/Track C secondary data — why no φ (no quantum errors)
- B5 Lean declaration map — `THEOREM_MAP.md` CQN section
- B6 Reproducibility: rerun commands + SHA-256 manifest verification

## Likely viva questions (prepared answers in report chapters cited)
1. Why is a negative/empty result a thesis contribution? → §1.2, §6.3 (boundary + template; proposal §7.1).
2. Track A is hand-picked — exchangeability? → §5–6.2: assumed (A2/A4), family-transfer diagnostics, no distribution-free claim.
3. n=20, upper bound 13.9% one-sided — underpowered? → §6.2: yes for <5% threshold (needs n≥59); reported as bound.
4. Why is b̂ > b^SOTA not fixable with more shots/bigger active space? → §1.1, §6.1 (bias floor; pilot active-space sweep).
5. Novelty vs LUCB/bandit literature? → Ch. 4 + G0 dossier: LUCB-like allocation acknowledged; novelty is SOTA-relative estimand + band + census.
6. Basis-set error excluded — real-world validity? → §5 limitation; SSE17 secondary folds it into published deviations.
7. Why NEVPT2 as SOTA comparator? → computed for all 20, multireference-capable; CCSD(T) sensitivity included.
