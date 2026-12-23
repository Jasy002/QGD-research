"""Confirmatory analysis of the expansion census (independent split).

Design frozen in EXPANSION_ADDENDUM.md §3 and journal/EXPANSION_PROTOCOL.md:
floors from calibration decisions only, flags on evaluation decisions,
per-cohort and pooled phi with Clopper-Pearson intervals. The floor and CP
rules are imported from the pilot census script so they are identical.

usage: python census_expansion.py [--coverage 0.95] [--qmethod CASSCF_Q]
                                  [--cmethod NEVPT2_C]

Writes ../results/confirmatory_analysis.json. Until the frozen split has a
finite floor (>= 19 calibration decisions at 0.95) and n >= 59 evaluation
decisions, the output is labelled `underpowered-exploratory` - never
confirmatory.
"""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import states_expansion as ST

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
H2K = 627.509474
_SPLIT_V2 = RES / "split_frozen_v2.json"
SPLIT = _SPLIT_V2 if _SPLIT_V2.exists() else RES / "split_frozen.json"


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pilot = _load(HERE.parents[1] / "census/scripts/census.py", "pilot_census")


def load_states():
    out = {}
    for f in sorted((RES / "states").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        out[d["name"]] = d
    # Batch-2 BH2 reuses pilot doublet states (same pipeline; see
    # EXPANSION_ADDENDUM2.md). Copy/symlink BH2_D_*.json into RES/states on
    # the compute machine, or they are loaded from the pilot results dir.
    pilot_states = HERE.parents[2] / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/results/states"
    for name in ("BH2_D_bent", "BH2_D_lin"):
        fp = pilot_states / f"{name}.json"
        if name not in out and fp.exists():
            out[name] = json.loads(fp.read_text(encoding="utf-8"))
    return out


def decision_rows(S):
    rows = []
    for did, a, b, cat, desc in ST.DECISIONS:
        if did not in ST.EXPANSION_IDS or a not in S or b not in S:
            continue
        A, B = S[a], S[b]
        r = dict(id=did, A=a, B=b, category=cat, desc=desc, delta={})
        for m in set(A["E"]) & set(B["E"]):
            if A["E"][m] is None or B["E"][m] is None:
                continue
            r["delta"][m] = (A["E"][m] - B["E"][m]) * H2K
        if "FCI" in r["delta"]:
            r["truth"] = r["delta"]["FCI"]
            rows.append(r)
    return rows


def analyse(rows, split, coverage, qmethod, cmethod):
    assign = {d["id"]: d for d in split["decisions"]}
    cal = [r for r in rows if assign.get(r["id"], {}).get("assignment") == "calibration"]
    ev = [r for r in rows if assign.get(r["id"], {}).get("assignment") == "evaluation"]
    qerr = [abs(r["delta"][qmethod] - r["truth"]) for r in cal if qmethod in r["delta"]]
    serr = [abs(r["delta"][cmethod] - r["truth"]) for r in cal if cmethod in r["delta"]]
    bq = pilot.conformal_floor(qerr, coverage)
    bs = pilot.conformal_floor(serr, coverage)
    finite = math.isfinite(bq) and math.isfinite(bs)

    flags = []
    for r in ev:
        if qmethod not in r["delta"] or cmethod not in r["delta"]:
            continue
        m, gs, best = abs(r["truth"]), r["delta"][cmethod], bs
        flags.append(dict(
            id=r["id"], family=assign[r["id"]].get("family", "XH2"), m=m,
            A_lo=(2 * bq < abs(gs) - best) and (abs(gs) + best <= 2 * bs),
            A_star=(2 * bq < m) and (m <= 2 * bs),
            A_hi=(2 * bq < abs(gs) + best) and (abs(gs) - best <= 2 * bs)))

    def counts(sel):
        n = len(sel)
        return dict(n=n,
                    n_lo=sum(f["A_lo"] for f in sel),
                    n_star=sum(f["A_star"] for f in sel),
                    n_hi=sum(f["A_hi"] for f in sel),
                    phi_lo_cp95=pilot.cp_interval(sum(f["A_lo"] for f in sel), n) if n else None,
                    phi_star_cp95=pilot.cp_interval(sum(f["A_star"] for f in sel), n) if n else None,
                    phi_hi_cp95=pilot.cp_interval(sum(f["A_hi"] for f in sel), n) if n else None)

    families = sorted({f["family"] for f in flags})
    out = dict(
        frozen_split=split["frozen"], coverage=coverage, qmethod=qmethod, cmethod=cmethod,
        n_calibration=len(cal), n_evaluation=len(ev), n_scored=len(flags),
        floors=dict(quantum=bq if math.isfinite(bq) else "inf",
                    sota=bs if math.isfinite(bs) else "inf"),
        finite_floor=finite,
        complete=len(rows) == len(ST.EXPANSION_IDS),
        label=("confirmatory" if finite and len(flags) >= 59 else "underpowered-exploratory"),
        pooled=counts(flags),
        per_family={fam: counts([f for f in flags if f["family"] == fam]) for fam in families},
        per_decision=flags,
    )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coverage", type=float, default=0.95)
    ap.add_argument("--qmethod", default="CASSCF_Q")
    ap.add_argument("--cmethod", default="NEVPT2_C")
    a = ap.parse_args()
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    rows = decision_rows(load_states())
    out = analyse(rows, split, a.coverage, a.qmethod, a.cmethod)
    path = RES / "confirmatory_analysis.json"
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    p = out["pooled"]
    print(f"label={out['label']} complete={out['complete']} "
          f"cal={out['n_calibration']} eval={out['n_evaluation']} scored={out['n_scored']}")
    print(f"floors quantum={out['floors']['quantum']} sota={out['floors']['sota']} finite={out['finite_floor']}")
    print(f"pooled A_lo={p['n_lo']} A*={p['n_star']} A_hi={p['n_hi']} of {p['n']} -> {path}")


if __name__ == "__main__":
    main()
