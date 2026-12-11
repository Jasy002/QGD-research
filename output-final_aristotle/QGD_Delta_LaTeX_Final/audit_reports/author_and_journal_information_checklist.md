# QGD-Delta — Author and Journal Information Checklist

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY author and journal information audit

---

## 1. Author Information — ALL MISSING

The following author information fields are present as placeholders in the manuscript and MUST be completed by the authors before submission:

| Field | Current Value | Required | Status |
|-------|--------------|----------|--------|
| Author names | `[Author Name(s)]` | Real author names | MISSING |
| Affiliations | `[Affiliation(s)]` | Real affiliations | MISSING |
| Corresponding author | `Corresponding author: [e-mail address]` | Name + email | MISSING |
| Email addresses | `[e-mail address]` | Real email addresses | MISSING |

**Location:** `main.tex` line 39:
```latex
\author{[Author Name(s)] $\cdot$ [Affiliation(s)] $\cdot$ Corresponding author: [e-mail address]}
```

---

## 2. Journal Information — NOT SELECTED

| Item | Status | Notes |
|------|--------|-------|
| Target journal | NOT SELECTED | "The journal is currently undecided" |
| Journal-specific formatting | NOT APPLIED | Journal-neutral formatting used |
| Page limits | UNKNOWN | Depends on target journal |
| Reference style | unsrtnat | May need to change |
| Figure format requirements | UNKNOWN | Depends on target journal |

**The manuscript uses journal-neutral formatting (article class, 11pt, 1in margins, standard packages).**

---

## 3. Missing Submission Components

The following components are NOT present in the manuscript and will need journal-specific adaptation:

| Component | Status | Notes |
|-----------|--------|-------|
| Funding statement | MISSING | Not in manuscript |
| Acknowledgments | MISSING | Not in manuscript |
| Conflict-of-interest statement | MISSING | Not in manuscript |
| Ethics statement | MISSING | Not in manuscript |
| Data availability declaration | MISSING | Draft available in reproducibility report |
| Author contributions | MISSING | Not in manuscript |
| ORCID iDs | MISSING | Not in manuscript |
| Keywords | PRESENT | Line 50 of main.tex |

---

## 4. Placeholder Text Check

Searched `main.tex` for placeholder text that could be accidentally presented as completed:

| Pattern | Found | Location |
|---------|-------|----------|
| `[Author Name(s)]` | YES | Line 39 |
| `[Affiliation(s)]` | YES | Line 39 |
| `[e-mail address]` | YES | Line 39 |
| `TODO` | NO | — |
| `FIXME` | NO | — |
| `XXX` | NO | — |
| `placeholder` | NO | — |

**Result: Only the 3 author placeholder fields remain. No other placeholder text found.**

---

## 5. Journal-Neutral Formatting Assessment

| Element | Current | Journal-Neutral? |
|---------|---------|-----------------|
| Document class | article (11pt) | YES |
| Margins | 1 inch | YES |
| Bibliography style | unsrtnat | MAY NEED CHANGE (depends on journal) |
| Figure placement | [htbp] | YES |
| Table placement | [htbp] | YES |
| Caption style | Standard | YES |
| Section numbering | Standard | YES |

**Status: Journal-neutral formatting maintained. Ready for journal-specific adaptation.**

---

## 6. Author Action Checklist

Before journal submission, authors must:

- [ ] Replace `[Author Name(s)]` with actual author names
- [ ] Replace `[Affiliation(s)]` with actual affiliations
- [ ] Replace `[e-mail address]` with actual corresponding author email
- [ ] Select target journal
- [ ] Add funding statement
- [ ] Add acknowledgments
- [ ] Add conflict-of-interest statement
- [ ] Add ethics statement (if required)
- [ ] Add data availability declaration
- [ ] Add author contributions (if required)
- [ ] Add ORCID iDs (if required)
- [ ] Apply journal-specific formatting (reference style, page limits, figure formats)

---

## 7. Overall Status

**Status: AUTHOR INPUT REQUIRED**

The manuscript is scientifically complete but cannot be submitted without author information (names, affiliations, email) and journal selection. All placeholders are clearly marked and easily identifiable.