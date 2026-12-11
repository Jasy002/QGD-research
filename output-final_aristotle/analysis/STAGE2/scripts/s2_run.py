"""STAGE 2 core runner: one (training draw, representation) fit -> tuned KRR (both selection arms) -> frozen-equivalent
independent certification layer -> decision metrics. Used by s2_validate.py, s2_main.py and s2_lowdata.py."""
import os, sys, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_common as S
import s2_krr as K

REPS = {
    "C11": ["C11"], "ND24": ["ND24"], "U0": ["U0"], "MF": ["MF"], "Q": ["Q"],
    "C11+Q": ["C11", "Q"], "C11+MF": ["C11", "MF"], "C11+U0": ["C11", "U0"],
}
SHOT_REPS = ("Q", "C11+Q")

C, ns, d, por, E, F, N, bc = S.load_all()
FT = S.load_features()
IDX = FT["idx"]
POS2 = np.full(N, -1); POS2[IDX] = np.arange(len(IDX))
FOLD = C["fold"]
TR_EDGE, EVAL_MOLS, EDGE_MOLS = S.needed_sets(C)
# TRAIN P1 edges as indices into TR_EDGE
_loc = np.full(N, -1); _loc[TR_EDGE] = np.arange(len(TR_EDGE))
E_I = _loc[E.i.values[C["m_tr"]]]; E_K = _loc[E.k.values[C["m_tr"]]]
assert (E_I >= 0).all() and (E_K >= 0).all()
_P = None


def _shot_feat(args):
    t, i, shots, rep = args
    els, nh, edges = S.qgd.mol_graph(d.can.values[i]); n = len(els)
    P = _P[t][:, :2 ** n]
    return S.qgd.features_from_probs(S.qgd.sample_probs(P, n, shots, 0.0, S.shot_rng(shots, rep, i)), els, edges).astype(np.float32)


def shot_features(shots, rep):
    """1 finite-shot realisation (multinomial, `shots` per time point) for every edge molecule; explicit seeds"""
    global _P
    if _P is None:
        _P = np.load(os.path.join(S.CACHE, "exactP_edge.npy"))
        assert np.array_equal(np.load(os.path.join(S.CACHE, "exactP_edge_idx.npy")), EDGE_MOLS)
    with Pool(8) as p:
        X = np.array(p.map(_shot_feat, [(t, i, shots, rep) for t, i in enumerate(EDGE_MOLS)], chunksize=64))
    return X


def blocks_for(rep_name, shot_X=None):
    """row-aligned feature blocks; with shot_X, rows of edge molecules are appended as deployment copies (Q block
    replaced by shot features, other blocks unchanged). Returns blocks, deployment row map."""
    bl = [FT[b] for b in REPS[rep_name]]
    if shot_X is None:
        return bl, POS2
    ext = []
    for b, X in zip(REPS[rep_name], bl):
        add = shot_X if b == "Q" else X[POS2[EDGE_MOLS]]
        ext.append(np.vstack([X, add]))
    dep = POS2.copy(); dep[EDGE_MOLS] = len(IDX) + np.arange(len(EDGE_MOLS))
    return ext, dep


def assemble(pred_eval, pred_tr):
    g = np.full(N, np.nan)
    g[EVAL_MOLS] = pred_eval; g[TR_EDGE] = pred_tr
    return g


def evaluate_g(g, arrays=False):
    met, rec = S.certify(E, d, C, bc - g)
    if arrays:
        return met, rec["cert"], S.score_arrays(E, d, C, bc - g)
    return met, rec["cert"]


def run_one(rep_name, sub, grid_m=K.GRID_M, grid_l=K.GRID_L, lambda_profile=False, shots=None, arms=("MSE", "PD")):
    """shots: None or list of (shots, rep_seed) deployment realisations evaluated with the fitted model(s)"""
    t0 = time.time()
    rows = POS2[sub]; assert (rows >= 0).all()
    y = bc[sub]; fold = FOLD[sub]
    pe_rows = POS2[TR_EDGE]; pe_fold = FOLD[TR_EDGE]; pe_y = bc[TR_EDGE]
    blocks, _ = blocks_for(rep_name)
    rep = K.Rep(blocks, rows)
    tun = K.tune(rep, rows, y, fold, pe_rows, pe_fold, pe_y, E_I, E_K, grid_m, grid_l)
    t_tune = time.time() - t0
    out = dict(rep=rep_name, n_train=int(len(sub)), dim=int(rep.dim), grid_m=list(grid_m), grid_l=list(grid_l),
               cv_mse=tun["mse"].tolist(), cv_pd=tun["pd"].tolist(), seconds_tune=t_tune, arms={})
    certs = {}
    ev_rows = POS2[EVAL_MOLS]
    for arm in arms:
        tab = tun["mse"] if arm == "MSE" else tun["pd"]
        for rank in range(tab.size):          # Deviation 1: skip grid points whose full fit is numerically infeasible
            a, b = K.select(tab, rank)
            m, lam = grid_m[a], grid_l[b]
            lams = list(grid_l) if (lambda_profile and arm == "MSE") else [lam]
            P = K.fit_predict(rep, rows, y, m, lams, ev_rows)
            bi = lams.index(lam)
            if np.all(np.isfinite(P[bi])):
                break
        met, cert, arr = evaluate_g(assemble(P[bi], tun["xfit"][a, b]), arrays=True)
        arr["cert"] = cert
        met.update(n_infeasible_grid_points=int((~np.isfinite(tab)).sum()), selection_rank=rank, m=m, lam=lam, m_edge=a in (0, len(grid_m) - 1), lam_edge=b in (0, len(grid_l) - 1),
                   cv_mse=float(tun["mse"][a, b]), cv_pd=float(tun["pd"][a, b]))
        certs[arm] = arr
        if lambda_profile and arm == "MSE":
            prof = []
            for j, l2 in enumerate(lams):
                if not (np.all(np.isfinite(P[j])) and np.isfinite(tun["mse"][a, j])):
                    prof.append(dict(lam=l2, n_cert=None, infeasible=True)); continue
                mt, _ = evaluate_g(assemble(P[j], tun["xfit"][a, j]))
                prof.append(dict(lam=l2, n_cert=mt["n_cert"], n_wrong=mt["n_wrong"], graph_coverage=mt["graph_coverage"],
                                 q=mt["q"], mae_pair_residual=mt["mae_pair_residual"], cv_mse=float(tun["mse"][a, j]),
                                 cv_pd=float(tun["pd"][a, j])))
            met["lambda_profile_DIAGNOSTIC_ONLY"] = prof
        if shots and rep_name in SHOT_REPS:
            met["shots"] = []
            for (S_, r_), Xs in shots:
                bl2, dep = blocks_for(rep_name, Xs)
                rep2 = K.Rep(bl2, rows)
                pe2 = K.crossfit(rep2, rows, y, fold, dep[TR_EDGE], pe_fold, m, lam)
                ev2 = K.fit_predict(rep2, rows, y, m, [lam], dep[EVAL_MOLS])[0]
                ms, cs = evaluate_g(assemble(ev2, pe2))
                ms.update(shots=S_, shot_rep=r_)
                met["shots"].append(ms)
        out["arms"][arm] = met
    out["seconds_total"] = time.time() - t0
    return out, certs
