#!/usr/bin/env python3
"""Descriptive LOO analysis of the expansion cohort (batch 1+).

Independent recomputation of the addendum's descriptive numbers from the
stored per-state JSONs (no PySCF needed): per-decision gaps by method,
full-sample and leave-one-out conformal floors (cov0.90/0.95), LOO
coverage, and eligibility flags vs the NEVPT2_C comparator. This is
descriptive/leakage-labelled (full-sample floors), NOT the confirmatory
split analysis in census_expansion.py.

usage: python analyze_expansion_loo.py   ->  ../results/expansion_loo.json
"""
import importlib.util
import json
import math
from pathlib import Path

import states_expansion as ST

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
PILOT_STATES = (HERE.parents[2]
                / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/results/states")
H2K = 627.509474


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
    # Batch-2 BH2 reuses pilot D states (same pipeline); fall back to pilot dir.
    for name in ("BH2_D_bent", "BH2_D_lin"):
        fp = PILOT_STATES / f"{name}.json"
        if name not in out and fp.exists():
            out[name] = json.loads(fp.read_text(encoding="utf-8"))
    return out


def decision_rows(S):
    rows = []
    for did, a, b, cat, desc in ST.DECISIONS:
        if did not in ST.EXPANSION_IDS or a not in S or b not in S:
            continue
        A, B = S[a], S[b]
        r = dict(id=did, category=cat, desc=desc, delta={})
        for m in set(A["E"]) & set(B["E"]):
            if A["E"][m] is None or B["E"][m] is None:
                continue
            r["delta"][m] = (A["E"][m] - B["E"][m]) * H2K
        if "FCI" in r["delta"] and "CASSCF_Q" in r["delta"]:
            r["truth"] = r["delta"]["FCI"]
            rows.append(r)
    return rows


def floors_and_flags(rows, coverage):
    def errs(m):
        return {r["id"]: abs(r["delta"][m] - r["truth"]) for r in rows if m in r["delta"]}
    out = {}
    for m in ("CASSCF_Q", "NEVPT2_C", "CCSD(T)", "CASSCF_C", "CASSCF_M"):
        e = errs(m)
        if e:
            out[m] = {"n": len(e), "full_floor": pilot.conformal_floor(list(e.values()), coverage)}
    per = []
    for r in rows:
        if "NEVPT2_C" not in r["delta"]:
            continue
        bq = pilot.conformal_floor([abs(x["delta"]["CASSCF_Q"] - x["truth"])
                                    for x in rows if x["id"] != r["id"]], coverage)
        bs = pilot.conformal_floor([abs(x["delta"]["NEVPT2_C"] - x["truth"])
                                    for x in rows if x["id"] != r["id"]], coverage)
        m_, gs = abs(r["truth"]), r["delta"]["NEVPT2_C"]
        per.append({
            "id": r["id"], "m": m_, "bhat_loo": bq, "bS_loo": bs,
            "A_lo": (2 * bq < abs(gs) - bs) and (abs(gs) + bs <= 2 * bs),
            "A_star": (2 * bq < m_) and (m_ <= 2 * bs),
            "A_hi": (2 * bq < abs(gs) + bs) and (abs(gs) - bs <= 2 * bs),
            "quantum_covered": abs(r["delta"]["CASSCF_Q"] - r["truth"]) <= bq,
        })
    return out, per


def main():
    S = load_states()
    rows = decision_rows(S)
    result = {"n_decisions": len(rows), "ids": [r["id"] for r in rows]}
    for cov in (0.95, 0.90):
        floors, per = floors_and_flags(rows, cov)
        key = f"cov{int(cov * 100)}"
        result[key] = {
            "floors_full_sample": floors,
            "n_lo": sum(p["A_lo"] for p in per), "n_star": sum(p["A_star"] for p in per),
            "n_hi": sum(p["A_hi"] for p in per), "n": len(per),
            "quantum_loo_coverage": (sum(p["quantum_covered"] for p in per) / len(per)) if per else None,
        }
        if cov == 0.95:
            result[key]["per_decision"] = per
    out_path = RES / "expansion_loo.json"
    out_path.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
    for cov in ("cov95", "cov90"):
        r = result[cov]
        print(cov, "floors", {k: round(v["full_floor"], 4) if math.isfinite(v["full_floor"]) else v["full_floor"]
                               for k, v in r["floors_full_sample"].items()},
              "flags lo/star/hi", r["n_lo"], r["n_star"], r["n_hi"],
              "loo_cov", r["quantum_loo_coverage"])
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
