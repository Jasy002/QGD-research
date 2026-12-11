# Pilot report: error floor vs margin for adaptive fault-tolerant QPE (Parts III–XII)

**Verdict: NO-GO.** On this pilot, no decision was settled by the quantum treatment alone. The
quantum treatment's floor is larger than the classical floors. Kill criteria KC2, KC3 and KC6
fire. Under the stop rule, this direction is not developed further.

Companion files:
* `PILOT_PROTOCOL.md`: settings and kill criteria, committed before any outcome was computed.
* `PRIOR_ART_AUDIT.md`: Parts I–II, including the overlap matrix and the provisional novelty
  statement.
* `results/tables.md`: every table quoted below.
* `results/pilot_numbers.json`: the same numbers in machine-readable form.
* `results/qpe_emulation.json`: the exact-spectrum QPE emulation.
* `results/sse17_published.csv`: Track B, published data.
* `results/trackC_published.csv`: Track C, published data.
* `scripts/`: all code. `run_all.sh` recomputes the states, then `analyze.py` and
  `qpe_emulate.py` produce the results.

Provenance labels used below:
* **[computed]**: produced by this pilot (PySCF 2.14, cc-pVDZ, frozen core).
* **[published]**: transcribed from a cited full text.
* **[assumption]**: a modelling choice, not a measurement.

The isolation rule was respected. No QGD-Δ code, results, abstract, Stage 1/2 material,
manuscript or Lean file was modified. All work is in `analysis/PILOT_QPE_FLOOR/`.

---

## Part III – Benchmark of decisions

The pilot has two 20-decision sets, because no single source meets all requirements.

**Track A [computed], 20 decisions, main experiment.** These are small main-group systems that
are strongly or moderately correlated. For these systems exact frozen-core FCI in the same basis
can be computed. That makes the truth inside the model exact, so the error of a QPE-on-active-space
answer can be measured directly; this is the only way to test Part IX. Geometries were optimised
per state at CASSCF(full valence)/cc-pVDZ.

The cost of this choice: Track A has no transition-metal systems. That makes it a weak proxy for
the priority classes 5–6 of the brief, and this is a main limitation (see Track B). The decisions
were chosen before any outcome was computed. Several were picked because they are known to be
hard: C₂, B₂, Si₂, the BN/CN⁺ near-degeneracies, and vertical CH₂.

| id | system | decision (Δ = E_A − E_B, sign decides) | category | k_C / k_Q | known difficulty |
|---|---|---|---|---|---|
| D01 | CH₂ | ³B₁ vs ¹A₁ (adiabatic) | spin state | 6/12 | classic singlet–triplet test |
| D02 | SiH₂ | triplet vs singlet | spin state | 6/12 | ordering reversed relative to CH₂ |
| D03 | NH₂⁺ | triplet vs singlet | spin state | 6/12 | moderate |
| D04 | PH₂⁺ | triplet vs singlet | spin state | 6/12 | moderate |
| D05 | ³CH₂ | bent vs linear | barrier/TS-like | 6/12 | small barrier |
| D06 | ³NH₂⁺ | bent vs linear | barrier/TS-like | 6/12 | very small barrier |
| D07 | BH₂ | bent ²A₁ vs linear ²Πᵤ | barrier/TS-like | 6/12 | Renner–Teller pair |
| D08 | NH | ³Σ⁻ vs ¹Δ | spin state (open-shell singlet) | 5/10 | needs multireference |
| D09 | BH | ¹Σ⁺ vs ³Π | spin state | 5/10 | moderate |
| D10 | AlH | ¹Σ⁺ vs ³Π | spin state | 5/10 | moderate |
| D11 | C₂ | ¹Σg⁺ vs ³Πᵤ | competing states | 8/16 | strongly multireference, near-degenerate |
| D12 | C₂ | ¹Σg⁺ vs ³Σg⁻ | competing states | 8/16 | strongly multireference |
| D13 | C₂ | ³Πᵤ vs ³Σg⁻ | competing states | 8/16 | multireference |
| D14 | B₂ | ³Σg⁻ vs ⁵Σᵤ⁻ | spin state | 8/16 | HF/MP2 qualitatively wrong |
| D15 | Si₂ | ³Σg⁻ vs ³Πᵤ | competing states | 8/16 | near-degenerate |
| D16 | BN | ³Π vs ¹Σ⁺ | spin state | 8/16 | known near-degeneracy |
| D17 | CN⁺ | ³Π vs ¹Σ⁺ | spin state | 8/16 | near-degenerate, multireference |
| D18 | BeO | ³Π vs ¹Σ⁺ | spin state | 8/16 | moderate |
| D19 | SiC | ³Π vs ³Σ⁻ | competing states | 8/16 | moderate |
| D20 | CH₂ at singlet geometry | vertical triplet vs singlet | spin state (vertical) | 6/12 | near-degenerate |

k_C is the classical active space (CASSCF/NEVPT2); k_Q is the active space given to QPE. Full
definitions are in `scripts/states.py`. All 34 states converged. Reference Δ values (FCI) are in
the Part IV table.

**Track B [published], 17 decisions.** SSE17 (Radoń, Drabik, Hodorowicz, Szklarzewicz, *Chem.
Sci.* 15, 20189 (2024), doi:10.1039/d4sc05471g, CC BY 3.0). It contains spin-state gaps of 17
Fe/Co/Mn/Ni complexes with reference values derived from experiment (Table 1), plus signed errors
of 11 wave-function methods (ESI Table S17). Nine are adiabatic spin-crossover decisions with
|ΔE_ref| between 3.0 and 6.9 kcal/mol (A1–A9); eight are vertical decisions with |ΔE_ref| between
26 and 75 kcal/mol (B1–B4, C1–C4).

**Track C [published], 3 decisions** (`results/trackC_published.csv`):
* C1: P450 Cpd I doublet vs quartet, 0.02 kcal/mol (Goings et al., arXiv:2202.01244).
* C2: Cpd I sextet, 42.7 kcal/mol above (same source).
* C3: Ti-metallocene T3(+C₂H₄) vs T4, 0.0266 Ha ≈ 16.7 kcal/mol at TCC(T)/30 orbitals (Lin et
  al., arXiv:2609.16558v2, Table A4).

Tracks B and C together give 20 published decisions. None of them has an exact active-space
energy, so QPE output cannot be emulated for them; they test only the classical
margin-versus-floor picture.

## Part IV – Classical error floors

**Track A, per decision [computed]** (kcal/mol; truth = frozen-core FCI/cc-pVDZ):

| id | FCI Δ | HF | MP2 | CCSD(T) | NEVPT2(k_C) | QPE answer = CASCI(k_Q) | QPE model error |
|---|---|---|---|---|---|---|---|
| D01 | −11.77 | −25.91 | −15.49 | −12.06 | −13.10 | −7.60 | 4.16 |
| D02 | 18.60 | 5.44 | 15.40 | 18.56 | 17.73 | 18.84 | 0.24 |
| D03 | −31.09 | −44.63 | −33.74 | −31.45 | −32.88 | −26.11 | 4.97 |
| D04 | 15.18 | 2.06 | 12.31 | 15.17 | 14.46 | 16.08 | 0.90 |
| D05 | −6.82 | −11.88 | −8.94 | −6.86 | −6.57 | −12.13 | −5.31 |
| D06 | −0.83 | −2.86 | −1.75 | −0.85 | −0.69 | −0.63 | 0.20 |
| D07 | −9.07 | −11.97 | −10.01 | −9.08 | −8.53 | −10.44 | −1.38 |
| D08 | −42.82 | – | – | – | −43.44 | −36.18 | 6.65 |
| D09 | −29.97 | −9.08 | −22.21 | −29.83 | −29.43 | −34.91 | −4.95 |
| D10 | −42.37 | −27.90 | −38.83 | −42.46 | −42.82 | −45.95 | −3.57 |
| D11 | −0.81 | 53.77 | −3.79 | −1.60 | −1.99 | −5.75 | −4.94 |
| D12 | −18.32 | 66.14 | −27.41 | −18.60 | −20.48 | −18.75 | −0.42 |
| D13 | −17.52 | 12.36 | −23.62 | −17.00 | −18.48 | −13.00 | 4.52 |
| D14 | −6.02 | 49.54 | 9.07 | −4.58 | −5.35 | −2.40 | 3.63 |
| D15 | −0.40 | −13.48 | 0.67 | −0.81 | 0.54 | 0.29 | 0.69 |
| D16 | −1.13 | −65.21 | 6.82 | 0.26 | −0.41 | 0.34 | 1.47 |
| D17 | 0.67 | −74.91 | 12.56 | 3.41 | 1.89 | 1.20 | 0.54 |
| D18 | 16.53 | −28.07 | 24.72 | 15.48 | 15.20 | 15.44 | −1.09 |
| D19 | −12.08 | −2.35 | −7.77 | −11.71 | −12.97 | −10.00 | 2.08 |
| D20 | 0.42 | −13.27 | −3.23 | 0.14 | −0.87 | 4.63 | 4.21 |

**Error components, kept separate.**

1. *Statistical/numerical.* All classical numbers are deterministic. SCF/CASSCF convergence
   thresholds contribute ≪ 0.01 kcal/mol (energy tolerances 10⁻⁹–10⁻¹⁰ Ha in `compute_state.py`).
   QPE statistical error is a separate, controlled quantity ε (Part V). It is **not** part of b.
2. *Basis-set error.* This is deliberately **excluded** in Track A, because the truth is FCI in
   the same cc-pVDZ basis. So Track A floors measure correlation-treatment error only. Basis
   error for real decisions is additional and was not calibrated. In Track B it is folded into
   each published method's deviation from experiment, and cannot be separated from the
   published data.
3. *Active-space truncation.* For QPE this is the **whole** of b_Q: CASCI(k_Q) is exact inside
   k_Q, so its deviation from FCI is the truncation error. This is measured exactly for every
   decision (last column).
4. *Missing dynamic correlation.* For QPE this is the same thing as item 3: in Track A,
   correlation outside k_Q is dynamic correlation. The NEVPT2 columns show how much of it a
   classical perturbative correction recovers. CASSCF_Q has median |error| 2.83 kcal/mol;
   NEVPT2 on the smaller k_C space has 0.88.
5. *Other systematic error.* Geometry (fixed per state, the same for all methods), the
   frozen-core approximation (shared by truth and methods), and, in Track B, the error of the
   experimental reference itself. SSE17 reports intrinsic uncertainties of roughly 1–3 kcal/mol
   for its reference values [published].

**Calibrated floors [computed]** (90% split-conformal, leave-one-out over the decisions):

| method | n | MAE | max | 90% floor b | sign errors |
|---|---|---|---|---|---|
| HF | 19 | 28.7 | 84.5 | 75.6 | 7 |
| MP2 | 19 | 5.16 | 15.1 | 11.9 | 4 |
| CCSD(T) | 19 | 0.54 | 2.75 | **1.45** | 1 |
| NEVPT2(k_C) | 20 | 0.93 | 2.16 | 1.79 | 2 |
| CASCI/CASSCF(k_Q) = QPE answer | 20 | 2.80 | 6.65 | **5.31** | 2 |
| NEVPT2(k_Q) (k_Q ≤ 12 only) | 11 | 0.70 | 1.70 | 1.70 | 0 |

Sign errors are counted against FCI at infinite precision; they are not certifications.

**Status of the floor.** It is **empirically and statistically calibrated**: a conformal
quantile over a hand-picked set. It is not theoretically bounded and not
experimentally calibrated in Track A. Split-conformal coverage ≥ 90% holds only under
exchangeability. Our decisions are a curated, non-random set, so **no distribution-free
guarantee is established**.

Empirical coverage of b_Q:
* Leave-one-out: 0.90.
* Calibrated on hydrides, applied to diatomics: 1.00.
* Calibrated on diatomics, applied to hydrides: 0.64.

The CCSD(T) floor transfers badly from hydrides to diatomics (0.11). The floor is therefore
family-dependent. It is an empirical calibration, and it is not presented as a theorem.

## Part V – Quantum decision simulation (fault-tolerant QPE, emulated)

No present-day hardware feasibility is claimed.

**Primitive [assumption].** Ideal QPE returns the exact ground-state energy of the k_Q-orbital
active-space Hamiltonian, built on CASSCF(k_Q) orbitals. This favours the quantum side, since
those orbitals would themselves need a large classical calculation. The decision estimate is
ΔÊ = Ê_A − Ê_B with per-energy precision ε.

**Certification rule (the same for every method).** Certify sign(ΔÊ) if |ΔÊ| − 2ε > b + τ.
Declare "floor-limited" if |ΔÊ| + 2ε ≤ b + τ: then no precision can certify. The main analysis
uses τ = 0.

**Uniform QPE.** ε = 1 kcal/mol (≈ 1.6 mHa) per energy.

**Adaptive QPE.** ε₀ = 8 kcal/mol, halved every round. Stop at "certified", at "floor-limited",
or at ε < ε_min = 0.1 kcal/mol ("unresolved").

**Cost model [assumption, from published algorithm analysis].** Qubitized QPE with a half-sine
window needs ≈ πλ/(2ε) walk-operator queries per energy for standard deviation ε (Bellonzi et
al., arXiv:2406.06335, App. B, Eq. 9).
* Adaptive/uniform cost = Σ_r ε_r⁻¹ / ε_chem⁻¹, times a union-bound factor ln(2R/δ)/ln(2/δ)
  with δ = 0.05. This ratio does not depend on λ.
* λ is the Pauli 1-norm of the k_Q Hamiltonian [computed]: 58–289 Ha. The formula was checked
  against OpenFermion.
* **Toffoli counts were not computed.** The Toffoli cost per walk step depends on the block
  encoding (DF/THC) and was not estimated, so there is no logical-gate count.

**Per decision results [computed].** Deterministic worst case, plus an exact-spectrum emulation
with 1000 repetitions per decision, using Fejér-kernel outcome statistics from the 6 lowest
k_Q roots and the leading-determinant overlap:

| id | b_Q | status | ε needed per energy | rounds (det.) | adaptive/uniform cost (det.) | emulated P(certified) | emulated P(wrong vs FCI) | emulated mean cost ratio | uniform walk queries/shot (both states) |
|---|---|---|---|---|---|---|---|---|---|
| D01 | 5.31 | certified | 1.15 | 4 (ε_final 1) | 2.58 | 0.994 | 0.003 | 3.15 | 2.2e5 |
| D02 | 5.31 | certified | 6.76 | 2 (ε_final 4) | 0.45 | 1.000 | 0.001 | 0.46 | 1.6e5 |
| D03 | 5.31 | certified | 10.4 | 1 (ε_final 8) | 0.12 | 1.000 | 0.002 | 0.22 | 2.5e5 |
| D04 | 5.31 | certified | 5.39 | 2 (ε_final 4) | 0.45 | 1.000 | 0.001 | 0.57 | 1.7e5 |
| D05 | 4.97 | certified | 3.58 | 3 (ε_final 2) | 1.14 | 1.000 | 0.005 | 1.00 | 2.2e5 |
| D06 | 5.31 | floor-limited | ∞ | 3 (ε_final 2) | 1.14 | 0.024 | 0.015 | 1.62 | 2.4e5 |
| D07 | 5.31 | certified | 2.57 | 3 (ε_final 2) | 1.14 | 1.000 | 0.007 | 1.29 | 1.9e5 |
| D08 | 4.97 | certified | 15.6 | 1 (ε_final 8) | 0.12 | 1.000 | 0.000 | 0.18 | 1.7e5 |
| D09 | 5.31 | certified | 14.8 | 1 (ε_final 8) | 0.12 | 1.000 | 0.001 | 0.19 | 1.4e5 |
| D10 | 5.31 | certified | 20.3 | 1 (ε_final 8) | 0.12 | 1.000 | 0.000 | 0.18 | 1.2e5 |
| D11 | 5.31 | certified | 0.22 | 7 (ε_final 0.125) | 24.2 | 0.960 | 0.007 | 17.8 | 3.6e5 |
| D12 | 5.31 | certified | 6.72 | 2 (ε_final 4) | 0.45 | 1.000 | 0.002 | 0.46 | 3.6e5 |
| D13 | 5.31 | certified | 3.84 | 3 (ε_final 2) | 1.14 | 1.000 | 0.000 | 0.96 | 3.8e5 |
| D14 | 5.31 | floor-limited | ∞ | 4 (ε_final 1) | 2.58 | 0.023 | 0.012 | 2.60 | 3.0e5 |
| D15 | 5.31 | floor-limited | ∞ | 3 (ε_final 2) | 1.14 | 0.017 | 0.007 | 1.54 | 2.2e5 |
| D16 | 5.31 | floor-limited | ∞ | 3 (ε_final 2) | 1.14 | 0.022 | 0.009 | 1.51 | 4.5e5 |
| D17 | 5.31 | floor-limited | ∞ | 3 (ε_final 2) | 1.14 | 0.023 | 0.014 | 1.88 | 4.5e5 |
| D18 | 5.31 | certified | 5.06 | 2 (ε_final 4) | 0.45 | 1.000 | 0.002 | 0.60 | 5.3e5 |
| D19 | 5.31 | certified | 2.34 | 3 (ε_final 2) | 1.14 | 0.999 | 0.003 | 1.52 | 3.6e5 |
| D20 | 5.31 | floor-limited | ∞ | 6 (ε_final 0.25) | 11.7 | 0.060 | 0.006 | 10.4 | 2.2e5 |

Rounds and ε_final are from the deterministic run. The mean emulated rounds are in
`results/tables.md`.

Summary:
* The adaptive QPE stops with 14/20 certified and 6/20 floor-limited.
* Over certified decisions, adaptive/uniform cost has median **0.45**, range 0.125–24.2. In the
  emulation the median is 0.58, range 0.18–17.8.
* Floor-limited decisions are recognised only after spending 1.14–11.7× the uniform cost.
* Emulated wrong-sign rate against FCI is ≤ 1.5% per decision.
* Remaining uncertainty at stopping is ±2ε_final on Δ, plus the floor b_Q = 5.31 kcal/mol, which
  does not shrink.

## Part VI – Adaptive classical baseline

**Ladder [computed]:** HF → MP2 → CCSD(T) → NEVPT2 on full-valence CASSCF(k_C). The expensive
reference is frozen-core FCI.
* Single-reference rungs are skipped for the open-shell singlet (D08).
* The ladder fits these systems: the lower rungs are cheap and fail in known ways (HF/MP2 on C₂,
  B₂, BN). CCSD(T) is the standard single-reference workhorse. NEVPT2 is the standard
  multireference rung.
* The ladder uses the **same certification rule** as QPE: certify at the first rung with
  |ΔE_rung| > b_rung + τ.

**Where it stops:**
* HF: 0.
* MP2: 8 (D01, D02, D03, D09, D10, D12, D13, D18).
* CCSD(T): 6 (D04, D05, D07, D14, D17, D19).
* NEVPT2(k_C): 2 (D08, D11).
* Unresolved: 4 (D06, D15, D16, D20).
* Wrong classical certifications: **0**.

**Cost.** Measured wall time, summed over both states, excluding geometry optimisation.
* Adaptive ladder / FCI has median **0.012**, range 1.4·10⁻⁴ to 1.14.
* This ratio is a small-system artifact. Here FCI is affordable; for target systems the
  reference would be unaffordable.

## Part VII – Core scientific tests (Track A, n = 20, 95% Clopper–Pearson intervals)

| # | quantity | result |
|---|---|---|
| 1 | settled by the initial classical method (HF) | 0/20 = 0% [0–17%] |
| 2 | required classical refinement (and were settled by it) | 16/20 = 80% [56–94%] |
| 3 | unresolved after the full classical ladder | 4/20 = 20% [6–44%] (D06, D15, D16, D20) |
| 4 | quantum refinement can settle (certified by adaptive QPE) | 14/20 = 70% [46–88%] |
| 4′ | **of which not settled by the classical ladder (quantum-only)** | **0/20 = 0% [0–17%]; one-sided 95% upper bound 13.9%** |
| 5 | unresolved for QPE because of the systematic floor | 6/20 = 30% [12–54%] (D06, D14, D15, D16, D17, D20) |
| 6 | adaptive-QPE / uniform-QPE cost (certified decisions) | median 0.45 (0.125–24.2) deterministic; 0.58 (0.18–17.8) emulated |
| 7 | adaptive-classical / uniform-classical-reference cost | median 0.012 (1.4·10⁻⁴–1.14) |
| 8 | quantum/classical cost for decisions each settles | **not computed.** Every QPE-certified decision is also certified by the classical ladder, so there is no decision on which only one method competes. An absolute ratio would need Toffoli-per-step and hardware-rate assumptions that would dominate the result (KC7 logic). |

All four classically unresolved decisions are also floor-limited for QPE. QPE adds no decision
that the ladder misses. It loses two that the ladder settles: D14 and D17.

**Track B [published].** CCSD(T) on SSE17 has MAE 1.48 and max 3.50 kcal/mol, giving a floor of
3.50.
* It certifies 13/17 decisions, all correctly. A1, A6, A7 and A9 are unresolved. CCSD(T) has
  the sign of A1 wrong, but that decision was not certified.
* PBE0-CCSD(T) certifies 15/17. CASPT2 has floor 7.3 and certifies 9.
* A1 and A7 (|ΔE_ref| = 3.0) are unresolved by **every** method.
* Their margin is comparable to the 1–3 kcal/mol uncertainty of the experimental reference
  itself, so the decision cannot be checked against the reference either.
* The SSE17 multireference calculations use active spaces that are solved exactly classically.
  QPE on the same space would give the same CASSCF-level energy, so the floor in Track B comes
  from dynamic correlation. Exact active-space precision does not reduce it.

**Track C [published].**
* C1 (0.02 kcal/mol) is declared unresolvable by the authors for model and environment reasons.
* C2 (42.7) and C3 (≈16.7) are settled classically.
* Track C contains no decision in the "g > b and classically unresolved" class.

## Part VIII – Kill criteria (fixed in `PILOT_PROTOCOL.md` before outcomes)

| KC | operational test | result | fires? |
|---|---|---|---|
| 1 | one-sided 95% upper bound of quantum-only fraction < 5% | 13.9% at k = 0, n = 20; minimum possible at n = 20 is 13.9% (declared in advance) | **not testable** at n = 20 (would need n ≥ 59) |
| 2 | b_Q ≥ min(b_CCSD(T), b_NEVPT2) or > 10% wrong QPE certifications | b_Q = 5.31 ≥ 1.45 | **YES** |
| 3 | quantum-only set empty in main analysis and in ≥ 80% of sensitivity variants | empty in main analysis; empty in 49/54 = 91% of variants | **YES** |
| 4 | LOO coverage of b_Q < 80% or hydride → diatomic transfer < 70% | 0.90 and 1.00 (reverse direction 0.64, not part of the criterion) | no, as specified |
| 5 | one prior paper has ≥ 4 of 5 core elements | max ≈ 2 | no |
| 6 | quantum-only regime flips under family leave-one-out or "hard only" | flips from 0 to 1 when XH is dropped (D11) | **YES** |
| 7 | GO would rest on absolute quantum-vs-classical cost | there is no GO | no |

Thresholds were not changed after the results were seen.

## Part IX – The central "error floor" idea

**Is there a real distinction between precision error and model error? Yes.** In Track A it is
exact by construction.
* At any precision, QPE's answer converges to CASCI(k_Q), not to FCI.
* The residual model error is between −5.31 and +6.65 kcal/mol (median |·| 2.83).

**Does more QPE precision stop helping? Yes.**

| ε per energy (kcal/mol) | 8 | 4 | 2 | 1 | 0.5 | 0.25 | 0.1 | → 0 |
|---|---|---|---|---|---|---|---|---|
| certified (with floor), all correct | 4 | 8 | 12 | 13 | 13 | 13 | 14 | 14 |
| "certified" ignoring the floor | 7 | 12 | 15 | 16 | 17 | 18 | 20 | 20 |
| … of which WRONG | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |

**Crossover estimate.** Precision helps until 2ε is small compared with b_Q, at about ε ≈ 1
kcal/mol, or roughly b_Q/5. Below that, one decision is gained (D11, between ε = 0.25 and 0.1).
* Without a floor, extra precision **creates** confident wrong answers: D15 (Si₂) and D16 (BN).
* Increasing the active space did not lower the typical model error. Median |error| was 1.84
  (k_C), 2.05 (k_mid) and 2.83 (k_Q). The maximum fell from 11.9 to 8.7 to 6.65.
* A small classical perturbative correction (NEVPT2, median 0.88) beats exact diagonalisation
  in a doubled active space.
* This agrees with the published statement that QPE gives controllable accuracy only "in a given
  orbital space" and that dynamic correlation is a separate, mandatory step (Castaldo & Reiher,
  arXiv:2603.19081). It also agrees with the active-space non-convergence of SQD-only energies
  (arXiv:2609.16558).

**Is g > b a useful boundary?** It is a correct description, but not a useful decision rule.
* Classified by the true margin g against b_Q, all 14 decisions with g > b_Q have the correct QPE
  sign at infinite precision. Of the 6 with g ≤ b_Q, 4 are correct and 2 wrong (D15, D16).
* In practice g is unknown. The operational rule uses the estimated margin |ΔÊ|, and it
  misclassified 2/20 relative to the true-g class:
  * D14 (g = 6.0 > b) is declared floor-limited, because the model error shrinks the estimated
    margin to 2.4.
  * D11 (g = 0.81 ≤ b) is certified, correctly, only because the model error *inflates* the
    margin to 5.75. That is luck, not resolution.
* The g > b decisions are exactly the ones the classical ladder already settles. With the
  classical floors (1.45–1.79) four to three times smaller than b_Q, every decision with
  g > b_Q also has g > b_classical.

**Conclusion for Part IX.** The distinction is real but already known (P7, P2, P3). With present
active-space QPE it works *against* the research question: the quantum floor sits above the
classical floors. QPE-on-active-space needs a dynamic-correlation correction to compete. Once
that correction is added (the NEVPT2_Q variant), the floor is set by the classical correction,
and the quantum part no longer sets the decision boundary.

## Part X – Sensitivity and robustness

There are 54 pre-registered variants:
* coverage ∈ {0.8, 0.9, 1.0};
* τ ∈ {0, 0.5, 1.0};
* quantum treatment ∈ {CASSCF_M, CASSCF_Q, NEVPT2_Q};
* ε_min ∈ {0.1, 0.5}.

There are also 5 benchmark subsets (4 family leave-one-out, plus "hard only").

Results:
* **Quantum-only count = 0 in 49/54 variants.** The 5 nonzero variants all use CASSCF_M at 80%
  coverage. In those variants the classical ladder makes **2–3 wrong certifications**, so the
  apparent quantum-only decision comes with an unreliable classical baseline.
* NEVPT2_Q (QPE + classical dynamic correlation) has 0 quantum-only in every variant. It needs
  quantum-measured RDMs, whose cost is not modelled.
* Family leave-one-out: dropping XH₂, A₂ or AB gives 0. Dropping XH gives 1 (D11), the
  precarious certification described in Part IX. Keeping only "hard" decisions (n = 13) gives 0.
* Track B: at 80% coverage, CCSD(T) certifies 14/17 and PBE0-CCSD(T) 16/17. At 100%, 13/17 and
  15/17. The unresolved TM decisions are those with |ΔE_ref| ≈ 3 kcal/mol, close to the
  reference uncertainty, in every case.

The **negative** conclusion is robust (0 in 91% of variants). The only positive signals come from
a weaker floor that also breaks the classical side, and from one decision whose certification
rests on a favourable model error. In the sense of the brief, any positive claim would be
**fragile**.

## Part XI – Feasibility

| category | what falls in it |
|---|---|
| 1. ordinary HPC/classical | All of Track A. 34 states on a single 8-core node took about 10 h in total, FCI included. Also the CCSD(T)/CASPT2 Track B methods, as published. |
| 2. DMRG/tensor networks | Active spaces up to roughly 40–60 orbitals, including the 43-orbital Cpd I space of arXiv:2202.01244 [published]. The QPE-answer (exact active-space energy) of any decision in this range is classically computable, so "quantum-only" cannot occur there by construction. |
| 3. small proof of concept only | The adaptive-QPE stopping logic itself: emulated here. Small hardware demonstrations of phase estimation exist in the literature; none was run here. |
| 4. future fault-tolerant hardware | QPE on active spaces beyond DMRG reach. Published estimates for single target energies are large: e.g. 139,000 QPU-hours in the catalyst workflow of arXiv:2406.06335, and about 73 h with 4.6 million physical qubits for Cpd I in arXiv:2202.01244 [published]. |
| 5. not reliably validatable now | Decisions with margins ≲ 3 kcal/mol in transition-metal systems. The experimental references themselves carry 1–3 kcal/mol uncertainty (SSE17), and no exact truth exists for comparison (e.g. A1, A7, Cpd I C1). |

"Can be simulated classically" was **not** treated as advantage. Every quantum number here is an
emulation.

## Part XII – Final decision

# NO-GO

1. **FINAL RESEARCH QUESTION.** The question under test is unchanged; under the NO-GO it is not
   revised. "For strongly correlated energy-ordering decisions, when does a calibrated classical
   floor make classical refinement insufficient, and can adaptive FT-QPE resolve those decisions
   more cheaply than uniform QPE and an adaptive classical ladder?" Pilot answer: in the tested
   population, the decisions the classical ladder cannot settle are also the decisions QPE cannot
   settle, because QPE-on-active-space has a larger floor.

2. **SCIENTIFIC BOTTLENECK.** Missing dynamic correlation outside the active space. It sets
   b_Q = 5.31 kcal/mol, versus 1.45 for CCSD(T) and 1.79 for NEVPT2. QPE precision does not touch
   this. A second bottleneck: reference data for TM decisions with g ≈ 1–3 kcal/mol are
   themselves uncertain by about 1–3 kcal/mol.

3. **EXACT NOVELTY CLAIM (provisional).** "Within the literature searched (arXiv, OpenAlex, Europe
   PMC; 2026-10-01; 16 works inspected in full text or in part plus 137 forward-citation titles;
   patents not searched), we did not identify a study that simultaneously (X) calibrates an
   empirical floor for the energy difference returned by exact active-space phase estimation, (Y)
   uses it in a sign-certification rule that stops adaptive QPE when a decision is settled or
   provably floor-limited, and (Z) compares this decision by decision with an adaptive classical
   ladder certified by the same rule."
   * It is PROVISIONAL: one key source (Proppe et al., Faraday Discuss. 2016) was not verified;
     Scholar/Scopus/WoS were not available; generic adaptive-QPE papers were checked by title
     only.
   * Each element is standard on its own. The novelty is only in combining them, and the pilot
     result for that combination is negative.

4. **CLOSEST 5 PRIOR WORKS.**
   * Goings et al., arXiv:2202.01244 (PNAS 2022).
   * Bellonzi et al., arXiv:2406.06335.
   * Castaldo & Reiher, arXiv:2603.19081.
   * Scavino, arXiv:2607.02888.
   * Radoń et al., *Chem. Sci.* 2024 (SSE17), doi:10.1039/d4sc05471g.
   * Also relevant: Lin et al., arXiv:2609.16558; Huang & Izmaylov, arXiv:2509.14917; Reiher,
     arXiv:2109.03732.

5. **WHAT THEY ALREADY SOLVE.**
   * QPE is exact only within the orbital space, and dynamic correlation is a separate step (P7,
     P11, P3).
   * A concrete decision exists that is unresolvable for model reasons regardless of precision
     (P2, Cpd I).
   * Uniform-precision FT resource estimates (P1, P2).
   * Decision-level framing in which bias shifts the effective margin (P4, for error mitigation).
   * Adaptive measurement with stopping for a chemistry selection problem (P5).
   * Empirical method floors against experiment for TM spin states (P8).
   * Classical system-specific uncertainty quantification (P9/P10).

6. **WHAT REMAINS UNSOLVED.**
   * A calibrated floor for QPE-on-active-space *differences*, and a decision-level census of
     quantum-only decisions. The pilot attempted both, and in this population the census is
     empty.
   * Whether a quantum-only regime exists for decisions whose relevant active space is beyond
     DMRG reach. The pilot cannot test this: by construction, such decisions have no exact
     reference for calibrating b_Q.

7. **PILOT DATASET.** Track A, 20 computed decisions (Part III table). Tracks B + C, 20 published
   decisions (17 SSE17 + 3 case studies). Values are only those in the cited sources, in
   `results/sse17_published.csv` and `results/trackC_published.csv`.

8. **ERROR-FLOOR DEFINITION.** For a method m, b_m is the ⌈0.9 n⌉-th smallest |ΔE_m − ΔE_ref|
   over the other n − 1 decisions (split-conformal, leave-one-out). It is empirically calibrated.
   Marginal 90% coverage holds only under exchangeability, and no distribution-free guarantee
   holds for a curated set. For QPE, b_Q is the floor of CASCI(k_Q).

9. **QUANTUM METHOD.** Ideal fault-tolerant qubitized QPE on the k_Q-orbital active space.
   Adaptive precision schedule ε_r = 8/2^r kcal/mol, with the certification rule of Part V.
   Emulated from exact spectra; not run on hardware.

10. **CLASSICAL BASELINE.** HF → MP2 → CCSD(T) → NEVPT2(k_C), with the same certification rule.
    Reference: frozen-core FCI.

11. **ADAPTIVE STOPPING RULE.** Stop "certified" when |ΔÊ| − 2ε > b + τ. Stop "floor-limited"
    when |ΔÊ| + 2ε ≤ b + τ. Stop "unresolved" when ε < ε_min. Use a union bound over rounds at
    δ = 0.05.

12. **COST MODEL.** About πλ/(2ε) walk queries per energy, from arXiv:2406.06335 App. B.
    Adaptive/uniform is a λ-free ratio. λ is the computed Pauli 1-norm. No Toffoli or wall-clock
    quantum costs are given (not computed). Classical cost is measured wall time.

13. **MAIN EXPERIMENT.** As executed in this pilot: Track A census with exact truth, the precision
    sweep, the g > b test, the active-space scan, the emulation and the sensitivity grid; plus
    the Track B/C classical census. No further experiment is proposed (NO-GO).

14. **KILL CRITERIA RESULTS.** KC1 not testable. KC2, KC3 and KC6 fire. KC4, KC5 and KC7 do not
    fire.

15. **MAIN RESULT.**
    * 0/20 quantum-only decisions; one-sided 95% upper bound 13.9%; 0 in 49/54 sensitivity
      variants.
    * QPE floor 5.31 vs CCSD(T) 1.45 kcal/mol.
    * QPE certified 14/20, the classical ladder 16/20, with no wrong certifications by either.
    * Adaptive QPE costs a median 0.45× uniform QPE on certified decisions, but up to 24× on
      near-floor decisions, and 1.1–11.7× uniform just to recognise floor-limited ones.
    * Raising precision beyond about 1 kcal/mol gains one decision. Without the floor it produces
      two confident wrong answers.

16. **LIMITATIONS.**
    * Track A is small main-group molecules in cc-pVDZ, not transition-metal catalysts.
    * The quantum-only regime was emulated by capping the classical ladder at k_C.
    * The decision set is curated, not random.
    * n = 20 cannot reach the 5% bound of KC1.
    * Basis-set error is excluded from Track A.
    * The Track B references carry 1–3 kcal/mol uncertainty.
    * No Toffoli or hardware costs.
    * QPE + dynamic-correlation (NEVPT2_Q) cost is not modelled.
    * Novelty search: no patents, no Scholar/Scopus/WoS, one key paper unverified.

17. **STRONG ENOUGH FOR A FULL PAPER?** Not as the proposed positive method paper. The data could
    support a short negative or benchmark note, stating that active-space QPE has a larger
    decision floor than standard classical methods on this population and that precision beyond
    about 1 kcal/mol does not help. Whether such a note is publishable is not assessed here.

18. **WHAT WOULD HAVE TO BE TRUE FOR A HIGH-IMPACT JOURNAL.**
    * A defensibly sampled population of decisions, with n large enough for KC1 (≥ 59 at k = 0).
    * A non-empty quantum-only set whose margins exceed a quantum floor that includes dynamic
      correlation.
    * Validation of that floor against references that are themselves reliable at the needed
      margin.
    * Logical-gate costs. None of these holds in the pilot.

19. **WHAT WOULD MAKE THE PROJECT UNPUBLISHABLE.**
    * Presenting the g > b distinction as new; it is established (P7, P2).
    * Claiming quantum-only decisions from D11-type certifications driven by model error.
    * Claiming a guarantee from a curated-set conformal quantile.
    * Comparing uniform "chemical accuracy" claims instead of decision-level guarantees.

20. **FINAL RECOMMENDATION.** **NO-GO. Stop developing this direction**, as the stop rule
    requires. No reframed question and no new idea list are proposed. The pilot materials remain
    available as a record of the negative result.
