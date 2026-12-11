"""STAGE 2 shared definitions (see STAGE2_ENHANCEMENT_PROTOCOL.md).
Loads the frozen split / edges / targets through the Stage-1 audit helpers (unchanged), defines the explicit seeds,
the representations, and the certification metrics. Nothing here changes the frozen test set, the target, the graph
rule or the certification layer.
"""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(S2, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "analysis", "QML", "scripts"))
import audit_common as A  # noqa: E402  (frozen Stage-1 audit helpers; independent certification layer)
import qgd  # noqa: E402  (unchanged QGD feature map)

RES = os.path.join(S2, "results")
CACHE = os.path.join(S2, "cache")
os.makedirs(RES, exist_ok=True); os.makedirs(CACHE, exist_ok=True)

# ---------------------------------------------------------------- explicit seeds (never Python hash())
S2SEED = 20261001
N_DRAWS = 20
NSUB = 8000
LOWDATA_SIZES = (800, 2000, 4000)
TWO_B_FROZEN = 2 * 17.27        # frozen B0 per-molecule bound B (kcal/mol), pair envelope 2B (Stage-1 report)


def draw_subsample(train_idx, j, n=NSUB):
    """training draw j (j = 0..19): 8,000 TRAIN molecules without replacement"""
    return np.sort(np.random.default_rng([S2SEED, 1, j]).choice(train_idx, n, replace=False))


def lowdata_subset(sub_j, j, n):
    """nested low-data subsets of draw j (first n of a fixed permutation)"""
    perm = np.random.default_rng([S2SEED, 2, j]).permutation(sub_j)
    return np.sort(perm[:n])


def shot_rng(shots, rep, i):
    return np.random.default_rng([S2SEED, 3, int(shots), int(rep), int(i)])


# ---------------------------------------------------------------- representations
C11_COLS = ["nC", "nH", "nN", "nO", "nF", "b1", "b2", "b3", "ba", "rings", "heavy"]
ELEMS = ["C", "N", "O", "F"]
BORD = [1.0, 1.5, 2.0, 3.0]


def nd24(smiles):
    """No-dynamics 24-number descriptor: the parameters that DEFINE H(x), summarised with the same element /
    bond-order grouping as the QGD readout, with no time evolution.
    [n_e (4), sum of attached H over atoms of element e (4), m_w bonds of order w (4),
     sum over bonds of order w of (delta_u+delta_v) (4), heavy-degree counts deg 1,2,3,>=4 (4),
     total coupling sum_w, cyclomatic number, sum delta, sum_(uv) w|delta_u-delta_v|]"""
    els, nh, edges = qgd.mol_graph(smiles)
    n = len(els)
    _, delta, _ = qgd.params(els, nh)
    ne = [sum(e == E for e in els) for E in ELEMS]
    he = [float(sum(nh[u] for u in range(n) if els[u] == E)) for E in ELEMS]
    mw = [sum(1 for _, _, w in edges if w == o) for o in BORD]
    dw = [float(sum(delta[u] + delta[v] for u, v, w in edges if w == o)) for o in BORD]
    deg = np.zeros(n, int)
    for u, v, _ in edges:
        deg[u] += 1; deg[v] += 1
    dc = [int((deg == 1).sum()), int((deg == 2).sum()), int((deg == 3).sum()), int((deg >= 4).sum())]
    sw = float(sum(w for _, _, w in edges))
    cyc = len(edges) - n + 1
    return np.array(ne + he + mw + dw + dc + [sw, cyc, float(delta.sum()),
                    float(sum(w * abs(delta[u] - delta[v]) for u, v, w in edges))], np.float64)


# ---------------------------------------------------------------- frozen data
def load_all():
    C, ns, d, por, E, F = A.load()
    N = len(d)
    bc = A.bond_correct(d, por, "GFN2-xTB")
    return C, ns, d, por, E, F, N, bc


def load_features():
    """features for universe2 = frozen universe U  union  all TRAIN molecules (built by s2_features.py)"""
    Z = np.load(os.path.join(CACHE, "features_s2.npz"))
    return {k: Z[k] for k in Z.files}


def needed_sets(C):
    tr_edge, ca_edge, te_edge = C["tr_edge_mol"], C["ca_edge_mol"], C["te_edge_mol"]
    eval_mols = np.unique(np.r_[ca_edge, te_edge])
    edge_mols = np.unique(np.r_[tr_edge, ca_edge, te_edge])
    return tr_edge, eval_mols, edge_mols


# ---------------------------------------------------------------- certification + decision metrics
def certify(E, d, C, bcq):
    r, rec = A.independent_certify(E, d, bcq, C["m_tr"], C["m_ca"], C["m_te"])
    te_i, te_k = rec["i"], rec["k"]
    unc = ~rec["cert"]
    need = np.unique(np.r_[te_i[unc], te_k[unc]])
    allm = np.unique(np.r_[te_i, te_k])
    ratio = np.abs(rec["dhat"]) / rec["bound"]
    out = dict(n_cert=r["n_cert"], n_wrong=r["n_wrong"], graph_coverage=r["graph_coverage"], q=r["q"],
               cert_rate=r["n_cert"] / r["n_test_edges"],
               edge_coverage=float(rec["cov"].mean()),
               median_bound=float(np.median(rec["bound"])),
               median_bound_over_2B=float(np.median(rec["bound"]) / TWO_B_FROZEN),
               median_d_over_bound=float(np.median(ratio)),
               mae_pair_residual=float(np.mean(rec["s"])),
               molecules_needing_ref=int(len(need)), molecules_avoided=int(len(allm) - len(need)),
               n_test_molecules=int(len(allm)))
    return out, rec


def score_arrays(E, d, C, bcq):
    """same quantities as the certification layer, kept for the calibration-bootstrap variance decomposition:
    CAL graph-max normalised scores, TEST |dhat|/sigma, TEST sign-correctness"""
    import pandas as pd
    I, Kk, G = E.i.values, E.k.values, E.graph.values
    ref = d.ref_AE.values.astype(float)
    s = np.abs(bcq[I] - bcq[Kk]); dref = ref[I] - ref[Kk]; dhat = dref + (bcq[I] - bcq[Kk])
    PHI = E[A.FEATURES].values.astype(float)
    theta = np.linalg.lstsq(PHI[C["m_tr"]], np.log(s[C["m_tr"]] + 0.1), rcond=None)[0]
    sig = np.exp(PHI @ theta)
    gmax = pd.Series((s / sig)[C["m_ca"]]).groupby(G[C["m_ca"]]).max().values
    te = C["m_te"]
    return dict(gmax=gmax.astype(np.float64), t_ratio=(np.abs(dhat[te]) / sig[te]).astype(np.float64),
                t_s_ratio=(s[te] / sig[te]).astype(np.float64),
                t_correct=((np.sign(dhat[te]) == np.sign(dref[te])) & (dref[te] != 0)))


def dump(obj, path):
    with open(path, "w") as f:
        json.dump(obj, f, indent=1)
