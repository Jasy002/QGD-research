"""STAGE 2 engineering validation (protocol section 7.0, stop condition SC1).
On the FROZEN training subsample with the FROZEN 5x4 grid and the MSE-CV criterion, the Stage-2 runner must reproduce the
recorded / Stage-1 results: Q1 352/0 (0.25, 0.01), B5-MF 358/0 (0.25, 0.001), 11-descriptor 353/2, U = 0 418/1.
These are already-known numbers; nothing new about the test set is learned here.
usage (repo root): python analysis/STAGE2/scripts/s2_validate.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S
import s2_krr as K

EXPECT = {"Q": (352, 0, 0.25, 0.01), "MF": (358, 0, 0.25, 0.001), "C11": (353, 2, 0.25, 0.01), "U0": (418, 1, 0.25, 0.1)}
out = {}
ok = True
for rep, (nc, nw, m, lam) in EXPECT.items():
    res, _ = R.run_one(rep, R.C["sub"], grid_m=K.FROZEN_M, grid_l=K.FROZEN_L, arms=("MSE",))
    a = res["arms"]["MSE"]
    match = (a["n_cert"], a["n_wrong"], a["m"], a["lam"]) == (nc, nw, m, lam)
    ok &= match
    out[rep] = dict(expected=[nc, nw, m, lam], got=[a["n_cert"], a["n_wrong"], a["m"], a["lam"]], match=match,
                    graph_coverage=a["graph_coverage"], seconds=res["seconds_total"])
    print(rep, out[rep], flush=True)
out["all_match"] = bool(ok)
S.dump(out, os.path.join(S.RES, "s2_validation.json"))
print("ALL MATCH" if ok else "MISMATCH")
