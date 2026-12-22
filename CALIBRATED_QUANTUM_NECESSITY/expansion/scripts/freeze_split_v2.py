#!/usr/bin/env python3
"""Freeze split v2 for the full expansion cohort (batches 1+2).

Rule (EXPANSION_ADDENDUM2.md): expansion decisions sorted by id
(D21..D77 with batches 1+2 in states_expansion.py), index % 3 == 0 ->
calibration (19), else evaluation (38). Must run BEFORE any batch-2
gap is computed; refuses to overwrite split_frozen_v2.json.
Batch-1's split_frozen.json (21 decisions, 7/14) is retained unchanged
as the batch-1 record; census_expansion.py prefers v2 when present.
"""
import json
from pathlib import Path

import states_expansion as ST

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "results" / "split_frozen_v2.json"


def main():
    if OUT.exists():
        raise SystemExit(f"refusing to overwrite frozen split: {OUT}")
    ids = sorted(ST.EXPANSION_IDS)
    rows = [dict(id=i, family="XH2", assignment=("calibration" if k % 3 == 0 else "evaluation"))
            for k, i in enumerate(ids)]
    doc = dict(
        frozen="2026-12-21",
        source="CALIBRATED_QUANTUM_NECESSITY/expansion/EXPANSION_ADDENDUM2.md",
        rule="sorted by id within expansion cohort (batches 1+2); index % 3 == 0 -> calibration",
        note=("57 expansion decisions -> 19 calibration / 38 evaluation. Finite floor at "
              "delta=0.05 (needs >=19 cal). Phi <5% one-sided threshold needs >=59 evaluation "
              "(batch 3); until then label stays underpowered-exploratory per addendum."),
        decisions=rows,
        n_calibration=sum(r["assignment"] == "calibration" for r in rows),
        n_evaluation=sum(r["assignment"] == "evaluation" for r in rows),
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"frozen {len(rows)} decisions -> {OUT} "
          f"(calibration {doc['n_calibration']}, evaluation {doc['n_evaluation']})")


if __name__ == "__main__":
    main()
