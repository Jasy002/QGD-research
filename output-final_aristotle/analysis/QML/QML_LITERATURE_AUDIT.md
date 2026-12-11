# QML novelty audit (Phase 1)

## 1. What was searched

| Pass | Script | Source | Queries | Unique records |
|---|---|---|---|---|
| 1 | `scripts/qml_literature.py` | arXiv API (all-field AND of the words) + Crossref bibliographic | 37 topic queries × 2 sources (73 of 74 calls succeeded) | 1 256 |
| 2 | `scripts/qml_literature2.py` | arXiv API, field-restricted phrase queries | 25 | 96 |

Logs with every query, hit count and record are in `literature/qml_search.json` and `literature/qml_search2.json`
(search date 2026-09-29). The 17 topic areas of the brief were each covered by at least one query (list in the
scripts).

**Limits of the search (stated plainly).** arXiv + Crossref only; Google Scholar, Scopus and Web of Science were not
accessible. Screening was on titles for all records and on abstracts for about 35 records; **no full text was
read**. The arXiv phrase search returned implausibly few hits for some combinations (e.g. 0 for
`abs:"quantum kernel" AND abs:energy AND abs:molecular`), so absence of a hit is weak evidence. In chemistry
"quantum machine learning" often means *classical* ML of quantum-chemical properties (e.g. the Δ-ML paper arXiv 1503.04987); such papers were classified as classical.

## 2. Close papers (abstract-level coding; "n/s" = not stated in the abstract)

Overlap scale of the brief: 0 unrelated · 1 conceptual · 2 shared QML mechanism · 3 shared molecular task ·
4 shared learning target · 5 essentially same methodology · 6 experimentally equivalent. "Overlap" is scored against
the selected method Q1 (quantum graph-dynamics Δ-kernel feeding a graph-level conformal certifier of isomer orderings).

| # | Paper (title, arXiv id; authors not re-verified) | Problem | Representation / encoding | QML architecture | Target / data | Baselines | Hardware / sim | Advantage shown? | Overlap with Q1 |
|---|---|---|---|---|---|---|---|---|---|
| L1 | *Quantum evolution kernel: ML on graphs with programmable arrays of qubits*, arXiv 2107.03247 (2021) | graph classification | graph topology written into an Ising-type Hamiltonian; time evolution; measurement histograms | kernel from distributions of measured observables | graph benchmark datasets (n/s which) | standard graph kernels | numerical + neutral-atom feasibility study | "performs well compared to standard graph kernels"; no advantage claim in abstract | **2** (same mechanism family: Hamiltonian evolution driven by the graph → measured distributions → kernel). Not regression, not energies, no certification |
| L2 | *Quantum feature maps for graph ML on a neutral atom quantum processor*, arXiv 2211.16337 (2022) | graph classification | graph → parameters of a tunable Hamiltonian on up to 32 atoms | quantum evolution kernel on hardware | graph datasets incl. a toxicity dataset (n/s details) | classical graph kernels (n/s) | neutral-atom QPU | abstract reports interactions distinguish graphs that local classical tests cannot; no general advantage claim | **2** |
| L3 | *Quantum hardware-induced graph kernel based on Gaussian boson sampling*, arXiv 1905.12646 (2019) | graph classification | adjacency → GBS device samples | GBS graph kernel | standard graph benchmarks | standard graph kernels | simulation | "performs well"; no advantage | **2** (quantum graph kernel, different device/mechanism) |
| L4 | *Quantum Gaussian process model of PES for a polyatomic molecule*, arXiv 2202.10601 (2022) | PES regression | geometry vector into fixed-ansatz circuit | quantum-kernel GP, BO of gate parameters | 6-D PES of one molecule | n/s | simulation | no advantage claim | **2–3** (quantum-kernel regression of molecular energies; single molecule, no Δ, no decisions) |
| L5 | *Benchmarking quantum fidelity kernels for GP regression*, arXiv 2407.15961 (2024) | regression benchmarks | vector encodings, BIC-grown circuits | fidelity-kernel GP | "regression problems of practical interest" (n/s) | optimised classical kernels | simulation | n/s in abstract | **2** |
| L6 | *Adapting QML for bond dissociation energies*, arXiv 2510.06563 (2025) | BDE prediction | 6-qubit ZZFeatureMap on curated descriptors | VQR, QSVR, QNN, QCNN, QRF | BDE (n/s dataset) | SVR, RF, MLP | Qiskit Aer | abstract: classical baselines strong (text truncated in our record) | **3** (molecular energetics, QK regression on descriptors; no Δ, no pairs) |
| L7 | Q2SAR, arXiv 2506.14920 / 2607.11701 (2025–26) | QSAR classification | PCA-reduced descriptors | quantum multiple-kernel SVM | DYRK1A inhibitors | gradient boosting | simulation | reports improvement on one dataset | **1–2** |
| L8 | QBioFusion-QSAR, arXiv 2606.21213 (2026) | small-data QSAR classification | Morgan/Tanimoto + quantum fidelity kernel on descriptors | QMKL-SVM with linear/RBF controls | 54-molecule set | Morgan/Tanimoto, linear, RBF | simulation | **Morgan/Tanimoto strongest single representation** | **1–2** (but methodologically instructive: same Tanimoto control as our B4) |
| L9 | *Quantum conformal prediction*, arXiv 2304.03398 (2023) | UQ for quantum models | — | conformal sets from shot randomness | synthetic / generic | — | simulation + hardware noise | coverage guarantee (not accuracy advantage) | **2** (QML + conformal; no molecules, no graph-level simultaneity) |
| L10 | *Adaptive conformal prediction for QML*, arXiv 2511.18225 (2025) | conformal under drifting hardware noise | — | ACI on quantum models | generic | — | hardware noise | validity under drift | **1–2** |
| L11 | *Conditional validity of quantum event classifiers…*, arXiv 2609.02781 (2026) | auditing QK classifiers with finite shots | — | finite-shot QK Gram propagated through calibration | collider benchmark | classical pipelines | simulation | shows validity can fail if shot noise is not propagated | **1–2** (relevant caveat for our shot-noise test) |
| L12 | *Power of data in QML*, arXiv 2011.01938 (2021) | theory of QML advantage | projected quantum kernels | PQK, geometric difference test | engineered datasets | classical kernels | simulation | advantage only on engineered data | **1** (our kernel is a projected-type kernel; their geometric-difference test is relevant) |
| L13 | *Exponential concentration in quantum kernel methods*, arXiv 2208.11060 (2022) | theory | — | fidelity kernels | — | — | — | negative (concentration) | **1** |
| L14 | *Similarity of bandwidth-tuned quantum kernels and classical kernels*, arXiv 2503.05602 (2025); *ZZ feature map induces a signless Laplacian metric*, arXiv 2608.29422 (2026); *Dequantization via random Fourier features*, arXiv 2505.15902 (2025) | classical surrogates of QKs | vector encodings | fidelity kernels | benchmarks | RBF / Gaussian surrogate | simulation | **negative**: tuned QKs ≈ RBF; ZZ-map QK has a closed-form Gaussian surrogate | **kills vector-encoded QK candidates** |
| L15 | *Better than classical? The subtle art of benchmarking QML*, arXiv 2403.07059 (2024); *Quantum kernel methods under scrutiny*, arXiv 2409.04406 (2024); arXiv 2604.18837 (2026); *How quantum is the advantage?*, arXiv 2608.18155 (2026) | QML benchmarking | many | 12+ models | 160+ datasets | tuned classical | simulation/hardware | **negative on average**; removing entanglement often does not hurt | **1** (sets the evaluation standard adopted here) |
| L16 | *Coherent Floquet quantum reservoirs for molecular property prediction*, arXiv 2609.11071 (2026); *Robust QRC for molecular property prediction*, arXiv 2412.06758 (2024) | molecular property classification | graph events / descriptors driving a quantum reservoir | QRC + classical readout | activity, BBB permeability | classical models (n/s) | simulation | n/s | **2** (quantum dynamics as molecular representation) |
| L17 | *Active quantum kernel acquisition for GP regression*, arXiv 2606.28833; AQKA arXiv 2605.14672 (2026) | shot allocation for QK Gram estimation | — | QK-GP/KRR | generic | uniform shots | simulation | shot savings | **1** |

## 3. Exact-combination checks

| Combination | Hit found? |
|---|---|
| quantum kernel / QML **Δ-learning** of low-level → high-level electronic-structure error | none found |
| QML for **differential (isomer-pair) error** or isomer energy ordering | none found |
| QML + **graph-level (simultaneous) conformal certification** of pairwise decisions | none found |
| quantum **graph-dynamics kernel** applied to molecular **regression** / energetics | none found (L1–L3 are classification of generic graph benchmarks; L16 are property classification) |
| QML + selective escalation to expensive quantum-chemistry references | none found |

## 4. Verdict

* No retrieved paper is overlap ≥ 5 with Q1. The highest overlaps are **2** (L1–L3, L9, L16: same QML mechanism
  families) and **3** (L6: quantum-kernel regression of molecular energetics on descriptors).
* Each *component* of Q1 exists: quantum graph-evolution kernels (L1, L2), quantum-kernel regression of molecular
  energies (L4, L6), QML with conformal guarantees (L9–L11), Δ-learning (classical), graph-level conformal
  certification (the frozen classical study). The only gap is the **combination and the target**: a quantum
  many-body representation of the molecular graph used to learn *differential* errors of low-cost methods, judged by
  a *decision-level* certified-escalation endpoint against a matched classical limit of the same dynamics.
* That is a *combination/application* gap (novelty class "methodological integration"), not a new QML mechanism.
  It survives the ≥5 rejection gate, but it cannot be described as "first" or as a new quantum algorithm, and the
  search limits in §1 apply.
* The strongest prior-art threat to **any** vector-encoded quantum-kernel candidate is L14: tuned fidelity kernels
  (including the ZZ feature map) have analytic classical Gaussian surrogates. This is why the vector-encoded
  candidate (C-A in `QML_REPORT.md`) was killed before implementation.
