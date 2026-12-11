# Pilot protocol (written and committed before any decision outcome was computed)

Project: prior-art check and 20-decision feasibility test of the research question
"when does a calibrated classical error floor make classical refinement insufficient, and can
adaptive fault-tolerant QPE settle those decisions more cheaply than uniform-precision QPE and an
adaptive classical ladder?"

This is a separate project. The QGD-Δ code, results, abstract, Stage 1/2 results, manuscript and
Lean files are not touched.

Status when this file was committed: one state (CH2 singlet) had been computed as a smoke test of
the code. No energy difference, error, floor or decision outcome had been looked at.

## 1. Three evidence tracks

* **Track A (computed, main experiment).** 20 energy-ordering decisions on small strongly or
  moderately correlated molecules (definitions in `scripts/states.py`). For these, exact
  frozen-core FCI in the same basis is affordable, so the truth inside the model is known
  exactly. All numbers are computed by us with PySCF 2.14 (cc-pVDZ, frozen core). Geometries are
  optimised per state at CASSCF(full valence). Track A is the only track where the
  precision-versus-model-error question can be tested exactly, because QPE output (exact
  active-space energy) and the full-space truth are both available.
* **Track B (published, transition-metal spin states).** The SSE17 set (Radoń et al., Chem. Sci.
  2024, CC BY 3.0): 17 spin-state decisions on Fe/Co/Mn/Ni complexes with reference values derived
  from experiment, and per-complex signed errors of 11 wave-function methods (ESI Table S17).
  Track B tests whether the margin-versus-floor picture holds with experimental references and
  real transition-metal chemistry. QPE output cannot be emulated here (no exact active-space
  energies are published), so Track B only measures classical floors and margins.
* **Track C (published case studies).** Decisions taken from full texts: cytochrome P450 Cpd I
  spin states (arXiv:2202.01244) and the Ti-catalyst T3/T4 transition states (arXiv:2609.16558).
  Used qualitatively.

## 2. Track A methods (fixed)

Rungs of the budgeted classical ladder, cheap to expensive: HF → MP2 → CCSD(T) → NEVPT2 on a
full-valence CASSCF (k_C orbitals). Single-reference rungs are skipped for open-shell singlets.
The expensive classical reference (the "uniform classical reference") is frozen-core FCI.

Quantum treatment: ideal QPE returns the exact ground-state energy of the active-space
Hamiltonian with k_Q > k_C orbitals (k_Q = 10, 12 or 16, see `states.py`), built on CASSCF(k_Q)
orbitals. This choice favours the quantum side, because CASSCF(k_Q) orbitals would themselves
need a large-active-space calculation. QPE has no dynamic correlation outside k_Q.

In a small-molecule pilot, CASSCF(k_Q) is classically cheap. The "quantum-only" set is therefore
an emulation: we cap the classical ladder at k_C and treat k_Q as reachable only by QPE. This is
a modelling assumption and it is reported as such.

## 3. Pre-registered settings (copied verbatim into `scripts/analyze.py`)

* Error floor of a method: split-conformal leave-one-out quantile. For decision i, take
  |error| of the method on the other decisions (n−1 values) and use the ⌈n·0.90⌉-th smallest
  (coverage target 90%). An empirical coverage check is reported. With exchangeability, this
  gives marginal coverage ≥ 90% for a new decision drawn from the same population. Our
  decisions are not a random sample, so **no distribution-free guarantee is claimed**.
* Classical stopping: certify at the first applicable rung with |ΔE_rung| > b_rung + τ, τ = 0
  (main) and τ ∈ {0.5, 1.0} kcal/mol (sensitivity).
* Uniform QPE: ε = 1.0 kcal/mol (≈1.6 mHa) per energy. It certifies if |ΔE_Q| − 2ε > b_Q + τ.
* Adaptive QPE: ε_0 = 8 kcal/mol per energy, halved each round. Stop with "certified" if
  |ΔÊ| − 2ε > b_Q + τ. Stop with "floor-limited" if |ΔÊ| + 2ε ≤ b_Q + τ (no precision can
  certify). Stop with "unresolved" if ε would drop below ε_min = 0.1 kcal/mol.
* Cost model: qubitized QPE with a half-sine window needs about πλ/(2ε) walk-operator queries
  per energy for standard deviation ε (Bellonzi et al., arXiv:2406.06335, App. B, Eq. 9). The
  ratio adaptive/uniform = Σ_r ε_r⁻¹ / ε_chem⁻¹ × union-bound factor ln(2R/δ)/ln(2/δ), with
  δ = 0.05. This ratio does not depend on λ. Absolute counts use the Pauli 1-norm λ of the k_Q
  Hamiltonian. No Toffoli count is claimed: the Toffoli cost per walk step depends on the block
  encoding (DF/THC) and was not computed.
* Classical cost: measured wall-clock seconds of each rung on this machine, summed over both
  states. Geometry optimisation is excluded and is the same for all methods.
* Exact-spectrum QPE emulation: textbook QPE outcome statistics (Fejér kernel) from the exact
  k_Q eigenvalues (6 roots) and the weight of the leading determinant in each root, with M shots
  per energy, repeated 1000 times. Reported: empirical decision-error rates against the
  infinite-precision answer and against FCI.

## 4. Pre-specified kill criteria (operational form, fixed now)

* **KC1** – NO-GO if the one-sided 95% Clopper–Pearson upper bound of the quantum-only correct
  fraction is < 5%. *Declared now:* with n = 20 the smallest possible upper bound (k = 0) is
  13.9%, so KC1 **cannot fire on this pilot**. It is reported as "not testable at n = 20". A
  test with power would need n ≥ 59 decisions at k = 0.
* **KC2** – NO-GO if the QPE floor b_Q (90% floor over all Track-A decisions) is ≥ the smaller of
  the CCSD(T) and NEVPT2_C floors. In that case QPE certifies, at best, what the classical rungs
  already certify. Also NO-GO if > 10% of QPE-certified decisions are wrong.
* **KC3** – NO-GO if the quantum-only set is empty in the main analysis and in ≥ 80% of the
  sensitivity variants.
* **KC4** – NO-GO if the floor calibration is not defensible. Operationally: the empirical
  leave-one-out coverage of b_Q is < 80%, or the coverage of a floor calibrated on one family
  (hydrides) and applied to the other (diatomics) is < 70%.
* **KC5** – REFRAME (or NO-GO) if one prior paper has ≥ 4 of the 5 core elements: (i) explicit
  error floor, (ii) margin-versus-floor decision classes, (iii) adaptive quantum precision with
  stopping, (iv) adaptive classical comparison under the same guarantee, (v) population census.
* **KC6** – NO-GO if the existence of a quantum-only regime flips when one molecular family is
  dropped (family leave-one-out) or when only the "hard" decisions are kept.
* **KC7** – NO-GO if the GO verdict would rest on an absolute quantum-versus-classical cost
  comparison. Such a comparison needs Toffoli-per-step and hardware-speed assumptions that this
  pilot does not verify.

## 5. Sensitivity variants (fixed now)

coverage ∈ {0.80, 0.90, 1.00 (max error)}; τ ∈ {0, 0.5, 1.0}; quantum active space ∈ {k_mid,
k_Q}; quantum treatment ∈ {QPE-CASCI(k_Q), QPE-CASCI(k_Q) + NEVPT2 (only where k_Q ≤ 12; this
needs quantum-measured RDMs, whose cost is not modelled)}; ε_min ∈ {0.1, 0.5}; family
leave-one-out (XH₂, XH, homonuclear diatomics, heteronuclear diatomics).
