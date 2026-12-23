#!/usr/bin/env python3
"""Generate MIDTERM_PRESENTATION.pptx (18 slides) from census numbers.

Stdlib + python-pptx. Charts are native shapes (bars / scatter dots from
census/results/census_results.json), so the deck is editable in PowerPoint.
Run: python3 build_pptx.py  ->  MIDTERM_PRESENTATION.pptx next to this file.
"""
import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "census/results/census_results.json").read_text())
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
NAVY = RGBColor(0x1F, 0x3B, 0x57)
BLUE = RGBColor(0x44, 0x77, 0xAA)
RED = RGBColor(0xCC, 0x66, 0x77)
GREEN = RGBColor(0x22, 0x88, 0x33)
GREY = RGBColor(0x55, 0x55, 0x55)
LIGHT = RGBColor(0xEE, 0xF2, 0xF7)
_n = [0]


def box(slide, x, y, w, h, fill=None):
    from pptx.util import Emu
    shp = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    return shp


def text(slide, x, y, w, h, content, size=14, bold=False, color=None, align=None):
    tx = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tx.text_frame
    tf.word_wrap = True
    lines = content.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln
        p.font.size = Pt(size)
        p.font.bold = bold
        if color is not None:
            p.font.color.rgb = color
        if align is not None:
            p.alignment = align
        p.space_after = Pt(4)
    return tx


def slide(title, bullets, note=None, title_size=30):
    _n[0] += 1
    s = prs.slides.add_slide(BLANK)
    box(s, 0, 0, 13.333, 1.05, NAVY)
    text(s, 0.5, 0.18, 12.3, 0.75, title, size=title_size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    text(s, 0.5, 1.25, 12.3, 5.6, "\n".join("• " + b for b in bullets), size=17)
    text(s, 0.5, 7.08, 12.3, 0.3,
         f"Calibrated Quantum Necessity — MTech midterm  |  {_n[0]}", size=10, color=GREY)
    if note:
        s.notes_slide.placeholders[1].text = note
    return s


# 1 Title
s = prs.slides.add_slide(BLANK); _n[0] += 1
box(s, 0, 0, 13.333, 7.5, NAVY)
text(s, 0.8, 1.6, 11.7, 2.2, "Calibrated Quantum Necessity", size=44, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
text(s, 0.8, 3.2, 11.7, 1.0, "A Decision-Level Frontier for Molecular Energy Ordering", size=26, color=RGBColor(0xFF, 0xFF, 0xFF))
text(s, 0.8, 5.2, 11.7, 1.4, "Jasmine Sultana  •  Dept. of Computer Science, Vidyasagar University  •  [Guide TBD]\nStage 1: formal theory (full proofs; mechanized verification supplementary) + SOTA-relative calibrated census",
     size=17, color=RGBColor(0xDD, 0xE6, 0xF0))
s.notes_slide.placeholders[1].text = "Title slide. Fill author/guide from INPUTS.md before presenting."

slide("Decisions, not energies", [
    "Screening action depends on sign(gap), not chemical accuracy",
    "Certify only when error bound < decision margin; else escalate to expensive reference",
    "Two errors: shot noise (reducible) vs systematic floor (irreducible)",
    "Thesis question: is there a decision quantum can certify that best classical cannot?",
], "Report Ch.1. Emphasize margin vs bound picture verbally.")

slide("Why SOTA-relative? (the QGD-Δ lesson)", [
    "Beating a weak baseline proves nothing about quantum contribution",
    "QGD-Δ: 352 certified vs baseline 287 — but mean-field control 358 (p=0.62)",
    "Classical learners certified 505–615: pipeline gain ≠ quantum gain",
    "Hence comparator = best available classical (SOTA), same guarantee",
], "Preliminary work, report Ch.6.1 / proposal §3.")

slide("Research questions", [
    "RQ1 (screen): what fraction of decisions are advantage-eligible vs SOTA, with CIs?",
    "RQ2 (formal): exact characterization of the eligible set + monotonicity + sharpness",
    "RQ3 (gated): beat SOTA at equal cost/error — only if RQ1 positive AND hardware exists",
    "Both RQ1 outcomes publishable: empty set = boundary theorem, not failure",
], "Proposal §0. RQ3 gated off in Stage 1 (no resource).")

slide("Literature gap (today's rigorous review)", [
    "Lee 2023: no evidence for exponential advantage in ground-state chemistry",
    "Bellonzi 2024: utility × hardness × resources — but per-energy accuracy, no margins/floors",
    "Goings 2022 / Lin 2026: single-system floors block decisions classical also misses",
    "No precedent found for calibrated floor + SOTA-relative census (searched sources)",
    "33 full texts targeted-read; G0 provisional only for Scholar/Scopus/patents",
], "docs/LITERATURE_REVIEW.md. Novelty = combination/estimand, components standard.")

slide("Formal model: the advantage-eligible set", [
    "A* = { d : 2·b̂ < |g_d| ≤ 2·b^SOTA_d }   (quantum certifies, SOTA cannot)",
    "Only estimates observable → band A*_lo ⊆ A* ⊆ A*_hi (proved, sharp)",
    "P7: eligibility requires b̂ < b^SOTA — else A* empty regardless of shots",
    "SES algorithm: calibrate → form bands → check P7 → certify → audit → gate",
], "Report Ch.3 + SES box. Point at the two inequalities.")

# 7 Aim 1
s = slide("Aim 1 — Formal theory: main theorems proved (Gate G1: PASS)", [
    "Band inclusions + sharpness counterexamples + tightness at perfect estimate",
    "Monotonicity in both floors + ladder nesting corollaries",
    "Floor-ordering necessity + emptiness corollary (P7)",
    "Independent mechanized verification (supplementary): full build + axiom audit",
], "AdvantageEligibility.lean (9 theorems) + reused P1/P4/P5/P6 declarations.")
_n[0] -= 0  # slide() already counted

slide("Aim 2 — census design (protocol frozen first)", [
    "Track A: 20 decisions, exact FCI/cc-pVDZ gaps, CASCI(kQ) quantum answers",
    "SOTA comparator NEVPT2(kC) (CCSD(T) sensitivity); LOO conformal floors, δ=0.05",
    "Estimands φ_lo, φ_hi with Clopper–Pearson intervals; 200 nested resplits",
    "SSE17/Track C secondary only (no quantum errors → no φ)",
], "PROTOCOL.md frozen before computation; deviation (LOO) logged there.")

# 9 floors chart (native bars)
_n[0] += 1
s = prs.slides.add_slide(BLANK)
box(s, 0, 0, 13.333, 1.05, NAVY)
text(s, 0.5, 0.18, 12.3, 0.75, "Floors: quantum sits ~3× above classical", size=30, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
fs95 = RES["full_sample_floors"]["cov95"]; fs90 = RES["full_sample_floors"]["cov90"]
data = [("CASCI_Q (quantum)", fs90["CASCI_Q"], fs95["CASCI_Q"], RED),
        ("NEVPT2_C (SOTA)", fs90["NEVPT2_C"], fs95["NEVPT2_C"], BLUE),
        ("CCSD(T) (SOTA)", fs90["CCSD(T)"], fs95["CCSD(T)"], GREEN)]
for i, (lab, v90, v95, col) in enumerate(data):
    y = 1.7 + i * 1.45
    text(s, 0.5, y + 0.25, 2.6, 0.5, lab, size=16, bold=True)
    for j, (v, cc) in enumerate([(v90, BLUE), (v95, RED)]):
        box(s, 3.2, y + j * 0.52, 8.0 * v / 7.5, 0.42, cc)
        text(s, 3.3 + 8.0 * v / 7.5, y + j * 0.52 + 0.05, 1.6, 0.4, f"{v:.2f}", size=14)
text(s, 0.5, 6.35, 12.3, 0.5, "Full-sample conformal floors (kcal/mol)  •  blue = cov0.90, red = cov0.95", size=14, color=GREY)
text(s, 0.5, 7.08, 12.3, 0.3, f"Calibrated Quantum Necessity — MTech midterm  |  {_n[0]}", size=10, color=GREY)
s.notes_slide.placeholders[1].text = "census/results/census_results.json full_sample_floors; cov90 values asserted equal to pilot_numbers.json."

# 10 margins scatter (native shapes)
_n[0] += 1
s = prs.slides.add_slide(BLANK)
box(s, 0, 0, 13.333, 1.05, NAVY)
text(s, 0.5, 0.18, 12.3, 0.75, "Margins vs 2×floors: the eligible interval is empty", size=30, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
per = sorted(RES["primary_per_decision"], key=lambda p: p["m"])
x0, x1, y0, dy, vmax = 1.6, 11.8, 1.55, 0.27, 46.0
def X(m): return x0 + (x1 - x0) * m / vmax
lo2, hi2 = 2 * fs95["NEVPT2_C"], 2 * fs95["CASCI_Q"]
for i, p in enumerate(per):
    y = y0 + i * dy
    text(s, 0.45, y - 0.09, 0.95, 0.25, p["id"], size=11, align=PP_ALIGN.RIGHT)
    shp = s.shapes.add_shape(9, Inches(X(p["m"]) - 0.07), Inches(y), Inches(0.14), Inches(0.14))
    shp.fill.solid(); shp.fill.fore_color.rgb = BLUE; shp.line.fill.background()
    text(s, X(p["m"]) + 0.12, y - 0.09, 1.2, 0.25, f'{p["m"]:.1f}', size=11)
for xv, col, lab in [(lo2, GREEN, f"2·bSOTA={lo2:.2f}"), (hi2, RED, f"2·bhat={hi2:.2f}")]:
    box(s, X(xv), y0 - 0.25, 0.035, len(per) * dy + 0.3, col)
    text(s, X(xv) - 0.9, 6.55, 2.2, 0.3, lab, size=12, bold=True, color=col)
text(s, 0.5, 6.9, 12.3, 0.3, f"A* needs margin > {hi2:.2f} AND ≤ {lo2:.2f} — impossible (P7)  |  {_n[0]}", size=12, color=GREY)
s.notes_slide.placeholders[1].text = "Primary LOO cov95 flags are all zero; lines show full-sample cov95 floors for context."

slide("Census headline result", [
    "Primary: A*_lo = A* = A*_hi = 0 / 20  →  φ = 0 (95% CP upper 0.168; one-sided 0.139)",
    "Every sensitivity also 0: cov0.90, CCSD(T) comparator, 200 nested resplits, family LOO, Mondrian",
    "LOO quantum-floor coverage 0.95 — floor is real, just above classical floors",
    "Gate S0 fires (negative): Stage 1 concludes with the boundary result",
], "census/results/tables.md. Say the upper bound out loud — do not claim φ<5%.")

slide("Calibration honesty (Gate G2: PARTIAL)", [
    "Family transfer cov0.90: hydride→diatomic 1.00, diatomic→hydride 0.64",
    "Exchangeability fails across families (Gibbs et al. predicted mechanism)",
    "Mondrian per-family floors: still φ=0 (coverage 0.91 / 1.00)",
    "Claim: empirically calibrated per population — never distribution-free",
], "Report §6.2. This slide pre-empts the hardest viva question.")

slide("Preliminary pilot synthesis", [
    "Quantum-only decisions: 0/20 main analysis; 0 in 49/54 sensitivity variants",
    "Bigger active space ≠ smaller error (median |err| 1.84 → 2.83, kC→kQ)",
    "Classical NEVPT2 correction (median 0.88) beats exact diagonalization in doubled space",
    "Decisions classical cannot settle are also floor-limited for QPE",
], "PILOT_QPE_FLOOR report Parts IV–X. Feasibility evidence, Ch.6.1.")

slide("Gates dashboard", [
    "G0 prior art: PROVISIONAL (33 full texts read; Scholar/Scopus outstanding)",
    "G1 formal: PASS (CI green, standard axioms only)",
    "G2 calibration: PARTIAL (transfer failure disclosed)",
    "S0 eligibility: FIRES negative (φ_lo = 0)  •  S1 resources: none assumed → Aim 3 stopped",
], "GATE_LOG.md. Stop rule: no new direction invented after a gate fires.")

slide("Contribution", [
    "First SOTA-relative, calibrated, decision-level census of quantum advantage eligibility",
    "Exact formal characterization (band + sharpness + floor-ordering), fully proved",
    "Reusable template: protocol → floors → band → census, fully reproducible",
    "Negative result with exact bounds — prevents weak-baseline advantage claims",
], "Report Ch.6.3. Novelty = estimand + combination, not algorithm.")

slide("Remaining work (final semester)", [
    "G0 finish: Scholar/Scopus/WoS search via institute library; Poiani-2022 text",
    "Census v2 only where quantum answers are computable (target n ≥ 59 for 5% bound)",
    "M6 one-page Aim-3 resource note; M7 final thesis + journal manuscript",
    "Keep mechanized verification green on every push",
], "Report §8 table M1–M7 with current status.")

slide("Limitations — stated plainly", [
    "Curated Track-A population (not random); same-basis truth (basis error excluded)",
    "n=20 → wide bounds; Mondrian bands underpowered",
    "G0 provisional; several 2026 classical-frontier refs are preprints",
    "No quantum hardware used or claimed — emulated ideal QPE only",
], "Pre-empt examiners; each limitation has a mitigation in report Ch.5/7.")

slide("Hunting where advantage exists (screened 11 candidates)", [
    "Escape condition (proved): eligibility requires quantum floor < SOTA bound",
    "SSE17 adiabatic spin gaps PASS the inequality at statistical floor only (1 mHa/energy)",
    "Only A2 (margin 6.9) survives adding basis error; none survive full cost gate today",
    "Cpd I (0.02 margin) and Ti selectivity (sign agreed) fail; Bellonzi/Ru/Fe4S4 need supplement data",
    "Quantum-data: coherent 2,654 vs uniform shadows 251k at n=12 (95x; optimal DFE ties coherent — scoped)"
], "Extended SES screen over literature problem sets. PASS = 2*bQ < margin <= 2*bS; cost gate separate (FTQC-era Toffoli estimates).")
slide("Next phase: beyond the active-space floor", [
    "Extended SES screen: full-Hamiltonian floor decomposition + cost inequality",
    "Literature/resource census (Bellonzi / von Burg / Goings problem sets)",
    "Hybrid calibration: SQD-TCC-style correction vs CASPT2 at equal active space",
    "Gate: hardware demonstration only if a decision class passes screen + calibration",
    "Kill criteria pre-registered: empty screen or correction floor >= CASPT2 floor stops the line",
], "Proposed direction formulated in report Ch.8.1. Stage 1 needs no hardware.")

s = slide("Thank you — questions welcome", [
    "Artefacts: PROTOCOL.md · census/ (data+scripts+results) · mechanized verification (CI)",
    "Branch: thesis/cqn-midterm (Jasy002/QGD-research)",
    "Backup slides: per-decision table, sensitivity grid, viva Q&A (thesis/VIVA_QA.md)",
], "Point to backup (B1–B6 in SLIDES_OUTLINE.md) for deep questions.")

out = HERE / "MIDTERM_PRESENTATION.pptx"
prs.save(str(out))
print(f"wrote {out} slides={len(prs.slides)}")
