"""Stage 2: independent external validation of the frozen Certification Graph (S2_PROTOCOL.md).

usage (from analysis/S2):  python3 scripts/s2_main.py            # logged final run
Inputs : ../E0/data/qm9_molecules.csv (read only), data/x1_molecules.csv, data/x2_molecules.csv,
         data/x1_experiment.csv (all made by scripts/s2_prep_external.py), ../S1/results/s1_qm9_final.json (gate)
Outputs: results/s2_final.json, results/s2_x1_edges.csv, results/s2_x2_edges.csv, results/run_log.txt

The Stage-1 code is executed verbatim (everything in scripts/s1_qm9.py before its RESULT section) so that the
corrections, scale model, graph rule, calibration and evaluation are literally the frozen ones.
"""
import os, sys, json, time, hashlib, datetime, platform
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
S1FILE = os.path.join(HERE, "..", "..", "S1", "scripts", "s1_qm9.py")
T_START = time.perf_counter()

# ---------------- 1. execute the frozen Stage-1 code ----------------
src = open(S1FILE).read()
cut = src.index("RESULT = dict(")
sys.argv = ["s1_qm9.py", "--final"]
ns = {"__name__": "s1_frozen", "__file__": S1FILE}
exec(compile(src[:cut], S1FILE, "exec"), ns)
from e1_common import conf_quantile, conf_rank, clopper_pearson, power_binom, describe  # noqa: E402  (path set by S1 code)
from rdkit import Chem, DataStructs, rdBase  # noqa: E402

SEED, ALPHA, PRIMARY = ns["SEED"], ns["ALPHA"], ns["PRIMARY"]
LV = "GFN2-xTB"
EH = 627.5095
S1J = json.load(open(os.path.join(HERE, "..", "..", "S1", "results", "s1_qm9_final.json")))
RES = dict(protocol="S2_PROTOCOL.md", alpha=ALPHA, seed=SEED, level_external=LV)


def close(a, b, tol=1e-8):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------- 2. consistency gate + internal (QM9 TEST) baselines ----------------
GATE, INTERNAL, RECS, BC = {}, {}, {}, {}
for lv in PRIMARY:
    r_, recs, bc = ns["run_main"](lv, "bond")
    RECS[lv], BC[lv] = recs, bc
    s1 = S1J["levels"][lv]["bond"]["P1"]
    GATE[lv] = dict(q_GM=close(r_["P1"]["q_GM"], s1["q_GM"]), B=close(r_["P1"]["B"], s1["B"]),
                    gm_cov=r_["P1"]["GM"]["graph_coverage"]["x"] == s1["GM"]["graph_coverage"]["x"],
                    bf_cov=r_["P1"]["BF"]["graph_coverage"]["x"] == s1["BF"]["graph_coverage"]["x"],
                    n_cert=r_["P1"]["GM"]["n_cert"] == s1["GM"]["n_cert"])
    INTERNAL[lv] = r_
RES["consistency_gate"] = GATE
RES["consistency_gate_pass"] = all(all(v.values()) for v in GATE.values())
assert RES["consistency_gate_pass"], GATE
print("gate passed", flush=True)

EDGES = ns["EDGES"]
qm9_te = ns["masks"](EDGES, "mainTEST", "P1")
qm9_ca = ns["masks"](EDGES, "mainCAL", "P1")
qm9_tr = ns["masks"](EDGES, "mainTRAIN", "P1")


def metrics(s, dd, dh, dr, G, B):
    """graph/edge coverage, safety, gain, tightness for one bound on one set of test edges"""
    ug, inv = np.unique(G, return_inverse=True)
    ng = len(ug)
    cov = s <= dd
    cert = np.abs(dh) > dd
    wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
    new = cert & (np.abs(dh) <= 2 * B)
    gcov = np.bincount(inv, weights=(~cov).astype(float), minlength=ng) == 0
    gwrong = np.bincount(inv, weights=wrong.astype(float), minlength=ng) > 0
    R = dd / (2 * B)
    return dict(n_graphs=int(ng), n_edges=int(len(s)), graph_coverage=float(gcov.mean()) if ng else None,
                graph_coverage_x=int(gcov.sum()), graph_coverage_cp=clopper_pearson(int(gcov.sum()), ng) if ng else None,
                edge_coverage=float(cov.mean()) if len(s) else None,
                graph_false_cert=float(gwrong.mean()) if ng else None, graphs_any_wrong=int(gwrong.sum()),
                n_cert=int(cert.sum()), n_correct=int((cert & ~wrong).sum()), n_wrong=int(wrong.sum()),
                edge_fcr=float(wrong.sum() / cert.sum()) if cert.sum() else None,
                n_new=int(new.sum()), n_wrong_new=int((wrong & new).sum()), frac_new=float(new.mean()) if len(s) else None,
                n_unresolved=int((~cert).sum()),
                median_R=float(np.median(R[np.isfinite(R)])) if np.isfinite(R).any() else None,
                R_quartiles=[float(np.quantile(R, q)) for q in (0.1, 0.25, 0.5, 0.75, 0.9)] if np.isfinite(R).all() and len(R) else None,
                frac_R_lt_1=float(np.mean(R < 1)) if len(R) else None)


# ---------------- 3. ablations on QM9 TEST (S2_PROTOCOL §4) ----------------
ABL = {}
for lv in PRIMARY:
    rec, bc = RECS[lv]["P1"], BC[lv]
    s, sig, dh, dr, B = rec["s"], rec["sig"], rec["dhat"], rec["dref"], rec["B"]
    G = EDGES.graph.values
    A = {}
    A["A_2B"] = metrics(s[qm9_te], np.full(qm9_te.sum(), 2 * B), dh[qm9_te], dr[qm9_te], G[qm9_te], B)
    qPE = conf_quantile(rec["r"][qm9_ca], ALPHA)
    A["B_pairwise_conformal"] = metrics(s[qm9_te], sig[qm9_te] * qPE, dh[qm9_te], dr[qm9_te], G[qm9_te], B)
    q1 = conf_quantile(pd.Series(s[qm9_ca]).groupby(G[qm9_ca]).max().values, ALPHA)
    A["C_graphmax_no_scale"] = metrics(s[qm9_te], np.full(qm9_te.sum(), q1), dh[qm9_te], dr[qm9_te], G[qm9_te], B) | dict(q=q1)
    # D: pseudo-graphs ignoring formula
    sizes = pd.Series(G[qm9_ca]).value_counts().values
    rca = rec["r"][qm9_ca]
    Dm = []
    for t in range(20):
        rng = np.random.default_rng(SEED + 500 + t)
        perm = rng.permutation(len(rca)); sz = rng.permutation(sizes)
        cuts = np.cumsum(sz)[:-1]
        qD = conf_quantile(np.array([g.max() for g in np.split(rca[perm], cuts)]), ALPHA)
        Dm.append(metrics(s[qm9_te], sig[qm9_te] * qD, dh[qm9_te], dr[qm9_te], G[qm9_te], B) | dict(q=qD))
    A["D_graphmax_no_formula_clustering"] = {k: float(np.mean([m[k] for m in Dm])) for k in
                                             ("q", "graph_coverage", "edge_coverage", "graph_false_cert", "median_R", "frac_new", "n_wrong")}
    A["D_graphmax_no_formula_clustering"]["n_seeds"] = 20
    for corr in ("raw", "atoms"):
        rr = ns["run_main"](lv, corr, types=("P1",), full=False)[0]["P1"]["GM"]
        A[f"E_{corr}_correction"] = dict(graph_coverage=rr["graph_coverage"]["est"], edge_coverage=rr["edge_coverage"]["est"],
                                          median_R=rr["R"]["median"], frac_new=rr["frac_new"], n_wrong=rr["n_wrong"],
                                          graph_false_cert=rr["graphs_any_wrong_cert"]["est"])
    gm = INTERNAL[lv]["P1"]["GM"]
    A["F_K_bond_correction_complete"] = metrics(s[qm9_te], sig[qm9_te] * rec["qGM"], dh[qm9_te], dr[qm9_te], G[qm9_te], B)
    A["BF_bonferroni"] = dict(graph_coverage=INTERNAL[lv]["P1"]["BF"]["graph_coverage"]["est"],
                              edge_coverage=INTERNAL[lv]["P1"]["BF"]["edge_coverage"]["est"],
                              median_R=INTERNAL[lv]["P1"]["BF"]["R"]["median"], frac_new=INTERNAL[lv]["P1"]["BF"]["frac_new"],
                              n_cert=INTERNAL[lv]["P1"]["BF"]["n_cert"], n_wrong=INTERNAL[lv]["P1"]["BF"]["n_wrong"],
                              graph_false_cert=INTERNAL[lv]["P1"]["BF"]["graphs_any_wrong_cert"]["est"])
    ad = S1J["levels"][lv]["adaptive"]["protocol_matched"]
    A["G_fixed_P1"] = dict(graph_coverage=gm["graph_coverage"]["est"], median_R=gm["R"]["median"], frac_new=gm["frac_new"])
    A["H_adaptive_P4_matched(S1)"] = dict(graph_coverage=ad["graph_coverage"]["est"], median_R=ad["median_R"], frac_new=ad["frac_new"])
    p2 = INTERNAL[lv]["P2"]["GM"]
    A["I_similarity_P1"] = A["G_fixed_P1"]
    A["J_random_isomer_P2"] = dict(graph_coverage=p2["graph_coverage"]["est"], median_R=p2["R"]["median"], frac_new=p2["frac_new"],
                                   median_d_P1_over_P2=S1J["levels"][lv]["artifact"]["medd_P1_over_P2"])
    ABL[lv] = A
RES["ablations_qm9_test"] = ABL
print("ablations done", flush=True)


# ---------------- 4. append the external molecules to the frozen namespace ----------------
X1 = pd.read_csv("data/x1_molecules.csv")
X2 = pd.read_csv("data/x2_molecules.csv")
EXP = pd.read_csv("data/x1_experiment.csv")
d0 = ns["d"]
N0 = len(d0)
qm9_can = dict(zip(d0.can.values, range(N0)))


def ext_rows(X, tag, ref_ae, b_lv):
    R = X.copy()
    R["index"] = -1 - np.arange(len(R))
    R["portion"] = tag
    R["ref_AE"] = ref_ae
    R["b_" + LV] = b_lv
    R["group_key"] = tag + ":" + R.xid
    R["split"] = tag
    R["scaffold"] = R.scaffold.fillna("")
    return R


x1_ref = -X1.E_G4MP2_elec_Eh.values * EH
x1_app = -X1.E_xtb_Eh.values * EH
x2_ref = -X2.dE_W1F12_kcal.values
x2_app = -X2.E_xtb_Eh.values * EH
ext = pd.concat([ext_rows(X1, "X1", x1_ref, x1_app - x1_ref), ext_rows(X2, "X2", x2_ref, x2_app - x2_ref)], ignore_index=True)
cols = list(d0.columns)
d = pd.concat([d0, ext.reindex(columns=cols)], ignore_index=True)
extinfo = pd.concat([X1.assign(tag="X1"), X2.assign(tag="X2")], ignore_index=True)
ns["d"] = d
ns["form"] = d.chemformula.values
ns["por"] = np.r_[ns["por"], ext.portion.values].astype(object)
ns["can"] = d.can.values
ns["ref"] = d.ref_AE.values.astype(float)
ns["eclass"] = d.family.str.split("|").str[0].values
ns["arom"] = d.arom.values > 0
gen = ns["gen"]
t0 = time.perf_counter()
ns["FP"] = list(ns["FP"]) + [gen.GetFingerprint(Chem.MolFromSmiles(sm)) for sm in ext.smiles.values]
T_FP = time.perf_counter() - t0
por, form = ns["por"], ns["form"]
isX1 = por == "X1"; isX2 = por == "X2"


def build_ext(popname, groups, types=("P1",), miniso=5, min_edges=2, ehat=None):
    """copy of the frozen S1 build() with the two size thresholds as parameters (S2_PROTOCOL §2)"""
    can, FP, CAP = ns["can"], ns["FP"], ns["CAP"]
    out = []
    for f in sorted(groups):
        S = groups[f]
        if len(S) < miniso:
            continue
        rng = np.random.default_rng(ns["hseed"](f"{SEED}|S1G|{f}|{popname}"))
        anchors = rng.choice(S, min(CAP, len(S)), replace=False)
        for a in anchors:
            iso = S[can[S] != can[a]]
            if len(iso) == 0:
                continue
            if "P1" in types:
                sims = np.array(DataStructs.BulkTanimotoSimilarity(FP[a], [FP[j] for j in iso]))
                out.append((a, iso[np.lexsort((iso, -sims))[0]], "P1", f))
            if "P2" in types:
                out.append((a, iso[rng.integers(len(iso))], "P2", f))
            if "P4" in types:
                gap = np.abs(ehat[a] - ehat[iso])
                out.append((a, iso[np.lexsort((iso, gap))[0]], "P4", f))
    E = pd.DataFrame(out, columns=["i", "k", "type", "formula"])
    E["lo"] = E[["i", "k"]].min(axis=1); E["hi"] = E[["i", "k"]].max(axis=1)
    E = E.drop_duplicates(["lo", "hi", "type", "formula"]).drop(columns=["lo", "hi"])
    E["graph"] = popname + "|" + E.type + "|" + E.formula
    sz = E.groupby("graph").size()
    E = E[E.graph.map(sz).values >= min_edges].reset_index(drop=True)
    E["pop"] = popname
    return E


# build_ext must reproduce the frozen build() on QM9 CAL (P1 and P2 use the same rng stream as S1 only when the
# same types are requested; S1 requested P1,P2,P3 together, so we check P1 alone against the frozen P1 edges)
_chk = build_ext("mainCAL", ns["groups_of"](por == "CAL"), types=("P1",))
_ref = EDGES[(EDGES["pop"] == "mainCAL") & (EDGES.type == "P1")][["i", "k", "graph"]].reset_index(drop=True)
RES["build_ext_reproduces_S1_P1"] = bool(_chk[["i", "k", "graph"]].equals(_ref))
assert RES["build_ext_reproduces_S1_P1"]

gX1 = ns["groups_of"](isX1)
gX2 = ns["groups_of"](isX2)
t0 = time.perf_counter()
EX = {}
EX["X1A"] = build_ext("X1", gX1, ("P1",), miniso=2, min_edges=1).assign(pop="X1A")
T_GRAPH = time.perf_counter() - t0
EX["X1P"] = build_ext("X1", gX1, ("P1",), miniso=5, min_edges=2).assign(pop="X1P")
EX["X1R"] = build_ext("X1", gX1, ("P1", "P2"), miniso=2, min_edges=1)
EX["X1R"] = EX["X1R"][EX["X1R"].type == "P2"].assign(pop="X1R")
EX["X2G"] = build_ext("X2", gX2, ("P1",), miniso=5, min_edges=2).assign(pop="X2G")
x2idx = np.where(isX2)[0]
allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]
EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")
for k in EX:
    EX[k]["graph"] = k + "|" + EX[k].type + "|" + EX[k].formula
t0 = time.perf_counter()
FEX = {k: ns["features"](v) for k, v in EX.items()}
T_FEAT = time.perf_counter() - t0
b_all = d["b_" + LV].values.astype(float)
bc, coef = ns["correct"](b_all, ns["BOND"], por == "TRAIN")
assert np.allclose(bc[:N0], BC[LV], equal_nan=True)


def run_ext(key, cal_type="P1", qfix=None, E_cal=None):
    """calibrate on QM9 (frozen S1 masks) and evaluate on external edge set EX[key]"""
    base = EDGES if E_cal is None else E_cal
    q = base[(base["pop"].isin(["mainTRAIN", "mainCAL"])) & (base.type == cal_type)]
    E = pd.concat([q, FEX[key]], ignore_index=True)
    tr = (E["pop"].values == "mainTRAIN"); ca = (E["pop"].values == "mainCAL"); te = (E["pop"].values == FEX[key]["pop"].iloc[0])
    t0 = time.perf_counter()
    o, rec = ns["evaluate"](E, bc, tr, ca, te, por == "CAL", full=True, qfix=qfix)
    o["_seconds"] = time.perf_counter() - t0
    return o, rec, E, te


OUT_EXT = {}
o, rec, E1A, te1A = run_ext("X1A")
assert close(o["q_GM"], S1J["levels"][LV]["bond"]["P1"]["q_GM"]) and close(o["B"], S1J["levels"][LV]["bond"]["P1"]["B"])
OUT_EXT["X1A"] = o
REC1A = rec
T_EVAL = o["_seconds"]
OUT_EXT["X1P"], RECP, E1P, te1P = run_ext("X1P")
OUT_EXT["X1R"], _, _, _ = run_ext("X1R", cal_type="P2")
OUT_EXT["X2G"], REC2G, E2G, te2G = run_ext("X2G")
OUT_EXT["X2ALL"], REC2A, E2A, te2A = run_ext("X2ALL")
# adaptive P4: deployable corrected approximate energies
Eh = ns["ref"] + bc
P4 = [build_ext("main" + p, ns["groups_of"](por == p), ("P4",), 5, 2, ehat=Eh) for p in ("TRAIN", "CAL")]
E4q = ns["features"](pd.concat(P4, ignore_index=True))
EX["X14"] = build_ext("X1", gX1, ("P4",), miniso=2, min_edges=1, ehat=Eh).assign(pop="X14")
EX["X14"]["graph"] = "X14|" + EX["X14"].type + "|" + EX["X14"].formula
FEX["X14"] = ns["features"](EX["X14"])
OUT_EXT["X14_matched"], REC4, E4, te4 = run_ext("X14", cal_type="P4", E_cal=E4q)
assert close(OUT_EXT["X14_matched"]["q_GM"], S1J["levels"][LV]["adaptive"]["protocol_matched"]["q_GM"])
OUT_EXT["X14_P1calibrated"], _, _, _ = run_ext("X14", cal_type="P4", E_cal=E4q, qfix=(RECS[LV]["P1"]["theta"], RECS[LV]["P1"]["qGM"]))
RES["external_methods"] = {k: {kk: vv for kk, vv in v.items() if not kk.startswith("_")} for k, v in OUT_EXT.items()}
print("external evaluated", flush=True)

# explicit deployment-information check: dhat from GFN2-xTB energies and structure only
fX = d[ns["BOND"]].values.astype(float) @ np.array([coef[c] for c in ns["BOND"]])
Eh_direct = np.r_[np.full(N0, np.nan), np.r_[x1_app, x2_app]] - fX
I1, K1 = E1A.i.values[te1A], E1A.k.values[te1A]
LEAK = dict(dhat_uses_approx_only=bool(np.allclose(REC1A["dhat"][te1A], Eh_direct[I1] - Eh_direct[K1], atol=1e-6)),
            ref_perm_invariance_X1A=OUT_EXT["X1A"]["leak"]["cert_invariant_to_reference_permutation"],
            ref_perm_invariance_X2=OUT_EXT["X2G"]["leak"]["cert_invariant_to_reference_permutation"],
            cal_is_qm9_only=bool(not (por[E1A.i.values[E1A["pop"].values == "mainCAL"]] != "CAL").any()),
            x1_formulas_not_in_qm9=bool(len(set(form[isX1]) & set(form[:N0])) == 0),
            q_GM_equals_frozen=bool(close(OUT_EXT["X1A"]["q_GM"], S1J["levels"][LV]["bond"]["P1"]["q_GM"])))
RES["leakage"] = LEAK
RES["leakage_all_pass"] = all(LEAK.values())

# ---------------- 5. per-edge tables, domain classes, chemistry subgroups ----------------
qgm = REC1A["qGM"]; Bf = REC1A["B"]


def edge_table(E, te, rec, label):
    I, K = E.i.values[te], E.k.values[te]
    T = E.loc[te, ["graph", "formula", "type", "tanimoto", "family", "eclass"]].copy()
    T["mol_i"] = d.xid.values[I] if "xid" in d else None
    T["mol_k"] = d.xid.values[K] if "xid" in d else None
    T["smiles_i"] = d.smiles.values[I]; T["smiles_k"] = d.smiles.values[K]
    T["heavy"] = d.heavy.values[I]
    T["b3_any"] = ((d.b3.values[I] > 0) | (d.b3.values[K] > 0)).astype(int)
    T["arom_any"] = ((d.arom.values[I] > 0) | (d.arom.values[K] > 0)).astype(int)
    T["s"] = rec["s"][te]; T["sigma"] = rec["sig"][te]; T["d_GM"] = rec["sig"][te] * rec["qGM"]
    T["dhat"] = rec["dhat"][te]; T["dref"] = rec["dref"][te]; T["twoB"] = 2 * rec["B"]
    T["covered"] = T.s <= T.d_GM
    T["cert_GM"] = T.dhat.abs() > T.d_GM
    T["cert_2B"] = T.dhat.abs() > T.twoB
    T["correct_sign"] = (np.sign(T.dhat) == np.sign(T.dref)) & (T.dref != 0)
    T["set"] = label
    return T.reset_index(drop=True)


d["xid"] = np.r_[np.array([f"QM9-{i}" for i in d0["index"].values], dtype=object), ext.xid.values]
T1 = edge_table(E1A, te1A, REC1A, "X1A")
T1["domain"] = np.where(T1.heavy <= 9, "IN", np.where(T1.heavy <= 11, "NEAR", "OUT"))
T2 = pd.concat([edge_table(E2G, te2G, REC2G, "X2G"), edge_table(E2A, te2A, REC2A, "X2ALL")], ignore_index=True)


def sub_metrics(T, mask):
    t = T[mask]
    if len(t) == 0:
        return dict(n_edges=0, n_graphs=0)
    m = metrics(t.s.values, t.d_GM.values, t.dhat.values, t.dref.values, t.graph.values, Bf)
    m["power_095_vs_090"] = power_binom(m["n_graphs"], 0.95, 0.90) if m["n_graphs"] else 0.0
    m["underpowered"] = m["power_095_vs_090"] < 0.8
    return m


RES["x1_domain"] = {c: sub_metrics(T1, T1.domain == c) for c in ("IN", "NEAR", "OUT")}
fam = T1.family.fillna("")
RES["x1_chemistry"] = {
    "aromatic (either molecule)": sub_metrics(T1, T1.arom_any == 1),
    "non-aromatic": sub_metrics(T1, T1.arom_any == 0),
    "hydrocarbons (CH)": sub_metrics(T1, T1.eclass == "CH"),
    "heteroatom (N/O/F)": sub_metrics(T1, T1.eclass != "CH"),
    "fluorinated": sub_metrics(T1, T1.eclass == "F"),
    "contains C#C or C#N": sub_metrics(T1, T1.b3_any == 1),
    "ring systems (anchor ring/aromatic)": sub_metrics(T1, ~fam.str.endswith("acyclic")),
    "acyclic": sub_metrics(T1, fam.str.endswith("acyclic")),
}
RES["x2_chemistry"] = {"X2 graph (frozen rule)": sub_metrics(T2, T2.set == "X2G"),
                       "X2 all pairs": sub_metrics(T2, T2.set == "X2ALL"),
                       "X2 all pairs, >=1 triple bond": sub_metrics(T2, (T2.set == "X2ALL") & (T2.b3_any == 1)),
                       "X2 all pairs, no triple bond": sub_metrics(T2, (T2.set == "X2ALL") & (T2.b3_any == 0))}

# ---------------- 6. higher-level reference audit ----------------
x2_q = [qm9_can.get(c, -1) for c in X2.can.values]
X2m = X2.assign(qm9_row=x2_q)
X2m = X2m[X2m.qm9_row >= 0]
X2m = X2m.drop_duplicates("can")
mref = d0.ref_AE.values
pairs = []
rows = X2m.to_dict("records")
for a in range(len(rows)):
    for b in range(a + 1, len(rows)):
        ra, rb = rows[a], rows[b]
        dG4 = -(mref[ra["qm9_row"]] - mref[rb["qm9_row"]])      # E_i - E_k at G4(MP2) (electronic)
        dW1 = ra["dE_W1F12_kcal"] - rb["dE_W1F12_kcal"]         # E_i - E_k at W1-F12 (electronic)
        pairs.append(dict(i=ra["xid"], k=rb["xid"], qm9_i=int(d0["index"].values[ra["qm9_row"]]), qm9_k=int(d0["index"].values[rb["qm9_row"]]),
                          dE_G4MP2=dG4, dE_W1F12=dW1, u=dG4 - dW1, order_flip=bool(np.sign(dG4) != np.sign(dW1))))
PR = pd.DataFrame(pairs)
absu = PR.u.abs().values if len(PR) else np.array([])
u95 = float(np.quantile(absu, 0.95)) if len(absu) else None
USTAR = max(u95 or 0.0, 2 * 0.83)
por_c8h8 = por[qm9_can[X2m.can.values[0]]] if len(X2m) else None
RES["reference_audit"] = dict(
    x2_matched_to_qm9=int(len(X2m)), x2_matched_ids=X2m.xid.tolist(), c8h8_qm9_portion=por_c8h8,
    n_pairs=int(len(PR)), abs_u=describe(absu) if len(absu) else None, u95=u95, u_max=float(absu.max()) if len(absu) else None,
    n_order_flips=int(PR.order_flip.sum()) if len(PR) else 0,
    published_G4MP2_vs_W1F12=dict(RMSD=0.83, MAD=0.67, largest=-2.19, n_isomers=45, source="Karton & Martin 2012, Table 5"),
    u_star=USTAR)
# certification survival against W1-F12 in X2 (GM certificates are G4(MP2)-calibrated; correctness judged vs W1-F12)
t2 = T2[T2.set == "X2ALL"]
RES["reference_audit"]["x2_GM_certificates_vs_W1F12"] = dict(n_cert=int(t2.cert_GM.sum()), n_reversed=int((t2.cert_GM & ~t2.correct_sign).sum()),
                                                             n_robust=int((t2.dhat.abs() > t2.d_GM + USTAR).sum()),
                                                             n_robust_reversed=int(((t2.dhat.abs() > t2.d_GM + USTAR) & ~t2.correct_sign).sum()))
# X1 vs experiment (descriptive): experimental analogue of dref is -(dHf_i - dHf_k)
ex = dict(zip(EXP.xid, EXP.dHf_exp)); exg = dict(zip(EXP.xid, EXP.dHf_G4MP2))
T1["dref_exp"] = [-(ex[a] - ex[b]) if a in ex and b in ex else np.nan for a, b in zip(T1.mol_i, T1.mol_k)]
T1["dref_G4MP2_298"] = [-(exg[a] - exg[b]) if a in exg and b in exg else np.nan for a, b in zip(T1.mol_i, T1.mol_k)]
hasx = T1.dref_exp.notna()
T1["exp_minus_G4MP2_diff"] = T1.dref_exp - T1.dref_G4MP2_298
T1["correct_sign_exp"] = np.where(hasx, (np.sign(T1.dhat) == np.sign(T1.dref_exp)) & (T1.dref_exp != 0), False)
RES["reference_audit"]["x1_experiment"] = dict(
    n_edges_with_exp=int(hasx.sum()),
    abs_exp_minus_G4MP2_differential=describe(T1.exp_minus_G4MP2_diff[hasx].abs().values) if hasx.any() else None,
    n_GM_cert_with_exp=int((T1.cert_GM & hasx).sum()),
    n_GM_cert_reversed_by_exp=int((T1.cert_GM & hasx & ~T1.correct_sign_exp).sum()),
    n_GM_cert_reversed_by_G4MP2=int((T1.cert_GM & ~T1.correct_sign).sum()),
    n_G4MP2_vs_exp_order_disagreements=int((hasx & (np.sign(T1.dref_G4MP2_298) != np.sign(T1.dref_exp))).sum()))
RES["reference_audit"]["x1_robust_certificates"] = dict(
    n_robust=int((T1.dhat.abs() > T1.d_GM + USTAR).sum()), n_robust_new=int(((T1.dhat.abs() > T1.d_GM + USTAR) & ~T1.cert_2B).sum()),
    graph_coverage_with_margin=float((T1.assign(ok=T1.s <= T1.d_GM - USTAR).groupby("graph").ok.all()).mean()),
    median_d_GM=float(T1.d_GM.median()), u_star=USTAR)

# ---------------- 7. decision quality ----------------


def decision(T, refcol, name):
    m = T[refcol].notna() if refcol in T else np.ones(len(T), bool)
    t = T[m]
    ok = (np.sign(t.dhat) == np.sign(t[refcol])) & (t[refcol] != 0)
    out = {}
    for meth, cc in (("GM", t.cert_GM), ("2B", t.cert_2B)):
        out[meth] = dict(correct=int((cc & ok).sum()), incorrect=int((cc & ~ok).sum()), unresolved=int((~cc).sum()))
    out["approx_order_agrees_all_edges"] = int(ok.sum()); out["n"] = int(len(t)); out["reference"] = name
    return out


RES["decision_quality"] = dict(X1A_vs_G4MP2=decision(T1, "dref", "G4(MP2)"), X1A_vs_experiment=decision(T1, "dref_exp", "experiment dHf(298K)"),
                               X2ALL_vs_W1F12=decision(T2[T2.set == "X2ALL"], "dref", "W1-F12"),
                               X2G_vs_W1F12=decision(T2[T2.set == "X2G"], "dref", "W1-F12"))

# ---------------- 8. computational utility ----------------


def utility(E, te, dd_by_method, dh):
    G = E.graph.values[te]; I = E.i.values[te]; K = E.k.values[te]
    out = {}
    allmol = pd.Series(np.r_[I, K]).groupby(np.r_[G, G]).nunique()
    for meth, dd in dd_by_method.items():
        unres = np.abs(dh) <= dd
        mol = pd.Series(np.r_[I[unres], K[unres]]).groupby(np.r_[G[unres], G[unres]]).nunique()
        out[meth] = dict(N_evals=int(mol.sum()), n_unresolved_edges=int(unres.sum()))
    out["N_all"] = int(allmol.sum())
    base = out["2B"]["N_evals"]
    for meth in dd_by_method:
        out[meth]["saving_vs_2B"] = (base - out[meth]["N_evals"]) / base if base else None
        out[meth]["saving_vs_all"] = (out["N_all"] - out[meth]["N_evals"]) / out["N_all"]
    return out


def method_bounds(o, rec, E, te, ca):
    """the bounds of every method on the test edges te, calibrated on the P1 calibration edges ca"""
    sig = rec["sig"][te]
    Mg = pd.Series(E.graph.values).map(pd.Series(E.graph.values).value_counts()).values[te]
    rc = np.sort(rec["r"][ca]); n = len(rc)
    ks = np.array([conf_rank(n, ALPHA / m) for m in Mg])
    qBF = np.where(ks <= n, rc[np.clip(ks - 1, 0, n - 1)], np.inf)
    return {"2B": np.full(te.sum(), 2 * o["B"]), "PE": sig * o["q_PE"], "CL": sig * o["q_CL"], "BF": sig * qBF, "GM": sig * o["q_GM"]}


UT = {}
UT["X1A"] = utility(E1A, te1A, method_bounds(OUT_EXT["X1A"], REC1A, E1A, te1A, E1A["pop"].values == "mainCAL"), REC1A["dhat"][te1A])
Eq = EDGES
for lv in PRIMARY:
    o = INTERNAL[lv]["P1"]; rec = RECS[lv]["P1"]
    UT["QM9TEST_" + lv] = utility(Eq, qm9_te, method_bounds(o, rec, Eq, qm9_te, qm9_ca), rec["dhat"][qm9_te])
refcost = json.load(open("results/s2_refcost.json")) if os.path.exists("results/s2_refcost.json") else None
x1sec = float(X1.t_xtb_s.sum() + X1.t_desc_s.sum())
calmol = set(Eq.i.values[qm9_ca]) | set(Eq.k.values[qm9_ca])
trainmol = int((por[:N0] == "TRAIN").sum())
overhead = dict(x1_xtb_plus_descriptors_s=x1sec, x1_fingerprints_s=T_FP, x1_graph_build_s=T_GRAPH, x1_features_all_sets_s=T_FEAT,
                x1_calibrate_and_certify_s=T_EVAL, x1_molecules=int(len(X1)))
overhead["x1_total_overhead_s"] = x1sec + T_FP * len(X1) / (len(X1) + len(X2)) + T_GRAPH + T_FEAT + T_EVAL
if refcost:
    lb = min(m["t_ccsdt_total_s"] for m in refcost["molecules"])
    lbx1 = [m["t_ccsdt_total_s"] for m in refcost["molecules"] if m["name"].startswith("X1")]
    overhead["reference_lower_bound_s_min"] = lb
    overhead["reference_lower_bound_s_X1"] = lbx1[0] if lbx1 else None
    overhead["overhead_in_reference_units"] = overhead["x1_total_overhead_s"] / (lbx1[0] if lbx1 else lb)
    g = UT["X1A"]
    saved = g["2B"]["N_evals"] - g["GM"]["N_evals"]
    overhead["net_saving_vs_2B"] = (saved - overhead["overhead_in_reference_units"]) / g["2B"]["N_evals"] if g["2B"]["N_evals"] else None
    overhead["net_saving_vs_all"] = (g["N_all"] - g["GM"]["N_evals"] - overhead["overhead_in_reference_units"]) / g["N_all"]
overhead["calibration_reference_evaluations"] = dict(qm9_cal_graph_molecules=len(calmol), qm9_train_molecules_for_correction=trainmol,
                                                     total=len(calmol) + trainmol)
sv = UT["X1A"]["2B"]["N_evals"] - UT["X1A"]["GM"]["N_evals"]
ngr = OUT_EXT["X1A"]["n_test_graphs"]
overhead["break_even_graphs_vs_2B"] = (len(calmol) + trainmol) / (sv / ngr) if sv > 0 else None
overhead["break_even_graphs_vs_all"] = (len(calmol) + trainmol) / ((UT["X1A"]["N_all"] - UT["X1A"]["GM"]["N_evals"]) / ngr)
RES["utility"] = UT
RES["cost"] = overhead

# ---------------- 9. distribution shift ----------------
cal_rows = np.where(por[:N0] == "CAL")[0]
FPc = [ns["FP"][i] for i in cal_rows]
nn = np.array([max(DataStructs.BulkTanimotoSimilarity(ns["FP"][N0 + j], FPc)) for j in range(len(X1))])
nn2 = np.array([max(DataStructs.BulkTanimotoSimilarity(ns["FP"][N0 + len(X1) + j], FPc)) for j in range(len(X2))])
tq = Eq[qm9_ca]
smd = {}
for c in ns["FEATURES"][1:]:
    x, y = tq[c].values.astype(float), FEX["X1A"][c].values.astype(float)
    sd = np.sqrt(0.5 * (x.var() + y.var()))
    smd[c] = float((y.mean() - x.mean()) / sd) if sd > 0 else 0.0
fams = sorted(set(d.family.dropna()))
fc = pd.Series(d0.family.values[cal_rows]).value_counts(normalize=True)
fx = pd.Series(X1.family.values).value_counts(normalize=True)
RES["shift"] = dict(heavy_cal=describe(d0.heavy.values[cal_rows].astype(float)), heavy_x1=describe(X1.heavy.values.astype(float)),
                    atoms_mean_cal={a: float(d0[a].values[cal_rows].mean()) for a in ns["ATOMS"]},
                    atoms_mean_x1={a: float(X1[a].mean()) for a in ns["ATOMS"]},
                    family_share_cal={k: float(v) for k, v in fc.items()}, family_share_x1={k: float(v) for k, v in fx.items()},
                    family_TV=float(0.5 * sum(abs(fc.get(f, 0) - fx.get(f, 0)) for f in fams)),
                    nn_tanimoto_x1_to_qm9cal=describe(nn), nn_tanimoto_x2_to_qm9cal=describe(nn2),
                    smd_edge_features_x1A_vs_cal=smd,
                    edges_per_graph_cal=describe(pd.Series(tq.graph).value_counts().values.astype(float)),
                    edges_per_graph_x1A=describe(pd.Series(FEX["X1A"].graph).value_counts().values.astype(float)),
                    sigma_hat_cal=describe(RECS[LV]["P1"]["sig"][qm9_ca]), sigma_hat_x1A=describe(REC1A["sig"][te1A]),
                    abs_dhat_cal=describe(np.abs(RECS[LV]["P1"]["dhat"][qm9_ca])), abs_dhat_x1A=describe(np.abs(REC1A["dhat"][te1A])),
                    s_cal_descriptive=describe(RECS[LV]["P1"]["s"][qm9_ca]), s_x1A_descriptive=describe(REC1A["s"][te1A]),
                    x1_formulas_in_qm9=int(len(set(form[isX1]) & set(form[:N0]))), x1_n_formulas=int(len(set(form[isX1]))),
                    graph_counts={k: int(v.graph.nunique()) for k, v in FEX.items()}, edge_counts={k: int(len(v)) for k, v in FEX.items()})

# ---------------- 10. power ----------------
RES["power"] = {k: dict(n_graphs=int(OUT_EXT[k]["n_test_graphs"]), power_095_vs_090=power_binom(OUT_EXT[k]["n_test_graphs"], .95, .90),
                        power_095_vs_093=power_binom(OUT_EXT[k]["n_test_graphs"], .95, .93),
                        power_095_vs_085=power_binom(OUT_EXT[k]["n_test_graphs"], .95, .85)) for k in ("X1A", "X1P", "X14_matched")}
RES["power"]["X1A_n_edges"] = int(te1A.sum())

# ---------------- 11. pre-registered criteria and decision (S2_PROTOCOL §6-7) ----------------
g = OUT_EXT["X1A"]["GM"]
cpu = g["graph_coverage"]["cp"][1] if g["graph_coverage"]["cp"] else 0
new = g["n_new"]; wn = g["n_wrong_new"]
ra = RES["reference_audit"]
x2e = RES["x2_chemistry"]["X2 all pairs"]["edge_coverage"]
C = {
    "X-A": bool(g["graph_coverage"]["est"] >= 0.85 and cpu >= 0.95),
    "X-E": bool(g["edge_coverage"]["est"] >= 0.90),
    "X-C": bool(g["graphs_any_wrong_cert"]["est"] <= 0.10),
    "X-D": bool(g["R"]["median"] <= 0.6),
    "X-G": bool(g["frac_new"] >= 0.05 and ((wn == 0) if new < 20 else (wn / new <= 0.05))),
    "X-S": bool(OUT_EXT["X14_matched"]["GM"]["graph_coverage"]["est"] >= 0.85),
    "X-H": bool((ra["x2_GM_certificates_vs_W1F12"]["n_reversed"] + ra["x1_experiment"]["n_GM_cert_reversed_by_exp"])
                <= 0.05 * max(1, ra["x2_GM_certificates_vs_W1F12"]["n_cert"] + ra["x1_experiment"]["n_GM_cert_with_exp"])
                and ra["x2_GM_certificates_vs_W1F12"]["n_robust_reversed"] == 0),
    "X-U": bool(ra["x1_robust_certificates"]["median_d_GM"] > USTAR),
    "X-B": bool(RES["leakage_all_pass"]),
    "X-P": bool(RES["power"]["X1A"]["power_095_vs_090"] >= 0.8),
    "X-2": bool(x2e is not None and x2e >= 0.90),
}
K1 = not (C["X-A"] and C["X-E"])
if K1 and not C["X-C"]:
    status = "A"
elif K1 or not C["X-P"] or not C["X-H"] or not C["X-U"]:
    status = "B"
elif all(C[k] for k in ("X-A", "X-E", "X-C", "X-D", "X-G", "X-S", "X-H", "X-U", "X-P")):
    status = "C"
else:
    status = "B"
RES["criteria"] = C
RES["K1_external_coverage_fails"] = K1
RES["status"] = status
RES["central_answer"] = {"C": "YES", "B": "PARTIALLY", "A": "NO"}[status]
RES["env"] = dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, rdkit=rdBase.rdkitVersion,
                  scipy=__import__("scipy").__version__, tblite=__import__("importlib.metadata").metadata.version("tblite"),
                  pyscf=__import__("importlib.metadata").metadata.version("pyscf"))
RES["data_sha256"] = {f: hashlib.sha256(open(p, "rb").read()).hexdigest() for f, p in
                      (("qm9_molecules.csv", "../E0/data/qm9_molecules.csv"), ("x1_molecules.csv", "data/x1_molecules.csv"),
                       ("x2_molecules.csv", "data/x2_molecules.csv"), ("x1_experiment.csv", "data/x1_experiment.csv"))}
RES["wall_clock_total_s_not_hashed"] = None


def J(x):
    if isinstance(x, dict):
        return {str(k): J(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [J(v) for v in x]
    if isinstance(x, (np.floating, float)):
        x = float(x)
        return None if not np.isfinite(x) else float(f"{x:.10g}")
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return x


# timing values vary between runs; they are written to a separate file so the result JSON is reproducible
TIMING = dict(cost=RES.pop("cost"), total_wall_clock_s=time.perf_counter() - T_START)
RES["cost_counts"] = dict(calibration_reference_evaluations=TIMING["cost"]["calibration_reference_evaluations"],
                          break_even_graphs_vs_2B=TIMING["cost"]["break_even_graphs_vs_2B"],
                          break_even_graphs_vs_all=TIMING["cost"]["break_even_graphs_vs_all"])
RES.pop("wall_clock_total_s_not_hashed")
txt = json.dumps(J(RES), indent=1, sort_keys=True)
open("results/s2_final.json", "w").write(txt)
json.dump(J(TIMING), open("results/s2_timing.json", "w"), indent=1, sort_keys=True)
T1.to_csv("results/s2_x1_edges.csv", index=False, float_format="%.5f")
T2.to_csv("results/s2_x2_edges.csv", index=False, float_format="%.5f")
PR.to_csv("results/s2_x2_reference_pairs.csv", index=False, float_format="%.5f")
with open("results/run_log.txt", "a") as fh:
    fh.write(f"{datetime.datetime.utcnow().isoformat()}Z s2_main.py sha256(json)={hashlib.sha256(txt.encode()).hexdigest()}\n")
print("status", status, RES["central_answer"], C, "sha", hashlib.sha256(txt.encode()).hexdigest())
