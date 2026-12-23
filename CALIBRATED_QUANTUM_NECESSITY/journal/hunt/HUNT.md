# Hunt v1 — where does advantage actually exist? (screened 2026-12-21)

**Method.** Extended SES screen (report §8.1): a candidate *passes* iff
`2·bQ < margin ≤ 2·bS` for a quantum floor scenario bQ **and** the cost gate
(full-Hamiltonian QPE feasible at that floor) is not contradicted by the
paper's own resource estimates. Values are extracted from the full texts in
`../docs/LITERATURE_REVIEW.md` (locators per row in `hunt_candidates.csv`,
produced by `hunt_screen.py`). No value is interpolated.

## Findings (11 candidates)

| Class | Verdict |
|---|---|
| **SSE17 adiabatic spin gaps A1/A7/A8/A9** (margins 3.0–4.2, bS = CCSD(T) cov0.90 floor 3.50) | **PASS inequality under stat-only floor** (bQ = 1.26 = 1 mHa/energy gap floor: 2·1.26 = 2.52 < margin ≤ 7.0); **fail** once basis error ≥ 2.5 included |
| **SSE17 A2** (margin 6.9) | **PASS even at bQ = 2.5** (5.0 < 6.9 ≤ 7.0); fails at 3.5 |
| Cpd I doublet–quartet (Goings) | Fail all scenarios (margin 0.02; DMRG extrapolation bound 0.3 from Table V) |
| Cpd I sextet–quartet | Fail (classical certifies: agreement 0.1, margin 42.7) |
| Ti-metallocene T3–T4 (Lin) | Fail as *sign* decision (all methods agree sign, margin 16.7); it is an *accuracy* decision (SQD-TCC(T) vs CCSD(T) differ >1 kcal/mol; SQD alone spread 6.35 kcal/mol over 20–30 orbitals, Table A4) |
| Bellonzi N₂-cycle, von Burg Ru cycle, Fe₄S₄ (Legeza) | INSUFFICIENT-DATA in main texts (per-step margins in supplements/figures not tabulated in extracted text) |

**Cost gate (all candidates):** every PASS-inequality row fails today's cost
gate — full-Hamiltonian QPE at 1 mHa/energy on TM complexes (hundreds of
orbitals, ~10¹⁰–10¹² Toffoli class in von Burg/Bellonzi estimates) is
fault-tolerant-era, not near-term. The hunt therefore locates the advantage
region **mathematically** (SSE17-class adiabatic spin gaps, sensitive to the
basis-error component of bQ) while showing it is **not yet practical**.

## Caveats that can flip rows

- SSE17 margins are vs experimental references with ~1–3 kcal/mol intrinsic
  uncertainty (Radoń et al.): including reference uncertainty in the effective
  margin widens bS (easier pass) but also makes the *decision itself*
  reference-relative — stated per row in the CSV.
- bS here is a *method floor* (cov0.90 conformal quantile of published
  deviations), not a per-decision published uncertainty; per-decision
  derivation is expansion-protocol Tier-1 work.
- bQ scenarios are assumptions (1 mHa/energy statistical target from
  von Burg/Bellonzi), not measurements; the +basis scenarios use round
  2.5/3.5 kcal/mol gap floors consistent with TM basis-set error scales in
  the SSE17 literature.

## Next extraction targets (hunt v2)

1. Bellonzi supplement: per-step ΔG margins for Schrock/bridged-Mo/pincer cycles.
2. von Burg supplement: DFT/DMRG intermediate relative energies (Ru cycle).
3. Goings supplement: QPE Toffoli/runtime at Cpd I G/X spaces vs DMRG hours
   (Fig. 14 scaling: CPU ∝ orbitals^3.1 at fixed bond dimension).

Deliverable of hunt v2: re-screen C9–C11 with printed margins; any PASS there
becomes the calibrated-candidate target for the hybrid-floor aim.
