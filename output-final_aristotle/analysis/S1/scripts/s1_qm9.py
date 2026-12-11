"""Stage 1: formula-cluster simultaneous (graph-level) calibration on MultiXC-QM9 (S1_PROTOCOL.md).

usage (from analysis/S1):  python3 scripts/s1_qm9.py --dev     # TEST formulas dropped before anything else
                           python3 scripts/s1_qm9.py --final   # logged final run
Inputs : ../E0/data/qm9_molecules.csv (read only; E0/E1 files are never written)
Outputs: results/s1_qm9_{dev,final}.json, results/s1_qm9_final_edges.csv.gz (per-edge records, final only)
"""
import sys, os, json, hashlib, datetime, platform
import numpy as np, pandas as pd
from scipy.stats import beta as betad
from rdkit import Chem, DataStructs, RDLogger, rdBase
from rdkit.Chem import rdFingerprintGenerator
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "E1", "scripts"))
from e1_common import conf_rank, conf_quantile, clopper_pearson, ClusterBoot, rate_summary, power_binom, describe  # noqa
RDLogger.DisableLog("rdApp.*")

MODE = "final" if "--final" in sys.argv else "dev"
SEED = 20260928
ALPHA = 0.05
CAP = 10
MINISO = 5
NREP = 200
E0 = "../E0/data/"
PRIMARY = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
ATOMS = ["nC", "nH", "nN", "nO", "nF"]
BOND = ATOMS + ["b1", "b2", "b3", "ba", "rings"]
CORR = {"raw": [], "atoms": ATOMS, "bond": BOND}
FEATURES = ["const", "tanimoto", "heavy", "d_rings", "d_arom", "d_bonds", "d_rotb", "d_hb", "d_fsp3", "same_scaffold"]
FORBIDDEN = {"b", "s", "ref", "ref_AE", "delta_ref", "dref", "scale_logratio", "gap_ref", "dhat", "Ehat"}
MARGINS = [0.5, 1.0, 2.0]


def hb(s):
    return hashlib.sha256(s.encode()).digest()


def hseed(s):
    return int(hashlib.sha256(s.encode()).hexdigest()[:8], 16)


d = pd.read_csv(E0 + "qm9_molecules.csv")
form = d.chemformula.values
por_f = {f: ("TRAIN" if hb(f"{SEED}|S1|{f}")[0] % 8 < 2 else "CAL" if hb(f"{SEED}|S1|{f}")[0] % 8 < 5 else "TEST")
         for f in sorted(set(form))}
por = np.array([por_f[f] for f in form], dtype=object)
if MODE == "dev":
    keep = por != "TEST"
    d = d[keep].reset_index(drop=True); por = por[keep]; form = d.chemformula.values
    cm = por == "CAL"
    por[cm] = np.where([hb(f"{SEED}|S1dev|{f}")[0] % 2 == 0 for f in form[cm]], "CAL", "TEST")
d["portion"] = por
N = len(d)
eclass = d.family.str.split("|").str[0].values
arom = d.arom.values > 0
can = d.can.values
ref = d.ref_AE.values.astype(float)

LEAK = {}
fp_ = {p: set(form[por == p]) for p in ("TRAIN", "CAL", "TEST")}
LEAK["formulas_disjoint"] = all(len(fp_[a] & fp_[b]) == 0 for a, b in (("TRAIN", "CAL"), ("TRAIN", "TEST"), ("CAL", "TEST")))
LEAK["features_allowed"] = len(FORBIDDEN & set(FEATURES)) == 0

gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
FP = [gen.GetFingerprint(Chem.MolFromSmiles(s)) for s in d.smiles]
print("fingerprints done", flush=True)


# ---------------- graph construction (S1_PROTOCOL §3) ----------------
def build(popname, groups, pool_of, types=("P1", "P2", "P3"), ehat=None):
    """groups: dict formula -> np.array of molecule indices (the set S); pool_of: formula -> array for P3 draws"""
    out = []
    for f in sorted(groups):
        S = groups[f]
        if len(S) < MINISO:
            continue
        rng = np.random.default_rng(hseed(f"{SEED}|S1G|{f}|{popname}"))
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
            if "P3" in types:
                pool = pool_of[f]
                out.append((a, pool[rng.integers(len(pool))], "P3", f))
            if "P4" in types:
                gap = np.abs(ehat[a] - ehat[iso])
                out.append((a, iso[np.lexsort((iso, gap))[0]], "P4", f))
    E = pd.DataFrame(out, columns=["i", "k", "type", "formula"])
    E["lo"] = E[["i", "k"]].min(axis=1); E["hi"] = E[["i", "k"]].max(axis=1)
    E = E.drop_duplicates(["lo", "hi", "type", "formula"]).drop(columns=["lo", "hi"])
    E["graph"] = popname + "|" + E.type + "|" + E.formula
    sz = E.groupby("graph").size()
    E = E[E.graph.map(sz).values >= 2].reset_index(drop=True)
    E["pop"] = popname
    return E


def groups_of(mask):
    idx = np.where(mask)[0]
    return {f: np.array(v) for f, v in pd.Series(idx).groupby(form[idx])}


def p3pool(mask):
    idx = np.where(mask)[0]
    return {f: idx[form[idx] != f] for f in set(form[idx])}


col = lambda c: d[c].values.astype(float)


def features(E):
    I, K = E.i.values, E.k.values
    E = E.copy()
    E["tanimoto"] = [DataStructs.TanimotoSimilarity(FP[i], FP[k]) for i, k in zip(I, K)]
    E["const"] = 1.0
    E["heavy"] = 0.5 * (col("heavy")[I] + col("heavy")[K])
    E["d_rings"] = np.abs(col("rings")[I] - col("rings")[K])
    E["d_arom"] = np.abs(col("arom")[I] - col("arom")[K])
    E["d_bonds"] = sum(np.abs(col(c)[I] - col(c)[K]) for c in ("b1", "b2", "b3", "ba"))
    E["d_rotb"] = np.abs(col("rotb")[I] - col("rotb")[K])
    E["d_hb"] = np.abs(col("hbd")[I] - col("hbd")[K]) + np.abs(col("hba")[I] - col("hba")[K])
    E["d_fsp3"] = np.abs(col("fsp3")[I] - col("fsp3")[K])
    sc = d.scaffold.fillna("").values
    E["same_scaffold"] = (sc[I] == sc[K]).astype(float)
    E["eclass"] = eclass[I]
    E["family"] = d.family.values[I]
    E["portion"] = por[I]
    return E


# populations
POPS = []
for p in ("TRAIN", "CAL", "TEST"):
    m = por == p
    POPS.append(build("main" + p, groups_of(m), p3pool(m)))
nontrain = por != "TRAIN"
halfbit = np.array([hb(f"{SEED}|S1A|{j}")[0] % 2 for j in d["index"].values])
gA = groups_of(nontrain)
big = {f for f, v in gA.items() if len(v) >= 2 * MINISO}
for h in (0, 1):
    m = nontrain & (halfbit == h) & np.isin(form, list(big))
    POPS.append(build(f"A{h}", groups_of(m), None, types=("P1",)))
for p in ("TRAIN", "CAL", "TEST"):
    for tag, m in (("Darom", arom), ("Dnon", ~arom)):
        mm = (por == p) & m
        POPS.append(build(tag + p, groups_of(mm), None, types=("P1",)))
EDGES = features(pd.concat(POPS, ignore_index=True))
print("graphs built", len(EDGES), flush=True)
LEAK["edges_within_portion"] = bool((por[EDGES.i.values] == por[EDGES.k.values]).all())
LEAK["isomer_edges_same_formula"] = bool((form[EDGES.i.values] == form[EDGES.k.values])[EDGES.type.values != "P3"].all())
LEAK["A_halves_disjoint_molecules"] = len(set(EDGES.i[EDGES["pop"] == "A0"]) | set(EDGES.k[EDGES["pop"] == "A0"])) > 0 and \
    len((set(EDGES.i[EDGES["pop"] == "A0"]) | set(EDGES.k[EDGES["pop"] == "A0"])) &
        (set(EDGES.i[EDGES["pop"] == "A1"]) | set(EDGES.k[EDGES["pop"] == "A1"]))) == 0
LEAK["arom_graphs_all_aromatic"] = bool(arom[EDGES.i[EDGES["pop"].str.startswith("Darom")]].all() and
                                        arom[EDGES.k[EDGES["pop"].str.startswith("Darom")]].all())


# ---------------- core evaluation ----------------
def correct(b, cols, fitmask):
    if not cols:
        return b.copy(), {}
    X = d[cols].values.astype(float)
    coef, *_ = np.linalg.lstsq(X[fitmask], b[fitmask], rcond=None)
    return b - X @ coef, dict(zip(cols, map(float, coef)))


def cert_wrong(dhat, dref, dd):
    """certification uses ONLY the approximate gap; correctness is judged afterwards with the reference gap"""
    cert = np.abs(dhat) > dd
    wrong = cert & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))
    return cert, wrong


def graph_max(vals, graphs):
    s = pd.Series(vals).groupby(graphs).max()
    return s


def evaluate(E, bc, tr, ca, te, calmol, a=ALPHA, full=True, qfix=None):
    """E: edge table; bc: corrected per-molecule errors; tr/ca/te: edge masks (TRAIN edges for sigma, CAL graphs, TEST graphs);
    calmol: molecule mask for B. qfix: (theta, qGM) from another protocol (adaptive mismatch test)."""
    I, K = E.i.values, E.k.values
    PHI = E[FEATURES].values.astype(float)
    s = np.abs(bc[I] - bc[K])
    Eh = ref + bc
    dhat = Eh[I] - Eh[K]; dref = ref[I] - ref[K]
    G = E.graph.values
    if qfix is None:
        theta, *_ = np.linalg.lstsq(PHI[tr], np.log(s[tr] + 0.1), rcond=None)
    else:
        theta = qfix[0]
    sig = np.exp(PHI @ theta); r = s / sig
    Rg_cal = graph_max(r[ca], G[ca])
    ncal = len(Rg_cal)
    qGM = conf_quantile(Rg_cal.values, a) if qfix is None else qfix[1]
    qPE = conf_quantile(r[ca], a)
    rng = np.random.default_rng(SEED + 7)
    cal_idx = np.where(ca)[0]
    one = pd.Series(cal_idx).groupby(G[ca]).apply(lambda v: v.values[rng.integers(len(v))]).values
    qCL = conf_quantile(r[one], a)
    ab = np.abs(bc)
    B = conf_quantile(ab[calmol], a / 2)
    # B_G: graph-level simultaneous absolute envelope
    nodes_max = pd.concat([pd.Series(ab[I[ca]], index=G[ca]), pd.Series(ab[K[ca]], index=G[ca])]).groupby(level=0).max()
    BG = conf_quantile(nodes_max.values, a)
    # Bonferroni per test graph
    Mg = pd.Series(G).map(pd.Series(G).value_counts()).values
    rc = np.sort(r[ca]); nce = len(rc)
    ks = np.array([conf_rank(nce, a / m) for m in Mg])
    qBF = np.where(ks <= nce, rc[np.clip(ks - 1, 0, nce - 1)], np.inf)
    LEAK_local = dict(cal_test_graphs_disjoint=len(set(G[ca]) & set(G[te])) == 0,
                      sigma_fit_on_train_only=bool(qfix is not None or (tr.sum() > 0 and not (tr & (ca | te)).any())))
    # reference-permutation invariance of the certification decision (leakage check)
    perm = np.random.default_rng(SEED + 11).permutation(len(dref))
    LEAK_local["cert_invariant_to_reference_permutation"] = bool(
        np.array_equal(cert_wrong(dhat, dref, sig * qGM)[0], cert_wrong(dhat, dref[perm], sig * qGM)[0]))
    out = dict(n_cal_graphs=int(ncal), n_cal_edges=int(ca.sum()), n_test_graphs=int(len(set(G[te]))), n_test_edges=int(te.sum()),
               n_train_edges=int(tr.sum()), theta=dict(zip(FEATURES, map(float, theta))), q_GM=qGM, q_PE=qPE, q_CL=qCL,
               qGM_over_qPE=qGM / qPE if qPE > 0 else None, B=B, B_G=BG, leak=LEAK_local,
               rank_GM=conf_rank(ncal, a),
               coverage_given_cal_beta_q05=float(betad.ppf(0.05, conf_rank(ncal, a), ncal + 1 - conf_rank(ncal, a)))
               if conf_rank(ncal, a) <= ncal else None)
    Gte = G[te]
    cbg = ClusterBoot(Gte)
    ug, ginv = np.unique(Gte, return_inverse=True)
    ng = len(ug)
    methods = (("M0", np.full(len(s), 2 * B)), ("M0sim", np.full(len(s), 2 * BG)), ("PE", sig * qPE), ("CL", sig * qCL),
               ("BF", sig * qBF), ("GM", sig * qGM))
    if not full:
        methods = tuple(m for m in methods if m[0] in ("M0", "PE", "BF", "GM"))
    for name, dd in methods:
        dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
        cov = st <= dt
        cert, wrong = cert_wrong(dh, dr, dt)
        viol_cert = cert & ~cov
        gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
        gwrong = np.bincount(ginv, weights=wrong.astype(float), minlength=ng) > 0
        gviolcert = np.bincount(ginv, weights=viol_cert.astype(float), minlength=ng) > 0
        gcert = np.bincount(ginv, weights=cert.astype(float), minlength=ng) > 0
        new = cert & (np.abs(dh) <= 2 * B)
        _, wrong_new = cert_wrong(dh, dr, dt)
        wrong_new = wrong_new & new
        gc = int(gcov.sum())
        m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng if ng else None, cp=clopper_pearson(gc, ng) if ng else None),
                 edge_coverage=rate_summary(cov, np.ones(len(cov), bool), cbg),
                 graphs_any_wrong_cert=dict(x=int(gwrong.sum()), est=float(gwrong.mean()) if ng else None,
                                            cp=clopper_pearson(int(gwrong.sum()), ng) if ng else None),
                 graphs_any_violated_cert=dict(x=int(gviolcert.sum()), est=float(gviolcert.mean()) if ng else None),
                 graphs_with_cert=int(gcert.sum()),
                 wrong_cert_given_graph_has_cert=float(gwrong[gcert].mean()) if gcert.any() else None,
                 graph_coverage_given_graph_has_cert=float(gcov[gcert].mean()) if gcert.any() else None,
                 n_cert=int(cert.sum()), n_wrong=int(wrong.sum()), n_violated_cert=int(viol_cert.sum()),
                 edge_fcr=rate_summary(wrong, cert, cbg), edge_viol_given_cert=rate_summary(~cov, cert, cbg),
                 frac_cert=float(cert.mean()), n_new=int(new.sum()), frac_new=float(new.mean()),
                 n_wrong_new=int(wrong_new.sum()), frac_wrong_among_new=float(wrong_new.sum() / new.sum()) if new.sum() else None,
                 n_unresolved=int((np.abs(dh) <= dt).sum()),
                 R=describe(dt / (2 * B)), median_d=float(np.median(dt[np.isfinite(dt)])) if np.isfinite(dt).any() else None)
        m["R"]["frac_lt_06"] = float(np.mean(dt / (2 * B) < 0.6))
        m["R"]["q95"] = float(np.quantile(dt / (2 * B), 0.95))
        if name == "GM":
            m["R_vs_2BG"] = describe(dt / (2 * BG))
            fam = E.family.values[te]
            m["by_family"] = {f: dict(n_edges=int((fam == f).sum()), n_graphs=int(len(set(Gte[fam == f]))),
                                      median_R=float(np.median(dt[fam == f] / (2 * B))), frac_R_lt_1=float(np.mean(dt[fam == f] / (2 * B) < 1)),
                                      edge_coverage=float(np.mean(cov[fam == f])), frac_new=float(np.mean(new[fam == f])))
                              for f in sorted(set(fam))}
            m["reference_margin"] = {}
            for u in MARGINS:
                gcu = np.bincount(ginv, weights=(st > dt - u).astype(float), minlength=ng) == 0
                rob = (np.abs(dh) > dt + u) & (np.abs(dh) <= 2 * B)
                m["reference_margin"][str(u)] = dict(graph_coverage_margin=float(gcu.mean()), edge_coverage_margin=float(np.mean(st <= dt - u)),
                                                     frac_robust_new=float(rob.mean()), n_robust_new=int(rob.sum()),
                                                     frac_new_with_ref_gap_below_u=float(np.mean(np.abs(dr[new]) < u)) if new.sum() else None)
            m["frac_independent_cert"] = float(np.mean(np.abs(dh) > 2 * B))
            m["graph_level_edges_per_graph"] = describe(np.bincount(ginv))
        out[name] = m
    rec = dict(s=s, sig=sig, r=r, dhat=dhat, dref=dref, qGM=qGM, B=B, theta=theta)
    return out, rec


def masks(E, pop_prefix, typ, portion=None):
    m = (E["pop"].values == pop_prefix) & (E.type.values == typ)
    return m


def run_main(lv, corr, types=("P1", "P2", "P3"), full=True):
    b = d["b_" + lv].values.astype(float)
    trm = por == "TRAIN"
    bc, coef = correct(b, CORR[corr], trm)
    res = dict(comp_coef=coef)
    recs = {}
    for T in types:
        tr = masks(EDGES, "mainTRAIN", T); ca = masks(EDGES, "mainCAL", T); te = masks(EDGES, "mainTEST", T)
        res[T], recs[T] = evaluate(EDGES, bc, tr, ca, te, por == "CAL", full=full and T == "P1")
    return res, recs, bc


def repeated_splits(rec, lv):
    """TRAIN fixed; non-TRAIN P1 graphs re-partitioned into CAL/TEST halves by formula"""
    m = (EDGES.type.values == "P1") & np.isin(EDGES["pop"].values, ["mainCAL", "mainTEST"])
    Rg = graph_max(rec["r"][m], EDGES.formula.values[m])
    vals = Rg.values
    covs = []
    for t in range(NREP):
        rng = np.random.default_rng(SEED + 100 + t)
        p = rng.permutation(len(vals)); h = len(vals) // 2
        q = conf_quantile(vals[p[:h]], ALPHA)
        covs.append(float(np.mean(vals[p[h:]] <= q)))
    covs = np.array(covs)
    return dict(n_graphs_total=int(len(vals)), n_rep=NREP, mean=float(covs.mean()), sd=float(covs.std()),
                q05=float(np.quantile(covs, .05)), q95=float(np.quantile(covs, .95)), frac_below_090=float(np.mean(covs < 0.90)))


def split_A(lv, bc):
    tr = masks(EDGES, "mainTRAIN", "P1"); ca = masks(EDGES, "A0", "P1"); te = masks(EDGES, "A1", "P1")
    o, _ = evaluate(EDGES, bc, tr, ca, te, (por != "TRAIN") & (halfbit == 0), full=False)
    return {k: o[k] for k in ("n_cal_graphs", "n_test_graphs", "q_GM", "GM", "PE", "BF")}


def loeo(lv):
    b = d["b_" + lv].values.astype(float)
    out = {}
    for c in sorted(set(eclass)):
        tem = masks(EDGES, "mainTEST", "P1") & (EDGES.eclass.values == c)
        ntg = len(set(EDGES.graph.values[tem]))
        if ntg < 20:
            out[c] = dict(n_test_graphs=ntg, eligible=False)
            continue
        fit = (por == "TRAIN") & (eclass != c)
        bc, _ = correct(b, BOND, fit)
        tr = masks(EDGES, "mainTRAIN", "P1") & (EDGES.eclass.values != c)
        ca = masks(EDGES, "mainCAL", "P1") & (EDGES.eclass.values != c)
        o, _ = evaluate(EDGES, bc, tr, ca, tem, (por == "CAL") & (eclass != c), full=False)
        out[c] = dict(eligible=True, n_test_graphs=ntg, n_cal_graphs=o["n_cal_graphs"], q_GM=o["q_GM"],
                      graph_coverage=o["GM"]["graph_coverage"], edge_coverage=o["GM"]["edge_coverage"]["est"],
                      median_R=o["GM"]["R"]["median"], frac_new=o["GM"]["frac_new"],
                      graphs_any_wrong_cert=o["GM"]["graphs_any_wrong_cert"]["est"])
    return out


def aromatic(lv):
    b = d["b_" + lv].values.astype(float)
    bc, _ = correct(b, BOND, (por == "TRAIN") & ~arom)
    tr = masks(EDGES, "DnonTRAIN", "P1"); ca = masks(EDGES, "DnonCAL", "P1")
    out = {}
    for tag in ("Darom", "Dnon"):
        te = masks(EDGES, tag + "TEST", "P1")
        o, _ = evaluate(EDGES, bc, tr, ca, te, (por == "CAL") & ~arom, full=False)
        out[tag] = dict(n_cal_graphs=o["n_cal_graphs"], n_test_graphs=o["n_test_graphs"], q_GM=o["q_GM"],
                        graph_coverage=o["GM"]["graph_coverage"], edge_coverage=o["GM"]["edge_coverage"]["est"],
                        median_R=o["GM"]["R"]["median"], frac_new=o["GM"]["frac_new"],
                        graphs_any_wrong_cert=o["GM"]["graphs_any_wrong_cert"]["est"])
    return out


def adaptive(lv, bc, rec_p1):
    """P4 = energy-adaptive nearest competitor, built from the deployable corrected approximate energies"""
    Eh = ref + bc
    P4 = []
    for p in ("TRAIN", "CAL", "TEST"):
        P4.append(build("main" + p, groups_of(por == p), None, types=("P4",), ehat=Eh))
    E4 = features(pd.concat(P4, ignore_index=True))
    tr, ca, te = (E4["pop"].values == "mainTRAIN"), (E4["pop"].values == "mainCAL"), (E4["pop"].values == "mainTEST")
    matched, _ = evaluate(E4, bc, tr, ca, te, por == "CAL", full=False)
    mism, _ = evaluate(E4, bc, tr, ca, te, por == "CAL", full=False, qfix=(rec_p1["theta"], rec_p1["qGM"]))
    pick = lambda o: dict(n_cal_graphs=o["n_cal_graphs"], n_test_graphs=o["n_test_graphs"], q_GM=o["q_GM"],
                          graph_coverage=o["GM"]["graph_coverage"], edge_coverage=o["GM"]["edge_coverage"]["est"],
                          median_R=o["GM"]["R"]["median"], frac_new=o["GM"]["frac_new"], n_cert=o["GM"]["n_cert"],
                          graphs_any_wrong_cert=o["GM"]["graphs_any_wrong_cert"], PE_graph_coverage=o["PE"]["graph_coverage"]["est"],
                          median_abs_dhat=float(np.median(np.abs((Eh[E4.i.values] - Eh[E4.k.values])[te]))))
    return dict(protocol_matched=pick(matched), calibrated_on_P1=pick(mism))


def scaffold_subset(lv, bc, rec):
    te = masks(EDGES, "mainTEST", "P1")
    fitkeys = set(d.group_key.values[por != "TEST"])
    gk = d.group_key.values
    novel = np.array([(gk[i] not in fitkeys) and (gk[k] not in fitkeys) for i, k in zip(EDGES.i.values, EDGES.k.values)])
    m = te & novel
    G = EDGES.graph.values
    sz = pd.Series(G[m]).value_counts()
    keep = m & np.isin(G, sz.index[sz >= 2])
    s, dd = rec["s"][keep], rec["sig"][keep] * rec["qGM"]
    ug, inv = np.unique(G[keep], return_inverse=True)
    gcov = np.bincount(inv, weights=(s > dd).astype(float), minlength=len(ug)) == 0 if len(ug) else np.array([])
    return dict(n_edges=int(keep.sum()), n_graphs=int(len(ug)), graph_coverage=float(gcov.mean()) if len(ug) else None,
                edge_coverage=float(np.mean(s <= dd)) if keep.sum() else None)


def adversarial(rec):
    te = np.where(masks(EDGES, "mainTEST", "P1"))[0]
    dd = rec["sig"][te] * rec["qGM"]; s = rec["s"][te]
    tan = EDGES.tanimoto.values[te]
    sel = (tan >= 0.7)
    viol = sel & (s > dd)
    o = np.argsort(-(s / dd))[:15]
    top = [dict(smiles_i=d.smiles.values[EDGES.i.values[te[j]]], smiles_k=d.smiles.values[EDGES.k.values[te[j]]],
                formula=EDGES.formula.values[te[j]], tanimoto=float(tan[j]), s=float(s[j]), d=float(dd[j]), ratio=float(s[j] / dd[j]))
           for j in o]
    return dict(n_high_sim=int(sel.sum()), n_high_sim_violated=int(viol.sum()),
                violation_rate_high_sim=float(viol.sum() / sel.sum()) if sel.sum() else None, top_ratio_all=top)


def shift(bc):
    out = {}
    for T in ("P1",):
        ca, te = masks(EDGES, "mainCAL", T), masks(EDGES, "mainTEST", T)
        smd = {}
        for c in FEATURES[1:]:
            x, y = EDGES[c].values[ca], EDGES[c].values[te]
            sd = np.sqrt(0.5 * (x.var() + y.var()))
            smd[c] = float((y.mean() - x.mean()) / sd) if sd > 0 else 0.0
        fams = sorted(set(EDGES.family.values))
        fc = {f: float(np.mean(EDGES.family.values[ca] == f)) for f in fams}
        ft = {f: float(np.mean(EDGES.family.values[te] == f)) for f in fams}
        G = EDGES.graph.values
        msz = lambda m: pd.Series(G[m]).value_counts().values
        fsize = pd.Series(form).value_counts()
        gf = lambda m: fsize[pd.unique(EDGES.formula.values[m])].values
        molm = lambda p: por == p
        out[T] = dict(smd_features=smd, family_share_cal=fc, family_share_test=ft,
                      family_TV=float(0.5 * sum(abs(fc[f] - ft[f]) for f in fams)),
                      edges_per_graph_cal=describe(msz(ca)), edges_per_graph_test=describe(msz(te)),
                      formula_size_cal=describe(gf(ca)), formula_size_test=describe(gf(te)),
                      heavy_mean_cal=float(col("heavy")[molm("CAL")].mean()), heavy_mean_test=float(col("heavy")[molm("TEST")].mean()),
                      atoms_mean_cal={a: float(col(a)[molm("CAL")].mean()) for a in ATOMS},
                      atoms_mean_test={a: float(col(a)[molm("TEST")].mean()) for a in ATOMS},
                      eclass_share_cal_graphs=pd.Series(EDGES.eclass.values[ca]).groupby(G[ca]).first().value_counts(normalize=True).to_dict(),
                      eclass_share_test_graphs=pd.Series(EDGES.eclass.values[te]).groupby(G[te]).first().value_counts(normalize=True).to_dict(),
                      abs_bprime_median_cal=float(np.median(np.abs(bc[molm("CAL")]))), abs_bprime_median_test=float(np.median(np.abs(bc[molm("TEST")]))),
                      abs_bprime_q95_cal=float(np.quantile(np.abs(bc[molm("CAL")]), .95)), abs_bprime_q95_test=float(np.quantile(np.abs(bc[molm("TEST")]), .95)),
                      refAE_mean_cal=float(ref[molm("CAL")].mean()), refAE_mean_test=float(ref[molm("TEST")].mean()),
                      n_formulas={p: int(len(fp_[p])) for p in fp_})
    return out


def dependence():
    out = {}
    for p in ("CAL", "TEST"):
        for T in ("P1", "P2", "P3"):
            m = masks(EDGES, "main" + p, T)
            mol = np.r_[EDGES.i.values[m], EDGES.k.values[m]]
            cnt = pd.Series(mol).value_counts()
            # molecules appearing in more than one graph
            gm = pd.concat([pd.Series(EDGES.graph.values[m], index=EDGES.i.values[m]), pd.Series(EDGES.graph.values[m], index=EDGES.k.values[m])])
            ng_per_mol = gm.groupby(level=0).nunique()
            out[f"{p}_{T}"] = dict(n_edges=int(m.sum()), n_graphs=int(len(set(EDGES.graph.values[m]))), n_unique_molecules=int(len(cnt)),
                                   participation_max=int(cnt.max()), frac_molecules_in_ge2_edges=float(np.mean(cnt >= 2)),
                                   n_molecules_in_ge2_graphs=int((ng_per_mol >= 2).sum()))
    return out


RESULT = dict(mode=MODE, protocol="S1_PROTOCOL.md", alpha=ALPHA, seed=SEED, cap=CAP, miniso=MINISO, features=FEATURES,
              env=dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, rdkit=rdBase.rdkitVersion,
                       scipy=__import__("scipy").__version__),
              data_sha256={f: hashlib.sha256(open(E0 + f, "rb").read()).hexdigest() for f in ("qm9_molecules.csv",)},
              portions_molecules={p: int((por == p).sum()) for p in ("TRAIN", "CAL", "TEST")},
              portions_formulas={p: int(len(fp_[p])) for p in fp_},
              graph_counts={f"{a}|{b}": int(n) for (a, b), n in EDGES.groupby(["pop", "type"]).graph.nunique().items()},
              edge_counts={f"{a}|{b}": int(n) for (a, b), n in EDGES.groupby(["pop", "type"]).size().items()},
              dependence=dependence(), levels={})
LEAK_ALL = []
for lv in PRIMARY:
    L = {}
    for corr in ("raw", "atoms"):
        r_, _, _ = run_main(lv, corr, types=("P1", "P2"), full=False)
        L[corr] = r_
        LEAK_ALL.append(r_["P1"]["leak"])
    r_, recs, bc = run_main(lv, "bond")
    L["bond"] = r_
    LEAK_ALL.append(r_["P1"]["leak"])
    L["artifact"] = dict(medd_P1_over_P2=r_["P1"]["GM"]["median_d"] / r_["P2"]["GM"]["median_d"],
                         medd_P1_over_P3=r_["P1"]["GM"]["median_d"] / r_["P3"]["GM"]["median_d"],
                         median_R_vs_2B_atoms=float(np.median((recs["P1"]["sig"] * recs["P1"]["qGM"])[masks(EDGES, "mainTEST", "P1")]
                                                              / (2 * L["atoms"]["P1"]["B"]))),
                         median_R_vs_2B_raw=float(np.median((recs["P1"]["sig"] * recs["P1"]["qGM"])[masks(EDGES, "mainTEST", "P1")]
                                                            / (2 * L["raw"]["P1"]["B"]))))
    L["repeated_splits"] = repeated_splits(recs["P1"], lv)
    L["split_A"] = split_A(lv, bc)
    L["loeo"] = loeo(lv)
    L["aromatic"] = aromatic(lv)
    L["adaptive"] = adaptive(lv, bc, recs["P1"])
    L["scaffold_subset"] = scaffold_subset(lv, bc, recs["P1"])
    L["adversarial"] = adversarial(recs["P1"])
    L["shift"] = shift(bc)
    ntg = r_["P1"]["n_test_graphs"]
    L["power"] = dict(n_test_graphs=ntg, power_090=power_binom(ntg, 0.95, 0.90), power_085=power_binom(ntg, 0.95, 0.85),
                      power_093=power_binom(ntg, 0.95, 0.93))
    RESULT["levels"][lv] = L
    if MODE == "final":
        te = masks(EDGES, "mainTEST", "P1")
        RESULT.setdefault("_recs", {})[lv] = recs["P1"]
    print(lv, "done", flush=True)

LEAK["per_evaluation_all_pass"] = all(all(v for v in x.values()) for x in LEAK_ALL)
RESULT["leakage"] = LEAK
RESULT["leakage_all_pass"] = all(LEAK.values())
recs_final = RESULT.pop("_recs", None)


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


txt = json.dumps(J(RESULT), indent=1, sort_keys=True)
open(f"results/s1_qm9_{MODE}.json", "w").write(txt)
if MODE == "final":
    te = masks(EDGES, "mainTEST", "P1")
    out = EDGES.loc[te, ["graph", "i", "k", "formula", "eclass", "family", "tanimoto"]].copy()
    for lv, rec in recs_final.items():
        out["s_" + lv] = rec["s"][te]; out["dgraph_" + lv] = (rec["sig"] * rec["qGM"])[te]
        out["dhat_" + lv] = rec["dhat"][te]; out["dref_" + lv] = rec["dref"][te]
    out.to_csv("results/s1_qm9_final_edges.csv.gz", index=False, float_format="%.5f")
    with open("results/run_log.txt", "a") as fh:
        fh.write(f"{datetime.datetime.utcnow().isoformat()}Z s1_qm9.py --final sha256(json)={hashlib.sha256(txt.encode()).hexdigest()}\n")
print("wrote", MODE, hashlib.sha256(txt.encode()).hexdigest())
