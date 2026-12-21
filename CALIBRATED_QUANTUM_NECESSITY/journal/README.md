# Journal submission package (QMI-targeted draft)

| File | Purpose |
|---|---|
| `MANUSCRIPT.md` | Journal draft (abstract 224 words; convert to Word/LaTeX at submission) |
| `references.bib` | 37 verified entries (build: `build_bib.py` from `../docs/review/search_logs/verified_seeds.json`) |
| `figures_tiff/` | Fig. 1–2, 300 dpi TIFF/LZW (build: `make_tiff_figures.py`, Pillow) |
| `cover_letter.md`, `highlights.md` | Drafts (author placeholders) |
| `QMI_CHECKLIST.md` | Venue checklist with current pass/fail status |
| `EXPANSION_PROTOCOL.md` | Frozen confirmatory expansion protocol (n≥59, independent split) |
| `RED_TEAM_Q1.md` | Hostile-referee simulation + dispositions |
| `SUPPLEMENTARY.md` | Supplementary index (S1–S10) |
| `LICENSE-MIT.txt`, `LICENSE-CC-BY-4.0.txt`, `CITATION.cff` | Licence/Zenodo-ready metadata (author confirmation pending) |

**Remaining before submission:** author block + declarations, Zenodo DOI,
format conversion, reference DOI enrichment, live QMI guideline check.
See `QMI_CHECKLIST.md`. Scientific content is frozen at branch tip except
for the expansion protocol's confirmatory census (future work).
