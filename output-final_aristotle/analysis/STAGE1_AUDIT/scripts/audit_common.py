"""Shared helpers for the STAGE-1 audit. The frozen S1 namespace is loaded ONLY for the edge table (graph rule,
already recounted independently in a1) and the per-molecule table; every decision quantity is recomputed here with
independent code (independent_certify)."""
import os, sys, math, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
QML = os.path.join(ROOT, "analysis", "QML")
sys.path.insert(0, os.path.join(QML, "scripts"))
RES = os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results")
LEVELS = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
FEATURES = ["const", "tanimoto", "heavy", "d_rings", "d_arom", "d_bonds", "d_rotb", "d_hb", "d_fsp3", "same_scaffold"]
BOND = ["nC", "nH", "nN", "nO", "nF", "b1", "b2", "b3", "ba", "rings"]


def load(qml_dir=QML):
    from qml_common import setup
    C = setup()
    ns = C["ns"]
    d, por, E = ns["d"], ns["por"], C["E"]
    F = np.load(os.path.join(qml_dir, "data", "features_ideal.npz"))
    return C, ns, d, por, E, F


def bond_correct(d, por, lv):
    """independent re-implementation of the frozen bond-count correction (least squares on TRAIN molecules)"""
    b = d["b_" + lv].values.astype(float)
    X = d[BOND].values.astype(float)
    m = por == "TRAIN"
    coef = np.linalg.lstsq(X[m], b[m], rcond=None)[0]
    return b - X @ coef


def conf_q(scores, a):
    s = np.sort(np.asarray(scores, float)); n = len(s)
    k = math.ceil((n + 1) * (1 - a) - 1e-12)
    return float(s[k - 1]) if 1 <= k <= n else float("inf")


def independent_certify(E, d, bcq, m_tr, m_ca, m_te, alpha=0.05):
    """re-implementation of the graph-max split-conformal certification layer.
    bcq: per-molecule corrected (and Delta-corrected) approximate-minus-reference error.
    The approximate gap is formed WITHOUT the reference: dhat_approx = (Eapp_i - Eapp_k) - (corr_i - corr_k) - (g_i - g_k);
    here expressed as dref + (bcq_i - bcq_k), which is algebraically identical (checked in a2)."""
    I, K, G = E.i.values, E.k.values, E.graph.values
    ref = d.ref_AE.values.astype(float)
    s = np.abs(bcq[I] - bcq[K])
    dref = ref[I] - ref[K]
    dhat = dref + (bcq[I] - bcq[K])
    PHI = E[FEATURES].values.astype(float)
    theta = np.linalg.lstsq(PHI[m_tr], np.log(s[m_tr] + 0.1), rcond=None)[0]
    sig = np.exp(PHI @ theta)
    r = s / sig
    gmax = pd.Series(r[m_ca]).groupby(G[m_ca]).max().values
    q = conf_q(gmax, alpha)
    te = np.where(m_te)[0]
    bound = sig[te] * q
    cert = np.abs(dhat[te]) > bound
    correct = (np.sign(dhat[te]) == np.sign(dref[te])) & (dref[te] != 0)
    wrong = cert & ~correct
    cov = s[te] <= bound
    ug, inv = np.unique(G[te], return_inverse=True)
    gcov = np.bincount(inv, weights=(~cov).astype(float), minlength=len(ug)) == 0
    return dict(q=q, n_cal_graphs=int(len(gmax)), n_test_graphs=int(len(ug)), n_test_edges=int(len(te)),
                n_cert=int(cert.sum()), n_wrong=int(wrong.sum()), graph_coverage=float(gcov.mean()),
                graph_cov_x=int(gcov.sum())), dict(cert=cert, wrong=wrong, cov=cov, graph=G[te], inv=inv,
                                                    dhat=dhat[te], dref=dref[te], bound=bound, s=s[te], i=I[te], k=K[te])


def load_pred(qml_dir, name, U, N):
    g = np.full((N, len(LEVELS)), np.nan)
    g[U] = np.load(os.path.join(qml_dir, "data", f"preds_{name}.npz"))["g"]
    return g


def graph_diff(inv, ng, ca, cb):
    return np.bincount(inv, weights=ca.astype(float), minlength=ng) - np.bincount(inv, weights=cb.astype(float), minlength=ng)
