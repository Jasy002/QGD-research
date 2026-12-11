"""Read-only provenance check (no model is fitted, no result file outside this folder is written).

Purpose: the blueprint brief states that "later exact permutation analysis gave approximately 4.4e-6" for the
QGD-Delta vs frozen-certifier comparison. No file in the project records that value. This script computes the EXACT
two-sided graph-level sign-flip permutation p-value (the test pre-registered in analysis/QML/QML_PROTOCOL.md section 5)
from the committed per-edge certificate vectors of the independent Stage-1 decision layer
(analysis/STAGE1_AUDIT/results/a2_cert_*.npz), by exact enumeration of the null distribution with a
dynamic programme over integer per-graph differences (equivalent to enumerating all 2^181 sign patterns).
Holm adjustment over the five pre-registered comparators is applied to the exact p-values.

usage (repo root): python3 analysis/QGD_FINAL_PAPER_BLUEPRINT/scripts/exact_signflip_check.py
"""
import json, os
from fractions import Fraction
import numpy as np

RES = "analysis/STAGE1_AUDIT/results"
OUT = "analysis/QGD_FINAL_PAPER_BLUEPRINT/results/exact_signflip_check.json"
L = lambda m: dict(np.load(os.path.join(RES, f"a2_cert_{m}.npz"), allow_pickle=True))
R = {m: L(m) for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")}
inv = R["Q1"]["inv"]; ng = int(inv.max() + 1)


def exact_two_sided(d):
    d = [int(round(x)) for x in d if round(x) != 0]
    obs = abs(sum(d))
    dist = {0: 1}
    for x in d:  # each nonzero graph difference gets sign +/- with prob 1/2
        nd = {}
        for s, c in dist.items():
            nd[s + x] = nd.get(s + x, 0) + c
            nd[s - x] = nd.get(s - x, 0) + c
        dist = nd
    tot = 2 ** len(d)
    ext = sum(c for s, c in dist.items() if abs(s) >= obs)
    return Fraction(ext, tot), len(d), int(sum(d))


out = dict(n_graphs=ng, n_edges=int(len(inv)), source=RES, tests={})
for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
    assert np.array_equal(R[comp]["i"], R["Q1"]["i"]) and np.array_equal(R[comp]["k"], R["Q1"]["k"])
    da = (np.bincount(inv, weights=R["Q1"]["cert"].astype(float), minlength=ng)
          - np.bincount(inv, weights=R[comp]["cert"].astype(float), minlength=ng))
    p, nnz, diff = exact_two_sided(da)
    out["tests"][comp] = dict(diff=diff, graphs_nonzero=nnz, p_exact_raw=float(p))
ps = {k: v["p_exact_raw"] for k, v in out["tests"].items()}
run = 0.0
for r, k in enumerate(sorted(ps, key=ps.get)):
    run = max(run, min(1.0, (len(ps) - r) * ps[k])); out["tests"][k]["p_exact_holm"] = run
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps(out, indent=1))
