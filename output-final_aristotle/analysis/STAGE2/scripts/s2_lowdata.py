"""STAGE 2 low-data regime (protocol section 7.7): nested subsets n = 800 / 2,000 / 4,000 of each of the 20 training
draws (seed [20261001, 2, j]); 8 representations; common grid; both selection arms; same test set and certification.
usage (repo root): python analysis/STAGE2/scripts/s2_lowdata.py"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S

OUTD = os.path.join(S.RES, "lowdata"); os.makedirs(OUTD, exist_ok=True)
ORDER = ["Q", "MF", "U0", "ND24", "C11", "C11+Q", "C11+MF", "C11+U0"]
if __name__ == "__main__":
    for n in S.LOWDATA_SIZES:
        for j in range(S.N_DRAWS):
            sub = S.lowdata_subset(S.draw_subsample(R.C["train_idx"], j), j, n)
            for rep in ORDER:
                p = os.path.join(OUTD, f"n{n}_d{j:02d}_{rep}.json")
                if os.path.exists(p):
                    continue
                res, arrs = R.run_one(rep, sub)
                res.update(draw=j, n=n, subset_seed=[S.S2SEED, 2, j])
                np.savez_compressed(p[:-5] + ".npz", **{f"{arm}_cert": a["cert"] for arm, a in arrs.items()})
                S.dump(res, p)
                print(n, j, rep, {k: (v["n_cert"], v["n_wrong"], round(v["graph_coverage"], 3)) for k, v in res["arms"].items()}, flush=True)
