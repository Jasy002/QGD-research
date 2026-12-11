# Breakthrough mission — prior-art record

Information only. No experiment was run. The existing paper, its submitted abstract, QGD-Δ, Stage 1, Stage 2 and all
earlier results and code are unchanged.

## 1. What was searched, and the limits

| Item | Value |
|---|---|
| Queries in this mission | 112. That is 58 broad scan and lead-candidate queries (`scripts/bt_literature.py`), 38 adversarial "kill" queries (`scripts/bt_kill_search.py`: 28 arXiv phrase queries and 10 OpenAlex queries) and 16 third-round kill queries on the narrowest claim (`scripts/bt_kill_search2.py`) |
| Sources | arXiv API (all-field AND search and `abs:"phrase"` search) and OpenAlex (full-text search, with abstracts reconstructed) |
| Unique records retrieved | 595 (by title), stored with abstracts in `results/bt_*.json` |
| Forward-citation check | 5 seed works, 348 citing works retrieved through the OpenAlex `cites:` filter, with titles keyword-screened (`results/bt_kill_search.json`, key `forward`). One caveat: for the P450 seed, OpenAlex resolved the title to the paper's **data record** (7 citing works), not the paper itself. The forward-citation coverage of that seed is therefore weak |
| Records from earlier stages reused | `analysis/STAGE3/STAGE3_LITERATURE_AUDIT.md` (2,610 records) and `analysis/DECISION_AUDIT/ABC_LITERATURE_AUDIT.md` (1,074 records plus 371 citing works). Items taken from these are marked "(earlier stage)" |
| Screening depth | Every title was screened, and about 30 abstracts were read for this mission. **No full text was read.** |
| Not searched | Google Scholar, Scopus, Web of Science, patent databases, ChemRxiv full text, theses repositories, conference proceedings without open APIs. arXiv's AND semantics returned 0 hits for many long queries, so OpenAlex carries those |

**Consequence.** Every "no study found" statement below is limited to this search. It is weak evidence of absence,
not proof.

## 2. Closest prior work to the final candidate (decision-conditioned quantum necessity)

Coding: **P** = overlap with the scientific problem; **M** = overlap with the method; H/M/L = high/medium/low. Unless
noted otherwise, everything was read at abstract level only.

| # | Work | What it did | P | M | What it leaves open |
|---|---|---|---|---|---|
| R1 | *Feasibility of accelerating homogeneous catalyst discovery with fault-tolerant quantum computers* (arXiv 2406.06335, 2024) | Defines a set of ground-state energy problems for N₂-fixation catalysts. Analyses each on **economic utility, classical hardness and quantum resources**. Compares double-factorised QPE runtime (139,000 QPU-h) with DMRG (≈400,000 CPU-h) | **H** | M | Works per problem and per energy at a fixed accuracy target. No decision margin, no calibrated systematic floor, no partition of decisions into classically certified / quantum-decidable / futile, no stopping |
| R2 | *Reliably assessing the electronic structure of cytochrome P450 on today's classical computers and tomorrow's quantum computers* (arXiv 2202.01244, 2022) | Studies convergence of DMRG+NEVPT2 and CCSD(T) for **spin gaps** in P450 models. Gives qubitised-QPE resource estimates. Defines a **"classical–quantum advantage boundary"** | **H** | M | One enzyme family, no calibration. The boundary is drawn on energies and convergence, not on certified decisions. No floor-limited futility, no adaptive cost |
| R3 | *Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry* (Nat. Commun. 2023; OpenAlex W4362698547) | Argues that the features which make state preparation easy also help classical heuristics, and finds no evidence of generic exponential advantage | M | L | Energy-level hardness; does not ask which *decisions* need a quantum computer |
| R4 | *Hunting for quantum advantage in electronic structure calculations is a highly non-trivial task* (arXiv 2603.28648, 2026) | High-accuracy DMRG for Fe₄S₄ CAS(54,36), a system listed on the IBM/RIKEN **Quantum Advantage Tracker**; CASSCF up to CAS(89,102) | M | L | Shows the classical frontier keeps moving. Instance and energy level, not decisions |
| R5 | *Quantum Advantage in Computational Chemistry?* (2025; OpenAlex W4416875003) | Compares classical methods with QPE over time, extending a hardware/algorithm progress framework. Expects QPE to overtake FCI/high-order CC in the coming decade for tens to hundreds of atoms | M | L | Asymptotic method-level comparison at fixed accuracy; no decision margins |
| R6 | *Utility-Scale Quantum Computational Chemistry* (2026; OpenAlex W7168168841) | Perspective: quantum algorithms must fit into high-throughput pipelines and deliver value, not only treat a few strongly correlated structures | M | L | A position paper; no formal decision model or test |
| R7 | *Tailored coupled cluster with sample-based quantum diagonalization: Ti metallocene 1-hexene selectivity* (arXiv 2609.16558, 2026) | Selectivity needs relative transition-state energies within 1 kcal/mol. **SQD alone did not converge relative energies within accessible active spaces**; adding TCC(T) dynamic correlation was needed, and the result differs from CCSD(T) by >1 kcal/mol | M | M | Direct evidence that the outside-active-space floor controls the decision. One system, no calibration, no census, no stopping |
| R8 | *Correction scheme for molecular total energies from QPE under limited qubit resources* (arXiv 2603.02715, 2026); *Coupled cluster tailored with quantum computing* (2312.11012); *CC tailored by QSCI* (2506.16911) | Classical dynamic-correlation corrections on top of quantum active-space solutions | L | M | Methods for reducing the floor; none quantifies its effect on decisions |
| R9 | *Validation of quantum computing for transition-metal-oxide automotive catalysis* (arXiv 2512.19778, 2025); *Enabling chemically accurate QPE in the early fault-tolerant regime* (arXiv 2603.22778, 2026); *How will quantum computers provide an industrially relevant computational advantage in quantum chemistry?* (arXiv 2009.12472, 2020) | QPE resource estimates at chemical accuracy for TM oxides, Fe–S, P450 and CO₂ catalysts. 2009.12472 discusses basis-set and active-space complications | M | M | All use a **uniform chemical-accuracy target per energy** |
| R10 | *Initial state preparation for quantum chemistry on quantum computers* (arXiv 2310.18410, 2023); *Feasibility of performing quantum chemistry calculations on quantum computers* (2306.02620); *High ground state overlap via quantum embedding* (2408.01940) | Overlap and energy-distribution analysis of trial states. 2310.18410 notes that QPE should aim at **improvements relative to classical estimates** | L | M | Gives the overlap factor of the cost law. No decision model |
| R11 | *Probing quantum efficiency: system hardness in ground-state energy estimation* (2024; OpenAlex W4400179166) | Compares classical hardness (CC/CI deviations) with quantum costs: quantum costs are mostly unaffected by classical hardness, except state preparation | M | L | Energy level; no decisions or floors |
| R12 | Guided local Hamiltonian complexity: 2207.10250 (2022); *Dequantizing the QSVT: applications to quantum chemistry* (2022; OpenAlex W3211949586); *Physically-motivated guiding states* (2509.25815, 2025) | BQP-hardness at inverse-polynomial precision given a guiding state; classical solvability at constant relative precision | L | L | Gives the complexity motivation for 1/precision cost. At chemistry scales the margin-to-norm ratio is tiny for **every** decision, so it does not draw the practical boundary (see blueprint §V) |
| R13 | Robust / Bayesian / projective phase-**difference** estimation (2007.08697, 2021; 2307.09825; PCCP 2021) (earlier stage) | Direct estimation of energy gaps | L | **H** | Fixed target precision; no decision-driven stopping (forward citations checked in the earlier stage) |
| R14 | *Efficient ground-state energy estimation and certification on early FTQC* (2304.09827) (earlier stage, re-read) | Certifies that an energy estimate is within tolerance | L | M | Certifies accuracy, not an ordering decision |
| R15 | Decision-aware shot allocation (2605.14672, 2606.28833); *Decision kernels for quantum error mitigation* (2607.02888) (earlier stage) | Measurement allocation driven by the downstream decision; shift-invariant decisions depend only on gaps | L | **H** | Sampling-type estimators, fixed allocation, no systematic floor, no molecular census |
| R16 | SSE17 benchmark (Chem. Sci. 2024) and its 31 citing works, e.g. *High-quality quantum chemical data for spin state determination in TM complexes* (2026; Δ-ML to CASPT2/CC level over 500 complexes) | Reference spin-state energetics and classical method rankings | M | L | Classical; supplies reference data and the strongest Δ-ML classical control |
| R17 | Repository's own DRQR theory (`THEOREM_MAP.md`; unpublished) | Bias-floor converse, three-state anytime rule, multi-fidelity cost bounds | M | **H** | Abstract; no quantum estimator, no chemistry, no census |

## 3. Adversarial searches aimed at the narrowest claim

Each row was a deliberate attempt to find work that already does the claimed combination.

| Kill query (abbreviated) | Result |
|---|---|
| `"chemical accuracy" AND "phase estimation" AND decision` | 0 arXiv hits |
| `"quantum utility" AND chemistry AND "classical hardness"` | 0 arXiv hits; OpenAlex returns R1, R2 |
| `"phase estimation" AND "spin crossover"` / `"spin gap"` | 0 / 2 hits (R2 and an unrelated 2003 paper) |
| `"value of information" AND quantum AND chemistry` | 1 unrelated hit |
| `"quantum resource" AND uncertainty AND "active space"` | 0 |
| `"error budget" AND "quantum chemistry" AND "fault-tolerant"` | 0 |
| `"phase estimation" AND stopping` / `"hypothesis testing" AND energy` | 1 unrelated hit / 0 |
| `"quantum advantage" AND "active space" AND "dynamic correlation"` | 1 hit (R9, 2009.12472): qualitative discussion only |
| `"which molecules" AND "quantum computer"`; `"quantum-classical boundary" AND chemistry` | 0; 0 |
| OpenAlex: "how many chemical problems require quantum computers classical hardness census" | Only 31 records, all off-topic except R1 and R2 |
| Forward citations of R1 (3), R2 data record (7), R3 (248), R10 (59), SSE17 (31) | No title combines decisions, calibrated floors and quantum cost. R3's citing works include HamLib, the Spiers lecture and early-FT QPE papers: energy level only |

**Narrowest surviving gap.** Within the searched literature, no study was identified that, for a set of molecular
energy-ordering decisions, simultaneously
1. defines quantum necessity **per decision** (the sign of an energy difference with a margin), not per energy at a
   uniform accuracy target;
2. calibrates the **systematic floor** of the quantum active-space model (dynamic correlation and basis outside the
   active space) with a distribution-free guarantee, and uses it to separate decisions quantum computation can settle
   from decisions it cannot settle at any precision;
3. compares **decision-adaptive** quantum phase estimation against an equally decision-adaptive classical ladder,
   both with anytime-valid stopping;
4. reports the resulting census (fractions certified / quantum-decidable / futile) with confidence intervals as a
   function of active-space size and classical budget.

R1, R2 and R7 come closest: R1 and R2 on the problem, R7 on the floor mechanism. Every ingredient exists somewhere;
the combination and the decision-level problem formulation are what is new.

## 4. Candidate pool screened in this mission

| ID | Candidate | Main prior art | Verdict and failed gate |
|---|---|---|---|
| K1 | **Decision-conditioned quantum necessity (quantum-decidable band)** | R1, R2, R7, R13, R15 | **Survives** (narrow novelty, see §3) |
| K2 | Certified lower/upper energy bounds (SDP + variational) to order states | 2310.05844; v2RDM literature | Reject: quantum role weak, since bounds are classical; molecular SDP gaps are too loose for mHa decisions |
| K3 | Quantum-measured orbital entanglement for active-space selection | QICAS 2309.01676; autoCAS; 2306.09488 | Reject: classical DMRG already supplies the same information |
| K4 | Conformal calibration of active-space truncation error alone | Classical UQ | Not quantum on its own; **absorbed into K1** as the floor |
| K5 | QPE for reaction-selectivity (competing transition states) | R7, CovAngelo 2604.10487 | A domain of K1, not a separate question; **absorbed as second decision family** |
| K6 | Excited-state ordering by multi-eigenvalue QPE | Multi-eigenvalue QPE, QKSD | A domain of K1; inverted-gap sign already resolved classically (earlier stage) |
| K7 | Predicting trial-state overlap to triage QPE feasibility | R10, R11 | Largely done; **absorbed into K1** as the overlap factor of the cost law |
| K8 | Quantum-walk / quantum MCMC for rare conformations | 2603.08395, 2105.09690, QFold | Reject: only a speed claim; no molecular-scale evidence |
| K9 | Further QGD-Δ / quantum Δ-learning | Earlier stages | Reject: quantum contribution already tested at zero (Stage 2) |
| K10 | Learning from quantum data (shadows) | Earlier stage C5 | Reject: infeasible at chemical scale |
| K11 | Conical-intersection detection by Berry phase | 2304.06070 (earlier stage) | Reject: the decision version is published |
| K12 | Spin-state ordering census without the decision/floor machinery | SSE17 works, R2 | Reject on its own: classical benchmarking; **becomes K1's first decision family** |
| K13 | Decision-aware QEM / shot allocation (C1 of Stage 3) | R15 | Reject: novelty covered; even full success only restores a pipeline that classical controls beat |
| K14 | Verifying quantum chemistry outputs beyond classical reach | 2304.09827; verifiable-advantage literature | Reject for now: important, but no testable molecular formulation found; mostly complexity theory |
| K15 | Embedding-floor quantification (DMET/QDET with quantum solver) | 2408.01940, embedding literature | A floor source inside K1, not a separate question |
| K16 | Multi-fidelity classical+quantum allocation (DRQR with a quantum top level) | R17, R15 | The algorithmic layer of K1; on its own, methodological novelty is low (LUCB-type) |
