# Q1-040 - Submission support material: highlights and graphical abstract

**Date:** 2026-12-12
**Status:** Highlights drafted; graphical abstract specified (image generation optional).
**Note:** QMI's submission guidelines fetched on 2026-12-11 do not require highlights or a graphical abstract,
so these are optional support material, not submission blockers.

## Highlights (5, each <= 85 characters)

1. Decision-level evaluation of a quantum graph-dynamics representation.
2. The correction certified 352 isomer pairs vs 287 (+65; Holm p = 4.4e-6), one frozen evaluation.
3. No quantum-specific gain: a mean-field control of the same Hamiltonian matched it (358; p = 0.62).
4. Not robust to training draws (5/20 above baseline) and not useful under finite shots.
5. A matched-control template separates pipeline gain from quantum-specific contribution.

## Graphical abstract (specification)

A single horizontal panel, three zones:

1. **Left - representation.** A small molecule graph -> Hamiltonian H(x) -> simulated time evolution ->
   a 144-dimension feature vector. Label: "quantum-derived features (classically simulated)".
2. **Middle - decision pipeline.** Kernel Δ-model -> corrected isomer gap -> split-conformal bound ->
   certificate (green) or escalate (grey). Label: "unchanged certification layer".
3. **Right - the finding.** Three bars on the same axis: B0 287, QGD-Δ 352, mean-field 358.
   Caption: "pipeline gain, no quantum-specific attribution".

Constraints: grayscale-safe, no claimed advantage, the mean-field bar must be visually adjacent to QGD-Δ.
The existing Figure 1 (`fig1_workflow.png`) already covers zones 1-2 and can be cropped as a base.

**Optional next step:** generate the composite with matplotlib (scripted, reproducible) - say the word and I
will add `Q1_UPGRADE/scripts/q1_040_graphical_abstract.py`.
