"""FINAL stage: last external validation of the frozen Certification Graph on X3 = PAF64 (FINAL_PROTOCOL.md).

usage (from analysis/FINAL):  python3 scripts/final_main.py        # logged run (results + reproducibility rerun)
Inputs : ../E0/data/qm9_molecules.csv, ../S2/data/{x1_molecules,x2_molecules}.csv, ../S2/results/s2_final.json,
         ../S2/results/s2_refcost.json, ../S1/results/s1_qm9_final.json (gate), data/x3_molecules.csv (final_prep.py)
Outputs: results/final.json (hashed, reproducible), results/final_timing.json (wall-clock; not hashed),
         results/final_x3_edges.csv, results/final_x3_graphs.csv, results/final_failures.csv,
         results/final_method_metrics.csv, results/final_utility_sensitivity.csv, results/run_log.txt

The Stage-1 code is executed verbatim (everything in S1/scripts/s1_qm9.py before its RESULT section), and the
external-graph builder is the S2 copy of the frozen S1 build(), so correction, scale model, graph rule, calibration and
evaluation are literally the frozen ones. Nothing is fitted or tuned on X3.
"""
import os, sys, json, time, hashlib, datetime, platform
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
S1FILE = os.path.join(ROOT, "S1", "scripts", "s1_qm9.py")
T_START = time.perf_counter()

# ---------------- 1. execute the frozen Stage-1 code (it reads ../E0/data relative to cwd) ----------------
CWD = os.getcwd()
os.chdir(os.path.join(ROOT, "S1"))
src = open(S1FILE).read()
cut = src.index("RESULT = dict(")
sys.argv = ["s1_qm9.py", "--final"]
ns = {"__name__": "s1_frozen", "__file__": S1FILE}
exec(compile(src[:cut], S1FILE, "exec"), ns)
os.chdir(CWD)
from e1_common import conf_quantile, conf_rank, clopper_pearson, power_binom, describe  # noqa: E402
from rdkit import Chem, DataStructs, rdBase  # noqa: E402
from scipy.stats import binom  # noqa: E402

SEED, ALPHA, PRIMARY = ns["SEED"], ns["ALPHA"], ns["PRIMARY"]
LV = "GFN2-xTB"
EH = 627.5095
S1J = json.load(open(os.path.join(ROOT, "S1", "results", "s1_qm9_final.json")))
S2J = json.load(open(os.path.join(ROOT, "S2", "results", "s2_final.json")))
RES = dict(protocol="FINAL_PROTOCOL.md", alpha=ALPHA, seed=SEED, level_external=LV)


def close(a, b, tol=1e-8):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------- 2. consistency gate with the frozen Stage 1 (as S2) ----------------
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
qm9_ca = ns["masks"](EDGES, "mainCAL", "P1")

# ---------------- 3. append X1 (pooled secondary only) and X3 to the frozen namespace ----------------
X1 = pd.read_csv(os.path.join(ROOT, "S2", "data", "x1_molecules.csv"))
X2 = pd.read_csv(os.path.join(ROOT, "S2", "data", "x2_molecules.csv"))
X3all = pd.read_csv("data/x3_molecules.csv")
X3 = X3all[~X3all.excluded_overlap].reset_index(drop=True)
RES["x3_excluded_overlap"] = X3all.loc[X3all.excluded_overlap, "xid"].tolist()
d0 = ns["d"]
N0 = len(d0)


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
x3_ref = -X3.dE_G4MP2_kcal.values           # relative within formula (FINAL_PROTOCOL §1)
x3_app = -X3.E_xtb_Eh.values * EH
ext = pd.concat([ext_rows(X1, "X1", x1_ref, x1_app - x1_ref), ext_rows(X3, "X3", x3_ref, x3_app - x3_ref)], ignore_index=True)
d = pd.concat([d0, ext.reindex(columns=list(d0.columns))], ignore_index=True)
d["xid"] = np.r_[np.array([f"QM9-{i}" for i in d0["index"].values], dtype=object), ext.xid.values]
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
isX1 = por == "X1"; isX3 = por == "X3"
x3row = {N0 + len(X1) + j: j for j in range(len(X3))}


def build_ext(popname, groups, types=("P1",), miniso=5, min_edges=2, ehat=None):
    """verbatim copy of the S2 build_ext (= frozen S1 build() with the two size thresholds as parameters)"""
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


_chk = build_ext("mainCAL", ns["groups_of"](por == "CAL"), types=("P1",))
_ref = EDGES[(EDGES["pop"] == "mainCAL") & (EDGES.type == "P1")][["i", "k", "graph"]].reset_index(drop=True)
RES["build_ext_reproduces_S1_P1"] = bool(_chk[["i", "k", "graph"]].equals(_ref))
assert RES["build_ext_reproduces_S1_P1"]

gX1 = ns["groups_of"](isX1)
gX3 = ns["groups_of"](isX3)
EX = {}
EX["X1A"] = build_ext("X1", gX1, ("P1",), miniso=2, min_edges=1).assign(pop="X1A")
t0 = time.perf_counter()
EX["X3A"] = build_ext("X3", gX3, ("P1",), miniso=2, min_edges=1).assign(pop="X3A")
T_GRAPH = time.perf_counter() - t0
EX["X3P"] = build_ext("X3", gX3, ("P1",), miniso=5, min_edges=2).assign(pop="X3P")
allp = []
for f in sorted(gX3):
    S = gX3[f]
    allp += [(a, b, "ALL", f) for ii, a in enumerate(S) for b in S[ii + 1:] if ns["can"][a] != ns["can"][b]]
EX["X3ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(pop="X3ALL")
for k in EX:
    EX[k]["graph"] = k + "|" + EX[k].type + "|" + EX[k].formula
t0 = time.perf_counter()
FEX = {k: ns["features"](v) for k, v in EX.items()}
T_FEAT = time.perf_counter() - t0
b_all = d["b_" + LV].values.astype(float)
bc, coef = ns["correct"](b_all, ns["BOND"], por == "TRAIN")
assert np.allclose(bc[:N0], BC[LV], equal_nan=True)


def run_ext(key, cal_type="P1", qfix=None, E_cal=None):
    """calibrate on QM9 (frozen S1 masks) and evaluate on external edge set EX[key] (verbatim S2 logic)"""
    base = EDGES if E_cal is None else E_cal
    q = base[(base["pop"].isin(["mainTRAIN", "mainCAL"])) & (base.type == cal_type)]
    E = pd.concat([q, FEX[key]], ignore_index=True)
    tr = (E["pop"].values == "mainTRAIN"); ca = (E["pop"].values == "mainCAL"); te = (E["pop"].values == FEX[key]["pop"].iloc[0])
    t0 = time.perf_counter()
    o, rec = ns["evaluate"](E, bc, tr, ca, te, por == "CAL", full=True, qfix=qfix)
    o["_seconds"] = time.perf_counter() - t0
    return o, rec, E, te


OUT, RECX, EE, TE = {}, {}, {}, {}
for key in ("X3A", "X3P", "X3ALL", "X1A"):
    OUT[key], RECX[key], EE[key], TE[key] = run_ext(key)
T_EVAL = OUT["X3A"]["_seconds"]
s1gm = S1J["levels"][LV]["bond"]["P1"]
assert close(OUT["X3A"]["q_GM"], s1gm["q_GM"]) and close(OUT["X3A"]["B"], s1gm["B"])
# adaptive P4 (deployable corrected approximate energies); calibration = protocol-matched S1 P4 graphs
Eh = ns["ref"] + bc
P4 = [build_ext("main" + p, ns["groups_of"](por == p), ("P4",), 5, 2, ehat=Eh) for p in ("TRAIN", "CAL")]
E4q = ns["features"](pd.concat(P4, ignore_index=True))
EX["X34"] = build_ext("X3", gX3, ("P4",), miniso=2, min_edges=1, ehat=Eh).assign(pop="X34")
EX["X34"]["graph"] = "X34|" + EX["X34"].type + "|" + EX["X34"].formula
FEX["X34"] = ns["features"](EX["X34"])
OUT["X34_matched"], RECX["X34_matched"], EE["X34_matched"], TE["X34_matched"] = run_ext("X34", cal_type="P4", E_cal=E4q)
assert close(OUT["X34_matched"]["q_GM"], S1J["levels"][LV]["adaptive"]["protocol_matched"]["q_GM"])
OUT["X34_P1calibrated"], _, _, _ = run_ext("X34", cal_type="P4", E_cal=E4q, qfix=(RECS[LV]["P1"]["theta"], RECS[LV]["P1"]["qGM"]))
RES["external_methods"] = {k: {kk: vv for kk, vv in v.items() if not kk.startswith("_")} for k, v in OUT.items()}
print("external evaluated", flush=True)

# ---------------- 4. deployment-information / leakage assertions (FINAL_PROTOCOL §10) ----------------
fX = d[ns["BOND"]].values.astype(float) @ np.array([coef[c] for c in ns["BOND"]])
Eh_direct = np.r_[np.full(N0, np.nan), np.r_[x1_app, x3_app]] - fX
E3, te3, R3 = EE["X3A"], TE["X3A"], RECX["X3A"]
I3, K3 = E3.i.values[te3], E3.k.values[te3]
p4_direct = build_ext("X3", gX3, ("P4",), miniso=2, min_edges=1, ehat=np.nan_to_num(Eh_direct, nan=0.0))
std = lambda S: set(np.unique(np.r_[S.i.values, S.k.values]))
LEAK = dict(dhat_uses_approx_only=bool(np.allclose(R3["dhat"][te3], Eh_direct[I3] - Eh_direct[K3], atol=1e-6)),
            ref_perm_invariance_X3A=OUT["X3A"]["leak"]["cert_invariant_to_reference_permutation"],
            ref_perm_invariance_X34=OUT["X34_matched"]["leak"]["cert_invariant_to_reference_permutation"],
            cal_is_qm9_only=bool(not (por[E3.i.values[E3["pop"].values == "mainCAL"]] != "CAL").any()),
            cal_test_graphs_disjoint=OUT["X3A"]["leak"]["cal_test_graphs_disjoint"],
            x3_formulas_not_in_qm9=bool(len(set(form[isX3]) & set(form[:N0])) == 0),
            x3_molecules_not_in_qm9_x1_x2=bool(not X3[["in_QM9", "in_X1", "in_X2"]].values.any()),
            x3_no_duplicate_molecules=bool(not X3.dup_within_X3.any()),
            q_GM_equals_frozen=bool(close(OUT["X3A"]["q_GM"], s1gm["q_GM"])),
            B_equals_frozen=bool(close(OUT["X3A"]["B"], s1gm["B"])),
            p4_selection_uses_approx_only=bool(p4_direct[["i", "k"]].equals(EX["X34"][["i", "k"]].reset_index(drop=True))),
            edges_within_formula=bool((form[E3.i.values[te3]] == form[E3.k.values[te3]]).all()))
RES["leakage"] = LEAK
RES["leakage_all_pass"] = all(LEAK.values())
assert RES["leakage_all_pass"], LEAK

# ---------------- 5. per-edge table, strata, metrics ----------------
SCOLS = ["s_strained", "s_polycyclic", "s_unusual_pi", "s_conjugated", "s_aromatic"]


def method_bounds(o, rec, E, te, ca):
    """bounds of every method on the test edges te (verbatim S2)"""
    sig = rec["sig"][te]
    Mg = pd.Series(E.graph.values).map(pd.Series(E.graph.values).value_counts()).values[te]
    rc = np.sort(rec["r"][ca]); n = len(rc)
    ks = np.array([conf_rank(n, ALPHA / m) for m in Mg])
    qBF = np.where(ks <= n, rc[np.clip(ks - 1, 0, n - 1)], np.inf)
    return {"2B": np.full(te.sum(), 2 * o["B"]), "PE": sig * o["q_PE"], "CL": sig * o["q_CL"], "BF": sig * qBF, "GM": sig * o["q_GM"]}


def edge_table(key):
    E, te, rec, o = EE[key], TE[key], RECX[key], OUT[key]
    I, K = E.i.values[te], E.k.values[te]
    T = E.loc[te, ["graph", "formula", "type", "tanimoto", "family", "eclass"]].copy().reset_index(drop=True)
    T["mol_i"] = d.xid.values[I]; T["mol_k"] = d.xid.values[K]
    T["smiles_i"] = d.smiles.values[I]; T["smiles_k"] = d.smiles.values[K]
    T["heavy"] = d.heavy.values[I]
    T["s"] = rec["s"][te]; T["sigma"] = rec["sig"][te]; T["dhat"] = rec["dhat"][te]; T["dref"] = rec["dref"][te]
    T["twoB"] = 2 * rec["B"]
    MB = method_bounds(o, rec, E, te, E["pop"].values == "mainCAL")
    for m, dd in MB.items():
        T["d_" + m] = dd
        T["cert_" + m] = np.abs(T.dhat.values) > dd
        T["covered_" + m] = T.s.values <= dd
    T["correct_sign"] = (np.sign(T.dhat) == np.sign(T.dref)) & (T.dref != 0)
    for m in MB:
        T["wrong_" + m] = T["cert_" + m] & ~T.correct_sign
    if key.startswith("X3"):
        for c in SCOLS:
            v = X3[c].values
            T[c] = [int(v[x3row[i]] or v[x3row[k]]) for i, k in zip(I, K)]
        T["half"] = [X3.half.values[x3row[i]] for i in I]
    T["set"] = key
    return T, MB


T3, MB3 = edge_table("X3A")
TALL, MBALL = edge_table("X3ALL")
T1, _ = edge_table("X1A")
T3P, _ = edge_table("X3P")
BOOT = np.random.default_rng(SEED + 900)
NB = 2000
ug3, ginv3 = np.unique(T3.graph.values, return_inverse=True)
BW = BOOT.multinomial(len(ug3), np.ones(len(ug3)) / len(ug3), size=NB)


def full_metrics(T, m, W=None, ginv=None):
    """pre-registered metrics of FINAL_PROTOCOL §4 for method m on edge table T"""
    dd, s, dh, dr = T["d_" + m].values, T.s.values, T.dhat.values, T.dref.values
    B2 = T.twoB.values[0]
    G = T.graph.values
    ug, inv = np.unique(G, return_inverse=True); ng = len(ug)
    cov = s <= dd; cert = np.abs(dh) > dd
    wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
    new = cert & (np.abs(dh) <= B2)
    gcov = np.bincount(inv, weights=(~cov).astype(float), minlength=ng) == 0
    gwrong = np.bincount(inv, weights=wrong.astype(float), minlength=ng) > 0
    R = dd / B2
    out = dict(n_graphs=int(ng), n_edges=int(len(s)), graphs_covered=int(gcov.sum()), graph_coverage=float(gcov.mean()),
               graph_coverage_cp=clopper_pearson(int(gcov.sum()), ng), edges_covered=int(cov.sum()), edge_coverage=float(cov.mean()),
               n_cert=int(cert.sum()), n_new_vs_2B=int(new.sum()), frac_new=float(new.mean()), n_wrong=int(wrong.sum()),
               n_wrong_new=int((wrong & new).sum()),
               fcr=float(wrong.sum() / cert.sum()) if cert.sum() else None,
               fcr_cp=clopper_pearson(int(wrong.sum()), int(cert.sum())) if cert.sum() else None,
               graphs_any_wrong=int(gwrong.sum()), graph_false_cert=float(gwrong.mean()),
               graph_false_cert_cp=clopper_pearson(int(gwrong.sum()), ng),
               median_R=float(np.median(R)) if np.isfinite(R).all() else float(np.median(R[np.isfinite(R)])),
               mean_R=float(np.mean(R)) if np.isfinite(R).all() else None, frac_R_inf=float(np.mean(~np.isfinite(R))),
               median_d=float(np.median(dd[np.isfinite(dd)])) if np.isfinite(dd).any() else None,
               n_unresolved=int((~cert).sum()))
    if W is not None:
        a_cov = np.bincount(ginv, weights=cov.astype(float), minlength=W.shape[1])
        a_n = np.bincount(ginv, minlength=W.shape[1]).astype(float)
        bc_ = (W @ a_cov) / (W @ a_n)
        meds = []
        for w in W:
            rr = np.repeat(R, w[ginv])
            meds.append(np.median(rr) if len(rr) else np.nan)
        meds = np.array(meds)
        out["edge_coverage_boot95"] = [float(np.quantile(bc_, .025)), float(np.quantile(bc_, .975))]
        out["median_R_boot95"] = [float(np.nanquantile(meds, .025)), float(np.nanquantile(meds, .975))] if np.isfinite(meds).all() else None
    return out


METH = ["2B", "PE", "CL", "BF", "GM"]
RES["x3A_metrics"] = {m: full_metrics(T3, m, BW, ginv3) for m in METH}
RES["x3P_metrics"] = {m: full_metrics(T3P, m) for m in METH}
RES["x3ALL_metrics_descriptive"] = {m: full_metrics(TALL, m) for m in METH}
TP = pd.concat([T1, T3.drop(columns=SCOLS + ["half"])], ignore_index=True)
RES["pooled_X1A_X3A_metrics_descriptive"] = {m: full_metrics(TP, m) for m in METH}
T4 = edge_table("X34_matched")[0]
RES["x34_matched_metrics"] = {m: full_metrics(T4, m) for m in ("GM", "BF", "2B")}
g34 = OUT["X34_P1calibrated"]["GM"]
RES["x34_P1calibrated_GM"] = dict(graph_coverage=g34["graph_coverage"]["est"], n_cert=g34["n_cert"], n_wrong=g34["n_wrong"])

# strata (either molecule in stratum); halves
STR = {"strained": T3.s_strained == 1, "polycyclic": T3.s_polycyclic == 1, "unusual pi": T3.s_unusual_pi == 1,
       "conjugated": T3.s_conjugated == 1, "hydrocarbon (PAH)": T3.half == "PAH", "aromatic": T3.s_aromatic == 1,
       "perfluorinated (PAF)": T3.half == "PAF", "not strained": T3.s_strained == 0, "no unusual pi": T3.s_unusual_pi == 0}
RES["x3A_strata"] = {}
for nm, mk in STR.items():
    t = T3[mk.values]
    if len(t):
        mm = {m: full_metrics(t, m) for m in ("GM", "BF", "2B")}
        mm["power_095_vs_090"] = power_binom(mm["GM"]["n_graphs"], .95, .90)
        mm["mean_abs_s"] = float(t.s.abs().mean()); mm["median_s"] = float(t.s.median()); mm["max_s"] = float(t.s.max())
    else:
        mm = dict(n_edges=0)
    RES["x3A_strata"][nm] = mm
RES["x3A_by_formula"] = {f: dict(n_edges=int((T3.formula == f).sum()),
                                 covered_all=bool(T3[T3.formula == f].covered_GM.all()),
                                 n_cert_GM=int(T3[T3.formula == f].cert_GM.sum()), n_wrong_GM=int(T3[T3.formula == f].wrong_GM.sum()),
                                 max_s=float(T3[T3.formula == f].s.max()), median_d_GM=float(T3[T3.formula == f].d_GM.median()))
                         for f in sorted(set(T3.formula))}

# failure clusters (every uncovered edge or wrong certificate, any method)
fail = pd.concat([T3.assign(method=m)[(~T3["covered_" + m]) | T3["wrong_" + m]] for m in METH], ignore_index=True)
fail["bound_failed"] = fail.s > fail.apply(lambda r: r["d_" + r["method"]], axis=1)
fail["approx_wrong_order"] = ~fail.correct_sign
fail["reference_responsible"] = "NOT ASSESSABLE (no higher-level reference for X3)"
RES["x3A_failures"] = dict(n_rows=int(len(fail)), by_method={m: dict(n_uncovered=int((~T3["covered_" + m]).sum()),
                                                                    n_wrong=int(T3["wrong_" + m].sum())) for m in METH},
                           approx_wrong_order_edges=int((~T3.correct_sign).sum()), n_edges=int(len(T3)))

# ---------------- 6. max-score (GM) vs Bonferroni (BF), pre-registered rule §11 ----------------
g, b = RES["x3A_metrics"]["GM"], RES["x3A_metrics"]["BF"]
RES["gm_vs_bf"] = dict(
    n_cert_GM=g["n_cert"], n_cert_BF=b["n_cert"], n_wrong_GM=g["n_wrong"], n_wrong_BF=b["n_wrong"],
    median_d_GM=g["median_d"], median_d_BF=b["median_d"], graph_cov_GM=g["graph_coverage"], graph_cov_BF=b["graph_coverage"],
    cert_GM_only=int((T3.cert_GM & ~T3.cert_BF).sum()), cert_BF_only=int((T3.cert_BF & ~T3.cert_GM).sum()),
    edges_d_GM_lt_d_BF=int((T3.d_GM < T3.d_BF).sum()), edges_d_GM_gt_d_BF=int((T3.d_GM > T3.d_BF).sum()),
    edges_per_graph=describe(pd.Series(T3.graph).value_counts().values.astype(float)))
RES["gm_vs_bf"]["meaningful_GM_advantage"] = bool(g["n_cert"] > b["n_cert"] and g["n_wrong"] <= b["n_wrong"] and
                                                  g["median_d"] < b["median_d"] and g["graph_coverage"] >= b["graph_coverage"])
RES["gm_vs_bf"]["s2_frozen"] = dict(X1A=dict(n_cert_GM=S2J["external_methods"]["X1A"]["GM"]["n_cert"],
                                             n_cert_BF=S2J["external_methods"]["X1A"]["BF"]["n_cert"],
                                             n_wrong_GM=S2J["external_methods"]["X1A"]["GM"]["n_wrong"],
                                             n_wrong_BF=S2J["external_methods"]["X1A"]["BF"]["n_wrong"]),
                                    QM9TEST={lv: dict(n_cert_GM=S2J["ablations_qm9_test"][lv]["F_K_bond_correction_complete"]["n_cert"],
                                                      n_cert_BF=S2J["ablations_qm9_test"][lv]["BF_bonferroni"]["n_cert"],
                                                      median_R_GM=S2J["ablations_qm9_test"][lv]["F_K_bond_correction_complete"]["median_R"],
                                                      median_R_BF=S2J["ablations_qm9_test"][lv]["BF_bonferroni"]["median_R"])
                                             for lv in PRIMARY})


# ---------------- 7. computational utility (counts hashed; wall-clock parts in the timing file) ----------------
def utility(T, MB):
    G = T.graph.values; I = T.mol_i.values; K = T.mol_k.values
    out = {}
    out["N_all"] = int(pd.Series(np.r_[I, K]).groupby(np.r_[G, G]).nunique().sum())
    for m in MB:
        unres = ~T["cert_" + m].values
        out[m] = dict(N_evals=int(pd.Series(np.r_[I[unres], K[unres]]).groupby(np.r_[G[unres], G[unres]]).nunique().sum()),
                      n_unresolved_edges=int(unres.sum()))
    base = out["2B"]["N_evals"]
    for m in MB:
        out[m]["avoided_vs_2B"] = base - out[m]["N_evals"]
        out[m]["gross_saving_vs_2B"] = (base - out[m]["N_evals"]) / base if base else None
        out[m]["avoided_vs_all"] = out["N_all"] - out[m]["N_evals"]
        out[m]["gross_saving_vs_all"] = (out["N_all"] - out[m]["N_evals"]) / out["N_all"]
    return out


UT = dict(X3A=utility(T3, MB3), X3ALL_descriptive=utility(TALL, MBALL), X1A=utility(T1, MB3))
RES["utility"] = UT
calmol = set(EDGES.i.values[qm9_ca]) | set(EDGES.k.values[qm9_ca])
trainmol = int((por[:N0] == "TRAIN").sum())
CALCOST = len(calmol) + trainmol
RES["calibration_cost_reference_evaluations"] = dict(qm9_cal_graph_molecules=len(calmol), qm9_train_molecules=trainmol, total=CALCOST)
refcost = json.load(open(os.path.join(ROOT, "S2", "results", "s2_refcost.json")))
REFLB = [m["t_ccsdt_total_s"] for m in refcost["molecules"] if m["name"].startswith("X1")][0]
RES["reference_cost_lower_bound_s"] = REFLB

# ---------------- 8. distribution shift ----------------
cal_rows = np.where(por[:N0] == "CAL")[0]
FPc = [ns["FP"][i] for i in cal_rows]
nn3 = np.array([max(DataStructs.BulkTanimotoSimilarity(ns["FP"][N0 + len(X1) + j], FPc)) for j in range(len(X3))])
tq = EDGES[qm9_ca]
smd = {}
for c in ns["FEATURES"][1:]:
    x, y = tq[c].values.astype(float), FEX["X3A"][c].values.astype(float)
    sd = np.sqrt(0.5 * (x.var() + y.var()))
    smd[c] = float((y.mean() - x.mean()) / sd) if sd > 0 else 0.0
fams = sorted(set(d.family.dropna()))
fc = pd.Series(d0.family.values[cal_rows]).value_counts(normalize=True)
fx = pd.Series(X3.family.values).value_counts(normalize=True)
TV = float(0.5 * sum(abs(fc.get(f, 0) - fx.get(f, 0)) for f in fams))
hc, hx = d0.heavy.values[cal_rows].astype(float), X3.heavy.values.astype(float)
hq = d0.heavy.values.astype(float)
frac = lambda D: {a: float((D[a].sum()) / D[["nC", "nH", "nN", "nO", "nF"]].values.sum()) for a in ns["ATOMS"]}
s_cal = RECS[LV]["P1"]["s"][qm9_ca]
disjoint = hx.min() > hq.max()
inside = hx.min() >= hq.min() and hx.max() <= hq.max()
shift_class = "A" if (inside and np.median(nn3) >= 0.7) else ("C" if (disjoint and (np.median(nn3) < 0.5 or TV > 0.5)) else "B")
RES["shift"] = dict(heavy_cal=describe(hc), heavy_x3=describe(hx), heavy_range_qm9=[float(hq.min()), float(hq.max())],
                    heavy_range_x3=[float(hx.min()), float(hx.max())], heavy_ranges_disjoint=bool(disjoint),
                    atoms_mean_cal={a: float(d0[a].values[cal_rows].mean()) for a in ns["ATOMS"]},
                    atoms_mean_x3={a: float(X3[a].mean()) for a in ns["ATOMS"]},
                    element_fraction_cal=frac(d0.iloc[cal_rows]), element_fraction_x3=frac(X3),
                    family_share_cal={k: float(v) for k, v in fc.items()}, family_share_x3={k: float(v) for k, v in fx.items()},
                    family_TV=TV, nn_tanimoto_x3_to_qm9cal=describe(nn3), smd_edge_features_x3A_vs_cal=smd,
                    edges_per_graph_cal=describe(pd.Series(tq.graph).value_counts().values.astype(float)),
                    edges_per_graph_x3A=describe(pd.Series(T3.graph).value_counts().values.astype(float)),
                    sigma_hat_cal=describe(RECS[LV]["P1"]["sig"][qm9_ca]), sigma_hat_x3A=describe(T3.sigma.values),
                    abs_dhat_cal=describe(np.abs(RECS[LV]["P1"]["dhat"][qm9_ca])), abs_dhat_x3A=describe(np.abs(T3.dhat.values)),
                    s_cal=describe(s_cal), s_x3A=describe(T3.s.values),
                    s_x3A_PAH=describe(T3.s[T3.half == "PAH"].values), s_x3A_PAF=describe(T3.s[T3.half == "PAF"].values),
                    rings_mean_cal=float(d0.rings.values[cal_rows].mean()), rings_mean_x3=float(X3.rings.mean()),
                    arom_mean_cal=float(d0.arom.values[cal_rows].mean()), arom_mean_x3=float(X3.arom.mean()),
                    classification=shift_class)

# ---------------- 9. power (FINAL_PROTOCOL §5) ----------------
n3 = RES["x3A_metrics"]["GM"]["n_graphs"]; x3c = RES["x3A_metrics"]["GM"]["graphs_covered"]
c = int(binom.ppf(ALPHA, n3, 0.95))
while c >= 0 and binom.cdf(c, n3, 0.95) > ALPHA:
    c -= 1
grid = np.round(np.arange(0.949, 0.0, -0.001), 3)
mdc = next((float(p) for p in grid if c >= 0 and binom.cdf(c, n3, p) >= 0.8), None)
RES["power"] = dict(test="exact one-sided binomial, H0: graph coverage >= 0.95, alpha=0.05", n_graphs=n3, observed_covered=x3c,
                    critical_count_reject_if_le=c, p_value=float(binom.cdf(x3c, n3, 0.95)),
                    reject_H0=bool(x3c <= c), power_at_090=power_binom(n3, .95, .90), power_at_093=power_binom(n3, .95, .93),
                    power_at_085=power_binom(n3, .95, .85), min_detectable_coverage_power08=mdc,
                    min_detectable_deviation=(0.95 - mdc) if mdc is not None else None,
                    graph_coverage_cp=RES["x3A_metrics"]["GM"]["graph_coverage_cp"],
                    n_graphs_required_for_power08_at_090=next(n for n in range(10, 2000) if power_binom(n, .95, .90) >= 0.8),
                    power_X3P=power_binom(RES["x3P_metrics"]["GM"]["n_graphs"], .95, .90) if RES["x3P_metrics"]["GM"]["n_graphs"] else 0.0,
                    power_pooled=power_binom(RES["pooled_X1A_X3A_metrics_descriptive"]["GM"]["n_graphs"], .95, .90))

# ---------------- 10. reference validity (quoted from frozen S2; robust count descriptive) ----------------
ra = S2J["reference_audit"]
USTAR = ra["u_star"]
RES["reference"] = dict(x3_higher_level_reference="NOT AVAILABLE — no G4(MP2) vs higher-level comparison possible on X3",
                        s2_frozen_G4MP2_vs_W1F12=dict(n_pairs=ra["n_pairs"], abs_u=ra["abs_u"], u95=ra["u95"], u_max=ra["u_max"],
                                                     n_order_flips=ra["n_order_flips"], published=ra["published_G4MP2_vs_W1F12"]),
                        u_star=USTAR,
                        x3A_robust_certificates=dict(n_robust=int((T3.dhat.abs() > T3.d_GM + USTAR).sum()),
                                                     n_robust_new=int(((T3.dhat.abs() > T3.d_GM + USTAR) & ~T3.cert_2B).sum()),
                                                     n_cert_GM=int(T3.cert_GM.sum()),
                                                     n_cert_with_ref_gap_below_ustar=int((T3.cert_GM & (T3.dref.abs() < USTAR)).sum())),
                        median_d_GM_x3A=float(T3.d_GM.median()))

# ---------------- 11. pre-registered decision (S2 rule; FINAL_PROTOCOL §11) ----------------
gm = RES["x3A_metrics"]["GM"]
FIN = dict(gcov=gm["graph_coverage"], gcovHi=gm["graph_coverage_cp"][1], ecov=gm["edge_coverage"], gwrong=gm["graph_false_cert"],
           medianR=gm["median_R"], fracNew=gm["frac_new"], nNew=gm["n_new_vs_2B"], nWrongNew=gm["n_wrong_new"],
           adaptCov=RES["x34_matched_metrics"]["GM"]["graph_coverage"],
           nCertHigher=ra["x2_GM_certificates_vs_W1F12"]["n_cert"] + ra["x1_experiment"]["n_GM_cert_with_exp"],
           nRevHigher=ra["x2_GM_certificates_vs_W1F12"]["n_reversed"] + ra["x1_experiment"]["n_GM_cert_reversed_by_exp"],
           nRobustRev=ra["x2_GM_certificates_vs_W1F12"]["n_robust_reversed"],
           medianD=gm["median_d"], uStar=USTAR, power090=RES["power"]["power_at_090"],
           x2EdgeCov=S2J["x2_chemistry"]["X2 all pairs"]["edge_coverage"], leakageOk=RES["leakage_all_pass"],
           gateOk=RES["consistency_gate_pass"])
C = {"X-A": FIN["gcov"] >= 0.85 and FIN["gcovHi"] >= 0.95, "X-E": FIN["ecov"] >= 0.90, "X-C": FIN["gwrong"] <= 0.10,
     "X-D": FIN["medianR"] <= 0.6,
     "X-G": FIN["fracNew"] >= 0.05 and ((FIN["nWrongNew"] == 0) if FIN["nNew"] < 20 else (FIN["nWrongNew"] <= FIN["nNew"] / 20)),
     "X-S": FIN["adaptCov"] >= 0.85,
     "X-H": FIN["nRevHigher"] <= max(1, FIN["nCertHigher"]) / 20 and FIN["nRobustRev"] == 0,
     "X-U": FIN["uStar"] < FIN["medianD"], "X-B": FIN["leakageOk"], "X-P": FIN["power090"] >= 0.8, "X-2": FIN["x2EdgeCov"] >= 0.90}
C = {k: bool(v) for k, v in C.items()}
K1 = not (C["X-A"] and C["X-E"])
if K1 and not C["X-C"]:
    status = "A"
elif K1 or not C["X-P"] or not C["X-H"] or not C["X-U"]:
    status = "B"
elif all(C[k] for k in ("X-A", "X-E", "X-C", "X-D", "X-G", "X-S", "X-H", "X-U", "X-P")):
    status = "C"
else:
    status = "B"
RES["decision_input"] = FIN
RES["criteria"] = C
RES["K1_external_coverage_fails"] = K1
RES["status_before_rerun_check"] = status
RES["env"] = dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, rdkit=rdBase.rdkitVersion,
                  scipy=__import__("scipy").__version__, tblite=__import__("importlib.metadata").metadata.version("tblite"),
                  os=platform.platform(), machine=platform.machine())
RES["data_sha256"] = {f: hashlib.sha256(open(p, "rb").read()).hexdigest() for f, p in
                      (("qm9_molecules.csv", os.path.join(ROOT, "E0", "data", "qm9_molecules.csv")),
                       ("x1_molecules.csv", os.path.join(ROOT, "S2", "data", "x1_molecules.csv")),
                       ("x3_molecules.csv", "data/x3_molecules.csv"),
                       ("s2_final.json", os.path.join(ROOT, "S2", "results", "s2_final.json")),
                       ("s1_qm9_final.json", os.path.join(ROOT, "S1", "results", "s1_qm9_final.json")))}
# x3_molecules.csv carries per-run xTB timings; the hash is of the committed file used by both runs

# ---------------- 12. wall-clock cost, net utility, sensitivity (timing file; not hashed) ----------------
x3sec = float(X3.t_xtb_s.sum() + X3.t_desc_s.sum())
over_s = x3sec + T_FP * len(X3) / (len(X1) + len(X3)) + T_GRAPH + T_FEAT + T_EVAL
u = UT["X3A"]
sens = []
for mult in (1, 10, 100):
    ou = over_s / (REFLB * mult)
    for calc in (0, 1):
        for D in (1, 10, 100, 1000):
            for dens, UU in (("X3A", UT["X3A"]), ("X3ALL", UT["X3ALL_descriptive"])):
                sv = UU["2B"]["N_evals"] - UU["GM"]["N_evals"]
                net2B = sv - ou - calc * CALCOST / D
                netall = UU["N_all"] - UU["GM"]["N_evals"] - ou - calc * CALCOST / D
                sens.append(dict(ref_cost_multiplier=mult, calibration_counted=calc, deployments_amortized=D, graphs=dens,
                                 overhead_ref_units=ou, avoided_vs_2B=sv, net_vs_2B_evals=net2B,
                                 net_saving_vs_2B=net2B / UU["2B"]["N_evals"] if UU["2B"]["N_evals"] else None,
                                 net_vs_all_evals=netall, net_saving_vs_all=netall / UU["N_all"]))
SENS = pd.DataFrame(sens)
ou1 = over_s / REFLB
curve = [dict(cert_fraction=cf, net_saving_vs_all_idealized=cf - ou1 / u["N_all"]) for cf in np.round(np.arange(0, 0.51, 0.05), 2)]
TIMING = dict(x3_xtb_plus_descriptors_s=x3sec, x3_fingerprints_s=T_FP * len(X3) / (len(X1) + len(X3)), x3_graph_build_s=T_GRAPH,
              x3_features_all_sets_s=T_FEAT, x3_calibrate_and_certify_s=T_EVAL, x3_total_overhead_s=over_s,
              reference_lower_bound_s=REFLB, overhead_in_reference_units=ou1,
              net_vs_2B_evals=u["2B"]["N_evals"] - u["GM"]["N_evals"] - ou1,
              net_saving_vs_2B=(u["2B"]["N_evals"] - u["GM"]["N_evals"] - ou1) / u["2B"]["N_evals"] if u["2B"]["N_evals"] else None,
              net_saving_vs_all=(u["N_all"] - u["GM"]["N_evals"] - ou1) / u["N_all"],
              break_even_cert_fraction_idealized=ou1 / u["N_all"], cert_rate_curve=curve,
              total_wall_clock_s=time.perf_counter() - T_START)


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


txt = json.dumps(J(RES), indent=1, sort_keys=True)
open("results/final.json", "w").write(txt)
json.dump(J(TIMING), open("results/final_timing.json", "w"), indent=1, sort_keys=True)
T3.to_csv("results/final_x3_edges.csv", index=False, float_format="%.5f")
TALL.to_csv("results/final_x3all_edges.csv", index=False, float_format="%.5f")
T4.to_csv("results/final_x34_edges.csv", index=False, float_format="%.5f")
fail.to_csv("results/final_failures.csv", index=False, float_format="%.5f")
gt = T3.groupby("graph").agg(formula=("formula", "first"), half=("half", "first"), n_edges=("s", "size"),
                             **{f"covered_{m}": (f"covered_{m}", "all") for m in METH},
                             **{f"n_cert_{m}": (f"cert_{m}", "sum") for m in METH},
                             **{f"n_wrong_{m}": (f"wrong_{m}", "sum") for m in METH}).reset_index()
gt.to_csv("results/final_x3_graphs.csv", index=False)
rows = []
for setname, MM in (("X3A", RES["x3A_metrics"]), ("X3P", RES["x3P_metrics"]), ("X3ALL_descriptive", RES["x3ALL_metrics_descriptive"]),
                    ("pooled_X1A_X3A_descriptive", RES["pooled_X1A_X3A_metrics_descriptive"]), ("X34_matched", RES["x34_matched_metrics"])):
    for m, v in MM.items():
        rows.append(dict(set=setname, method=m, **{k: (json.dumps(J(vv)) if isinstance(vv, (list, dict)) else vv) for k, vv in v.items()}))
pd.DataFrame(rows).to_csv("results/final_method_metrics.csv", index=False, float_format="%.6g")
SENS.to_csv("results/final_utility_sensitivity.csv", index=False, float_format="%.6g")
with open("results/run_log.txt", "a") as fh:
    fh.write(f"{datetime.datetime.utcnow().isoformat()}Z final_main.py sha256(json)={hashlib.sha256(txt.encode()).hexdigest()}\n")
print("status", status, C, "sha", hashlib.sha256(txt.encode()).hexdigest(), flush=True)
