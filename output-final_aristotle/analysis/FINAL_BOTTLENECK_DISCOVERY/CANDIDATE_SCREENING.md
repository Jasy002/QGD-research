# CANDIDATE_SCREENING — bottleneck first, quantum second

This is the internal audit trail. Following the brief, the final output (FINAL_DECISION.md) names one
candidate or NO-GO. Nothing here is a recommended list of ideas.

Gate numbering (from the NO-GO rule):
G1 important bottleneck · G2 genuinely unresolved · G3 documented classical limitation ·
G4 mechanistic quantum contribution · G5 non-cosmetic quantum necessity · G6 defensible novelty ·
G7 strong classical control · G8 feasible proof of concept · G9 measurable scientific utility ·
G10 falsifiable kill criterion.

Excluded at the start by instruction: QGD-Δ in any form, and adaptive QPE with an error floor
(Project 2), including relabelled versions such as "QPE census for spin states / barriers / excited-state ordering".

---

## Part I–III screen: areas A–Z (+ spectroscopy)

Columns: decided quantity · what actually limits prediction (failure type) · is that documented ·
candidate quantum mechanism · first gate failed.

| Area | Decided quantity | Limiting factor (type) | Documented? | Quantum mechanism | Verdict |
|---|---|---|---|---|---|
| A Drug discovery (pipeline) | hit/lead choice | mainly data, ADMET, biology; physics only in sub-steps | yes (Santagati et al. 2301.04114: affinity needs ≈1 kcal/mol, limited by force fields **and sampling**) | none acts on the pipeline as a whole | **G4**: no mechanism at pipeline level; reduces to the sub-areas below |
| B Property prediction | ML property | data scarcity, distribution shift (representation / data) | yes | QML | **G4/G5**: a learning-data bottleneck; no quantum resource addresses missing labels (QGD-Δ Stage 2 already measured ≈0 quantum contribution) |
| C Protein–ligand interaction | interaction energy | force-field error; QM size (approximation + size) | yes | QPE/VQE on fragments | **G9**: fragment energies feed a sampling-dominated free energy; Project 2 floor logic applies to the fragment |
| D Docking | pose/score | scoring-function error (model error), not search | yes | QAOA / annealing on subgraph-isomorphism formulations (2210.11401, 2405.06657, 2508.18147) | **G3/G4**: the search is not the documented bottleneck; quantum optimisation targets the wrong failure |
| E Binding free energy | ΔG_bind | conformational sampling + force field | yes | amplitude estimation / quantum MCMC | **G5**: at best quadratic speedup on sampling, which does not survive error-correction overhead (Babbush et al. 2011.04149) |
| F Reaction prediction | major product | DFT error on competing barriers; conformers | yes | QPE on TS energies | **excluded** (Project 2 family: barrier-ordering decisions with an active-space floor) |
| G Pathway selection | network route | combinatorial exploration + energy accuracy | yes | quantum search | **G4**: Grover-type gain is quadratic (G5 again); energy accuracy is Project 2 |
| H Transition states | barrier | multireference character at TS | yes | QPE | **excluded** (Project 2 family) |
| I Strong correlation | ground-state energy | static correlation in large active spaces | partly; Lee et al. (2208.02199) find **no evidence** of exponential classical cost in relevant cases | QPE | **G3/G5**, and Project 2 family |
| J Transition-metal chemistry | spin/redox energetics | multireference + dynamic correlation | yes | QPE | **excluded** (Project 2 measured 0/20 quantum-only decisions) |
| K Spin-state ordering | ΔE_HL sign | as J | yes (SSE17) | QPE | **excluded** (Project 2) |
| L Photochemistry | product yield, time scales | **electronic-structure method** dominates the spread of predictions (cyclobutanone challenge, 2604.12749) | yes | full dynamics simulation | carried forward → finalist **V\*** and **E2E** |
| M Non-adiabatic dynamics | populations, branching | worst-case exponential nuclear wavefunction; approximate trajectory methods lose coherence | yes (2411.13669, 2603.19007, 2305.03156) | Hamiltonian simulation (Trotter / qubitization), analog bosonic simulators | carried forward → finalist **V\*** |
| N Conical intersections | geometric-phase effects, CI location | as M | yes | analog trapped-ion simulation (Whitlow et al. Nat. Chem. 2023; Valahu et al. 2211.07320); CI detection (2304.06070, 2402.12708) | **G6**: already demonstrated on hardware; detection version published |
| O Excited states | state ordering | double-excitation / CT failure of TDDFT | yes | multi-eigenvalue QPE | **excluded** (Project 2 family, with excited states) |
| P Charge / energy transfer | transfer rate, yield | HEOM cost at low T, many sites, structured baths | yes (general) | open-system quantum simulation (2101.06879, 2106.12882, 2502.18426) | **G6/G8**: many algorithm papers; classical HEOM / tensor-network baths are strong; no documented molecular decision that fails classically was found |
| Q Proton / electron transfer | rate, KIE | nuclear quantum effects + PES | yes | grid dynamics | **G5**: path-integral / NEO methods are adequate at the relevant sizes; the residual bottleneck is the PES (floor) |
| R Catalysis | activity / selectivity | DFT error; multireference active sites | yes | QPE resource estimates (2406.06335, FeMoco papers) | **excluded** (Project 2 family) |
| S Enzyme chemistry | mechanism / barrier | QM/MM size + correlation | yes (P450, 2202.01244) | QPE | **excluded** (Project 2 family; 2202.01244 already shows the 0.02 kcal/mol unresolvable gap) |
| T Molecular dynamics | rare events | timescale gap (sampling) | yes | quantum walk / quantum MCMC | **G5**: quadratic at best (2011.04149); classical enhanced sampling and ML collective variables advance faster |
| U Free energies | ΔF | sampling variance | yes | amplitude estimation | **G5** (same as E/T) |
| V Solvation | ΔG_solv | continuum-model error, explicit sampling | yes | VQE + PCM | **G4**: the error is in the solvent model and sampling, not in the electronic solver |
| W Electronic structure | E₀ | as I | as I | QPE | **excluded** (Project 2) |
| X Multireference | MR energies | intruder states, active-space choice | yes | QPE + perturbation theory | **excluded** (Project 2: active-space floor 5.31 kcal/mol vs NEVPT2 1.79) |
| Y Periodic / interfaces | adsorption energy | DFT error for correlated oxides; embedding | yes | embedding + QPE | **G9**: embedding floor (same structure as Project 2) |
| Z Molecular optimisation | design objective | objective function is a cheap surrogate; search is not the bottleneck | yes | QAOA / quantum generative models | **G3/G4**: no documented hardness of the search that a quantum resource addresses |
| SP-1 NMR spin dynamics (ZULF, strongly coupled spins) | spectrum → structure | 2^N spin Liouville space when spins are strongly coupled | yes (2109.13298, 2406.09340) | qubitized spin dynamics; the Hamiltonian is known to experimental precision (**no model floor**) | carried forward → finalist **NMR** |
| SP-2 Vibrational spectra | anharmonic levels | VSCF/VCI size | yes | QPE / Trotter on vibrational Hamiltonians (2009.05066, 1907/2204 works) | **G6**: well populated; classical VCI/VDMRG strong |
| SP-3 X-ray absorption | XAS spectrum | core-excited correlation | yes | time-domain QPE (2405.11015, 2506.15784, logical demo 2505.08612) | **G6**: occupied up to a logical-qubit hardware demonstration |
| Drug PDT photosensitizers | absorption + ISC rate | heavy-atom / TM multireference + SOC | yes | QPE + evolution proxy + vibronic dynamics (2512.15889) | finalist **PDT** |

**Pattern observed in the screen (stated before the finalist audit).** Almost every electronic-structure
route reduces to "exact solution of a model Hamiltonian whose parameterisation error dominates the
decision". Project 2 measured exactly that failure (0/20 quantum-only decisions). The only places where a
quantum mechanism is *structurally* different are:

1. **real-time dynamics**: the initial state is easy to prepare, there is no ground-state overlap problem,
   and the simulation error can be bounded; or
2. **Hamiltonians known to experimental precision**: nuclear-spin NMR.

The four finalists below are exactly these places.

---

## Part IV–VI: finalist audit

### Finalist V\*: classical-convergence boundary of non-adiabatic branching observables in vibronic models

*Question as drafted:* for which molecular vibronic Hamiltonians (anharmonic, many states, long times)
does the cost of converging a decision-relevant observable classically (e.g. a branching ratio or yield to
±0.05, using ML-MCTDH / TTNS / MPS) grow exponentially, while Trotterised quantum simulation has
polynomial cost? The aim was a census of the classical–quantum boundary for photophysical decisions.

| Gate | Finding | Evidence |
|---|---|---|
| G1 | Pass: photophysics and photochemistry decisions matter (solar materials, phototoxicity, PDT) | 2411.13669, 2512.15889 |
| G2 | **Partial**: Kang et al. define classical intractability *per observable and accuracy ε* and already identify the weakest classical regimes (long times, intermediate coupling, beyond-LVC models) | 2305.03156 (full text) |
| G3 | **Partial / weak**: worst-case exponential scaling is stated (2603.19007, 2411.13669), but the closest classical study found that MPS/TTNS discrepancies on a heterojunction exciton-dissociation model came from *insufficient bond dimension* and shrank from 0.05 to 0.005 absolute when it was increased. No molecular class with a documented, decision-relevant failure of converged tensor networks was found | 2509.00456 (full text) |
| G4 | Pass: Hamiltonian simulation with an easy initial state (Franck–Condon wavepacket) and bounded Trotter / qubitization error is a concrete mechanism | 2411.13669, 2603.19007 |
| G5 | **Fail**: in every regime the researcher can test (classical simulation), the classical baseline reproduces the result *by construction*. The quantum role exists only in extrapolation, at ≈10⁶–10⁷ Toffoli for vibronic models (2411.13669; 2506.08609: ≥97 qubits, depth O(10⁶) for 24-mode pyrazine), and that model class is the one where tensor networks currently converge | full texts |
| G6 | **Fail**: algorithm (Motlagh 2024), resource assay validated by classical emulation (2506.08609), regime identification (Kang 2023), bosonic encodings (2512.20828), analog hardware (Whitlow 2023, 2409.04427) and drug-related application (2512.15889) all exist. What remains is "a tensor-network bond-dimension census" (a classical study) plus re-used quantum resource formulae, i.e. **combination novelty** | PRIOR_ART.md |
| G7 | Pass: ML-MCTDH, TTNS/MPS (e.g. Renormalizer), surface hopping as an approximate control | 2509.00456 |
| G8 | Partial: the classical half is feasible; the quantum half is only resource counting | — |
| G9 | **Fail**: the vibronic model is parameterised by classical electronic structure. The cyclobutanone challenge (15 predictions, >70 researchers) concluded that the electronic-structure method strongly drives the outcome of the excited-state dynamics. An exactly propagated vibronic model inherits that error, so this is **the Project 2 floor transplanted to dynamics** | 2604.12749 (full text) |
| G10 | Pass: a kill criterion is definable (e.g. the TTNS bond dimension needed for ±0.05 grows polynomially → H0) | — |

**Verdict: REJECT** (G5, G6 and G9 fail; G3 is weak).

### Finalist E2E: model-free (non-Born–Oppenheimer) photochemical yields with bounded error

This removes the G9 floor of V\*: electrons and nuclei are treated together in first quantization, with
no vibronic model.

- **Prior art: decisive.** Eklund, Tikku, Sinnott, Huggins, Low, Berry, Kassal (arXiv 2603.19007, 2026)
  give exactly this: an end-to-end algorithm with bounded error (state preparation, qubitization,
  amplitude-estimated reaction yields and rates), with resource estimates for atmospheric photochemistry.
- **Feasibility.** 3 000–8 000 logical qubits and 10¹³–10¹⁶ Toffoli gates for a yield to ±0.095
  (from the full text). The central claim cannot be tested with classical simulation at a scale where it
  matters (G8), and the user has no fault-tolerant hardware.

**Verdict: REJECT** (G6, G8).

### Finalist NMR: spectra of strongly coupled nuclear-spin systems (ZULF / OTOC)

This is structurally the most attractive finalist: the spin Hamiltonian (shifts, J and dipolar couplings)
is known to experimental precision, so there is no model floor, and spins map one-to-one onto qubits.

- **Prior art: dense and recent.**
  - Seetharam et al. (2109.13298; Sci. Adv. 2023): digital simulation, hardware demonstration, argument
    for classically hard ZULF molecules.
  - Sels et al. (1910.14221): quantum approximate Bayesian computation for NMR inference.
  - 2406.09340: fault-tolerant resource estimates for natural products and small proteins, at a few
    hundred logical qubits and < 10¹² T gates.
  - 2510.19550 (Google Quantum AI, 2025): many-body nuclear spin echoes (OTOCs) used for molecular
    geometry learning, with experiments.
- **Classical counter** (background, not retrieved in this search): restricted-state-space liquid-state
  NMR simulation scales polynomially for weakly coupled, relaxing spin systems. The hard regime is
  limited to strongly coupled / ZULF / solid-state cases, which the papers above already target.
- **Drug-discovery decision.** Structure elucidation by routine high-field NMR is not classically
  bottlenecked by spin simulation (background knowledge), so G9 is weak for the user's domain.

**Verdict: REJECT** (G6; G9 weak).

### Finalist PDT: photosensitizer selection for photodynamic therapy (drug-discovery link)

- **Prior art.** 2512.15889 (2025) already applies fault-tolerant algorithms (threshold projection for
  absorption, evolution proxy and vibronic dynamics for ISC rates) to BODIPY photosensitizers, including
  heavy-atom and transition-metal cases, with resource estimates (180–350 logical qubits, 10⁷–10⁹
  Toffoli depth).
- **Mechanism.** The method works on active spaces of 11–45 orbitals, so the Project 2 active-space floor
  applies again to the absorption-window and ISC decisions (G9). A variant that "adds decision
  certification" would be combination novelty with the excluded Project 2 machinery.

**Verdict: REJECT** (G6, G9, and overlap with the excluded Project 2).

---

## Part VI summary: quantum-necessity matrix of the finalists

| Finalist | Can classical reproduce the claim in the testable regime? | Does a quantum role remain? | Gates failed |
|---|---|---|---|
| V\* | yes (TN/ML-MCTDH converge; extrapolated quantum claim only) | only as resource formulae (already published) | G5, G6, G9 |
| E2E | not testable classically at scale | yes in principle, but it is published and needs 10¹³–10¹⁶ Toffoli | G6, G8 |
| NMR | yes for most practical spectra; hard ZULF cases are targeted by existing work | yes, but occupied | G6, (G9) |
| PDT | the active-space floor dominates | exact active-space solution, i.e. the Project 2 failure mode | G6, G9 |

No finalist passes all ten gates, so the NO-GO rule applies.
