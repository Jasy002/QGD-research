# STAGE 2 — Literature novelty audit for the proposed enhancements (protocol §12)

## Search record

* **Script and log.** The search ran from `scripts/s2_literature.py` on 2026-09-29. The log is `results/s2_literature.json`
  and lists every query, its hit count and every record retrieved.
* **Sources.** arXiv API (all-field AND of the query words, 30 records per query) and Crossref bibliographic search
  (15 records per query).
* **Scope.** 33 queries over 14 topic groups: the 12 areas required by the brief plus two enhancement-specific groups, E1
  and E2. Both sources were queried each time, giving 66 calls, all of which succeeded, and 822 unique records.
* **Limits.** Screening was done on titles for all records and on abstracts for about 25 of them. **No full text was
  read.** Google Scholar, Scopus and Web of Science were not available. Crossref returns loosely ranked matches, so many
  hits are irrelevant. arXiv AND-queries returned 0 hits for several specific combinations (for example "quantum
  kernel correction semiempirical"). A missing hit is therefore **weak** evidence of absence.
* **Overlap scale** (as in the Stage-1 / QML audit): 0 unrelated · 1 conceptual · 2 shared QML mechanism · 3 shared
  molecular task · 4 shared learning target · 5 essentially the same method · 6 experimentally equivalent.

## Close papers relevant to Stage 2 (abstract-level coding)

| # | Paper (as retrieved; authors not re-verified unless stated) | What it does | Overlap with QGD-Δ / Stage-2 enhancements |
|---|---|---|---|
| S1 | *Quantum kernel-based delta (Δ)-learning for correcting a semiempirical method in the prediction of reaction barrier heights*, J. Chem. Phys. 2026 (Crossref 10.1063/5.0336022; authors Kautish, Sivakumar, Prasad) | Fidelity and projected quantum kernels (7 encoding circuits, ≤ 9 qubits) with SVR, KRR and GPR learn corrections of PM7 barrier heights toward ωB97X-D3/def2-TZVP; 840 model configurations | **4 (shared learning target class: quantum-kernel Δ-learning of a semiempirical error).** This is **new relative to the Stage-1/QML audit**, which reported "no hit" for quantum-kernel Δ-learning. **"Quantum Δ-learning" can therefore no longer be presented as an unexplored combination.** Differences: vector-encoded circuits rather than graph dynamics; barrier heights rather than isomer-pair differential errors; no conformal certification |
| S2 | *Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian*, arXiv 2509.09421 (2025) | Extends the quantum evolution kernel: node features enter as **local detunings**, edge features as geometry. Proposes local-observable kernels and combines observables from **multiple time steps** | **4–5 for the representation.** The QGD map (element- and H-dependent local detuning δ_u, bond-weighted Ising couplings, multi-time Z readout of global and local observables) belongs to this family and is methodologically very close. It differs in the physical interaction (bond-graph n_u n_v couplings rather than Rydberg distance), in the task (regression / certification rather than classification) and in the molecular data |
| S3 | *Quantum evolution kernel*, arXiv 2107.03247 (2021); *Quantum feature maps for graph ML on a neutral-atom QPU*, arXiv 2211.16337 (2022); *Harnessing a 256-qubit neutral atom simulator for graph classification*, arXiv 2605.04737 (2026) | Graph encoded in an Ising/Rydberg Hamiltonian; time evolution; histograms of measured observables; classical ML on top; hardware implementations | **2–3.** Same mechanism family as QGD. 2211.16337 argues that interactions generate correlations that local classical tests cannot distinguish. Stage 2 tests exactly this for our task (P5/P6) |
| S4 | *Robust quantum reservoir computing for molecular property prediction*, arXiv 2412.06758 (2024); *Coherent Floquet quantum reservoirs for molecular property prediction*, arXiv 2609.11071 (2026) | Fixed quantum dynamics as a molecular representation, with a trained classical readout. 2412.06758 reports more robust performance as the dataset shrinks | **2–3.** Same design pattern as QGD-Δ (fixed quantum dynamics feeding a classical learner). The low-data robustness claim of 2412.06758 motivates H8 and is tested here |
| S5 | *Hybrid quantum graph neural network for molecular property prediction*, arXiv 2405.05205 (2024); QGNN family (e.g. 1909.12264, 2107.03257) | Variational hybrid GNNs | **1–2.** Trainable circuits; QGD-Δ has no learned quantum parameter |
| S6 | *Quantum conformal prediction*, arXiv 2304.03398 (2023); *Adaptive conformal prediction for QML*, arXiv 2511.18225 (2025); *Quantum-enhanced conformal methods for multi-output uncertainty*, arXiv 2501.10414 (2025) | Conformal prediction for quantum models, including shot randomness | **2** (QML + conformal). Nothing on graph-level simultaneous certification of molecular pair orderings |
| S7 | Conformal prediction in molecular ML: *Conformal drug property prediction … covariate shift*, arXiv 2310.12033; *… under label shift*, arXiv 2608.17678; conformal UQ for ML interatomic potentials, arXiv 2208.08337; conformal QSAR regression (J. Chem. Inf. Model., Crossref) | Split or weighted conformal prediction for molecular properties | **1–2** for QGD-Δ (classical models; single-molecule intervals) |
| S8 | *Benchmarking data efficiency in Δ-ML and multifidelity models*, arXiv 2410.11391 (2024); *Barrier height prediction by ML correction of semiempirical calculations*, arXiv 2208.02289 (2022) | Classical Δ-ML of low-level errors | **3** (classical Δ-learning is the established paradigm that QGD-Δ instantiates) |
| E1-a | *Learning optimal conformal classifiers* (ConfTr), arXiv 2110.09192 (2021); *Direct prediction-set minimisation via bilevel conformal training*, arXiv 2506.06599 (2025); *Class adaptive conformal training*, arXiv 2601.09522 (2026) | Train or select models with the conformal efficiency objective in the loop | **E1 overlap 3–4.** Aligning model fitting or selection with the downstream conformal objective is an established idea. PD-CV is a simple instance of it: it selects on the error of the quantity that enters the certificate |
| E1-b | Relative-energy / difference-based learning (classical practice; e.g. energy-difference losses in Δ-ML and force-field fitting) | Losses on energy differences rather than absolute energies | **E1 overlap 3.** Scoring the within-pair difference is standard reasoning. **PD-CV is not claimed as novel.** It is a methodological correction whose value is empirical |
| E2 | Quantum–classical multiple-kernel learning (38 arXiv hits for "quantum classical multiple kernel learning"; e.g. Q2SAR / QBioFusion in the Stage-1 audit) and feature-concatenation hybrids | Combine quantum and classical kernels or features | **E2 overlap 4.** Block-equalised concatenation of classical descriptors with quantum features is a routine hybrid design. **It is not claimed as novel.** It serves here only as the experimental device for the complementarity test (H1/H2) |

## Assessment

1. **QGD-Δ representation.** It belongs to the quantum-evolution-kernel / quantum-reservoir family (S2–S4). The closest
   match is S2 (local detunings from node attributes, multi-time observables), at overlap 4–5 for the feature map. A
   novelty claim for the representation itself is **not supported**.
2. **Quantum Δ-learning.** S1 (J. Chem. Phys. 2026) already uses quantum-kernel Δ-learning to correct a semiempirical
   method. The Stage-1/QML statement that no such work was found is **superseded**, and any manuscript must cite S1 or
   comparable work. What remains distinctive, at abstract level only, is the *combination*: a graph-dynamics
   representation, a differential (isomer-pair) error target, and graph-level simultaneous conformal certification with
   matched classical controls. A distinctive combination is **not** evidence of methodological novelty (protocol §12).
3. **E1 (PD-CV).** An instance of decision-aligned or conformal-aware model selection (E1-a, E1-b), not novel. It is
   retained or rejected only on the Stage-2 evidence.
4. **E2 (hybrid concatenation).** A standard hybrid design, not novel.
5. **Matched-control evaluation** (quantum vs mean-field vs non-interacting vs no-dynamics, over 20 pre-registered training
   draws). Ablating interactions or entanglement is recommended practice in the QML benchmarking literature (Stage-1
   audit L15: "removing entanglement often does not hurt"). The Stage-2 design is a careful application of that practice
   to a decision-level certification task, not a new method.

**Conclusion.** No Stage-2 enhancement is claimed as novel. The scientific contribution of Stage 2, whatever its
empirical outcome, is **evidential**: a pre-registered, multi-draw attribution of what the quantum representation does
and does not contribute to decision-level certification.
