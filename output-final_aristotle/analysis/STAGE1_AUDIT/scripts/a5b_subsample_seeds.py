"""STAGE-1 audit A5b: training-subsample sensitivity, extended. Same procedure as the SEED block of a5_failure_first.py
(new random 8,000-molecule TRAIN subsample, features computed for molecules outside the frozen universe, re-tuning on the
pre-registered grid, independent decision layer) for further subsample seeds. All seeds run are reported.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a5b_subsample_seeds.py 3 4 5 6"""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a5_failure_first as M   # executes only the shared set-up (loading, B0); main block is guarded

OUTP = os.path.join(M.A.RES, "a5b_subsample_seeds.json")
OUT = json.load(open(OUTP)) if os.path.exists(OUTP) else {}
if __name__ == "__main__":
    for j in map(int, sys.argv[1:]):
        s2 = np.sort(np.random.default_rng(20260929 + 100 + j).choice(M.C["train_idx"], 8000, replace=False))
        new = s2[M.pos[s2] < 0]
        t = time.time()
        with Pool(8) as p:
            XQn = np.array(p.map(M.f_q, new, chunksize=64)); XMn = np.array(p.map(M.f_m, new, chunksize=64))
        rec = dict(n_new_molecules=int(len(new)), feature_seconds=time.time() - t)
        pos_ext = M.pos.copy(); pos_ext[new] = len(M.U) + np.arange(len(new))
        certs = {}
        for nm, X, Xn in (("Q1", M.F["QGD"], XQn), ("B5MF", M.F["MF"], XMn)):
            g, hp = M.run_single("rbf", np.vstack([X, Xn]), pos_ext, s2, M.bc, M.C["fold"], M.C["tr_edge_mol"], M.U, M.N)
            r, rr = M.A.independent_certify(M.E, M.d, M.bc - g, M.m_tr, M.m_ca, M.m_te)
            certs[nm] = rr["cert"]
            rec[nm] = dict(hp=hp, n_cert=r["n_cert"], n_wrong=r["n_wrong"], graph_coverage=r["graph_coverage"],
                           mae_pair_residual=float(np.mean(rr["s"])), vs_B0=M.signflip(rr["cert"], M.CERT["B0"]))
        rec["Q1_vs_B5MF"] = M.signflip(certs["Q1"], certs["B5MF"])
        OUT[f"seed{j}"] = rec
        json.dump(OUT, open(OUTP, "w"), indent=1)
        print(j, {k: (v["n_cert"], v["n_wrong"]) if isinstance(v, dict) and "n_cert" in v else v for k, v in rec.items()}, flush=True)
