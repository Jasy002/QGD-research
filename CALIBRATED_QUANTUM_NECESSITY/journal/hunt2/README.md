# Hunt2 experiment — ideal-sampling SQD probe (2026-12-21)

**Question.** On pilot decisions where classical floors already win, is the
bottleneck quantum *sampling* (determinant selection from a quantum state)
or the active-space *floor* itself? If sampled-subspace + PT2 correction
reproduces exact CASCI(k_Q) gaps but both remain far from FCI while
NEVPT2/CCSD(T) are close, the floor — not sampling — is the binding
constraint, and no sampling improvement can create eligibility here.

**Method** (`sqd_probe.py`, NumPy/SciPy determinant-sector builder validated
against pilot CASCI_Q energies to <1e-8 Ha for all 4 states):
exact CASCI(k_Q) vector → determinant probabilities → (i) deterministic
top-K (K=200, 1000) and (ii) shot-sampled unique determinants (20,000 draws,
seed 20261221) → subspace diagonalization → Epstein–Nesbet PT2 correction.
Decisions: D09 (BH singlet–triplet), D10 (AlH singlet–triplet), k_Q = 10.
Cirq statevector smoke check included (exact vs sampled top probability
0.848 vs 0.854 observed, 20k shots).

**Environment note (honest limitation).** PennyLane could not be installed
on this Android/Termux environment at any usable version (0.38–0.23 all
require compiled Rust deps `rustworkx`/`retworkx`/`malt`, unavailable to
build here); the experiment therefore uses NumPy/SciPy determinant
diagonalization + Cirq statevector validation, which have identical
statevector/sampling semantics to a PennyLane `default.qubit` run. Porting
the ansatz layer to PennyLane on a desktop changes no numbers above
(the sampling distributions are exact-state probabilities either way).

**Results** (gap errors vs FCI truth, kcal/mol; `sqd_probe_results.json`):

| Decision | CASCI_Q | NEVPT2_C | CCSD(T) | Top200+PT2 | Sampled20k+PT2 |
|---|---|---|---|---|---|
| D09 BH | −4.946 | +0.537 | +0.137 | −4.933 | −4.922 |
| D10 AlH | −3.574 | −0.450 | −0.081 | −3.569 | −3.596 |

Per-state: Top200+PT2 recovers the exact CASCI(k_Q) energy to ≤0.013 kcal/mol;
shot-sampled subspaces (64–106 unique determinants) + PT2 to ≤0.086 kcal/mol.

**Interpretation.** Ideal quantum sampling + PT2 correction essentially
solves the *within-active-space* problem — and still misses FCI by
3.5–4.9 kcal/mol on the gap, while classical NEVPT2/CCSD(T) miss by
0.08–0.54. Eligibility fails for the sampled method exactly as for exact
CASCI_Q: the binding term is dynamic correlation *outside* the active space,
which the classical corrections capture and the quantum sampling does not.
This isolates the floor mechanism experimentally (not just by floor
arithmetic) and confirms hunt v1's verdict for the active-space regime.
The passing region identified in hunt v1 (SSE17-class gaps under a
statistical-only full-Hamiltonian floor) is unaffected — sampling there
would need full-Hamiltonian QPE, not active-space sampling.

**Lean companion.** `subspace_rayleigh_ge` (variational lower bound for
subspace energies) added to `AdvantageEligibility.lean`; CI axiom-audited.

---

# Route X probe — quantum-data sample-complexity separation (2026-12-23)

**Task.** Estimate fidelity F = |<GHZ_n|psi>|^2 to +/-0.05 (99% normal factor)
for unknown psi in {GHZ+, GHZ-, W_n}, comparing (a) coherent swap test
(quantum, copies processed coherently) vs (b) single-copy random-Pauli
shadows (measure-first classical). Script: `quantum_data_probe.py`;
data: `quantum_data_probe_results.json`. Simulator: Cirq statevector +
NumPy exact Pauli-shadow second moments (setting enumeration; empirical
grouped simulation at n<=6 agrees with analytic variance to ~0.1%).

**Results (samples to +/-0.05):**

| n | Coherent (F=0 cases) | Shadow GHZ- | Shadow W | Ratio (GHZ-) |
|---|---|---|---|---|
| 4 | 2,654 | 10,037 | 8,046 | 3.8x |
| 6 | 2,654 | 22,665 | 17,688 | 8.5x |
| 8 | 2,654 | 74,096 | 48,553 | 27.9x |
| 10 | 2,654 | 112,418 | 76,371 | 42.4x |
| 12 | 2,654 | 251,388 | 234,584 | 94.7x |

For GHZ+ (F=1) the swap test is deterministic (1 shot); shadows need
7.7k (n=4) to 249k (n=12) shots. Cirq swap-test validation at n=4:
acceptance 1.000 (theory 1.0) for GHZ+/GHZ+, 0.492 (theory 0.5) for GHZ+/GHZ-.

**Interpretation.** In the quantum-data regime a genuine, growing
separation exists and is measurable at small n: coherent processing is
n-independent while measure-first single-copy estimation degrades
(~x25 variance from n=4 to 12, ~x1.5/qubit). This is the regime where
quantum advantage is provable/demonstrable — unlike classical molecular
data with active-space floors (hunt1/hunt2 SQD probe above), where the
same screen is empty. Scope limits: fidelity-to-target is one property
family; shadows here are local-Pauli (global Clifford shadows would
change constants, not the coherent-vs-single-copy distinction); n<=12
statevector regime, extrapolation by variance scaling only.

---

# Molecular quantum-data probe (2026-12-23, `molecular_qdata_probe.py`)

**Task.** Given copies of an unknown BH/AlH eigenstate (singlet ground vs
lowest triplet m=0 state of the same CASCI Hamiltonian, identified by
<S^2> = 0 vs 2), decide which it is: (a) coherent swap test vs the known
singlet reference (7 copies for 1% error, orthogonal states), vs
(b) classical determinant-basis sampling (Chernoff information between the
determinant distributions).

**Result: classical wins on this molecular task.** Singlet/triplet
determinant distributions have *disjoint support* (BC = 0.0, BH and AlH):
a single determinant sample can be conclusive (Chernoff C = 29.7 / 28.1,
N_classical ≈ 0.2 samples vs 7 coherent, ratio 0.02). Even the hardest
partner found among the 24 lowest sector eigenstates (BC = 0.38 / 0.32)
needs <= 4.7 classical samples (C >= -log BC), still below the coherent 7.
Ground-vs-A1-excited discrimination is likewise classically trivial
(C = 2.5-3.0, N ≈ 1.5-3.0).

**Interpretation.** Molecular eigenstates differ in determinant *support*
(symmetry sectors, occupation patterns), which single-copy determinant
sampling reads directly. Coherent advantage in the quantum-data regime
(Route X above) requires tasks where determinant distributions are
(near-)identical but phases/coherences differ — global properties such as
fidelities, not eigenstate identity. Quantum molecular data alone does not
create a separation; the task must hide its answer in coherences that
single-copy measurements destroy. Amplitude-estimation precision scaling
(1/epsilon coherent vs 1/epsilon^2 sampling) is the natural next probe.

---

## Critical-baseline tightening (DFE comparison, 2026-12-23)

`dfe_compare.py`: direct fidelity estimation (importance-sampled Pauli terms)
is the optimal single-copy classical estimator for this known-target task.
For the GHZ stabilizer projector, sum|c_P| = 1 exactly (2^n terms at
2^-n), so Var_DFE = 1 - F^2 -- *identical* to the coherent swap test at
every n (2,654 copies at F=0, both methods). The 95x separation above is
therefore scoped: coherent vs **uniform** Pauli shadows (the standard
shadow protocol), not vs optimal measure-first estimation for known-target
fidelity. Separations against *any* measure-first strategy (Danaci et al.)
require unknown-state learning tasks where no such decomposition is
available a priori; that is the correct next probe design, and claiming
more from the present task would be exactly the weak-baseline error this
thesis exists to expose. Shadow variance scaling fit (probe data):
log2 Var slope 0.58/qubit (GHZ-) and 0.59/qubit (W), i.e. ~x1.5 per qubit.
