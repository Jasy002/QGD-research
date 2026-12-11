"""STAGE 2: feature table for universe2 = frozen universe U  union  all 34,610 TRAIN molecules.
QGD / MF are taken from the frozen features_ideal.npz for U and computed with the unchanged qgd.py for the rest;
U0 is taken from the Stage-1 cache for U and computed for the rest; ND24 and C11 are computed for all.
Also caches the exact Born distributions (U = 1) of every edge molecule for the finite-shot experiments, and times the
feature maps (simulation cost).  usage (repo root): python analysis/STAGE2/scripts/s2_features.py"""
import os, sys, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_common as S

C, ns, d, por, E, F, N, bc = S.load_all()
CAN = d.can.values
U = F["U"]
idx = np.unique(np.r_[U, C["train_idx"]])
posU = np.full(N, -1); posU[U] = np.arange(len(U))
new = idx[posU[idx] < 0]
XU0_U = np.load(os.path.join(S.ROOT, "analysis", "STAGE1_AUDIT", "features_U0.npz"))["X"]
assert XU0_U.shape[0] == len(U)


def f_q(i): return S.qgd.qgd_features(CAN[i]).astype(np.float32)
def f_m(i): return S.qgd.mf_features(CAN[i]).astype(np.float32)
def f_u0(i): return S.qgd.qgd_features(CAN[i], U=0.0).astype(np.float32)
def f_nd(i): return S.nd24(CAN[i])


def f_p(i):
    els, nh, edges = S.qgd.mol_graph(CAN[i]); n = len(els)
    Om, de, Uu = S.qgd.params(els, nh)
    P = S.qgd.probs_exact(n, Om, de, Uu, edges)
    out = np.zeros((len(S.qgd.TIMES), 512)); out[:, :P.shape[1]] = P
    return out


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    timing = {}
    with Pool(8) as p:
        t = time.time(); XQn = np.array(p.map(f_q, new, chunksize=64)); timing["QGD_new"] = time.time() - t
        t = time.time(); XMn = np.array(p.map(f_m, new, chunksize=64)); timing["MF_new"] = time.time() - t
        t = time.time(); XUn = np.array(p.map(f_u0, new, chunksize=64)); timing["U0_new"] = time.time() - t
        t = time.time(); XND = np.array(p.map(f_nd, idx, chunksize=256)); timing["ND24_all"] = time.time() - t
    timing["n_new"] = int(len(new)); timing["n_all"] = int(len(idx))
    pos2 = np.full(N, -1); pos2[idx] = np.arange(len(idx))
    inU = posU[idx] >= 0
    def assemble(XU, Xn):
        X = np.zeros((len(idx), XU.shape[1]), np.float32)
        X[inU] = XU[posU[idx[inU]]]; X[~inU] = Xn
        return X
    XQ, XM, XU0 = assemble(F["QGD"], XQn), assemble(F["MF"], XMn), assemble(XU0_U, XUn)
    XC = d[S.C11_COLS].values.astype(np.float32)[idx]
    np.savez(os.path.join(S.CACHE, "features_s2.npz"), idx=idx, Q=XQ, MF=XM, U0=XU0, ND24=XND.astype(np.float32), C11=XC)
    # exact distributions of edge molecules for finite-shot experiments
    _, _, edge_mols = S.needed_sets(C)
    with Pool(8) as p:
        t = time.time(); P = np.array(p.map(f_p, edge_mols, chunksize=32)); timing["exactP_edge"] = time.time() - t
    np.save(os.path.join(S.CACHE, "exactP_edge.npy"), P); np.save(os.path.join(S.CACHE, "exactP_edge_idx.npy"), edge_mols)
    # single-process per-molecule cost on a fixed random sample (simulation-cost metric)
    rs = np.random.default_rng([S.S2SEED, 9]).choice(idx, 200, replace=False)
    per = {}
    for nm, fn in (("Q", f_q), ("U0", f_u0), ("MF", f_m), ("ND24", f_nd)):
        t = time.time(); [fn(i) for i in rs]; per[nm] = (time.time() - t) / len(rs)
    timing["cpu_seconds_per_molecule_single_process"] = per
    S.dump(timing, os.path.join(S.RES, "s2_feature_timing.json"))
    print(timing)
