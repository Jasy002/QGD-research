# A / B / C decision audit — prior-art record (Options B and C)

Information only. No experiment was run, and nothing in the existing paper, its abstract, QGD-Δ, Stage 1 or Stage 2
was changed.

## 1. What was searched, and the limits

| Item | Value |
|---|---|
| New queries in this audit | 72: 56 in `scripts/abc_literature.py` and 16 "kill" queries in `scripts/abc_literature_supp.py` |
| Sources | arXiv API (all-field AND search), OpenAlex (full-text search), with Crossref as fallback when OpenAlex was rate-limited (1 query) |
| Unique records retrieved | 1,074 (raw records in `results/abc_literature.json` and `results/abc_literature_supp.json`) |
| Forward-citation check | 7 seed papers, 371 citing works retrieved through the OpenAlex `cites:` filter. Each title was checked against decision, stopping, ranking and certification keywords (`scripts/abc_forward_citations.py`, `results/abc_forward_citations.json`) |
| Screening depth | Every title was screened. About 35 abstracts were read (quoted or paraphrased below). **No full text was read.** |
| Earlier project records used | `STAGE3.md` §C.2 (30 coded papers, 4 read in full text), `STAGE4.md` §C.1 (27 coded records) and `analysis/STAGE3/STAGE3_LITERATURE_AUDIT.md` (2,610 records). They are marked "(earlier stage)" |
| Not searched | Google Scholar, Scopus, Web of Science, patent databases, theses repositories and conference proceedings without open APIs. arXiv returned 0 hits for several long multi-word queries because the API uses AND semantics, so those queries rely on OpenAlex |

**Consequence.** Every statement of the form "no retrieved study does X" is limited to this search. Where you see "no
study found", read it as weak evidence of absence, not as proof.

## 2. Option B — adaptive stopping and certification of quantum energy(-difference) estimation

Coding: **M** = methodological overlap; **S** = scientific-question overlap; H/M/L = high/medium/low.

| # | Work (id, year) | What it already solves | M | S | What it leaves open, relative to B |
|---|---|---|---|---|---|
| B-1 | **DRQR** (this repository's earlier stages: `STAGE2.md`–`STAGE4.md`, `THEOREM_MAP.md`; unpublished) | Top-k certification over a multi-fidelity ladder where every level is biased. It gives a three-state anytime δ-correct rule, an exact bias-floor converse, a per-candidate cost bound and NP-hardness of planning, all machine-checked in Lean | **H** | **H** | Realistic quantum estimators and calibrated bias bounds, the gap-law cost prediction, and any empirical test. It was itself audited as "LUCB/elimination on widened intervals; modest (N2)" (`STAGE3.md` §C.5) |
| B-2 | Decision Kernels for Quantum Error Mitigation (arXiv 2607.02888, 2026; abstract) | Shift-invariant decisions (argmin, ranking, **top-k filtering**) depend only on gaps. Decision risk under shared device noise; a fixed-allocation shot-level converse | M | **H** | **Fixed allocation.** No sequential stopping, no anytime validity and no bias-bounded unresolvable region |
| B-3 | Quantum Gambling: best-arm strategies for generator selection in adaptive VQE (arXiv 2509.14917; JCTC 2026, earlier stage) | Bandit elimination to save quantum measurements | **H** | L | A different decision (choosing an operator, not ordering molecules); no bias model |
| B-4 | Efficient ground-state energy estimation **and certification** on early fault-tolerant QCs (arXiv 2304.09827, 2023; journal version 2025; abstract) | Certifies that an estimated ground-state energy is within a stated tolerance of the true value | M | M | Certifies *accuracy*, not an *ordering decision*; no allocation across molecules |
| B-5 | Robust phase estimation for energy differences (2007.08697; PRL 2021) · Projective quantum phase-*difference* estimation (2307.09825) · Bayesian phase-difference estimation (PCCP 2021) | Direct estimation of energy gaps on a quantum computer | M | M | Fixed target precision, no decision-driven stopping. Forward citations (54 and 30 citing works) contain no decision or stopping work |
| B-6 | Adaptive Bayesian QPE (2303.01517; 2107.00196; 2407.06006; *Finite-field hyperpolarizability via adaptive Bayesian QPE*, 2026) | Adaptive experiment design for phase estimation with stopping by posterior width, with Heisenberg-limited variants | **H** (adaptivity) | L | The stopping target is *precision*, not a *decision*. Allocation is within one estimate, not across candidates |
| B-7 | Variance-based shot allocation: Shot-efficient ADAPT-VQE (2507.16879) · *Adaptive estimation of quantum observables* (Quantum 2023) · ShadowGrouping (2023/2025) | Allocate measurements across Hamiltonian terms to reach a target accuracy | M | L | Accuracy-targeted, within one energy |
| B-8 | Sequential quantum hypothesis/parameter testing (2104.14706; 2605.04915; **2608.01248** *Quantum sequential parameter testing*, 2026) | Sequential tests that stop as soon as the evidence meets an error tolerance. 2608.01248 determines one parameter to a tolerance by ruling out distant values | **H** (mechanism) | L | One parameter or state discrimination, no molecules, no ordering, no systematic bias |
| B-9 | Anytime-valid quantum state tomography (2601.20761) · SPARTA anytime-valid VQA scheduling (2511.19551) · anytime-valid QML claim auditing (2609.02781) | Confidence sequences in quantum workflows | M | L | Different targets (states, optimiser steps, classifier claims) |
| B-10 | Classical best-arm and ranking-and-selection with bias: Mukherjee 2111.07458; Ao 2601.21471; Poiani 2406.03033; Wang & You 2606.21889 (earlier stage, some in full text) | Partial-identification feasibility, two-point converses, multi-fidelity cost optimality | **H** | L | Not quantum; most assume an exact top level |
| B-11 | Error cancellation in differences: homodesmotic VQE (2603.12737) · AFQMC correlated sampling for reaction energies (1703.01545) | Shows that differential errors can be much smaller than absolute errors | L | M | No decision rule, no stopping |
| B-12 | *Measurements as a roadblock to near-term practical quantum advantage in chemistry* (PRR 2022) | Quantifies how large measurement counts are for chemistry energies | L | M (motivation) | Supports B's premise that measurement cost matters. Forward citations (126) contain no decision-driven stopping work |
| B-13 | Classical simulation of the FeMoco model to chemical accuracy (2601.04621, 2026; abstract) | Describes the strongly correlated ground-state problem as **"ranking many competing, but largely simple, states"**, finds several spin isomers degenerate to chemical accuracy, and does this classically | L | M | Supports the ordering framing, but weakens the "quantum is needed" premise for that flagship system |

**Narrowest defensible gap (B).** Among the retrieved records, none combines all of the following:
1. anytime-valid sequential stopping driven by an *ordering or top-k decision* (not by a precision target);
2. applied to *quantum* molecular energy estimators;
3. with an explicit, calibrated *systematic-bias floor* that separates "more shots will help" from "more shots
   cannot help";
4. with a pre-registered *cost law* comparing sampling-type (1/ε²) and phase-estimation-type (1/ε) estimators.

Each ingredient exists separately (B-1 to B-10). The repository's own DRQR (B-1) already covers (1) and (3) in
abstract form.

**Prior-art verdict (B): STRONGLY RELATED, not solved.** The problem is open as a *combination*. Methodological novelty
is low, because the mechanism is LUCB-type elimination with widened intervals.

## 3. Option C — candidate quantum-native problems

| Cand. | Problem | Closest prior work (retrieved) | What prior work already solved | What remains | Quantum necessity (audit judgement) | Verdict |
|---|---|---|---|---|---|---|
| **C-a** | Spin-state ordering (ground spin state, spin-crossover sign) of transition-metal complexes | SSE17 benchmark from experimental data (Chem. Sci. 2024); CASPT2/CC spin-state work (JCTC 2016, 2018); CASPT2 vs DFT on heme models (2010); VQE heme spin-state energetics (2504.08494); open-shell SQD for Co complexes (2607.16389); ML multireference diagnostics (2205.02879 and three related 2020 papers) | Benchmarks, method rankings, small-active-space quantum computations, and ML prediction of multireference character | Certifying the *ordering decision* under calibrated method bias. Identifying which orderings remain undecidable classically | **Conditional.** Needed only where the active space exceeds what DMRG/SHCI/AFQMC can handle; disputed (Nat. Commun. 2023 "Evaluating the evidence for exponential quantum advantage"; 2601.04621) | **Strongly related**; usable only in the decision-level form (C*) |
| C-b | Sign of the S1–T1 gap in inverted-gap (INVEST) emitters | Many classical studies: TD-DFT failure analysis (2020, 2022), ΔDFT (2024), O2BMP2 at ADC(3)/EOM-CCSD accuracy (2603.11891), PPP-model ultrafast screening (2024), screening descriptors (2025), "a vanishing myth?" (2023) | Accurate classical prediction and high-throughput screening | Little that is quantum-specific | **Weak.** Classical correlated methods already resolve the sign at relevant sizes | **Reject** (no quantum necessity) |
| C-c | Existence and topology of conical intersections through the Berry phase | *A hybrid quantum algorithm to detect conical intersections* (2304.06070; published 2024): the binary Berry phase tolerates bounded cumulative error, with a bounded sampling cost and verifiable success. Trapped-ion CI simulations and direct observation of geometric-phase interference (both Nat. Chem. 2023); CI on superconducting hardware (2402.12708, 2410.18910); SA-OO-VQE couplings (2009.11417, 2109.04576); a 259k-molecule CI dataset (2605.14287) | **The quantum-native decision version (a binary topological invariant with a certified sampling cost) is already published** | Scaling and chemical relevance beyond small systems | Same conditionality as C-a. For real Hamiltonians the Berry phase is also classically accessible wherever the wavefunction is | **Reject** (closest prior work solves the core decision problem) |
| C-d | Non-adiabatic dynamics on analog quantum simulators | Nat. Chem. 2023 (×2), 2401.15565, 2503.07388, 2604.19319 | Proof-of-principle analog and digital simulation of model vibronic systems | Chemically realistic scale | Plausible in principle. Classical MCTDH-type methods handle the model sizes studied | **Reject for this project** (hardware-dependent; very high entry cost) |
| C-e | Learning molecular properties from quantum data (shadows of prepared states) | Stage 3 C5 (2002.12925, 2412.09423, 2002.08953) | Learning from wavefunctions or shadows | Q-data advantage at a chemically meaningful scale | The mechanism is genuine, but infeasible at the relevant scale (Stage 3) | **Reject** (feasibility) |
| **C\*** (C-a + census) | **Decision-level quantum necessity:** for which chemically important spin-state *orderings* do the best classical methods fail to certify the order at a calibrated tolerance, and what quantum resources would certify them? | 2601.04621 (ranking framing, classical, FeMoco); Nat. Commun. 2023 evidence review (classical hardness of energies); SSE17 (reference data); Kulik-group MR diagnostics; P450 classical-vs-quantum resource estimates (2202.01244, earlier stage) | Classical hardness of *energies*; ranking framing for *one* system | A census of classical hardness defined on *decisions* rather than energies, across a benchmark set, with calibrated bias bounds | Quantum necessity is the **object of study**. It is demonstrated only by resource estimation, never by running a quantum method beyond classical reach | **Strongly related**; the selected C representative |

**Forward-citation check (C).**
* *A hybrid quantum algorithm to detect conical intersections*: 11 citing works, none on decision or certification.
* SSE17: 31 citing works, none matched.
* *Origin of the failure of DFT for inverted gaps*: 78 citing works; 3 keyword hits, all classical screening and
  benchmark papers.

## 4. Option A — novelty context (from earlier stages; not re-searched)

* Quantum-kernel Δ-learning of a semiempirical method is published (J. Chem. Phys. 2026, DOI 10.1063/5.0336022).
* arXiv 2509.09421 is very close to the QGD feature map.
* arXiv 2608.17750 feeds transverse-field-Ising dynamics features into a graph-pair model.
* Quantum conformal prediction under shot noise is published (2304.03398, 2511.18225).

Remaining distinct elements of A:
* the coupling of a quantum-dynamics feature map to graph-level conformal certification of isomer orderings;
* the matched mean-field / U = 0 / ND24 attribution design;
* the 20-draw robustness and finite-shot audits.

These are evaluation novelties, not method novelties (`analysis/STAGE2/STAGE2_LITERATURE_AUDIT.md`,
`analysis/STAGE3/STAGE3_LITERATURE_AUDIT.md`).
