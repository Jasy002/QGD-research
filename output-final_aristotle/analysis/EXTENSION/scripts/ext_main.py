"""EXTENSION audit: one-component-at-a-time extensions of the frozen Certification Graph (EXTENSION_PROTOCOL.md).

usage (from analysis/EXTENSION):  python3 scripts/ext_main.py [--tag run1]
Inputs : frozen files only (config/ext_config.json lists them); the frozen FINAL code (which itself executes the frozen
         Stage-1 code) is executed in memory up to its section 4. Nothing outside analysis/EXTENSION is written.
Outputs: results/ext_results.json (hashed), results/ext_edges.csv, results/ext_method_metrics.csv,
         results/ext_group_metrics.csv, results/ext_slices.csv, results/ext_timing_<tag>.json (not hashed)
"""
import os, sys, json, time, hashlib, platform
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.join(HERE, "..")
FINALDIR = os.path.join(EXT, "..", "FINAL")
TAG = sys.argv[sys.argv.index("--tag") + 1] if "--tag" in sys.argv else "run"
CFG = json.load(open(os.path.join(EXT, "config", "ext_config.json")))
T0 = time.perf_counter()

# ---------------- 1. execute the frozen FINAL code up to its section 4 (no file is written by that part) -----------
CWD = os.getcwd()
os.chdir(FINALDIR)
src = open(os.path.join(FINALDIR, "scripts", "final_main.py")).read()
g = {"__name__": "final_frozen", "__file__": os.path.join(FINALDIR, "scripts", "final_main.py")}
exec(compile(src[:src.index("# ---------------- 4.")], "final_main.py", "exec"), g)
os.chdir(CWD)
ns, d = g["ns"], g["d"]
from e1_common import conf_quantile, conf_rank, clopper_pearson  # noqa: E402
from rdkit import Chem, DataStructs, rdBase  # noqa: E402

ALPHA, SEED, LV, EH = CFG["alpha"], CFG["seed"], CFG["level_external"], g["EH"]
assert ALPHA == g["ALPHA"] and SEED == g["SEED"]
RES = dict(version=CFG["version"], protocol=CFG["protocol"], alpha=ALPHA, seed=SEED)

# consistency gate with the frozen FINAL result
fx = json.load(open(os.path.join(FINALDIR, "results", "final.json")))
o3 = g["OUT"]["X3A"]
GATE = dict(stage1_gate=bool(g["RES"]["consistency_gate_pass"]),
            x3_graph_cov_14_of_16=o3["GM"]["graph_coverage"]["x"] == 14 and o3["GM"]["graph_coverage"]["n"] == 16,
            x3_qGM_frozen=abs(o3["q_GM"] - fx["external_methods"]["X3A"]["q_GM"]) < 1e-9,
            x3_ncert_frozen=o3["GM"]["n_cert"] == fx["external_methods"]["X3A"]["GM"]["n_cert"])
RES["gate"] = GATE
assert all(GATE.values()), GATE
print("gate passed", flush=True)

# ---------------- 2. append X2 (W1-F12 reference) exactly as the frozen S2 code did ----------------
X2 = pd.read_csv(os.path.join(EXT, "..", "S2", "data", "x2_molecules.csv"))
x2_ref = -X2.dE_W1F12_kcal.values
x2_app = -X2.E_xtb_Eh.values * EH
N_before = len(d)
e2 = g["ext_rows"](X2, "X2", x2_ref, x2_app - x2_ref)
d = pd.concat([d, e2.reindex(columns=[c for c in d.columns if c != "xid"])], ignore_index=True)
d["xid"] = np.r_[g["d"].xid.values, X2.xid.values]
ns["d"] = d
ns["form"] = d.chemformula.values
ns["por"] = np.r_[ns["por"], e2.portion.values].astype(object)
ns["can"] = d.can.values
ns["ref"] = d.ref_AE.values.astype(float)
ns["eclass"] = d.family.str.split("|").str[0].values
ns["arom"] = d.arom.values > 0
ns["FP"] = list(ns["FP"]) + [ns["gen"].GetFingerprint(Chem.MolFromSmiles(sm)) for sm in X2.smiles.values]
por, form = ns["por"], ns["form"]
b_all = d["b_" + LV].values.astype(float)
bc, coef = ns["correct"](b_all, ns["BOND"], por == "TRAIN")
assert np.allclose(bc[:N_before], g["bc"], equal_nan=True)
EX2 = g["build_ext"]("X2", ns["groups_of"](por == "X2"), ("P1",), miniso=5, min_edges=2).assign(pop="X2G")
EX2["graph"] = "X2G|" + EX2.type + "|" + EX2.formula
# POST-HOC deviation D1 (EXTENSION_PROTOCOL §7): all distinct-isomer X2 pairs, where the known S2 failures live; reported, never used in verdicts
x2idx = np.where(por == "X2")[0]
EX2ALL = pd.DataFrame([(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]],
                      columns=["i", "k", "type", "formula"]).assign(pop="X2ALL", graph="X2ALL|ALL|C8H8")

# ---------------- 3. one evaluation over all sets with the frozen evaluate() ----------------
EDGES = g["EDGES"]
qm = EDGES[(EDGES.type == "P1") & EDGES["pop"].isin(["mainTRAIN", "mainCAL", "mainTEST"])]
E = pd.concat([qm, g["FEX"]["X1A"], ns["features"](EX2), g["FEX"]["X3A"], ns["features"](EX2ALL)], ignore_index=True)
E["set"] = E["pop"].map({"mainTEST": "QM9T", "X1A": "X1A", "X2G": "X2G", "X3A": "X3A", "X2ALL": "X2ALL"})
tr = E["pop"].values == "mainTRAIN"; ca = E["pop"].values == "mainCAL"; te = E["set"].notna().values
o, rec = ns["evaluate"](E, bc, tr, ca, te, por == "CAL", full=True)
s, sig, r, dhat, dref = rec["s"], rec["sig"], rec["r"], rec["dhat"], rec["dref"]
qGM, B = rec["qGM"], rec["B"]
s1 = json.load(open(os.path.join(EXT, "..", "S1", "results", "s1_qm9_final.json")))["levels"][LV]["bond"]["P1"]
GATE2 = dict(qGM_equals_S1=bool(g["close"](qGM, s1["q_GM"])), B_equals_S1=bool(g["close"](B, s1["B"])))  # S1 json stores 1e-9 rounding
# X2G reproduces the frozen S2 per-edge record
s2x2 = pd.read_csv(os.path.join(EXT, "..", "S2", "results", "s2_x2_edges.csv"))
s2x2 = s2x2[s2x2.set == "X2G"].reset_index(drop=True)
m2 = E["set"].values == "X2G"
mine = pd.DataFrame(dict(mol_i=d.xid.values[E.i.values[m2]], mol_k=d.xid.values[E.k.values[m2]], dhat=dhat[m2], dref=dref[m2], s=s[m2]))
mm = s2x2.merge(mine, on=["mol_i", "mol_k"], suffixes=("_s2", ""))
GATE2["X2G_edges_match_S2"] = bool(len(mm) == len(s2x2) == m2.sum() and np.allclose(mm.dhat, mm.dhat_s2, atol=2e-5)
                                   and np.allclose(mm.dref, mm.dref_s2, atol=2e-5) and np.allclose(mm.s, mm.s_s2, atol=2e-5))
s2j = json.load(open(os.path.join(EXT, "..", "S2", "results", "s2_final.json")))
mA = E["set"].values == "X2ALL"
certA = np.abs(dhat[mA]) > sig[mA] * qGM
wrongA = certA & ~((np.sign(dhat[mA]) == np.sign(dref[mA])) & (dref[mA] != 0))
GATE2["X2ALL_matches_S2_certificates"] = bool(int(certA.sum()) == s2j["reference_audit"]["x2_GM_certificates_vs_W1F12"]["n_cert"]
                                              and int(wrongA.sum()) == s2j["reference_audit"]["x2_GM_certificates_vs_W1F12"]["n_reversed"])
RES["gate"].update(GATE2)
assert all(GATE2.values()), GATE2
print("evaluation gate passed", flush=True)

# ---------------- 4. per-edge covariates, flags, groups ----------------
I, K, G = E.i.values, E.k.values, E.graph.values
smi = d.smiles.values


def mol_flags(sm):
    m = Chem.MolFromSmiles(sm)
    rings = m.GetRingInfo().AtomRings()
    small = any(len(x) in (3, 4) for x in rings)
    poly = len(rings) >= 3
    trip = any(b.GetBondType() == Chem.BondType.TRIPLE for b in m.GetBonds())
    cumu = any(sum(1 for b in a.GetBonds() if b.GetBondType() == Chem.BondType.DOUBLE) >= 2 for a in m.GetAtoms())
    dbl_small = any(b.GetBondType() == Chem.BondType.DOUBLE and any(len(x) in (3, 4) and b.GetBeginAtomIdx() in x and b.GetEndAtomIdx() in x for x in rings)
                    for b in m.GetBonds())
    return small, poly, trip or cumu or dbl_small


need = np.unique(np.r_[I, K])
FL = {j: mol_flags(smi[j]) for j in need}
flag_small = np.array([FL[i][0] or FL[k][0] for i, k in zip(I, K)])
flag_poly = np.array([FL[i][1] or FL[k][1] for i, k in zip(I, K)])
flag_pi = np.array([FL[i][2] or FL[k][2] for i, k in zip(I, K)])
heavy = d.heavy.values.astype(float)[I]
ecl = E.eclass.values
SETS = ["QM9T", "X1A", "X2G", "X3A"]          # pre-registered; verdicts use only these
SETS_ALL = SETS + ["X2ALL"]                   # + post-hoc adversarial set (deviation D1)
setv = E["set"].values
# high-energy (evaluation-only stratification): less stable molecule of the edge in the least-stable quartile of its formula
refv = ns["ref"]
high_energy = np.zeros(len(E), bool)
for S_ in SETS_ALL:
    msk = setv == S_
    mols = np.unique(np.r_[I[msk], K[msk]])
    fr = pd.Series(refv[mols], index=mols).groupby(form[mols])
    q25 = fr.quantile(0.25)
    lo = np.minimum(refv[I[msk]], refv[K[msk]])
    high_energy[msk] = lo <= q25.reindex(form[I[msk]]).values

twoB = 2 * B
wrong_of = lambda cert: cert & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))

# calibration-graph quantities
Gc = G[ca]
Rg_cal = pd.Series(r[ca]).groupby(Gc).max()
assert abs(conf_quantile(Rg_cal.values, ALPHA) - qGM) < 1e-12
cal_graph_ecl = pd.Series(ecl[ca]).groupby(Gc).first().reindex(Rg_cal.index)
cal_graph_heavy = pd.Series(heavy[ca]).groupby(Gc).first().reindex(Rg_cal.index)
n_cal_edges = int(ca.sum())
rc_sorted = np.sort(r[ca])

# ---------------- 5. bounds of every method ----------------
BOUND = {}
BOUND["2B"] = np.full(len(E), twoB)
BOUND["A"] = sig * qGM
Mg = pd.Series(G).map(pd.Series(G[te]).value_counts()).fillna(1).values
ks = np.array([conf_rank(n_cal_edges, ALPHA / m) for m in Mg])
qBF = np.where(ks <= n_cal_edges, rc_sorted[np.clip(ks - 1, 0, n_cal_edges - 1)], np.inf)
BOUND["BF"] = sig * qBF
INFO = {}

# B_w: graph-level weighted conformal
def graph_cov(mask):
    df = pd.DataFrame(dict(g=G[mask], heavy=heavy[mask], tan=E.tanimoto.values[mask], small=flag_small[mask].astype(float),
                           ecl=ecl[mask]))
    nodes = pd.DataFrame(dict(g=np.r_[G[mask], G[mask]], j=np.r_[I[mask], K[mask]])).drop_duplicates()
    nodes["arom"] = (d.arom.values[nodes.j.values] > 0).astype(float)
    nodes["rings"] = d.rings.values[nodes.j.values].astype(float)
    agg = df.groupby("g").agg(heavy=("heavy", "first"), n_edges=("heavy", "size"), mean_tanimoto=("tan", "mean"),
                              frac_smallring=("small", "mean"), ecl=("ecl", "first"))
    na = nodes.groupby("g").agg(frac_aromatic=("arom", "mean"), mean_rings=("rings", "mean"))
    agg = agg.join(na)
    for c in ("CH", "CHN", "CHO", "CHNO", "F"):
        agg["eclass_" + c] = (agg.ecl == c).astype(float)
    return agg[CFG["B_weighted"]["graph_covariates"]]


def logistic_l2(X, y, lam=1.0, iters=100):
    Xb = np.c_[np.ones(len(X)), X]
    beta = np.zeros(Xb.shape[1])
    P = np.eye(Xb.shape[1]) * lam; P[0, 0] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(Xb @ beta, -700, 700)))
        H = Xb.T @ (Xb * (p * (1 - p))[:, None]) + P
        gr = Xb.T @ (p - y) + P @ beta
        step = np.linalg.solve(H, gr)
        beta -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return beta


def weighted_q(Rcal, wcal, wtest, a):
    order = np.argsort(Rcal)
    Rs, ws = Rcal[order], wcal[order]
    cum = np.cumsum(ws) / (ws.sum() + wtest)
    idx = np.searchsorted(cum, 1 - a - 1e-12)
    return float(Rs[idx]) if idx < len(Rs) else float("inf")


Xcal = graph_cov(ca).reindex(Rg_cal.index)
mu, sd = Xcal.mean(), Xcal.std(ddof=0).replace(0, 1.0)
BOUND["B_w"] = np.full(len(E), np.inf)
INFO["B_w"] = {}
for S_ in SETS_ALL:
    msk = setv == S_
    Xd = graph_cov(msk)
    Z = np.r_[((Xcal - mu) / sd).values, ((Xd - mu) / sd).values]
    y = np.r_[np.zeros(len(Xcal)), np.ones(len(Xd))]
    beta = logistic_l2(Z, y, 1.0)
    lo = np.c_[np.ones(len(Z)), Z] @ beta
    w = np.exp(np.clip(lo, -700, 700)) * len(Xcal) / len(Xd)
    wc, wd = w[:len(Xcal)], pd.Series(w[len(Xcal):], index=Xd.index)
    qj = {gg: weighted_q(Rg_cal.values, wc, wd[gg], ALPHA) for gg in Xd.index}
    BOUND["B_w"][msk] = sig[msk] * pd.Series(G[msk]).map(qj).values
    INFO["B_w"][S_] = dict(n_eff_cal=float(wc.sum() ** 2 / (wc ** 2).sum()), n_cal=int(len(wc)),
                           median_test_weight_share=float(np.median(wd.values / (wc.sum() + wd.values))),
                           frac_test_graphs_finite_threshold=float(np.mean(np.isfinite(list(qj.values())))),
                           classifier_train_accuracy=float(np.mean((lo > 0) == (y == 1))))

# B_tv
q_tv = conf_quantile(Rg_cal.values, CFG["B_tv"]["calibration_level"])
BOUND["B_tv"] = sig * q_tv
INFO["B_tv"] = dict(rho=CFG["B_tv"]["rho"], q=q_tv, q_over_qGM=q_tv / qGM)

# C_comp / C_size
def mondrian_graph(groups_cal, groups_edge):
    qg = {gg: conf_quantile(Rg_cal.values[groups_cal.values == gg], ALPHA) for gg in sorted(set(groups_cal.values))}
    ncal = {gg: int((groups_cal.values == gg).sum()) for gg in qg}
    return np.array([qg.get(x, np.inf) for x in groups_edge]), qg, ncal


def size_band(h):
    return np.where(h <= 7, "le7", np.where(h == 8, "8", np.where(h == 9, "9", "out")))


qC, qgC, ncC = mondrian_graph(cal_graph_ecl, ecl)
BOUND["C_comp"] = sig * qC
INFO["C_comp"] = dict(q=qgC, n_cal_graphs=ncC)
cal_band = pd.Series(size_band(cal_graph_heavy.values), index=cal_graph_heavy.index)
qS, qgS, ncS = mondrian_graph(cal_band, size_band(heavy))
qS[size_band(heavy) == "out"] = np.inf
BOUND["C_size"] = sig * qS
INFO["C_size"] = dict(q=qgS, n_cal_graphs=ncS)

# D_ref / D_emp
PR = pd.read_csv(os.path.join(EXT, "..", "S2", "results", "s2_x2_reference_pairs.csv"))
u_abs = np.abs(PR.u.values)
u_ref = conf_quantile(u_abs, CFG["D_reference"]["alpha_ref"])
q_half = conf_quantile(Rg_cal.values, CFG["D_reference"]["alpha_model"])
BOUND["D_ref"] = sig * q_half + u_ref
BOUND["D_emp"] = sig * qGM + CFG["D_reference"]["D_emp_u_kcal"]
ref_mols = sorted(set(PR.i) | set(PR.k))
INFO["D_ref"] = dict(n_pairs=int(len(u_abs)), u_calibrated=u_ref, rank_needed=conf_rank(len(u_abs), CFG["D_reference"]["alpha_ref"]),
                     q_model_half_alpha=q_half, n_molecules_with_higher_level_reference=len(ref_mols),
                     empirical_q95_u=float(np.quantile(u_abs, 0.95)))

# E_flag / E_sigma (Mondrian over edge groups, alpha/2 each)
def mondrian_edge(flag):
    out, info = np.full(len(E), np.inf), {}
    for v in (True, False):
        mc = ca & (flag == v)
        vals = pd.Series(r[mc]).groupby(G[mc]).max().values
        q = conf_quantile(vals, ALPHA / 2)
        out[flag == v] = q
        info[str(v)] = dict(q=q, n_cal_graphs=int(len(vals)), n_cal_edges=int(mc.sum()))
    return out, info


qE, INFO["E_flag"] = mondrian_edge(flag_small)
BOUND["E_flag"] = sig * qE
sig_med = float(np.median(sig[ca]))
flag_sig = sig > sig_med
qE2, INFO["E_sigma"] = mondrian_edge(flag_sig)
INFO["E_sigma"]["sigma_median_cal"] = sig_med
BOUND["E_sigma"] = sig * qE2
supported = (heavy <= cal_graph_heavy.max()) & np.array([ncC.get(x, 0) >= conf_rank(ncC.get(x, 0), ALPHA) and ncC.get(x, 0) >= 19 for x in ecl])
BOUND["E_support"] = np.where(supported, BOUND["A"], np.inf)
INFO["E_support"] = dict(max_cal_heavy=float(cal_graph_heavy.max()), frac_supported={S_: float(supported[setv == S_].mean()) for S_ in SETS_ALL})

# F_bf (weights fixed from costs: equal within a formula graph)
cost_mol = heavy ** 3  # reference cost proxy, fixed before data; identical for all edges of one formula graph
F_w = pd.Series(cost_mol).groupby(G).transform(lambda v: v / v.sum()).values
ksF = np.array([conf_rank(n_cal_edges, ALPHA * w) for w in F_w])
qF = np.where(ksF <= n_cal_edges, rc_sorted[np.clip(ksF - 1, 0, n_cal_edges - 1)], np.inf)
BOUND["F_bf"] = sig * qF
INFO["F_bf"] = dict(identical_to_BF=bool(np.allclose(np.where(te, BOUND["F_bf"], 0), np.where(te, BOUND["BF"], 0))))

# F_adapt (invalid; certification mask only)
pval = np.array([(1 + np.sum(rc_sorted >= abs(dh) / sg)) / (n_cal_edges + 1) for dh, sg in zip(dhat, sig)])
cert_adapt = np.zeros(len(E), bool)
for gg in np.unique(G[te]):
    idx = np.where(G == gg)[0]
    order = idx[np.argsort(pval[idx], kind="stable")]
    cum = np.cumsum(pval[order])
    cert_adapt[order[cum <= ALPHA]] = True

CERT = {m: np.abs(dhat) > b for m, b in BOUND.items()}
CERT["F_adapt"] = cert_adapt
CERT["G"] = CERT["B_w"] & CERT["C_comp"] & CERT["E_flag"]
BOUND["G"] = np.maximum.reduce([BOUND["B_w"], BOUND["C_comp"], BOUND["E_flag"]])
METHODS = ["2B", "A", "BF", "B_w", "B_tv", "C_comp", "C_size", "D_ref", "D_emp", "E_flag", "E_sigma", "E_support", "F_bf", "F_adapt", "G"]
EXTRA_CAL = {m: 0 for m in METHODS}
EXTRA_CAL["D_ref"] = len(ref_mols)  # W1-F12-level calculations (in addition to G4(MP2)) on the reference-calibration molecules


# ---------------- 6. metrics ----------------
def ci(x, n):
    return [float(v) for v in clopper_pearson(x, n)] if n else None


def metrics(S_, m):
    msk = setv == S_
    b = BOUND.get(m)
    cert = CERT[m][msk]
    wrong = wrong_of(CERT[m])[msk]
    gs = G[msk]
    ug, ginv = np.unique(gs, return_inverse=True)
    out = dict(set=S_, method=m, n_edges=int(msk.sum()), n_graphs=int(len(ug)))
    if m != "F_adapt":
        cov = s[msk] <= b[msk]
        gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=len(ug)) == 0
        out.update(graph_cov_x=int(gcov.sum()), graph_cov=float(gcov.mean()), graph_cov_ci=ci(int(gcov.sum()), len(ug)),
                   edge_cov=float(cov.mean()),
                   median_d_over_2B=float(np.median(b[msk] / twoB)) if np.isfinite(b[msk]).any() else float("inf"),
                   frac_infinite_bound=float(np.mean(~np.isfinite(b[msk]))))
    else:
        out.update(graph_cov_x=None, graph_cov=None, graph_cov_ci=None, edge_cov=None, median_d_over_2B=None, frac_infinite_bound=None)
    gw = np.bincount(ginv, weights=wrong.astype(float), minlength=len(ug)) > 0
    new = cert & (np.abs(dhat[msk]) <= twoB)
    nodes = set(np.r_[I[msk], K[msk]])
    unc = ~cert
    need_ref = set(np.r_[I[msk][unc], K[msk][unc]])
    unc2 = ~CERT["2B"][msk]
    need_2B = set(np.r_[I[msk][unc2], K[msk][unc2]])
    avoided = len(nodes) - len(need_ref)
    out.update(n_cert=int(cert.sum()), n_wrong=int(wrong.sum()), graphs_any_wrong=int(gw.sum()),
               graphs_any_wrong_ci=ci(int(gw.sum()), len(ug)), frac_cert=float(cert.mean()), n_new_beyond_2B=int(new.sum()),
               n_molecules=len(nodes), molecules_to_reference=len(need_ref), molecules_avoided=avoided,
               frac_molecules_avoided=avoided / len(nodes), molecules_avoided_vs_2B=len(need_2B) - len(need_ref),
               extra_calibration_reference=EXTRA_CAL[m], net_utility=avoided - EXTRA_CAL[m])
    return out


MET = pd.DataFrame([metrics(S_, m) for S_ in SETS_ALL for m in METHODS])

# group coverage (composition class, small-ring flag)
GROUPROWS = []
for S_ in SETS_ALL:
    # "sizeband" is a supplementary grouping added after the first run (deviation D2)
    for gname, gv in (("eclass", ecl), ("smallring", np.where(flag_small, "flagged", "unflagged")), ("sizeband", size_band(heavy))):
        for val in sorted(set(gv[setv == S_])):
            msk = (setv == S_) & (gv == val)
            for m in ["A", "BF", "B_w", "B_tv", "C_comp", "C_size", "E_flag", "E_sigma", "E_support", "G"]:
                cov = s[msk] <= BOUND[m][msk]
                ug, ginv = np.unique(G[msk], return_inverse=True)
                gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=len(ug)) == 0
                GROUPROWS.append(dict(set=S_, grouping=gname, group=val, method=m, n_edges=int(msk.sum()), n_graphs=int(len(ug)),
                                      graph_cov=float(gcov.mean()), graph_cov_ci=ci(int(gcov.sum()), len(ug)), edge_cov=float(cov.mean()),
                                      n_cert=int(CERT[m][msk].sum()), n_wrong=int(wrong_of(CERT[m])[msk].sum())))
GRP = pd.DataFrame(GROUPROWS)

# adversarial slices
tan = E.tanimoto.values
gsize = pd.Series(G).map(pd.Series(G).value_counts()).values
SLICES = {"all": np.ones(len(E), bool), "low_similarity": tan < 0.3, "high_similarity": tan >= 0.7, "large": heavy >= 20,
          "strained": flag_small, "polycyclic": flag_poly, "unusual_pi": flag_pi, "high_energy": high_energy,
          "sparse_formula": gsize == 1}
SL = []
for S_ in SETS_ALL:
    ms = setv == S_
    ec = pd.Series(ecl[ms]).value_counts(normalize=True)
    rare = ec[ec < 0.10].index.tolist()
    sl = dict(SLICES); sl["rare_family"] = np.isin(ecl, rare)
    for nm, sm_ in sl.items():
        msk = ms & sm_
        for m in ["A", "BF", "B_w", "B_tv", "C_comp", "E_flag", "E_sigma", "E_support", "F_adapt", "G"]:
            row = dict(set=S_, slice=nm, method=m, n_edges=int(msk.sum()), n_cert=int(CERT[m][msk].sum()),
                       n_wrong=int(wrong_of(CERT[m])[msk].sum()))
            row["edge_cov"] = float(np.mean(s[msk] <= BOUND[m][msk])) if (msk.sum() and m != "F_adapt") else None
            SL.append(row)
SLI = pd.DataFrame(SL)

# ---------------- 7. G5: dependence inside graphs ----------------
def dependence(mask, q):
    rg = pd.Series(r[mask]).groupby(G[mask])
    sizes = rg.size().values
    p_edge = float(np.mean(r[mask] > q))
    graph_miss = float(np.mean(rg.max().values > q))
    pred_indep = float(np.mean(1 - (1 - p_edge) ** sizes))
    lr = np.log(r[mask])
    grp = pd.Series(lr).groupby(G[mask])
    k = len(sizes); n = len(lr)
    msb = np.sum(sizes * (grp.mean().values - lr.mean()) ** 2) / (k - 1)
    msw = np.sum((lr - grp.transform("mean").values) ** 2) / (n - k)
    n0 = (n - np.sum(sizes ** 2) / n) / (k - 1)
    icc = float((msb - msw) / (msb + (n0 - 1) * msw))
    return dict(n_graphs=int(k), n_edges=int(n), mean_graph_size=float(sizes.mean()), p_edge_exceed=p_edge,
                graph_miss=graph_miss, graph_miss_pred_independent=pred_indep,
                m_eff=graph_miss / p_edge if p_edge > 0 else None, icc_log_r=icc)


BFq = {}
for m_ in range(1, 11):
    k_ = conf_rank(n_cal_edges, ALPHA / m_)
    BFq[m_] = float(rc_sorted[k_ - 1]) if k_ <= n_cal_edges else float("inf")
RES["dependence"] = dict(cal=dependence(ca, qGM), qm9_test=dependence(setv == "QM9T", qGM),
                         bonferroni_q_over_qGM_by_graph_size={str(m_): BFq[m_] / qGM for m_ in BFq},
                         cal_graph_size_distribution={str(k_): int(v) for k_, v in pd.Series(G[ca]).value_counts().value_counts().sort_index().items()})

# ---------------- 8. pre-registered survival rules ----------------
def row(S_, m):
    return MET[(MET.set == S_) & (MET.method == m)].iloc[0]


def min_group_cov(m):
    x = GRP[(GRP.set == "QM9T") & (GRP.grouping == "eclass") & (GRP.method == m) & (GRP.n_graphs >= 10)]
    return float(x.graph_cov.min())


VALID = {"B_w": True, "B_tv": True, "C_comp": True, "C_size": True, "D_ref": True, "D_emp": False, "E_flag": True,
         "E_sigma": True, "E_support": True, "F_bf": True, "F_adapt": False}
V = {}
for m in VALID:
    noharm = all(row(S_, m).n_wrong <= row(S_, "A").n_wrong for S_ in SETS)
    if m in ("B_w", "B_tv"):
        ben = bool(row("X3A", m).graph_cov >= 0.95 and (row("X1A", m).n_cert + row("X3A", m).n_cert) >= 1)
    elif m in ("C_comp", "C_size"):
        ben = bool(min_group_cov(m) >= min_group_cov("A") + 0.02 and row("QM9T", m).n_cert >= 0.5 * row("QM9T", "A").n_cert)
    elif m == "D_ref":
        ben = bool(np.isfinite(u_ref) and row("X2G", m).n_cert >= 1)
    elif m == "D_emp":
        ben = False
    elif m in ("E_flag", "E_sigma"):
        wr = sum(row(S_, m).n_wrong for S_ in ("X2G", "X3A")) < sum(row(S_, "A").n_wrong for S_ in ("X2G", "X3A"))
        cv = any(row(S_, m).edge_cov >= row(S_, "A").edge_cov + 0.02 for S_ in ("X2G", "X3A"))
        ben = bool((wr or cv) and row("QM9T", m).n_cert >= 0.75 * row("QM9T", "A").n_cert)
    elif m == "E_support":
        ben = bool(row("X1A", m).n_cert + row("X3A", m).n_cert >= 1)
    elif m == "F_bf":
        ben = bool(all(row(S_, m).n_cert > row(S_, "A").n_cert for S_ in SETS))
    else:
        ben = False
    V[m] = dict(valid=VALID[m], no_harm=bool(noharm), benefit=ben, survives=bool(VALID[m] and noharm and ben))
nsurv = sum(v["survives"] for v in V.values())
V["G"] = dict(retained=bool(nsurv >= 2), n_surviving_components=int(nsurv))
RES["verdicts"] = V
RES["min_group_cov_QM9T"] = {m: min_group_cov(m) for m in ["A", "BF", "C_comp", "C_size", "E_flag", "E_sigma"]}
RES["info"] = INFO
RES["qGM"], RES["B"], RES["twoB"] = qGM, B, twoB
RES["metrics"] = MET.to_dict("records")
RES["software"] = dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, rdkit=rdBase.rdkitVersion)


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, (np.floating, float)):
        x = float(x)
        return None if np.isnan(x) else (x if np.isfinite(x) else ("inf" if x > 0 else "-inf"))
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return x


os.makedirs(os.path.join(EXT, "results"), exist_ok=True)
R = lambda f: os.path.join(EXT, "results", f)
EDGE_OUT = pd.DataFrame(dict(set=setv[te], graph=G[te], formula=E.formula.values[te], mol_i=d.xid.values[I[te]], mol_k=d.xid.values[K[te]],
                             heavy=heavy[te], eclass=ecl[te], tanimoto=tan[te], s=s[te], sigma=sig[te], dhat=dhat[te], dref=dref[te],
                             flag_smallring=flag_small[te], flag_polycyclic=flag_poly[te], flag_unusual_pi=flag_pi[te], high_energy=high_energy[te]))
for m in METHODS:
    if m in BOUND:
        EDGE_OUT["d_" + m] = BOUND[m][te]
    EDGE_OUT["cert_" + m] = CERT[m][te]
    EDGE_OUT["wrong_" + m] = wrong_of(CERT[m])[te]
EDGE_OUT.to_csv(R("ext_edges.csv"), index=False, float_format="%.6f")
MET.drop(columns=["graph_cov_ci", "graphs_any_wrong_ci"]).to_csv(R("ext_method_metrics.csv"), index=False, float_format="%.6f")
GRP.drop(columns=["graph_cov_ci"]).to_csv(R("ext_group_metrics.csv"), index=False, float_format="%.6f")
SLI.to_csv(R("ext_slices.csv"), index=False, float_format="%.6f")
RES["output_sha256"] = {f: hashlib.sha256(open(R(f), "rb").read()).hexdigest()
                        for f in ("ext_edges.csv", "ext_method_metrics.csv", "ext_group_metrics.csv", "ext_slices.csv")}
js = json.dumps(clean(RES), indent=1, sort_keys=True)
open(R("ext_results.json"), "w").write(js)
json.dump(dict(tag=TAG, seconds_total=time.perf_counter() - T0, sha256_ext_results=hashlib.sha256(js.encode()).hexdigest()),
          open(R(f"ext_timing_{TAG}.json"), "w"), indent=1)
print("done", hashlib.sha256(js.encode()).hexdigest(), flush=True)
