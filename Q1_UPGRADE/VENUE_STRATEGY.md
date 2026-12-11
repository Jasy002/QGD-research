# Venue strategy

Quartiles change yearly - verify the current JCR/Scopus quartile at decision time. This file records the
**fit** analysis, not an impact claim.

## Candidate venues

| Venue | Type | Fit | Strengths of the project for it | Weakness to fix first |
|---|---|---|---|---|
| Quantum Machine Intelligence (Springer) | QML methods | High - the project assumed it in the author checklist | Decision-level evaluation, matched controls, honest negative result | Needs a clear methodological contribution and clean references |
| Machine Learning: Science and Technology (IOP) | ML for science | High | Reproducibility, matched-control template, real chemistry pipeline | Needs the statistical rigor upgrades (G3-G5) |
| Digital Discovery (RSC) | Chemistry + ML | Medium-high | Molecular screening decision framing, QM9/GMTKN55 | Must emphasize chemistry impact over quantum framing |
| Journal of Cheminformatics (Springer) | Cheminformatics | Medium | Certification/isomer ordering workflow | Stronger practical contribution needed |
| Quantum (open access) | Quantum science | Medium | Formal + empirical quantum angle | Quantum-specific advantage is not established - risky |
| npj Quantum Information | Quantum | Low-medium | High bar, positive results expected | Negative attribution result may be a hard sell |

## Shortlist (Phase 0 decision, 2026-12-11)

1. **Quantum Machine Intelligence (Springer)** - primary target. It is the venue already assumed in the
   project's author-confirmation documents, it is QML-focused, hybrid (no mandatory APC), and has no page
   charges. The negative-result/matched-control framing fits its "Research Article" type.
2. **Digital Discovery (RSC)** - best chemistry-facing alternative. Fits the molecular-screening framing, but it
   is gold open access with a **£2,200 APC**, so it needs a funding source.
3. **Machine Learning: Science and Technology (IOP)** - strong ML-for-science fit; requirements to be completed
   (the IOP submission page returned 404 on 2026-12-11).

## Requirements matrix (QMI and Digital Discovery checked 2026-12-11)

| Requirement | Quantum Machine Intelligence | Digital Discovery | Project status |
|---|---|---|---|
| Access model | Hybrid; no page charges | Gold OA, APC £2,200 | - |
| Abstract length | **150-250 words** | per article type | **FAIL** - current abstract is 353 words |
| Keywords | 4-6 | - | Not prepared |
| Citation style | **Name-year (Harvard)**, reference list alphabetized | RSC style | **FAIL** - manuscript uses numeric `[n]` |
| DOI format | Full links `https://doi.org/...` | - | **FAIL** - 0/23 currently |
| Reference list | Only cited works; all authors ideally | - | **FAIL** - 9 uncited entries |
| Data availability statement | Mandatory | Mandatory | **FAIL** - missing DOI/repository |
| Author contributions | Mandatory at submission | Yes | **BLOCKED** - 13 roles unassigned |
| Competing interests | Mandatory | Yes | **BLOCKED** |
| Funding statement | Mandatory | Yes | **BLOCKED** |
| ORCID | If available | - | Not recorded |
| Formatting | Word or LaTeX; decimal headings <= 3 levels; tables via table function | RSC template | DOCX exists; check heading levels |
| LLM use | Must be documented in Methods | Policy exists | Document if applicable |
| Figures | EPS/TIFF preferred; embedded in body acceptable | - | PNG/PDF exist; check formats |

**Implication:** the primary venue (QMI) adds three concrete manuscript requirements beyond the current
checklist: shorten the abstract to <= 250 words, convert to name-year citations, and document any LLM use in
the Methods section.

## Decision criteria

1. A venue where a **rigorous negative/methodological result** is welcome beats a venue that only rewards positive results.
2. Open-access cost must be checked before submitting (APC).
3. Prefer a venue whose reviewers will test reproducibility - the project is strongest there.
