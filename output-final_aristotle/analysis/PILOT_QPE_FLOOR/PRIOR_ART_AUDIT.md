# Part I – Prior-art audit (full-text where possible)

Searched on 2026-10-01. Sources: arXiv API, OpenAlex (search and forward citations), Europe PMC
(full text and supplementary files of open-access articles). Every query and returned record is
logged in `results/lit_search.jsonl` and `results/lit_citers.jsonl`. Full texts were retrieved
from arxiv.org/pdf or Europe PMC and read with `pdftotext`. They are not redistributed here;
quotations are short and attributed.

## 1. What was actually read

| # | Work (verified identifier) | Access | Sections read |
|---|---|---|---|
| P1 | Bellonzi et al., *Feasibility of accelerating homogeneous catalyst discovery with fault-tolerant quantum computers*, arXiv:2406.06335 | full text | abstract, §2–5, App. B (algorithm performance model) |
| P2 | Goings et al., *Reliably assessing the electronic structure of cytochrome P450 on today's classical computers and tomorrow's quantum computers*, arXiv:2202.01244 (PNAS 2022) | full text | all main text, App. C–E |
| P3 | Lin et al., *Tailored coupled cluster method with sample-based quantum diagonalization: … titanium-based metallocene …*, arXiv:2609.16558v2 | full text | all, incl. App. A.2–A.5 tables |
| P4 | Scavino, *Decision Kernels for Quantum Error Mitigation …*, arXiv:2607.02888 | full text | §1–3, §6–7, limitations |
| P5 | Huang & Izmaylov, *Quantum Gambling: Best-Arm Strategies for Generator Selection …*, arXiv:2509.14917 | full text | all |
| P6 | Russo et al., *Evaluating energy differences on a quantum computer with robust phase estimation*, arXiv:2007.08697 | full text | main text, supplement (searched) |
| P7 | Castaldo & Reiher, *Utility-scale quantum computational chemistry*, arXiv:2603.19081 | full text | §on correlation classes / dynamic correlation |
| P8 | Radoń et al., *Performance of quantum chemistry methods for … spin-state energetics … (SSE17)*, Chem. Sci. 15, 20189 (2024), doi:10.1039/d4sc05471g | full text and ESI (CC BY 3.0) | Table 1, §2.2.3, §3, ESI Table S17 |
| P9 | Reiher, *Molecule-specific uncertainty quantification in quantum chemical studies*, arXiv:2109.03732 | full text | §9–10 |
| P10 | Simm & Reiher, *Systematic error estimation for chemical reaction energies*, arXiv:1603.08557 | full text (abstract and intro read) | abstract, §1 |
| P11 | Ollitrault et al., *Improving the runtime of quantum phase estimation for chemistry through basis set optimization*, arXiv:2509.05733 | full text (abstract and intro read) | abstract, §1 |
| P12 | Gu et al., *Validation of quantum computing for transition metal oxide-based automotive catalysis*, arXiv:2512.19778 | full text (searched) | abstract, methods |
| P13 | Lee et al., *Is there evidence for exponential quantum advantage in quantum chemistry?*, arXiv:2208.02199 | full text (abstract and intro read) | abstract, state-preparation sections |
| P14 | Reiher et al., *Elucidating reaction mechanisms on quantum computers*, arXiv:1605.03590 | full text (searched) | error-budget section |
| P15 | Wang et al., *Efficient ground-state energy estimation and certification on early fault-tolerant quantum computers*, arXiv:2304.09827 | abstract and intro | – |
| P16 | Gundlach et al., *Quantum advantage in computational chemistry?*, arXiv:2508.20972 | abstract | – |
| – | Adaptive/iterative QPE background: Kitaev quant-ph/9511026; Svore–Hastings–Freedman 1304.0741; Wiebe–Granade 1508.00869; Kimmel–Low–Yoder 1502.02677; Lin–Tong 2102.11340; Ding–Lin 2211.11973 | identifiers and titles verified, full texts **not** inspected | – |

Searched but **not accessed**: the Faraday Discussion by Proppe, Husch, Simm & Reiher
(*Uncertainty quantification for quantum chemical models of complex reaction networks*, 2016,
doi:10.1039/c6fd00144k). The publisher blocked automated download and no open-access copy was
found, so it is **not verified**. Google Scholar, Scopus, Web of Science and patent databases
were not reachable. Patents were **not searched**.

Forward citations: OpenAlex lists 134 works citing the PNAS version of P2 and 3 citing P1. All
134 + 3 titles were screened by title only. Relevant ones were followed up: P7, P11, P15, P16.
A 2026 data record ("Variational energies and spin diagnostics for P450 Compound I across three
active spaces, CAS(17,15)–CAS(33,31)", Zenodo) suggests ongoing Cpd I work; no associated paper
was found.

## 2. Corrections to earlier project documents

Full-text reading changes two earlier claims. They are stated here so they are not repeated.

1. **arXiv:2609.16558 does not demonstrate a "systematic error floor" for QPE.**
   * It uses SQD on IBM hardware, not QPE.
   * It studies one decision, T3(+C₂H₄) vs T4. The relative energy is ΔE = 0.0266 Ha
     (≈16.7 kcal/mol) at TCC(T)/30 orbitals (Table A4).
   * SQD-only relative energies move from 0.01789 to 0.02670 to 0.02801 Ha over 20/25/30
     orbitals, a spread of about 6 kcal/mol, because static-only active-space energies do not
     converge.
   * TCC/TCC(T), which add dynamic correlation classically, change by only 0.00022/0.00041 Ha
     between 25 and 30 orbitals.
   * The authors report a CCSD(T) vs SQD-TCC(T) difference above 1 kcal/mol.
   * This supports "active-space-only energies are not converged; dynamic correlation is
     required". It does **not** define, calibrate or test a decision floor. The 16.7 kcal/mol
     margin is far above every spread they report, so the decision is not marginal in any
     treatment they tabulate.
2. **arXiv:2202.01244 already gives the clearest published instance of "g ≤ b: no quantum
   precision helps".**
   * Doublet–quartet gap of Cpd I: 0.02 kcal/mol (DMRG, 43-orbital G space).
   * The authors write that NEVPT2 "is not accurate enough to resolve the doublet and quartet
     states".
   * They also write that the protein model, dielectric and ligand model "can easily shift the
     energies by enough to change the qualitative result".
   * They conclude that "reliable identification of the lowest spin state of Cpd I as it
     appears in most experiments is not feasible".
   * The sextet lies 42.7 kcal/mol higher, and CCSD(T) and DMRG agree within 0.1 kcal/mol for
     sextet and quartet. That decision is classically settled.

## 3. Per-paper answers to questions A–K

(A) problem; (B) output; (C) explicit error floor; (D) separates precision error from
model/systematic error; (E) classifies decisions by margin vs floor; (F) adapts quantum
precision to the decision; (G) stops when settled; (H) adaptive quantum vs adaptive classical
under the same guarantee; (I) population census of classically unresolved decisions; (J)
confidence/coverage for the decision guarantee; (K) quantum resource cost.

**P1 Bellonzi 2024**
* A: Feasibility of FTQC for N₂-fixation homogeneous catalysts (utility, classical hardness,
  quantum cost).
* B: Toffoli, qubit and runtime estimates per Hamiltonian; DMRG cost extrapolations; utility in $.
* C: No. Accuracy target ε = 1.6 mHa "chemical accuracy".
* D: Only the algorithmic part. App. B bounds the deviation of QPE "from the true ground state
  energy of the active space Hamiltonian"; active-space model error is not quantified.
* E: No.
* F: No; ε is fixed.
* G: No.
* H: No. DMRG is extrapolated to chemical accuracy; this is cost-per-energy, not per-decision.
* I: No.
* J: Failure probability δ = 0.01, for the algorithmic error only.
* K: Yes.

**P2 Goings 2022**
* A: Cpd I spin-state ordering; a classical–quantum advantage boundary for runtime.
* B: CCSD(T) and DMRG(+NEVPT2) spin gaps for active spaces up to 58 orbitals; THC/DF QPE
  Toffoli counts and runtimes.
* C: No formal floor. Qualitatively identifies residual NEVPT2 and environment uncertainty.
* D: Qualitatively yes: active space, dynamic correlation and environment are separated in the
  discussion. Not quantified as a floor.
* E: Implicitly, for one decision ("not feasible" to identify the lowest spin state); no
  formal classes.
* F: No; 1 mHa target.
* G: No.
* H: No. DMRG runtime vs QPE runtime for ground-state energies at fixed accuracy.
* I: No; one system, four heme models.
* J: DMRG extrapolation errors by an empirical rule.
* K: Yes.

**P3 Lin 2026 (Ti catalyst)**
* A: SQD + tailored CC for one selectivity-determining TS pair.
* B: SQD, TCC and TCC(T) relative energies vs active space (20–30 orbitals).
* C: No.
* D: Partly. SQD statistical error (≈10⁻⁵ Ha from seeds and shots) is separated from
  active-space dependence and missing dynamic correlation.
* E: No.
* F: No.
* G: No.
* H: No.
* I: No.
* J: No.
* K: Classical wall time only; no fault-tolerant cost.

**P4 Scavino 2026 (QEM decision kernels)**
* A: When QEM accuracy gains fail to improve downstream argmin/ranking decisions.
* B: Theory of the residual gap law, Gaussian decision-risk formulas, Aer simulations.
* C: Partly. Deterministic bias is absorbed into an "effective margin" μ = Δ + La. Non-vanishing
  drift or model uncertainty is called "a source of an irreducible decision-risk floor".
* D: Yes (bias vs finite-shot variance), but for QEM bias, not active-space or chemistry
  model error.
* E: Partly; effective margins can be positive or negative.
* F: No. Fixed non-adaptive allocation. Adaptive allocation and stopping are explicitly listed
  as open ("require a separate adaptive theory").
* G: No.
* H: No.
* I: No.
* J: Risk formulas under a Gaussian surrogate.
* K: Shot overheads.

**P5 Huang & Izmaylov 2025**
* A: Generator selection in ADAPT-VQE as best-arm identification.
* B: Measurement savings from successive elimination.
* C, D, E: No.
* F: Yes; measurements are allocated adaptively.
* G: Yes; elimination with confidence radii.
* H, I: No.
* J: Confidence radii (heuristic schedule).
* K: Measurement counts.

**P6 Russo 2020**
* A: Robust phase estimation adapted to energy differences.
* B: Experimental energy differences (IBM device).
* C: No.
* D: Algorithmic error only.
* E: No.
* F: No; RPE is described as "a nonadaptive phase estimation protocol".
* G: No.
* H, I: No.
* J: RPE error bounds.
* K: Gate and CNOT counts.

**P7 Castaldo & Reiher 2026**
* A: Perspective on utility-scale quantum chemistry.
* B: Arguments and a correlation-class categorisation: class 0 single-reference; class 1 small
  active space; class 2 large active space, the "ultimate targets".
* C: No.
* D: Yes, explicitly. QPE delivers "energies of controllable accuracy in a given orbital space".
  Dynamic correlation "will be a mandatory separate step for quantitative predictions".
* E: Classification by correlation class, not by margin vs floor.
* F, G, H, I: No.
* J: Cites UQ work (P9, P10, Proppe 2016).
* K: Discusses comparison with CCSD(T) runtimes.

**P8 Radoń 2024 (SSE17)**
* A: Benchmark of quantum-chemistry methods for transition-metal spin-state energetics,
  referenced to experiment.
* B: Per-complex errors of 11 wave-function methods and 32 DFT methods.
* C: Empirical error statistics per method. CCSD(T): MAE 1.5, max 3.5 kcal/mol. CASPT2: MAE
  4.1, max 7.3. MRCI+Q: max 7–9. The references themselves have "intrinsic errors, possibly
  1–3 kcal mol⁻¹".
* D: No QPE. Distinguishes the reference uncertainty from method error.
* E: No.
* F, G, H: No.
* I: A 17-decision population, but not framed as "unresolved decisions".
* J: No.
* K: No.

**P9 / P10 Reiher; Simm & Reiher**
* A: System-specific uncertainty quantification for quantum-chemical predictions; Bayesian
  error bars for reaction energies.
* B: Confidence intervals and the recommendation of "benchmarking upon request" with "selective
  and directed refinement".
* C: Yes, for classical models (Bayesian error estimates).
* D: Model uncertainty is the topic; no QPE.
* E: Not as margin classes. P10 propagates uncertainty to reaction energies only.
* F: No.
* G: Not found.
* H: No.
* I: No.
* J: Bayesian intervals (model-based, not distribution-free).
* K: No.

**P11 Ollitrault 2025**
* A: Lowering QPE cost (λ) while adding dynamic correlation through basis and FNO choices.
* B: λ and orbital-count reductions on 58 molecules and N₂.
* C: No.
* D: Yes in substance. Active-space truncation limits accuracy; the remedy proposed is a better
  orbital basis.
* E–J: No.
* K: Yes (λ).

**P12 Gu 2025**
* QPE resource estimates for TM oxides and a Pd-zeolite fragment, studied against active-space
  size, basis quality and phase-estimation error.
* Uses CASSCF/NEVPT2 for validation.
* D: partly. C, E–J: no. K: yes.

**P13–P16**
* P13: questions exponential quantum advantage in ground-state chemistry (state preparation;
  classical heuristics).
* P14: FeMoco resource estimates with a 0.1 mHa total budget for the active space (uniform
  precision).
* P15: algorithmic certification of the ground-state energy of a *given* Hamiltonian; no model
  floor.
* P16: decades-long horizon before quantum beats classical in many chemistry regimes.
* None has a decision-level floor or adaptive stopping.

## 4. Overlap matrix

✓ = present, ◐ = partial or qualitative, ✗ = absent (in the parts read).

| Paper | Error floor | Decision regime (margin vs floor) | Adaptive quantum | Adaptive classical | Stopping | Population census | Cost model | Formal guarantee | Main difference from the question under test |
|---|---|---|---|---|---|---|---|---|---|
| P1 Bellonzi 2024 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (Toffoli, runtime, $) | ◐ (δ for QPE algorithmic error) | per-energy, fixed 1.6 mHa; no model floor; no decisions |
| P2 Goings 2022 | ◐ (qualitative) | ◐ (one decision declared unresolvable) | ✗ | ✗ | ✗ | ✗ | ✓ | ◐ (DMRG extrapolation rule) | one system; uniform 1 mHa; runtime boundary, not decision-level |
| P3 Lin 2026 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ◐ (classical wall time) | ✗ | SQD, one decision with 16.7 kcal/mol margin; shows active-space non-convergence |
| P4 Scavino 2026 | ◐ (bias → effective margin; "irreducible decision-risk floor") | ◐ | ✗ (fixed allocation; adaptivity left open) | ✗ | ✗ | ✗ | ◐ (shots) | ◐ (Gaussian risk) | QEM/NISQ, not FT-QPE; not chemistry model error |
| P5 Huang & Izmaylov 2025 | ✗ | ✗ | ✓ (measurement allocation) | ✗ | ✓ | ✗ | ◐ | ◐ | different decision (generator choice), no floor |
| P6 Russo 2020 | ✗ | ✗ | ✗ (non-adaptive RPE) | ✗ | ✗ | ✗ | ◐ | ◐ | energy differences, but no decision rule |
| P7 Castaldo & Reiher 2026 | ◐ (QPE accurate only "in a given orbital space") | ◐ (correlation classes) | ✗ | ✗ | ✗ | ✗ | ◐ | ✗ | perspective; no experiment |
| P8 SSE17 2024 | ✓ (empirical, per method, vs experiment) | ✗ | ✗ | ✗ | ✗ | ◐ (17 decisions) | ✗ | ✗ | classical benchmark only |
| P9/P10 Reiher UQ | ✓ (Bayesian, classical) | ◐ | ✗ | ◐ (refinement on request) | ✗ | ✗ | ✗ | ◐ (Bayesian) | classical UQ; no quantum, no stopping rule |
| P11 Ollitrault 2025 | ◐ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (λ) | ✗ | cost reduction to include dynamic correlation |
| P12 Gu 2025 | ◐ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | resource sensitivity to active space and basis |
| Adaptive/iterative QPE (Kitaev; SHF; Wiebe–Granade; Lin–Tong; Ding–Lin) | ✗ | ✗ | ✓ (precision schedules) | ✗ | ◐ (stop at target precision) | ✗ | ✓ | ✓ (algorithmic) | generic: precision on one eigenvalue, no decision or model floor (titles only) |

KC5 count (core elements i–v: explicit floor, margin-vs-floor classes, adaptive quantum with
stopping, adaptive-classical comparison under the same guarantee, census). No paper has more
than 2 full ✓; the highest combined counts are P4 (≈2 partial) and P9/P10 (1 ✓ + 2 ◐).
**KC5 does not fire.**

## 5. Part II – Already done / partly done / not found

**Already done**
* The distinction "QPE gives the exact answer only inside the chosen orbital space; dynamic
  correlation outside it is a separate, mandatory step" is stated explicitly (P7) and acted on
  (P2, P3, P11, P12). The precision-vs-model-error distinction is **established knowledge**,
  not a new idea.
* Single-decision demonstrations that a decision can be unresolvable for model reasons
  regardless of precision (P2, Cpd I doublet/quartet).
* Uniform-precision fault-tolerant cost estimates at "chemical accuracy" (P1, P2, P12, P14).
* Empirical method error statistics against experiment for TM spin states (P8). Classical
  Bayesian/system-specific UQ (P9, P10).
* Decision-level reformulation of quantum estimation, in which decisions depend on gaps and
  bias shifts the effective margin (P4). Adaptive measurement allocation with elimination for a
  quantum-chemistry selection task (P5). Adaptive/Heisenberg-limited phase-estimation
  schedules (algorithmic literature).

**Partly done**
* A floor for the *quantum* treatment (exact active-space energy) is discussed qualitatively but
  not calibrated, in P2, P3, P7 and P11.
* Decision regimes defined by margin vs bias, in P4 for QEM bias only, with fixed allocation.

**Not found (within the search)**
* A calibrated floor for QPE-on-active-space energy *differences*, combined with
  margin-vs-floor decision classes, an adaptive QPE stopping rule, an equally adaptive classical
  ladder under the same certification rule, and a census with confidence intervals on a defined
  decision population.

## 6. Narrowest defensible novelty statement (provisional)

"Within the literature searched (arXiv, OpenAlex and Europe PMC, 2026-10-01; 16 works inspected
in full text or in part, plus 137 forward-citation titles; patents not searched), we did not
identify a study that simultaneously
(X) calibrates an empirical error floor for the energy *difference* returned by exact
active-space phase estimation,
(Y) uses that floor in a sign-certification rule that stops adaptive QPE when a decision is
settled or provably floor-limited, and
(Z) compares this, decision by decision, with an adaptive classical method ladder certified by
the same rule, reporting the fraction of decisions that only the quantum treatment settles."

**Status: PROVISIONAL.**
* The Proppe 2016 Faraday Discussion could not be verified.
* Patents were not searched.
* Scholar/Scopus/WoS were not available.
* The generic adaptive-QPE papers were checked by title only.

The novelty is in how the elements are combined. Each element exists separately: (X) is a
standard benchmark-error statistic, (Y) is a textbook confidence-interval stopping rule, and
(Z) is a benchmarking protocol.
