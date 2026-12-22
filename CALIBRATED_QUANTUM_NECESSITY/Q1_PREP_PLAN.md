# CQN Q1 preparation plan

**Created:** 2026-12-21 · **Branch:** `thesis/cqn-midterm` (the active research line; `main` carries the earlier QGD-Delta paper)
**Scope:** planning only. This file changes no experiment, census result, manuscript claim or frozen protocol.
**Evidence sources:** `journal/QMI_CHECKLIST.md`, `journal/RED_TEAM_Q1.md`, `journal/EXPANSION_PROTOCOL.md`,
`journal/SUPPLEMENTARY.md`, `PROTOCOL.md`, `GATE_LOG.md`, `thesis/MIDTERM_REPORT.md`, `docs/LITERATURE_REVIEW.md`,
`INPUTS.md`, and the verification run recorded in §6.

## 1. Where the line stands

The CQN line is a SOTA-relative, decision-level study of quantum advantage eligibility for molecular
energy ordering, with a Lean 4 formalization and a calibrated census.

**Scientific core: done and internally consistent.**

- Formal object `A* = {d : 2*bhat < |g_d| <= 2*bS_d}` with Lean-proved identification band, sharpness,
  monotonicity, floor-ordering necessity (P7), SES stop-rule necessity and the SES-DRQR reduction.
  CI-verified with standard axioms only (GATE_LOG G1 PASS).
- Census on Track A (n = 20), protocol frozen before computation: `A*_lo = A* = A*_hi = 0/20`,
  `phi = 0` with two-sided 95% CP upper bound 0.168 (one-sided 0.139).
  Quantum floor 6.65 kcal/mol (cov 0.95) vs NEVPT2 2.16 / CCSD(T) 2.75 - the eligible set is empty
  by floor ordering, not by counting. All sensitivities empty; family transfer 0.64 is disclosed.
- Q1 journal package drafted for *Quantum Machine Intelligence*: manuscript (224-word abstract),
  37-entry bib, 300-dpi TIFF figures, cover letter, highlights, checklist, expansion protocol,
  hostile-referee review, supplementary index, licence files, `CITATION.cff`.

**Verdict:** the paper is scientifically submittable as a boundary (negative) result, but it is not
submission-ready. Blockers are (i) author/admin fields, (ii) archive DOI and format conversion,
(iii) prior-art search scope, and (iv) - the main acceptance risk - the n = 20 exploratory scale,
which a Q1 referee will read as "upper bound 13.9%, data dredging" (red team R2).

## 2. Readiness matrix

| Area | Status | Evidence | Blocker |
|---|---|---|---|
| Lean formalization + CI | PASS | GATE_LOG G1; runs 50794354529, 50803032085, 50810384301, 50821590430 | - |
| Census reproducibility | PASS | scripts rerun byte-identically on Windows (plain `python`); CI job `cqn-census.yml` added | - |
| Protocol frozen | PASS | `PROTOCOL.md` + git history | - |
| Primary statistical result | PASS (boundary) | `census/results/tables.md` | n = 20 -> wide upper bound |
| G0 prior art | PROVISIONAL | `docs/G0_POSITIONING_DOSSIER.md`, `docs/LITERATURE_REVIEW.md` | Scholar/Scopus/WoS/patents; 1 proceedings text |
| G2 calibration | PARTIAL | GATE_LOG | family transfer 0.64; n too small |
| Author block + declarations | FAIL | `INPUTS.md`, `journal/MANUSCRIPT.md` declarations | author-supplied |
| Data/code DOI + licence | FAIL/PARTIAL | `journal/QMI_CHECKLIST.md` items 11-12 | Zenodo mint; author confirm |
| Format (Word/LaTeX) | PENDING | checklist items 2, 6 | conversion |
| Reference DOI enrichment | PARTIAL | checklist item 8 | journal-version DOIs |
| Expansion census (n >= 59) | NOT STARTED | `journal/EXPANSION_PROTOCOL.md` | compute + data |

## 3. Work plan

Task IDs use the `CQ1-` prefix to avoid collision with the QGD-Delta plan's `Q1-` IDs.

### Phase A - Author/admin closure (blocking, author-supplied)

| ID | Task | Done when | Notes |
|---|---|---|---|
| CQ1-A1 | Fill `INPUTS.md`: names/order, roll number, guide, department/institute, template, midterm date, registered title | No `[TBD]` left in `INPUTS.md` | Only author can supply |
| CQ1-A2 | Complete the 7 declarations: competing interests, funding, CRediT contributions, ORCID, AI-use wording, data availability, code availability | No `[AUTHORS TO ...]` left in `MANUSCRIPT.md` | Ethical disclosure |
| CQ1-A3 | Confirm licence split: MIT for code, CC-BY-4.0 for paper | Licence named in manuscript + `CITATION.cff` | Files already in `journal/` |
| CQ1-A4 | Record the title decision (CQN working title vs registered thesis title) | One title everywhere | Title was never registered per INPUTS |
| CQ1-A5 | Mint Zenodo DOI for the frozen branch tip; update `CITATION.cff`, data-availability statement | DOI resolves | Mint only after content freeze |
| CQ1-A6 | Create QMI submission account metadata; re-check live guidelines | Checklist re-dated | Live guidelines checked 2026-12-21 (checklist updated: EPS/600-dpi figures, full DOI links, AI-use in Methods); account metadata is author-side |

### Phase B - Scientific hardening (main acceptance lever)

| ID | Task | Done when | Notes |
|---|---|---|---|
| CQ1-B1 | **Expansion census to n >= 59 Tier-1 decisions** under the frozen `EXPANSION_PROTOCOL.md` (independent split, stratified, per-cohort phi) | Confirmatory phi with one-sided 95% upper bound < 5% (or a positive lower bound) | The proposal's S0 threshold; directly retires red-team R2. Feasibility verified 2026-12-21 (pilot pipeline reproduces to <=7e-14 Ha). **Batch 1 done 2026-12-22**: 21/21 XH2 states computed, no failures; frozen 7/14 split is below the finite-floor minimum (19 calibration at 0.95), so the confirmatory phi is NOT claimable and `confirmatory_analysis.json` is labelled underpowered-exploratory. Descriptive (leakage-labelled) floors at cov0.95: quantum 8.43 vs NEVPT2 4.79 vs CCSD(T) 0.39; LOO quantum coverage 0.952; eligible set empty - the boundary result persists. Addendum 2 frozen 2026-12-21 (EXPANSION_ADDENDUM2.md): +12 molecules (GeH2, PH2, NH2, SiH2-, CH2-, GeH2+, PH2-, NH2-, BeH2+, MgH2+, CaH2+, BH2-Q states reusing pilot D states) -> 57 expansion decisions, split v2 19 cal / 38 eval (finite cov0.95 floors; phi<5% needs batch 3 to 59 eval). Batch-2 compute (35 states) pending desktop; runner/split scripts committed. Batch-1 LOO descriptives independently verified 2026-12-21 (expansion_loo.json: floors 8.43/4.79/0.39, coverage 0.952) |
| CQ1-B2 | Source per-decision published SOTA classical bounds (DMRG/CASPT2/DLPNO-CCSD(T)) or formally justify computed NEVPT2 as the SOTA comparator; log derivation rules | Every bS_d has a source + rule | Red-team M2 |
| CQ1-B3 | Fix census portability: write outputs with `encoding="utf-8", newline="\n"` (or document `PYTHONUTF8=1`), pin Python, log as a protocol deviation; investigate the one-ULP `mean_abs_diff_eps` difference | Byte-identical rerun on a clean checkout | **DONE 2026-12-21**: explicit UTF-8/LF writes, UTF-8 stdout, `math.fsum` for the one-ULP mean; full rerun leaves `git status` clean; deviation logged in `PROTOCOL.md` §9 |
| CQ1-B4 | Add a census CI job (`census.yml`) that runs the scripts and `git diff --exit-code` | CI green | **DONE 2026-12-21**: `.github/workflows/cqn-census.yml` (manifest check + rebuild + byte-identical diff + headline assertions; assertions verified locally) |
| CQ1-B5 | Optional: per-decision calibration-size sensitivity (leave-2-out / jackknife) | Table in supplementary | **DONE 2026-12-21**: leave-2-out cov0.90 floor distribution in census_results.json (min 4.97 / median 6.65 / max 6.65) + calibration bootstrap |

### Phase C - Prior-art closure (G0)

| ID | Task | Done when | Notes |
|---|---|---|---|
| CQ1-C1 | Scholar/Scopus/Web of Science/patents search via the institute library; log queries and screening | `docs/review/search_logs/` updated | G0 PROVISIONAL only for these |
| CQ1-C2 | Retrieve Poiani 2022 proceedings full text (META tier) and the 3 remaining bandit-proceedings texts | Reading log tier upgraded or NOT-FOUND | Existence-only use now |
| CQ1-C3 | Re-issue the G0 verdict in `GATE_LOG.md` and the dossier | G0 PASS (or scoped PASS) | Red-team R3 |

### Phase D - Manuscript and format

| ID | Task | Done when | Notes |
|---|---|---|---|
| CQ1-D1 | Enrich reference DOIs to journal versions (`build_bib.py` + `verified_seeds.json`); verify 37/37 entries | Every entry has final DOI or justification | **DONE 2026-12-21 (+round 2)**: 7 journal DOIs (Crossref) + round-2 OpenAlex enrichment (`DOI_ENRICHMENT_LOG2.md`): 33/37 entries carry a DOI (6 arXiv-form); remaining 4 (bowles2024 preprint, kaufmann2016 JMLR, kalyanakrishnan2012/gabillon2012 COLT) justified no-DOI in log |
| CQ1-D2 | Convert `MANUSCRIPT.md` to the QMI LaTeX (or Word) template: equations, name-year citations, alphabetical refs, figure placement | Template builds to PDF | **PARTIAL 2026-12-21**: Word draft built (`journal/MANUSCRIPT.docx` via `build_docx.py`, 3 tables + 2 figures embedded); final template polish pending author fields |
| CQ1-D3 | Final title page: authors, affiliations, corresponding e-mail, ORCID | No placeholders | Depends on A1 |
| CQ1-D4 | Visual PDF check + accessibility: 300-dpi TIFF, colour+pattern, contrast, alt text | Signed-off page-level check | Checklist items 16-17 |
| CQ1-D5 | Final consistency audit: every number against `census_results.json`; every claim against the claim-evidence classification; prohibited-wording list; abstract word count | Audit 0 mismatches | Mirrors the QGD-Delta audit discipline |

### Phase E - Submission

| ID | Task | Done when | Notes |
|---|---|---|---|
| CQ1-E1 | Final cover letter + highlights (placeholders resolved) | Ready to paste | Depends on A |
| CQ1-E2 | Pre-write the response to R1-R3 (novelty, scale, G0 scope) | Draft in `journal/` | Red-team verdict expects major revision |
| CQ1-E3 | Submit to QMI (or the re-decided venue) and archive the confirmation | Confirmation stored | After B1 or an explicit decision to submit at n = 20 |

## 4. Sequencing and gates

```
A (author/admin) --blocks--> D3, E
B1 (expansion)   --blocks--> E for the strong track (recommended)
B3/B4 (CI)       --independent, do first (cheap)
C (G0)           --blocks--> novelty claims at submission
D (format)       --after A, B1 content freeze
E                --after A, C, D; DOI (A5) minted at freeze
```

**Two tracks:**

- **Short track (submit now-ish):** A + C + D + E with n = 20. Honest boundary-result framing;
  expect major revision. Upper bound stays 13.9% (one-sided), and "calibrated" stays per-population wording.
- **Strong track (recommended):** add B1 (n >= 59, confirmatory) + B2 before E. This is the difference
  between an exploratory re-analysis and a pre-registered confirmatory census with an upper bound < 5%,
  which is what the proposal's own S0 threshold defines and what red-team R2 demands.

**Effort estimate:** A: 1-2 days (author); B3/B4: hours; B1: days of desktop compute plus PySCF setup;
C: days to weeks (library access); D: 2-4 days; E: 1 day.

## 5. Not in this plan

- The DRQR theory paper is a separate line (`Q1-050 ... Q1-052` in `Q1_UPGRADE/TASKBOARD.md` on `main`).
  Its SES-DRQR reduction work landed on this branch but it is not part of the CQN journal package.
- The QGD-Delta empirical paper (Paper A) keeps its own plan in `Q1_UPGRADE/`.

## 6. What was verified in this session (2026-12-21, Windows, Python 3.11.9)

1. `python census/scripts/build_dataset.py` reproduces the four frozen CSVs (SHA-256 values match the
   committed manifest content).
2. `python census/scripts/census.py` originally **failed on Windows** with
   `UnicodeEncodeError: 'charmap' codec can't encode character '\u2286'` - the
   script wrote with `Path.write_text` and no explicit encoding (cp1252 on
   Windows) and CRLF line endings. **Fixed 2026-12-21**: explicit UTF-8/LF on
   all writes, UTF-8 stdout, and `math.fsum` for the one-ULP
   `mean_abs_diff_eps_vs_pilot_cov90` difference (0.6121143144223868 ->
   platform-stable). A full rerun of all three scripts now leaves
   `git status` clean with plain `python` on Windows.
3. All headline values from the run match `census/results/tables.md`: primary 0/0/0 of 20,
   phi CP95 upper 0.1684, LOO coverage 0.950 [0.7513, 0.9987], nested-resplit mean coverage 0.933,
   family transfer 1.000/0.636, all sensitivities empty.
4. `output-final_aristotle/RequestProject/AdvantageEligibility.lean` exists with 16 theorem/lemma
   declarations; `.github/workflows/cqn-lean.yml` exists.
5. Expansion feasibility: a `--system-site-packages` venv with PySCF 2.15.1 (numpy 2.4.6,
   scipy 1.17.1 inherited) was created under the temp directory and the pilot `compute_state.py`
   was run on `BH_X1Sp` in a scratch copy (frozen results untouched). Geometry and every ladder
   energy match the stored pilot record to <= 7e-14 Hartree; wall time 63 s. The n >= 59 census is
   therefore compute-feasible here; it is deliberately not started before an addendum freezes the
   candidate list (protocol requirement).
