"""STAGE 2 main robustness protocol (protocol sections 7.1-7.5): 20 pre-specified training draws x 8 representations,
common extended grid, both selection arms, lambda-profile diagnostic, draw-linked 1,000-shot deployment for Q and C11+Q.
Resumable: finished (draw, representation) files are skipped.  usage (repo root): python analysis/STAGE2/scripts/s2_main.py"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S

OUTD = os.path.join(S.RES, "main"); os.makedirs(OUTD, exist_ok=True)
ORDER = ["Q", "MF", "U0", "ND24", "C11", "C11+Q", "C11+MF", "C11+U0"]
if __name__ == "__main__":
    draws = range(S.N_DRAWS) if len(sys.argv) < 2 else map(int, sys.argv[1:])
    for j in draws:
        sub = S.draw_subsample(R.C["train_idx"], j)
        todo = [r for r in ORDER if not os.path.exists(os.path.join(OUTD, f"d{j:02d}_{r}.json"))]
        if not todo:
            continue
        Xs = R.shot_features(1000, 1000 + j) if any(r in R.SHOT_REPS for r in todo) else None
        for rep in todo:
            res, arrs = R.run_one(rep, sub, lambda_profile=True, shots=[((1000, 1000 + j), Xs)] if Xs is not None else None)
            res.update(draw=j, draw_seed=[S.S2SEED, 1, j], shot_seed=[S.S2SEED, 3, 1000, 1000 + j, "molecule index"])
            np.savez_compressed(os.path.join(OUTD, f"d{j:02d}_{rep}.npz"),
                                **{f"{arm}_{k}": v for arm, a in arrs.items() for k, v in a.items()})
            S.dump(res, os.path.join(OUTD, f"d{j:02d}_{rep}.json"))
            a = res["arms"]
            print(j, rep, {k: (v["n_cert"], v["n_wrong"], round(v["graph_coverage"], 3), v["m"], v["lam"]) for k, v in a.items()},
                  [s["n_cert"] for s in a["MSE"].get("shots", [])], round(res["seconds_total"]), flush=True)
