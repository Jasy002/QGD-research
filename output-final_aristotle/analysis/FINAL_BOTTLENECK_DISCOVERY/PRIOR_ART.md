# PRIOR_ART — closest works and what they already solve

Search date 2026-10-02. FT = full text inspected in this operation (see SEARCH_LOG.md §3). Statements
marked FT were checked against the text; the others rest on the abstract or metadata only.

## 1. Closest works to the strongest near-candidate (V\* / E2E: quantum simulation of non-adiabatic molecular dynamics)

| # | Work | FT | What it already solves | What it does not do |
|---|---|---|---|---|
| 1 | Motlagh, Lang, Jain, …, Aspuru-Guzik, Arrazola, *Quantum algorithm for vibronic dynamics: case study on singlet fission solar cell design*, arXiv 2411.13669 (v3 2025) | FT | Product-formula algorithm for general vibronic Hamiltonians (any number of states / modes); the first Trotterisation beyond two states; resource estimates (6-state 21-mode anthracene dimer: 154 qubits, 2.76×10⁶ Toffoli for 100 fs; 4-state 246-mode anthracene–C₆₀: 1053 qubits, 2.66×10⁷ Toffoli); a materials-discovery workflow | No converged classical (ML-MCTDH/TTNS) comparison on its own instances; classical hardness is asserted through general references only |
| 2 | Eklund, Tikku, Sinnott, Huggins, Low, Berry, Kassal, *End-to-end simulation of chemical dynamics on a quantum computer*, arXiv 2603.19007 (2026) | FT | First end-to-end, bounded-error algorithm for dynamical observables (yields, rates) **without the Born–Oppenheimer approximation or a vibronic model**; exponentially faster initial-state preparation; resources for atmospheric photochemistry: 3 000–8 000 logical qubits, 10¹³–10¹⁶ Toffoli for a yield to ε = 0.095 | Far beyond near-term hardware; no classical benchmark at the target sizes |
| 3 | Kang, …, Beratan, Brown, *Seeking a quantum advantage with trapped-ion quantum simulations of condensed-phase chemical dynamics*, arXiv 2305.03156 (journal version not verified here) | FT | An operational definition of classical intractability for an observable O(t) up to time τ and accuracy ε; a comparison of noisy analog simulation against classical-digital methods for LVC-type models; identification of the regimes where classical methods are weakest (long times, intermediate coupling, beyond-LVC: anharmonic, nonlinear, dissipative) | No systematic molecular census and no decision-level output |
| 4 | *Quantum resource assay for the grid-based simulation of the photodynamics of pyrazine*, arXiv 2506.08609 (2025) | FT | Resource formulae validated by classical emulation; 17 qubits / depth O(10⁵) for a reduced model; ≥ 97 qubits / depth O(10⁶) for 24-mode pyrazine | Pyrazine 24-mode is classically solved by MCTDH (background knowledge), so it is a resource study, not a capability claim |
| 5 | *A further comparison of MPS and TTNS for nonadiabatic dynamics of exciton dissociation*, arXiv 2509.00456 (2025) | FT | **Classical counter-evidence**: on the P3HT:PCBM heterojunction model, discrepancies between tensor-network ansätze came from insufficient bond dimension; increasing it reduced the absolute population difference from 0.05 to 0.005 | It is a classical study, which is exactly why it weakens the quantum-necessity case |
| 6 | Janoš, …, Worth, Curchod, *Perspective on a challenge: predicting the photochemistry of cyclobutanone*, arXiv 2604.12749 (2026) | FT | 15 blind predictions from > 70 researchers; the challenge "underscored the impact of electronic-structure theory on the outcome of the excited-state dynamics and the need for its careful benchmarking" | Establishes that the dominant uncertainty is in the PES / electronic structure, i.e. the *model*, not the nuclear propagation |
| 7 | *Quantum algorithms for photoreactivity in cancer-targeted photosensitizers*, arXiv 2512.15889 (2025) | FT | Drug-relevant application (photodynamic therapy): absorption in the therapeutic window by threshold projection, ISC rates by evolution proxy plus vibronic dynamics, for BODIPY derivatives including heavy-atom / TM cases; 180–350 logical qubits, Toffoli depth 10⁷–10⁹ | Active-space based (11–45 orbitals), so it is subject to the active-space floor measured in Project 2 |
| 8 | Whitlow et al., *Quantum simulation of conical intersections using trapped ions*, Nat. Chem. 2023 (10.1038/s41557-023-01303-0; arXiv 2211.07319); Valahu et al., *Direct observation of geometric phase in dynamics around a conical intersection*, arXiv 2211.07320 | no | Analog hardware simulation of CI dynamics and geometric-phase interference | Model-scale systems |
| 9 | Ollitrault et al., PRL 125, 260511 (2020), *Nonadiabatic molecular quantum dynamics with quantum computers*; 2409.04427 (analog electron–nuclear dynamics, FT); 2512.20828 (bosonic encodings for vibronic models, FT); 2604.19319 (oracle-free Trotter algorithm for nonadiabatic dynamics, FT, abstract and summary) | partly | Digital, analog and bosonic algorithmic variants for the same problem class | — |

## 2. Closest works for the other finalists

| Work | FT | What it already solves |
|---|---|---|
| Seetharam et al., *Digital quantum simulation of NMR experiments*, arXiv 2109.13298 / Sci. Adv. 2023 | FT | Experimental digital NMR simulation; resource estimates for classically hard zero-field molecules; the role of intrinsic decoherence |
| Sels et al., *Quantum approximate Bayesian computation for NMR model inference*, arXiv 1910.14221 | no | Quantum-assisted inference of spin Hamiltonians from NMR data |
| *Prospects for NMR spectral prediction on fault-tolerant quantum computers*, arXiv 2406.09340 (2025) | FT | End-to-end FT resource analysis for ZULF NMR of natural products and small proteins (a few hundred logical qubits, < 10¹² T gates) |
| Google Quantum AI and collaborators, *Quantum computation of molecular geometry via many-body nuclear spin echoes*, arXiv 2510.19550 (2025); companion 2506.10191 | FT (2510.19550) | Measured OTOCs on molecules in liquid crystal, used to refine geometry and force-field models (toluene, dimethylbiphenyl) |
| Fomichev et al., *Simulating X-ray absorption spectroscopy … on a quantum computer*, arXiv 2405.11015; 2506.15784; logical QPE demonstration 2505.08612 | no | Spectroscopy as an FT application, up to a logical-qubit hardware demonstration |

## 3. Framing / baseline works (constrain every candidate)

| Work | FT | Relevance |
|---|---|---|
| Lee et al., *Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry*, arXiv 2208.02199 (Nat. Commun. 14, 1952, 2023) | FT | "we do not find evidence for the exponential scaling of classical heuristics in a set of relevant problems". This undercuts every ground-state route, consistent with Project 2 |
| Babbush et al., *Focus beyond quadratic speedups for error-corrected quantum advantage*, arXiv 2011.04149 (PRX Quantum 2021) | FT | "quadratic speedups will not enable quantum advantage on early generations of such fault-tolerant devices". This kills the sampling, free-energy, MD, docking-search and generic-optimisation routes |
| Santagati et al., *Drug design on quantum computers*, arXiv 2301.04114 (journal version not verified here) | FT | Binding affinity needs ≈ 1 kcal/mol; the bottleneck is the force field **and** ensemble sampling, and quantum electronic structure only addresses the first |
| Goings et al., arXiv 2202.01244 (P450), and arXiv 2609.16558 (SQD, Ti catalyst) | FT in the prior run | The precision-versus-model-error distinction is already published (the reason Project 2 is excluded) |
| Molecular docking on quantum annealers / neutral atoms: 2210.11401, 2405.06657, 2508.18147, 2608.19868 | no | The docking-search formulation is already explored, and it targets a non-bottleneck |

## 4. Novelty consequence

Within the literature searched (limits in SEARCH_LOG.md), every finalist's quantum mechanism is already
published for its problem class, and its central capability claim either:

- is published (E2E: 2603.19007; NMR: 2109.13298, 2406.09340, 2510.19550; PDT: 2512.15889); or
- reduces to a classical tensor-network study plus re-used quantum resource formulae (V\*), which is
  combination novelty.

No narrow novelty statement that also passes G5 and G9 could be formulated. This conclusion is
**PROVISIONAL**: patents, Google Scholar, Scopus and WoS were not searched, Semantic Scholar was
rate-limited, and forward citations of works 1–3 were not exhaustively enumerated.
