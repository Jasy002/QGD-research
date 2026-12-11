"""Apply the FROZEN B0 decision layer (unchanged `evaluate` of analysis/S1/scripts/s1_qm9.py) to every Delta-model.
usage (from analysis/QML): python3 scripts/qml_eval.py  -> results/qml_results.json, results/qml_edges_primary.csv.gz"""
import os, sys, json, datetime, platform, hashlib
import numpy as np, pandas as pd
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qml_common import setup, DATA, RES, QSEED, LEVELS, PRIMARY_LEVEL  # noqa: E402

C = setup()
ns, E = C["ns"], C["E"]
d, por = ns["d"], ns["por"]
N = len(d)
U = np.load(os.path.join(DATA, "features_ideal.npz"))["U"]
nq = np.load(os.path.join(DATA, "features_ideal.npz"))["nq"]
NQ = np.full(N, -1); NQ[U] = nq
BC = {lv: ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0] for lv in LEVELS}
m_tr, m_ca, m_te = C["m_tr"], C["m_ca"], C["m_te"]
I, K, G = E.i.values, E.k.values, E.graph.values
te = np.where(m_te)[0]
Gte = G[te]
ug, ginv = np.unique(Gte, return_inverse=True)
ng = len(ug)
FROZEN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "S1", "results", "s1_qm9_final.json")))
META = json.load(open(os.path.join(DATA, "preds_meta.json")))
clopper = ns["clopper_pearson"]


def load_pred(name):
    g = np.full((N, len(LEVELS)), np.nan)
    g[U] = np.load(os.path.join(DATA, f"preds_{name}.npz"))["g"]
    return g


def assess(bcq, lv, Bfrozen):
    out, rec = ns["evaluate"](E, bcq, m_tr, m_ca, m_te, por == "CAL", full=False)
    s, sig, dh, dr, q = rec["s"][te], rec["sig"][te], rec["dhat"][te], rec["dref"][te], rec["qGM"]
    dd = sig * q
    cert = np.abs(dh) > dd
    wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
    cov = s <= dd
    gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
    gwrong = np.bincount(ginv, weights=wrong.astype(float), minlength=ng) > 0
    uncert_mols = np.unique(np.r_[I[te][~cert], K[te][~cert]])
    all_mols = np.unique(np.r_[I[te], K[te]])
    res = dict(q_GM=q, B=out["B"],
               GM=dict(n_cert=int(cert.sum()), n_wrong=int(wrong.sum()), graph_coverage=float(gcov.mean()),
                       graph_coverage_cp=clopper(int(gcov.sum()), ng), edge_coverage=float(cov.mean()),
                       graphs_any_wrong=int(gwrong.sum()), frac_cert=float(cert.mean()),
                       median_bound_kcal=float(np.median(dd)), median_bound_over_2B_frozen=float(np.median(dd / (2 * Bfrozen))),
                       reference_molecules_needed=int(len(uncert_mols)), reference_molecules_total=int(len(all_mols)),
                       cert_beyond_2B_frozen=int((cert & (np.abs(dh) <= 2 * Bfrozen)).sum())),
               BF={k: out["BF"][k] for k in ("n_cert", "n_wrong")} | dict(graph_coverage=out["BF"]["graph_coverage"]["est"]),
               M0={k: out["M0"][k] for k in ("n_cert", "n_wrong")} | dict(graph_coverage=out["M0"]["graph_coverage"]["est"]),
               PE={k: out["PE"][k] for k in ("n_cert", "n_wrong")} | dict(graph_coverage=out["PE"]["graph_coverage"]["est"]),
               pred=dict(mae_pair_residual=float(np.mean(s)), rmse_pair_residual=float(np.sqrt(np.mean(s ** 2))),
                         mae_mol_test=float(np.nanmean(np.abs(bcq[np.unique(np.r_[I[te], K[te]])])))),
               leak=out["leak"])
    return res, dict(cert=cert, wrong=wrong, cov=cov, dd=dd, dh=dh, dr=dr, s=s)


def paired_test(ca, cb, nperm=10000, nboot=10000):
    """per-graph certificate-count differences; sign-flip permutation p-value and cluster bootstrap CI"""
    da = np.bincount(ginv, weights=ca.astype(float), minlength=ng) - np.bincount(ginv, weights=cb.astype(float), minlength=ng)
    obs = da.sum()
    rng = np.random.default_rng(QSEED + 99)
    perm = (rng.choice([-1, 1], size=(nperm, ng)) * da[None, :]).sum(1)
    p = float((np.sum(np.abs(perm) >= abs(obs)) + 1) / (nperm + 1))
    bs = da[rng.integers(0, ng, size=(nboot, ng))].sum(1)
    return dict(diff=float(obs), p_perm=p, ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                graphs_better=int((da > 0).sum()), graphs_worse=int((da < 0).sum()))


def holm(ps):
    k = sorted(ps, key=ps.get); m = len(k); adj, run = {}, 0
    for r, key in enumerate(k):
        run = max(run, min(1.0, (m - r) * ps[key])); adj[key] = run
    return adj


R = dict(protocol="QML_PROTOCOL.md", date=str(datetime.datetime.now()), seed=QSEED,
         env=dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                  sklearn=__import__("sklearn").__version__, scipy=__import__("scipy").__version__),
         s1_script_sha256=ns["S1_SHA256"], n_test_graphs=int(ng), n_test_edges=int(len(te)), models={}, meta=META)
EDGE = {}
names = ["B0"] + [k for k in META]
for lv_j, lv in enumerate(LEVELS):
    Bfrozen = FROZEN["levels"][lv]["bond"]["P1"]["B"]
    for nm in names:
        g = np.zeros((N, len(LEVELS))) if nm == "B0" else load_pred(nm)
        bcq = BC[lv] - g[:, lv_j]
        r, e = assess(bcq, lv, Bfrozen)
        R["models"].setdefault(nm, {})[lv] = r
        EDGE[(nm, lv)] = e
    # sanity: B0 equals the frozen result
    f = FROZEN["levels"][lv]["bond"]["P1"]["GM"]
    assert R["models"]["B0"][lv]["GM"]["n_cert"] == f["n_cert"] and R["models"]["B0"][lv]["GM"]["n_wrong"] == f["n_wrong"]

# paired tests at every level (primary = GFN2-xTB, Holm over the pre-registered comparator family)
R["tests"] = {}
for lv in LEVELS:
    T = {}
    for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
        if (comp, lv) in EDGE and ("Q1", lv) in EDGE:
            T[comp] = paired_test(EDGE[("Q1", lv)]["cert"], EDGE[(comp, lv)]["cert"])
    adj = holm({k: v["p_perm"] for k, v in T.items()})
    for k in T:
        T[k]["p_holm"] = adj[k]
    R["tests"][lv] = T
    # MAE of the pairwise residual: Q1 vs matched control and best classical, graph-cluster bootstrap
    R.setdefault("mae_tests", {})[lv] = {}
    for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
        if (comp, lv) in EDGE:
            da = np.bincount(ginv, weights=EDGE[("Q1", lv)]["s"] - EDGE[(comp, lv)]["s"], minlength=ng)
            cnt = np.bincount(ginv, minlength=ng)
            rng = np.random.default_rng(QSEED + 7)
            b = rng.integers(0, ng, size=(10000, ng))
            bs = da[b].sum(1) / cnt[b].sum(1)
            R["mae_tests"][lv][comp] = dict(diff=float(da.sum() / cnt.sum()), ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))])

# qubit sensitivity: primary-level GM certificates by number of qubits (heavy atoms) of the edge
nq_edge = NQ[I[te]]
R["by_qubits"] = {}
for nm in ("B0", "Q1", "B5MF", "B4", "B3"):
    if (nm, PRIMARY_LEVEL) in EDGE:
        c = EDGE[(nm, PRIMARY_LEVEL)]["cert"]
        R["by_qubits"][nm] = {str(n): dict(n_edges=int((nq_edge == n).sum()), n_cert=int(c[nq_edge == n].sum()),
                                           n_wrong=int(EDGE[(nm, PRIMARY_LEVEL)]["wrong"][nq_edge == n].sum()))
                              for n in sorted(set(nq_edge))}
json.dump(R, open(os.path.join(RES, "qml_results.json"), "w"), indent=1, default=float)
rows = []
for (nm, lv), e in EDGE.items():
    if lv == PRIMARY_LEVEL:
        rows.append(pd.DataFrame(dict(model=nm, graph=Gte, i=I[te], k=K[te], dhat=e["dh"], dref=e["dr"], bound=e["dd"],
                                      cert=e["cert"], wrong=e["wrong"], covered=e["cov"])))
pd.concat(rows).to_csv(os.path.join(RES, "qml_edges_primary.csv.gz"), index=False, float_format="%.5f")
for lv in LEVELS:
    print(lv, {nm: (R["models"][nm][lv]["GM"]["n_cert"], R["models"][nm][lv]["GM"]["n_wrong"],
                    round(R["models"][nm][lv]["GM"]["graph_coverage"], 3), round(R["models"][nm][lv]["pred"]["mae_pair_residual"], 2))
               for nm in names})
print(json.dumps(R["tests"][PRIMARY_LEVEL], indent=0))
