# PILOT_QPE_FLOOR — prior-art check and 20-decision feasibility pilot

Separate project. QGD-Δ material is frozen and was not modified.

**Verdict: NO-GO.** See `PILOT_REPORT.md`.

| file | content |
|---|---|
| `PILOT_PROTOCOL.md` | settings and kill criteria, committed before any outcome was computed |
| `PRIOR_ART_AUDIT.md` | Parts I–II: full-text audit, overlap matrix, provisional novelty statement |
| `PILOT_REPORT.md` | Parts III–XII and the 20-item final decision |
| `results/tables.md`, `results/pilot_numbers.json` | all computed numbers |
| `results/qpe_emulation.json` | exact-spectrum QPE emulation |
| `results/sse17_published.csv`, `results/trackC_published.csv` | transcribed published data (with sources) |
| `results/states/` | per-state energies (PySCF, cc-pVDZ, frozen core) and active-space integrals |
| `results/lit_search.jsonl`, `results/lit_citers.jsonl` | literature-search log |
| `scripts/` | `run_all.sh` (states) → `analyze.py`, `qpe_emulate.py`, `pauli_norm.py`, `report_numbers.py` |
