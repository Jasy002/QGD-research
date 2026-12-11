"""STAGE-1 audit A3: recompute every abstract statistic with independent code and higher Monte-Carlo resolution;
alternative / complementary analyses (Wilcoxon on graph-level differences, naive pair-level McNemar that ignores
clustering, calibration-set resampling, molecule- and pair-level prediction correlations).
Inputs: results/a2_cert_*.npz (independent decision layer) and the stored QML predictions.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a3_statistics.py"""
import os, sys, json
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A

L = lambda m: dict(np.load(os.path.join(A.RES, f"a2_cert_{m}.npz"), allow_pickle=True))
R = {m: L(m) for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")}
inv = R["Q1"]["inv"]; ng = int(inv.max() + 1)
OUT = dict(n_graphs=ng, n_edges=int(len(inv)), tests={})
NPERM, NBOOT = 1_000_000, 100_000
for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
    assert np.array_equal(R[comp]["i"], R["Q1"]["i"]) and np.array_equal(R[comp]["k"], R["Q1"]["k"])
    da = A.graph_diff(inv, ng, R["Q1"]["cert"], R[comp]["cert"])
    obs = float(da.sum())
    rng = np.random.default_rng(12345)
    cnt = 0
    for _ in range(NPERM // 100_000):
        s = (rng.choice([-1.0, 1.0], size=(100_000, ng)) * da).sum(1)
        cnt += int(np.sum(np.abs(s) >= abs(obs) - 1e-9))
    p_mc = (cnt + 1) / (NPERM + 1)
    bs = da[rng.integers(0, ng, size=(NBOOT, ng))].sum(1)
    nz = da[da != 0]
    w = stats.wilcoxon(nz) if len(nz) > 0 else None
    # naive pair-level McNemar (ignores formula-graph clustering; for contrast only)
    a, b = R["Q1"]["cert"], R[comp]["cert"]
    n10, n01 = int((a & ~b).sum()), int((~a & b).sum())
    mcn = stats.binomtest(n10, n10 + n01, 0.5).pvalue if n10 + n01 > 0 else 1.0
    OUT["tests"][comp] = dict(diff=obs, graphs_nonzero=int(len(nz)), graphs_better=int((da > 0).sum()), graphs_worse=int((da < 0).sum()),
                              p_signflip_mc_1e6=p_mc, p_signflip_mc_floor=1 / (NPERM + 1),
                              boot_ci95_1e5=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                              boot_se=float(bs.std()),
                              wilcoxon_signed_rank_p=float(w.pvalue) if w else None,
                              naive_pairlevel_mcnemar_exact_p=float(mcn), discordant_pairs=[n10, n01])
# Holm over the pre-registered family with the high-resolution p
ps = {k: v["p_signflip_mc_1e6"] for k, v in OUT["tests"].items()}
order = sorted(ps, key=ps.get); run = 0
for r, k in enumerate(order):
    run = max(run, min(1.0, (len(order) - r) * ps[k])); OUT["tests"][k]["p_holm_1e6"] = run
OUT["note_resolution"] = ("With 10,000 permutations the smallest attainable p is 1/10,001 = 9.999e-5 and the smallest "
                          "Holm-adjusted value for the first of 5 comparisons is 5 x 9.999e-5 = 0.0005; the recorded p_holm = 0.0005 "
                          "is therefore the Monte-Carlo resolution floor, i.e. a bound p <= 0.0005, not an estimate.")

# ---- calibration-set resampling: redraw CAL graphs with replacement, recompute q per model, recount TEST certificates
C, ns, d, por, E, F = A.load()
U = F["U"]; N = len(d)
m_tr, m_ca, m_te = C["m_tr"], C["m_ca"], C["m_te"]
bc = A.bond_correct(d, por, "GFN2-xTB")
I, K, G = E.i.values, E.k.values, E.graph.values
ref = d.ref_AE.values.astype(float)
PHI = E[A.FEATURES].values.astype(float)
te = np.where(m_te)[0]
cal_graphs = np.unique(G[m_ca])
recs = {}
for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3"):
    g = np.zeros(N) if m == "B0" else A.load_pred(A.QML, m, U, N)[:, 0]
    bcq = bc - g
    s = np.abs(bcq[I] - bcq[K]); dhat = (ref[I] - ref[K]) + (bcq[I] - bcq[K])
    th = np.linalg.lstsq(PHI[m_tr], np.log(s[m_tr] + 0.1), rcond=None)[0]
    sig = np.exp(PHI @ th)
    gmax = pd.Series((s / sig)[m_ca]).groupby(G[m_ca]).max()
    recs[m] = (gmax.reindex(cal_graphs).values, np.abs(dhat[te]), sig[te])
rng = np.random.default_rng(777)
NB = 2000
diffs = {k: [] for k in ("Q1-B0", "Q1-B5MF")}
counts = {m: [] for m in recs}
for _ in range(NB):
    idx = rng.integers(0, len(cal_graphs), len(cal_graphs))
    c = {}
    for m, (gm, adh, sg) in recs.items():
        q = A.conf_q(gm[idx], 0.05)
        c[m] = int((adh > sg * q).sum()); counts[m].append(c[m])
    diffs["Q1-B0"].append(c["Q1"] - c["B0"]); diffs["Q1-B5MF"].append(c["Q1"] - c["B5MF"])
OUT["calibration_resampling"] = dict(n_boot=NB, note="CAL formula graphs resampled with replacement; scale model, Delta-models and TEST set fixed",
                                     counts={m: dict(mean=float(np.mean(v)), sd=float(np.std(v)), q025=float(np.quantile(v, .025)), q975=float(np.quantile(v, .975))) for m, v in counts.items()},
                                     diffs={k: dict(mean=float(np.mean(v)), sd=float(np.std(v)), q025=float(np.quantile(v, .025)), q975=float(np.quantile(v, .975)),
                                                    frac_le_0=float(np.mean(np.array(v) <= 0))) for k, v in diffs.items()})

# ---- prediction correlations (molecule level = the recorded 0.85; plus Spearman and pair level)
te_mol = C["te_edge_mol"]
gq = A.load_pred(A.QML, "Q1", U, N)[:, 0]; gm = A.load_pred(A.QML, "B5MF", U, N)[:, 0]; gw = A.load_pred(A.QML, "B5WL", U, N)[:, 0]
It, Kt = I[te], K[te]
OUT["correlation"] = dict(
    molecule_level_pearson_Q1_B5MF=float(np.corrcoef(gq[te_mol], gm[te_mol])[0, 1]),
    molecule_level_spearman_Q1_B5MF=float(stats.spearmanr(gq[te_mol], gm[te_mol])[0]),
    n_molecules=int(len(te_mol)),
    pair_level_pearson_Q1_B5MF_of_predicted_differential_error=float(np.corrcoef(gq[It] - gq[Kt], gm[It] - gm[Kt])[0, 1]),
    pair_level_pearson_Q1_B5WL=float(np.corrcoef(gq[It] - gq[Kt], gw[It] - gw[Kt])[0, 1]),
    certificate_set_jaccard_Q1_B5MF=float((R["Q1"]["cert"] & R["B5MF"]["cert"]).sum() / (R["Q1"]["cert"] | R["B5MF"]["cert"]).sum()),
    certificate_overlap_Q1_B5MF=dict(both=int((R["Q1"]["cert"] & R["B5MF"]["cert"]).sum()), only_Q1=int((R["Q1"]["cert"] & ~R["B5MF"]["cert"]).sum()),
                                     only_B5MF=int((~R["Q1"]["cert"] & R["B5MF"]["cert"]).sum())),
    certificate_overlap_Q1_B0=dict(both=int((R["Q1"]["cert"] & R["B0"]["cert"]).sum()), only_Q1=int((R["Q1"]["cert"] & ~R["B0"]["cert"]).sum()),
                                   only_B0=int((~R["Q1"]["cert"] & R["B0"]["cert"]).sum())))
# ---- wrong-certificate comparison 2 vs 0
OUT["wrong_certificates"] = dict(B0=int(R["B0"]["wrong"].sum()), Q1=int(R["Q1"]["wrong"].sum()),
                                 B0_wrong_pairs_certified_by_Q1=int((R["B0"]["wrong"] & R["Q1"]["cert"]).sum()),
                                 exact_binomial_p_2_vs_0=float(stats.binomtest(2, 2, 0.5).pvalue))
json.dump(OUT, open(os.path.join(A.RES, "a3_statistics.json"), "w"), indent=1)
print(json.dumps(OUT, indent=1))
