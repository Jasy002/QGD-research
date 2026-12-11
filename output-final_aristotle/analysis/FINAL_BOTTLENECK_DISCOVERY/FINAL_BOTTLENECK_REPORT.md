# FINAL BOTTLENECK REPORT — one-shot search for a defensible quantum role in molecular science

Date: 2026-10-02. Operation type: literature audit only (116 queries; ≈ 3 000 records; 17 full texts
inspected). No experiment was run. QGD-Δ, Stage 1/2, the ICSTS abstract, the manuscript, the Lean files
and `PILOT_QPE_FLOOR` were not touched.

Companion files: `SEARCH_LOG.md` (databases, counts, limits), `CANDIDATE_SCREENING.md` (A–Z screen
and finalist gate audit), `PRIOR_ART.md` (closest works), `FINAL_DECISION.md` (the decision).

---

# RESULT

# NO-GO — NO NEW QUANTUM PROJECT JUSTIFIED

**The evidence does not currently justify starting another quantum research project.**

The recommendation is to preserve and finish the existing QGD-Δ work (a certified energy-ordering /
decision-certification contribution, presented without a quantum-advantage claim) rather than
manufacture novelty. See `FINAL_DECISION.md`.

---

## 1. How the search was run (Parts I–III)

The brief was followed in order: bottleneck → documented classical failure → quantum mechanism. All 26
areas A–Z, plus spectroscopy (NMR, vibrational, X-ray) and a drug-specific photochemistry application,
were screened (`CANDIDATE_SCREENING.md`). Each area was classified by *what actually limits prediction*:

| Limiting factor | Areas | Why quantum does not attack it |
|---|---|---|
| Data / representation | B, Z, A | No quantum resource supplies missing labels or a better objective (QGD-Δ Stage 2 measured ≈ 0 quantum contribution) |
| Sampling / timescales | E, T, U, (C, V) | Quantum sampling gains are at most quadratic, which does not survive error-correction overhead (Babbush et al. 2011.04149, FT) |
| Scoring-model error | D, V | Quantum optimisation targets the search, which is not the documented failure |
| Electronic-structure accuracy | C, F, H, I, J, K, O, R, S, W, X, Y | Quantum computers solve an active-space or embedding model exactly. The decision is then limited by what the model leaves out: **Project 2 measured this directly (QPE floor 5.31 vs CCSD(T) 1.45 kcal/mol; 0/20 quantum-only decisions)**, and Lee et al. (2208.02199, FT) found no evidence of exponential classical cost in relevant ground-state problems |
| Real-time quantum dynamics | L, M, N, P, Q | **Structurally different.** The initial state is easy, there is no overlap problem, and the error is bounded. Carried to the finalist audit |
| Hamiltonian known to experimental precision | NMR spin dynamics | **Structurally different.** There is no model floor. Carried to the finalist audit |

The key structural finding of the screen: **the Project 2 failure mode is generic.** Any route in which a
quantum computer exactly solves a Hamiltonian *whose parameters come from an approximate classical
calculation* inherits that calculation's error. That includes active spaces, embeddings and vibronic
models fitted to TDDFT / CASPT2. Only two escape routes exist:

1. **model-free dynamics** (no Born–Oppenheimer approximation, no fitted model); or
2. **Hamiltonians fixed by experiment** (NMR).

The finalist audit therefore concentrated on those routes.

## 2. Finalist audit (Parts IV–VI)

Details are in `CANDIDATE_SCREENING.md`. Summary:

| Finalist | Mechanism (Part III A–E) | Decisive finding | Gates failed |
|---|---|---|---|
| **V\***: classical-convergence boundary of non-adiabatic branching observables in vibronic models | Trotterised vibronic Hamiltonian simulation. Resource: polynomial cost versus worst-case exponential wavefunction. Classical counterpart: ML-MCTDH / TTNS / MPS | (i) Within the testable regime, tensor networks converge (2509.00456: discrepancies fall from 0.05 to 0.005 as the bond dimension grows). (ii) The vibronic model inherits electronic-structure error, which the cyclobutanone challenge identified as a dominant driver of predicted outcomes (2604.12749). (iii) Algorithm, resources and regime map are published (2411.13669, 2506.08609, 2305.03156). Remaining novelty is a classical census plus re-used formulae, i.e. combination novelty | G5, G6, G9 (G3 weak) |
| **E2E**: model-free (non-BO) photochemical yields | First-quantized grid simulation, qubitization, amplitude estimation | Published in full by Eklund et al. 2603.19007; requires 3 000–8 000 logical qubits and 10¹³–10¹⁶ Toffoli for a yield to ±0.095, so it cannot be tested by classical simulation at a meaningful scale | G6, G8 |
| **NMR**: strongly coupled / ZULF nuclear-spin spectra | Qubitized spin dynamics; no model floor | Occupied: 2109.13298 (with experiment), 1910.14221, 2406.09340 (FT resources), 2510.19550 (Google OTOC geometry learning). Routine drug-discovery NMR is not classically bottlenecked by spin simulation | G6 (G9 weak) |
| **PDT**: photosensitizer selection (drug-related) | QPE plus evolution proxy plus vibronic dynamics for absorption and ISC | Published (2512.15889). Active-space based, so it hits the Project 2 floor; adding certification would re-enter the excluded Project 2 | G6, G9 |

### Part V (combination novelty)
For each finalist, the strongest remaining "new" element was tested against the rule "A did X, B did Y,
we combine X + Y". V\* (tensor-network census + published quantum resource formulae) and PDT + decision
certification (2512.15889 + Project 2) are **pure combination novelty**. E2E and NMR have no
remaining element at all.

### Part VI (quantum necessity), the decisive gate
For every finalist, one of two things holds in the regime the researcher can test with classical
simulation / HPC:

- the strongest classical baseline (ML-MCTDH / TTNS, restricted-state-space spin simulation,
  CCSD(T) / NEVPT2) reproduces the claimed output; or
- the output is limited by a classical model-parameterisation error that the quantum component cannot
  remove.

The only quantum route with no model floor *and* a bounded error (E2E) is published and sits at 10¹³–10¹⁶
Toffoli. No candidate keeps a non-cosmetic quantum role that the researcher could falsify now.

## 3. Kill test that would have been used (Part IX), recorded for transparency

The following test was drafted for V\*, the only finalist with a classical half that can be tested.
It was written during the audit and was not committed before the finalist literature was read, so it is
recorded for transparency only and is **not** claimed as a formal pre-registration:

- **H1:** for at least one molecular vibronic benchmark class (anharmonic, ≥ 3 states, ≥ 20 modes, ≥ 500 fs),
  the TTNS / ML-MCTDH bond dimension needed to converge the branching ratio to ±0.05 grows exponentially
  with the number of modes (best fit exponential, ΔAIC ≥ 10 over a polynomial). Meanwhile the Trotter
  cost to the same accuracy grows at most polynomially, and the model-parameter uncertainty propagated
  from the electronic structure is below ±0.05 in the branching ratio.
- **H0 / kill:** polynomial bond-dimension growth (ΔAIC < 10 in favour of exponential), **or**
  propagated electronic-structure uncertainty ≥ ±0.05 (the decision is floor-limited, as in Project 2).

The threshold ±0.05 is half of the 0.1 resolution at which a branching ratio changes a qualitative
photochemical assignment (dominant versus minor channel). The ±0.05 / 0.005 figures reported by
2509.00456 show that classical tensor networks already reach this resolution on a large-model benchmark.

**Not executed.** The candidate failed G5, G6 and G9 on literature evidence before any experiment. In
particular, the second kill condition is already met in the literature (2604.12749 on the impact of
electronic structure). No threshold was set or changed after seeing results, because no results were
produced.

## 4. Impact test (Part XI) applied to the strongest near-candidate (V\*)

| Ingredient | Present? |
|---|---|
| 1 Important scientific question | yes |
| 2 Real unresolved bottleneck | partly (classical boundary not mapped by a census, but the regimes are already identified) |
| 3 Mechanistically justified quantum contribution | yes in principle (Hamiltonian simulation) |
| 4 Strong classical baseline | yes |
| 5 Falsifiable hypothesis | yes |
| 6 Non-trivial experimental result | **no**: the likely result (TN converges, or the decision is floor-limited) is anticipated by published work |
| 7 Independent validation | not possible for the quantum half without FT hardware |
| 8 Reproducibility | yes (classical half) |
| 9 Scientifically useful output | **no**: the decision is limited by electronic-structure error |
| 10 Clear limitations | yes |

The ingredients that make the work *quantum* (3, 7) and those that make it *useful* (6, 9) do not occur
together. That is the same conclusion as Project 2, reached here through a different physical route.

## 5. Novelty standard (Part X)

No final candidate exists, so no novelty claim is made. The statement that *no candidate survived* is
itself provisional. Databases searched: arXiv, OpenAlex, Crossref (and Semantic Scholar, mostly
rate-limited). Date: 2026-10-02. Records: ≈ 3 000 (2 114 unique titles). Full texts: 17. Not searched:
Google Scholar, Scopus, WoS, PubMed, patents. Citation chains: backward only, through the full texts; no
systematic forward-citation chase.

## 6. What would justify reopening (stated once; this is not a new idea list)

Only external evidence would justify reopening under the brief's standard, not a new search:

- a published demonstration that converged classical dynamics (TTNS / ML-MCTDH) fails for a named
  molecular class at decision-relevant accuracy **while** the electronic-structure uncertainty in that
  class is below the decision margin; or
- access to fault-tolerant hardware at the 10⁶–10⁷ Toffoli scale.

Neither condition holds today.

## 7. Stop rule

This was the final discovery operation. No Stage 2, Stage 3, further novelty audit, comparison or idea
list follows. Work should continue on the strongest existing project (QGD-Δ / certification work), whose
code, results and manuscript were left unchanged here.
