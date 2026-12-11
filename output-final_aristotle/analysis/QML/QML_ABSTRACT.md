# ABSTRACT (QML stage) — generated from the frozen claim ledger

Each sentence carries the ledger IDs (`QML_CLAIM_LEDGER.md`) that support it. Numbers are re-checked by
`scripts/check_ledger.py`. The abstract reports a negative result; it contains no claim of novelty in an
absolute sense, superiority, or quantum advantage (ledger L05, L22, L23 are UNSUPPORTED).

---

**A matched-control audit of quantum graph-dynamics features for decision-certified isomer energy ranking**

We asked whether a quantum machine-learning (QML) representation can make selective escalation in isomer energy
comparison more efficient: certifying, relative to G4(MP2), the order of isomer pairs computed with a low-cost method,
with graph-level simultaneous conformal bounds, and sending only uncertified pairs to the reference method [L02].
After a title/abstract-level literature screen in which no retrieved work reached our pre-set overlap threshold for the
chosen design [L04, L06], we tested a Δ-model built on features from simulated interacting quantum dynamics
driven by the molecular graph (one qubit per heavy atom, 1–9 qubits on QM9) [L20], inserted into an unchanged, frozen
certification graph [L01]. On the frozen QM9 test split (181 formula graphs, 1 534 pairs, GFN2-xTB) [L02], the
QML model certified 352 pairs with no wrong certificates, against 287 (2 wrong) for the frozen certifier
(+65, 95 % CI [39, 92], Holm p = 0.0005) [L07, L08], with graph coverage 0.961 [L11]. The mean-field classical limit
of the same dynamics certified 358 pairs (difference −6, CI [−26, 14], p = 0.62) [L07, L09], and a Weisfeiler–Lehman
graph kernel, fingerprint kernel ridge regression and gradient boosting certified 523, 505 and 615 pairs, all
significantly more than the QML model [L07, L10]. The QML model's kernel–target alignment was no higher than that of its
classical controls, and its predictions correlated 0.85 with the mean-field model [L19]. With 1 000 measurement shots
per time point it certified fewer pairs than the frozen certifier (246 vs 287) [L14]; on an external set of 40
graphs it certified 3 pairs versus 4 (underpowered) [L16]. A post-hoc setting in which the QML model exceeded its
mean-field control did not persist across other settings and is reported as exploratory only [L18]. Under the
pre-registered decision rule, whose evaluation was machine-checked, the outcome is "novel but not empirically
better" [L21]: the gain over the frozen certifier is reproduced by classical models using the same or less
information, all computations were classical simulations of ≤ 14 qubits, and no quantum advantage is claimed [L20, L22].
