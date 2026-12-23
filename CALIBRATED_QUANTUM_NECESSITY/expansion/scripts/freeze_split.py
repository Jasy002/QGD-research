"""Freeze the calibration/evaluation split for the expansion cohort.

Rule frozen in EXPANSION_ADDENDUM.md §3: decisions sorted by id within the
XH2 cohort, `calibration` when index % 3 == 0, `evaluation` otherwise.
Must run BEFORE any expansion gap is computed; refuses to overwrite an
existing split file.
"""
import json
from pathlib import Path

import states_expansion as ST

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "results" / "split_frozen.json"


def main():
    if OUT.exists():
        raise SystemExit(f"refusing to overwrite frozen split: {OUT}")
    ids = sorted(ST.EXPANSION_IDS)
    rows = [dict(id=i, family="XH2", assignment=("calibration" if k % 3 == 0 else "evaluation"))
            for k, i in enumerate(ids)]
    doc = dict(
        frozen="2026-12-21",
        source="CALIBRATED_QUANTUM_NECESSITY/expansion/EXPANSION_ADDENDUM.md §3",
        rule="sorted by id within cohort; index % 3 == 0 -> calibration, else evaluation",
        note=("finite split-conformal floor at delta=0.05 needs >= 19 calibration decisions; "
              "analysis is 'underpowered-exploratory' until then"),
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
