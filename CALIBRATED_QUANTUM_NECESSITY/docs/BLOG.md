# The Quantum Shortcut That Wasn't (Yet): What We Learned by Asking a Harder Question

*Calibrated Quantum Necessity — a reader's guide to the thesis and the paper*

> **TL;DR.** We asked: *is there a molecular decision — which of two states has lower
> energy — that a quantum computer can settle reliably when the best classical
> methods cannot?* For small molecules where classical computers can still do exact
> calculations, the answer is **no (0 out of 20 tested decisions)**, and we can point
> to the exact physical reason: the quantum method we tested was looking at only part
> of each molecule. When we changed the question — where the *data itself* is quantum —
> a real quantum advantage appeared and grew with system size (up to **95× fewer
> samples**). This document tells that story in plain language. The full thesis
> (49 pages, Vidyasagar University format) and journal manuscript are linked at the end.

---

## 1. The setup: a race decided by a photo-finish

Imagine two versions of a molecule — the same atoms arranged differently, or the same
molecule in two spin states. Which one has lower energy? Chemistry often only needs
that **sign**: which one wins. Everything downstream (which catalyst works, which
reaction happens) hangs on it.

Classical computers answer such questions all the time, but with errors. Think of each
method's answer as a measurement with an **error bar**. If the energy gap between the
two states (the *margin*) is bigger than the error bar, the method can confidently
call the winner. If the margin is smaller than the error bar, it must pass the question
to expensive exact calculations.

So the real question behind every "quantum advantage" headline in chemistry is not
*"can a quantum computer compute energies?"* It is:

> **Can a quantum computer settle decisions whose margins are too small for the best
> classical error bars — decisions classical computers must leave unresolved?**

That is the question this research asked, literally and measurably.

## 2. The catch: quantum computers were looking at a cropped photograph

The standard quantum algorithm for chemistry (phase estimation) works inside an
**active space**: a zoomed-in model containing only the most important electrons.
Everything outside the zoom — the remaining electrons jiggling in response
(*dynamic correlation*) — is ignored.

Here is the crux, and it is physical, not computational:

> **More shots, better hardware, longer runs — none of that fixes a cropped model.**
> Measuring a cropped photograph more precisely still doesn't show what's outside
> the crop.

Classical methods like NEVPT2 and CCSD(T) do the opposite trick: they start from
the same cropped model, then *add back* an estimated correction for everything
outside it. And for small molecules, that correction is very good — errors of
roughly **0.1–0.5 kcal/mol** on our test decisions, versus **3.5–5 kcal/mol** for
the cropped quantum model alone.

In other words: the classical methods were patching the photograph; the quantum
method was admiring its sharpness.

## 3. The test: 20 decisions, exact answers, frozen rules

To settle this fairly, we used 20 molecular decisions where the *exact* answer is
known (full configuration interaction on small molecules — expensive, but possible
at this size). Before computing anything new, we froze the rules in writing:
which quantum model, which classical champion, what error bar ("floor") each side
must calibrate from held-out data, and what would count as a quantum win:

> A decision is a **quantum win** only if its margin is *larger* than twice the
> quantum error bar (quantum can call it) **and** *smaller or equal* to twice the
> best classical error bar (classical cannot). We call such decisions
> **advantage-eligible**.

We also proved the governing mathematics first (in Lean 4, as a check on our own
reasoning — the thesis presents the proofs traditionally): because the true margin
is unobservable, eligibility can only be bracketed between a "surely eligible" and
"possibly eligible" band. And one theorem turned out to run the whole show:

> **Eligibility requires the quantum error bar to be *smaller* than the classical
> one.** If it isn't — anywhere in the population — the eligible set is empty,
> no matter how many shots you take.

## 4. The result: 0 out of 20 — and the reason is not what you'd expect

The quantum error floor came out at **6.65 kcal/mol** (95% coverage), against
classical floors of **2.16 (NEVPT2)** and **2.75 (CCSD(T))** — about three times
bigger. Every decision classical methods couldn't settle was *also* too close for
the quantum floor. Eligible decisions: **0 out of 20**, under every variant we tried
(different classical champions, different quantum settings, resampled data, and even
artificially shrinking the quantum error bar to a quarter — still zero, because the
margins themselves have a gap: nothing sits in the would-be winning zone).

Then we did the detective experiment. Skeptics could say: *"Maybe quantum sampling
is just weak — of course it loses."* So we simulated ideal quantum sampling
perfectly (determinant sampling from the exact active-space wavefunction, the way
real quantum hardware (SQD-style) would sample it, plus a perturbation correction):

- Sampling + correction reproduced the exact active-space answer to within
  **0.09 kcal/mol** — sampling is essentially solved.
- Yet that answer still missed the true (full) answer by **3.5–5 kcal/mol**.
- Classical corrections missed by only **0.08–0.54 kcal/mol**.

**Verdict: the bottleneck is not quantum sampling skill. It is the crop itself.**
The physics outside the active space is the whole story — and classical methods
already model it better.

## 5. So we went hunting: where *does* advantage exist?

A negative answer in one regime is a map, not a dead end. Our theorem says
advantage needs the quantum error bar to win. So we screened eleven named
decision classes from the recent literature (P450 catalysis, Ti-metallocene
selectivity, nitrogen-fixation cycles, Ru catalysis, Fe₄S₄ clusters,
transition-metal spin gaps). Findings, in plain terms:

- **Transition-metal spin gaps (SSE17 class):** margins of 3–7 kcal/mol sit in a
  zone classical methods genuinely can't settle (their best error bar is 3.5).
  A *full-molecule* quantum calculation — no crop — would have a statistical-only
  error bar small enough to win the inequality. But nobody can build that machine
  yet: the cost estimates are astronomically large (10¹⁰–10¹² quantum operations).
  **Mathematically eligible, practically waiting for fault-tolerant hardware.**
- **P450's famous 0.02 kcal/mol coin-flip:** too close for *any* error bar. Nobody
  wins that decision today, quantum included.
- **Ti selectivity:** everyone agrees on the sign; the fight is over accuracy
  at the 1 kcal/mol level — a different kind of decision, where quantum sampling
  alone fluctuated by 6+ kcal/mol until classical corrections were added.

The pattern is consistent: **where classical methods struggle most (small margins,
strong correlation), the cropped quantum model struggles more.** The exception —
full-molecule quantum calculation — is real but future hardware.

## 6. The breakthrough regime: when the data itself is quantum

Then we changed the question. What if the thing to be measured is not a molecule
described by classical data, but a **quantum state produced by a quantum device**
— a state of 12 qubits, say, prepared in a lab?

Now the classical competitor must *measure* the state copy by copy, guessing a
measurement basis each time, and reconstruct the answer from measurement records.
We estimated the fidelity ("how close is this state to the target state?") two ways:

- **Coherent (quantum) estimation:** compare the unknown state directly against
  the target with a swap test. Copies needed: **constant** (~2,654 for ±0.05
  precision at 99% confidence) — at *any* system size. At perfect fidelity, 1 copy.
- **Measure-first (classical shadows):** random single-qubit measurements +
  classical statistics. Copies needed: **10,037 at 4 qubits → 251,388 at 12 qubits.**

| Qubits | Coherent copies | Shadow copies needed | Quantum advantage |
|---|---|---|---|
| 4 | 2,654 | 10,037 | 3.8× |
| 8 | 2,654 | 74,096 | 27.9× |
| 12 | 2,654 | 251,388 | **94.7×** |

And we validated it on an actual quantum-circuit simulator (Cirq): the swap test
accepted identical states 100% of the time and orthogonal states 49.2% (theory: 50%).

*Honesty footnote (the kind this research exists to enforce):* a smarter
classical method — direct fidelity estimation, which importance-samples the
measurements instead of choosing them uniformly — ties the coherent test on
this known-target task. Our 95× is against the standard uniform-shadow
protocol, stated precisely in the thesis. Beating *every* classical
strategy requires learning tasks where the target isn't known in advance
(the Danaci et al. setting); that's the next experiment, not a detail.

**This is a real, measured quantum advantage — growing with system size — in the
regime where the data is quantum.** It doesn't contradict the molecular negative
result; it completes it. Advantage lives where classical measurement destroys the
information before processing. It dies where classical data lets classical
corrections do the same job better.

## 7. The map this research draws

| Regime | Quantum error bar | Classical error bar | Advantage? |
|---|---|---|---|
| Small molecules, active-space quantum | ~6.7 (crop floor) | ~2–3 (corrections) | **No** — proved + measured (0/20) |
| TM spin gaps, full-molecule quantum | ~1.3 (statistical only) | ~3.5 (best classical) | **On paper yes** — cost gate fails today |
| Quantum-native data | constant copies | grows ×1.5/qubit | **Yes, measured** (95× at n=12, growing) |

One inequality runs the whole map: **advantage exists exactly where the quantum
error bar beats the best classical one at the same guarantee.** Everything else —
shots, sampling cleverness, hardware generations — is commentary.

## 8. Why this matters beyond the headline

- **It stops wasted effort.** Teams were proposing to spend scarce quantum
  hardware time on decisions classical corrections already settle better. Now
  there's a calibrated screen saying which decisions those are.
- **It tells hardware builders what to aim at.** The target is self-defining:
  full-molecule calculations on strongly correlated systems where classical
  exact treatment is impossible — not bigger versions of cropped models.
- **It gives every future claim a test to pass.** Frozen protocol, calibrated
  floors on both sides, exact intervals, pre-registered expansion. Anyone
  claiming decision-level advantage can be asked one question: *show me your
  floor inequality.*

## 9. How to keep reading

**If you have 2 minutes:** the TL;DR box above and the table in §7.

**If you have 10 minutes:** this document, then the journal manuscript's
abstract, §2 (related work), and §7 (discussion) in
[`journal/MANUSCRIPT.md`](../journal/MANUSCRIPT.md).

**If you want the full story:** the thesis
[`thesis/CQN_MTech_Thesis_VU.pdf`](../thesis/CQN_MTech_Thesis_VU.pdf) —
Ch. 1 (question), Ch. 3 (the mathematics, proved traditionally),
Ch. 6 (all experiments: census, sampling probe, hunt, quantum-data separation),
Ch. 7 (the three-regime map), Ch. 9 (conclusions and future scope).

**If you want to check our work:** everything is reproducible from the
repository — frozen datasets with SHA-256 manifests, stdlib census scripts,
Lean formalization with CI axiom audits, and the quantum-data probe, all
linked from the [`README.md`](../README.md).

---

*Quantum disclaimer: all "quantum" answers for molecular decisions in this
research are exact classical solutions of active-space Hamiltonians (emulated
ideal quantum phase estimation), and the quantum-data experiments are
statevector simulations. No quantum hardware was used, and no claim of quantum
computational advantage for classical molecular data is made. The measured
separation in §6 concerns quantum-native data under simulation, with scope
limits stated in the thesis (Ch. 8).*
