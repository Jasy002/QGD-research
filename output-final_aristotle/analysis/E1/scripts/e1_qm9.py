"""E1 held-out validation of calibrated certification-graph edges on MultiXC-QM9 (E1_PROTOCOL.md).

usage (from analysis/E1):  python3 scripts/e1_qm9.py --dev     # development: TEST replaced by part of CAL, E0 test half never read
                           python3 scripts/e1_qm9.py --final   # the single final run (logged)
Inputs: ../E0/data/qm9_molecules.csv, ../E0/data/qm9_pairs.csv (only molecule ids, for set U)
Output: results/e1_qm9_{dev,final}.json, results/e1_qm9_final_pairs.csv.gz (per-pair records, final only)
"""
import sys, json, hashlib, datetime, platform
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs, RDLogger, rdBase
from rdkit.Chem import rdFingerprintGenerator
from e1_common import *
RDLogger.DisableLog("rdApp.*")

MODE = "final" if "--final" in sys.argv else "dev"
E0 = "../E0/data/"
PRIMARY = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
SECONDARY = ["MP2/6-31G(d)", "CCSD(T)/6-31G(d)"]
COMP = ["nC", "nH", "nN", "nO", "nF", "b1", "b2", "b3", "ba", "rings"]
FEATURES = ["const", "tanimoto", "heavy", "d_rings", "d_arom", "d_bonds", "d_rotb", "d_hb", "d_fsp3", "same_scaffold"]
FORBIDDEN = {"b", "s", "ref", "ref_AE", "delta_ref", "scale_logratio", "gap_ref"}
NANCH = {"TRAIN": 6000, "CAL": 6000, "TEST": 10000}
MINISO = 5
BINS = [0.0, 0.35, 0.55, 1.0000001]

d = pd.read_csv(E0 + "qm9_molecules.csv")
if MODE == "dev":
    d = d[d.split == "cal"].reset_index(drop=True)   # E0 test half is dropped before anything else
d["pos"] = np.arange(len(d))
por = np.empty(len(d), dtype=object)
e0cal = (d.split == "cal").values
por[e0cal] = np.where([h2(k) == 0 for k in d.group_key[e0cal]], "TRAIN", "CAL")
por[~e0cal] = "TEST"
if MODE == "dev":   # pseudo-test: half of the CAL groups (second hash bit)
    cm = por == "CAL"
    por[cm] = np.where([h2(k, "dev") == 0 for k in d.group_key[cm]], "CAL", "TEST")
d["portion"] = por

# ---------------- leakage assertions (E1-B) ----------------
LEAK = {}
g = {p: set(d.group_key[d.portion == p]) for p in ("TRAIN", "CAL", "TEST")}
LEAK["groups_disjoint"] = all(len(g[a] & g[b]) == 0 for a, b in (("TRAIN", "CAL"), ("TRAIN", "TEST"), ("CAL", "TEST")))
LEAK["features_allowed"] = len(FORBIDDEN & set(FEATURES)) == 0
if MODE == "final":
    LEAK["test_is_E0_test_half"] = bool((d.split[d.portion == "TEST"] == "test").all())
    LEAK["fit_sets_in_E0_cal_half"] = bool((d.split[d.portion != "TEST"] == "cal").all())

# ---------------- fingerprints ----------------
gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
FP = [gen.GetFingerprint(Chem.MolFromSmiles(s)) for s in d.smiles]
can = d.can.values; form = d.chemformula.values

# ---------------- pairs ----------------
def build_pairs(portion, nanch, rng, anchors=None, types=("P1", "P2", "P3")):
    idx = np.where(d.portion.values == portion)[0]
    byform = pd.Series(idx).groupby(form[idx]).apply(np.array).to_dict()
    elig = np.array([j for j in idx if len(byform[form[j]]) >= MINISO])
    if anchors is None:
        anchors = rng.choice(elig, min(nanch, len(elig)), replace=False)
    out = []
    for a in anchors:
        iso = byform[form[a]]
        iso = iso[can[iso] != can[a]]
        if len(iso) == 0:
            continue
        if "P1" in types:
            sims = np.array(DataStructs.BulkTanimotoSimilarity(FP[a], [FP[j] for j in iso]))
            p = iso[np.lexsort((iso, -sims))[0]]
            out.append((a, p, "P1"))
        if "P2" in types:
            out.append((a, iso[rng.integers(len(iso))], "P2"))
        if "P3" in types:
            while True:
                p = idx[rng.integers(len(idx))]
                if form[p] != form[a]:
                    break
            out.append((a, p, "P3"))
    P = pd.DataFrame(out, columns=["i", "k", "type"])
    P["lo"] = P[["i", "k"]].min(axis=1); P["hi"] = P[["i", "k"]].max(axis=1)
    P = P.drop_duplicates(["lo", "hi", "type"]).drop(columns=["lo", "hi"]).reset_index(drop=True)
    P["portion"] = portion
    return P

rng = np.random.default_rng(E1SEED)
PAIRS = pd.concat([build_pairs(p, NANCH[p], rng) for p in ("TRAIN", "CAL", "TEST")], ignore_index=True)
fit_forms = set(form[d.portion.values != "TEST"])
test_idx = np.where(d.portion.values == "TEST")[0]
tf = pd.Series(form[test_idx]).value_counts()
g2_anchor = np.array([j for j in test_idx if form[j] not in fit_forms and tf[form[j]] >= MINISO])
G2 = build_pairs("TEST", 0, rng, anchors=g2_anchor, types=("P1",)) if len(g2_anchor) else pd.DataFrame(columns=["i", "k", "type", "portion"])
G2["portion"] = "TEST_G2"
PAIRS = pd.concat([PAIRS, G2], ignore_index=True)
e0pairs = pd.read_csv(E0 + "qm9_pairs.csv", usecols=["i", "k"])
if MODE == "final":
    e0mol = set(e0pairs.i) | set(e0pairs.k)
    PAIRS["U"] = [(i not in e0mol) and (k not in e0mol) for i, k in zip(PAIRS.i, PAIRS.k)]
else:
    PAIRS["U"] = False
LEAK["pairs_within_portion"] = bool((d.portion.values[PAIRS.i] == d.portion.values[PAIRS.k]).all())

# ---------------- pair features (structure only) ----------------
I, K = PAIRS.i.values, PAIRS.k.values
PAIRS["tanimoto"] = [DataStructs.TanimotoSimilarity(FP[i], FP[k]) for i, k in zip(I, K)]
col = lambda c: d[c].values.astype(float)
PAIRS["const"] = 1.0
PAIRS["heavy"] = 0.5 * (col("heavy")[I] + col("heavy")[K])
PAIRS["d_rings"] = np.abs(col("rings")[I] - col("rings")[K])
PAIRS["d_arom"] = np.abs(col("arom")[I] - col("arom")[K])
PAIRS["d_bonds"] = sum(np.abs(col(c)[I] - col(c)[K]) for c in ("b1", "b2", "b3", "ba"))
PAIRS["d_rotb"] = np.abs(col("rotb")[I] - col("rotb")[K])
PAIRS["d_hb"] = np.abs(col("hbd")[I] - col("hbd")[K]) + np.abs(col("hba")[I] - col("hba")[K])
PAIRS["d_fsp3"] = np.abs(col("fsp3")[I] - col("fsp3")[K])
sc = d.scaffold.fillna("").values
PAIRS["same_scaffold"] = (sc[I] == sc[K]).astype(float)
PAIRS["formula"] = form[I]
PAIRS["family"] = d.family.values[I]
PAIRS["smiles_i"] = d.smiles.values[I]; PAIRS["smiles_k"] = d.smiles.values[K]
PAIRS["simbin"] = np.digitize(PAIRS.tanimoto.values, BINS) - 1
PHI = PAIRS[FEATURES].values.astype(float)
ref = col("ref_AE")
XB = d[COMP].values.astype(float)


def masks(ptype, portion):
    return (PAIRS.type.values == ptype) & (PAIRS.portion.values == portion)


def evaluate(b, lv, a=ALPHA, full=True):
    """b: per-molecule error vector at level lv (raw or corrected). Returns results per pair type."""
    ab = np.abs(b)
    calmol = d.portion.values == "CAL"
    B = conf_quantile(ab[calmol], a / 2)
    B_e0 = float(np.quantile(ab[calmol], 0.99))
    Ehat = ref + b
    dhat = Ehat[I] - Ehat[K]; dref = ref[I] - ref[K]
    s = np.abs(b[I] - b[K])
    res = dict(B=B, B_e0_q99=B_e0, n_cal_mol=int(calmol.sum()),
               B_test_mol_coverage=float(np.mean(ab[d.portion.values == "TEST"] <= B)))
    rec = {}
    for T in ("P1", "P2", "P3"):
        tr, ca, te = masks(T, "TRAIN"), masks(T, "CAL"), masks(T, "TEST")
        theta, *_ = np.linalg.lstsq(PHI[tr], np.log(s[tr] + 0.1), rcond=None)
        sig = np.exp(PHI @ theta)
        r = s / sig
        qhat = conf_quantile(r[ca], a)
        dM2 = sig * qhat
        dM1 = np.full(len(s), float(np.quantile(s[ca], 1 - a)))
        dM1c = np.full(len(s), conf_quantile(s[ca], a))
        out = dict(n_train=int(tr.sum()), n_cal=int(ca.sum()), n_test=int(te.sum()), qhat=qhat,
                   theta=dict(zip(FEATURES, map(float, theta))), d_M1=float(dM1[0]), d_M1_conformal=float(dM1c[0]))
        cb = ClusterBoot(PAIRS.formula.values[te])
        sub = lambda x: x[te]
        for name, dd in (("M0", np.full(len(s), 2 * B)), ("M1", dM1), ("M1c", dM1c), ("M2", dM2)):
            cov = s <= dd
            cert = np.abs(dhat) > dd
            wrong = cert & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))
            new = cert & (np.abs(dhat) <= 2 * B)
            m = dict(coverage=rate_summary(sub(cov), np.ones(te.sum(), bool), cb),
                     R=describe(sub(dd) / (2 * B)),
                     n_cert=int(sub(cert).sum()), frac_cert=float(sub(cert).mean()),
                     n_new=int(sub(new).sum()), frac_new=float(sub(new).mean()),
                     fcr=rate_summary(sub(wrong), sub(cert), cb),
                     fcr_new=rate_summary(sub(wrong), sub(new), cb),
                     wrong_over_all=float(sub(wrong).mean()),
                     median_d=float(np.median(sub(dd))))
            if name == "M2":
                m["frac_new_ref_below_1kcal"] = float(np.mean(np.abs(sub(dref)[sub(new)]) < 1.0)) if sub(new).sum() else None
                m["frac_cert_ref_below_1kcal"] = float(np.mean(np.abs(sub(dref)[sub(cert)]) < 1.0)) if sub(cert).sum() else None
                m["cov_margin_1kcal"] = float(np.mean(sub(s) <= sub(dd) - 1.0))
                m["cov_margin_05kcal"] = float(np.mean(sub(s) <= sub(dd) - 0.5))
                # certified pairs whose edge fails (selection-conditional miscoverage)
                m["miscov_given_cert"] = rate_summary(sub(~cov), sub(cert), cb)
                m["miscov_given_notcert"] = rate_summary(sub(~cov), sub(~cert), cb)
                if full:
                    m["by_simbin"] = {}
                    for bi in range(3):
                        bm = PAIRS.simbin.values[te] == bi
                        m["by_simbin"][f"{BINS[bi]:.2f}-{min(BINS[bi+1],1):.2f}"] = dict(
                            coverage=rate_summary(sub(cov), bm, cb), fcr=rate_summary(sub(wrong), sub(cert) & bm, cb),
                            frac_new=float(np.mean(sub(new)[bm])) if bm.sum() else None,
                            median_R=float(np.median(sub(dd)[bm] / (2 * B))) if bm.sum() else None)
                    fam = PAIRS.family.values[te]
                    m["by_family"] = {f: dict(n=int((fam == f).sum()), coverage=float(np.mean(sub(cov)[fam == f])),
                                              median_R=float(np.median(sub(dd)[fam == f] / (2 * B))),
                                              frac_new=float(np.mean(sub(new)[fam == f])))
                                      for f in sorted(set(fam))}
            out[name] = m
        if T == "P1":
            rec = dict(s=s, dM2=dM2, dM1=dM1, dhat=dhat, dref=dref, sig=sig, r=r, B=B, theta=theta, qhat=qhat)
            out["M2_B_e0"] = dict(median_R=float(np.median(dM2[te] / (2 * B_e0))),
                                  frac_new=float(np.mean((np.abs(dhat) > dM2)[te] & (np.abs(dhat)[te] <= 2 * B_e0))),
                                  frac_cert_indep=float(np.mean(np.abs(dhat)[te] > 2 * B_e0)))
            if full:
                # Mondrian by similarity bin (M3)
                m3 = {}
                cov3 = np.zeros(len(s), bool); d3 = np.full(len(s), np.nan)
                for bi in range(3):
                    cb_ = ca & (PAIRS.simbin.values == bi)
                    qb = conf_quantile(r[cb_], a)
                    mb = PAIRS.simbin.values == bi
                    d3[mb] = sig[mb] * qb
                    m3[f"bin{bi}_qhat"] = qb; m3[f"bin{bi}_ncal"] = int(cb_.sum())
                cov3 = s <= d3
                for bi in range(3):
                    bm = PAIRS.simbin.values[te] == bi
                    m3[f"bin{bi}_coverage"] = rate_summary(cov3[te], bm, cb)
                m3["coverage"] = rate_summary(cov3[te], np.ones(te.sum(), bool), cb)
                m3["median_R"] = float(np.median(d3[te] / (2 * B)))
                out["M3"] = m3
                # U subset (molecules never in an E0 pair file)
                um = PAIRS.U.values[te]
                out["U"] = dict(n=int(um.sum()), coverage=rate_summary((s <= dM2)[te], um, cb),
                                fcr=rate_summary(((np.abs(dhat) > dM2) & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0)))[te], (np.abs(dhat) > dM2)[te] & um, cb))
                # G2 formula-disjoint
                g2 = PAIRS.portion.values == "TEST_G2"
                cb2 = ClusterBoot(PAIRS.formula.values[g2]) if g2.sum() else None
                if g2.sum():
                    certg = np.abs(dhat[g2]) > dM2[g2]
                    wr = certg & ~((np.sign(dhat[g2]) == np.sign(dref[g2])) & (dref[g2] != 0))
                    out["G2"] = dict(n=int(g2.sum()), n_formulas=int(len(set(PAIRS.formula.values[g2]))),
                                     coverage=rate_summary(s[g2] <= dM2[g2], np.ones(g2.sum(), bool), cb2),
                                     median_R=float(np.median(dM2[g2] / (2 * B))),
                                     frac_new=float(np.mean(certg & (np.abs(dhat[g2]) <= 2 * B))),
                                     fcr=rate_summary(wr, certg, cb2),
                                     B_coverage_G2_molecules=float(np.mean(ab[np.unique(np.r_[PAIRS.i.values[g2], PAIRS.k.values[g2]])] <= B)))
                else:
                    out["G2"] = dict(n=0)
                # LOFO
                lofo = {}
                famall = PAIRS.family.values
                for f in sorted(set(famall[te])):
                    tm = te & (famall == f)
                    if tm.sum() < 100:
                        continue
                    qf = conf_quantile(r[ca & (famall != f)], a)
                    lofo[f] = dict(n=int(tm.sum()), coverage=float(np.mean(s[tm] <= sig[tm] * qf)), qhat=qf)
                out["LOFO"] = lofo
                # G3 random pair split
                pool = np.where(ca | te)[0]
                rr = np.random.default_rng(E1SEED + 3)
                perm = rr.permutation(pool); h = len(perm) // 2
                qg3 = conf_quantile(r[perm[:h]], a)
                out["G3_random_pair_split"] = dict(n_cal=int(h), n_test=int(len(perm) - h),
                                                   coverage=float(np.mean(r[perm[h:]] <= qg3)))
        res[T] = out
    return res, rec


def graph_level(rec, a=ALPHA):
    """per-formula graphs of TEST P1 edges: per-edge alpha vs Bonferroni alpha/M_g"""
    te = masks("P1", "TEST")
    ca = masks("P1", "CAL")
    rc = np.sort(rec["r"][ca])
    ix = np.where(te)[0]
    forms = PAIRS.formula.values[ix]
    out = {"n_graphs": 0}
    res = dict(per_edge=dict(viol=[], wrong=[], cyc=[], nnew=0, ncert=0), bonf=dict(viol=[], wrong=[], cyc=[], nnew=0, ncert=0))
    sizes = []
    for f in sorted(set(forms)):
        e = ix[forms == f]
        M = len(e)
        if M < 2:
            continue
        sizes.append(M)
        for key, aa in (("per_edge", a), ("bonf", a / M)):
            k = conf_rank(len(rc), aa)
            q = rc[k - 1] if k <= len(rc) else np.inf
            dd = rec["sig"][e] * q
            s = rec["s"][e]; dh = rec["dhat"][e]; dr = rec["dref"][e]
            cert = np.abs(dh) > dd
            wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
            res[key]["viol"].append(bool((s > dd).any()))
            res[key]["wrong"].append(bool(wrong.any()))
            res[key]["ncert"] += int(cert.sum())
            res[key]["nnew"] += int((cert & (np.abs(dh) <= 2 * rec["B"])).sum())
            edges = [(PAIRS.i.values[j], PAIRS.k.values[j]) if dh[t] > 0 else (PAIRS.k.values[j], PAIRS.i.values[j])
                     for t, j in enumerate(e) if cert[t]]
            nodes = set(PAIRS.i.values[e]) | set(PAIRS.k.values[e])
            res[key]["cyc"].append(has_cycle(nodes, edges))
    out["n_graphs"] = len(sizes)
    out["edges_per_graph"] = describe(sizes) if sizes else {}
    ntest = int(te.sum())
    for key in res:
        v = np.array(res[key]["viol"]); w = np.array(res[key]["wrong"])
        cbg = ClusterBoot(np.arange(len(v)))
        one = np.ones(len(v), bool)
        out[key] = dict(frac_graphs_any_violation=rate_summary(v, one, cbg),
                        frac_graphs_any_wrong_cert=rate_summary(w, one, cbg),
                        n_graphs_with_cycle=int(np.sum(res[key]["cyc"])),
                        n_cert=res[key]["ncert"], n_new=res[key]["nnew"],
                        frac_new_of_test_P1=res[key]["nnew"] / ntest)
    return out


def adversarial(rec):
    te = np.where(masks("P1", "TEST"))[0]
    dd = rec["dM2"][te]
    sel = te[(PAIRS.tanimoto.values[te] >= 0.55) & (dd < np.median(dd))]
    s, dM = rec["s"][sel], rec["dM2"][sel]
    viol = s > dM
    o = np.argsort(-(s / dM))[:15]
    top = [dict(smiles_i=PAIRS.smiles_i.values[j], smiles_k=PAIRS.smiles_k.values[j], tanimoto=float(PAIRS.tanimoto.values[j]),
                s=float(rec["s"][j]), d=float(rec["dM2"][j]), ratio=float(rec["s"][j] / rec["dM2"][j]),
                d_rings=float(PAIRS.d_rings.values[j]), d_arom=float(PAIRS.d_arom.values[j]), d_bonds=float(PAIRS.d_bonds.values[j]),
                d_hb=float(PAIRS.d_hb.values[j]), same_scaffold=bool(PAIRS.same_scaffold.values[j]))
           for j in sel[o]]
    return dict(n_selected=int(len(sel)), violation_rate=float(viol.mean()) if len(sel) else None,
                n_violations=int(viol.sum()), top=top)


def shift():
    ca, te = masks("P1", "CAL"), masks("P1", "TEST")
    smd = {}
    for c in FEATURES[1:]:
        x, y = PAIRS[c].values[ca], PAIRS[c].values[te]
        sd = np.sqrt(0.5 * (x.var() + y.var()))
        smd[c] = float((y.mean() - x.mean()) / sd) if sd > 0 else 0.0
    fam = lambda m: PAIRS.family.values[m]
    fams = sorted(set(PAIRS.family.values))
    fc = {f: float(np.mean(fam(ca) == f)) for f in fams}; ft = {f: float(np.mean(fam(te) == f)) for f in fams}
    tv = 0.5 * sum(abs(fc[f] - ft[f]) for f in fams)
    hv = lambda p: d.heavy.values[d.portion.values == p]
    return dict(smd_features=smd, family_share_cal=fc, family_share_test=ft, family_TV=float(tv),
                heavy_mean_cal=float(hv("CAL").mean()), heavy_mean_test=float(hv("TEST").mean()),
                test_P1_formula_in_fit_sets=float(np.mean([f in fit_forms for f in PAIRS.formula.values[te]])))


def dependence():
    out = {}
    for p in ("CAL", "TEST"):
        for T in ("P1", "P2", "P3"):
            m = masks(T, p)
            mol = np.r_[PAIRS.i.values[m], PAIRS.k.values[m]]
            cnt = pd.Series(mol).value_counts()
            out[f"{p}_{T}"] = dict(n_pairs=int(m.sum()), n_unique_molecules=int(len(cnt)),
                                   participation_max=int(cnt.max()), frac_molecules_in_ge2_pairs=float(np.mean(cnt >= 2)),
                                   n_formula_clusters=int(len(set(PAIRS.formula.values[m]))),
                                   pairs_per_cluster=describe(pd.Series(PAIRS.formula.values[m]).value_counts().values))
    return out


RESULT = dict(mode=MODE, protocol="E1_PROTOCOL.md", alpha=ALPHA, seed=E1SEED, features=FEATURES, leakage=LEAK,
              env=dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, rdkit=rdBase.rdkitVersion),
              data_sha256={f: hashlib.sha256(open(E0 + f, "rb").read()).hexdigest() for f in ("qm9_molecules.csv", "qm9_pairs.csv")},
              portions={p: int((d.portion == p).sum()) for p in ("TRAIN", "CAL", "TEST")},
              pair_counts={f"{a}|{b}": int(n) for (a, b), n in PAIRS.groupby(["portion", "type"]).size().items()},
              dependence=dependence(), shift=shift(), levels={})
RECS = {}
for lv in PRIMARY + SECONDARY:
    b = d["b_" + lv].values.astype(float)
    trm = d.portion.values == "TRAIN"
    coef, *_ = np.linalg.lstsq(XB[trm], b[trm], rcond=None)
    bc = b - XB @ coef
    prim = lv in PRIMARY
    r, rec = evaluate(bc, lv, full=prim)
    L = dict(corrected=r, comp_coef=dict(zip(COMP, map(float, coef))))
    if prim:
        L["raw"], _ = evaluate(b, lv, full=False)
        L["graph"] = graph_level(rec)
        L["adversarial"] = adversarial(rec)
        L["alpha_grid"] = {}
        for aa in ALPHA_GRID:
            ra, _ = evaluate(bc, lv, a=aa, full=False)
            p1 = ra["P1"]["M2"]
            L["alpha_grid"][str(aa)] = dict(coverage=p1["coverage"]["est"], cov_lo=p1["coverage"]["clu_lo"], median_R=p1["R"]["median"],
                                           frac_new=p1["frac_new"], fcr=p1["fcr"]["est"], n_cert=p1["n_cert"],
                                           M0_frac_cert=ra["P1"]["M0"]["frac_cert"], M0_fcr=ra["P1"]["M0"]["fcr"]["est"])
        # power at the effective sample size of P1 M2 coverage
        cv = r["P1"]["M2"]["coverage"]
        neff = cv.get("n_eff", cv["n"])
        L["power"] = dict(n=cv["n"], n_eff=neff, power_090=power_binom(neff, 0.95, 0.90), power_085=power_binom(neff, 0.95, 0.85),
                          power_093=power_binom(neff, 0.95, 0.93))
        RECS[lv] = rec
    RESULT["levels"][lv] = L
    print(lv, "done", flush=True)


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
open(f"results/e1_qm9_{MODE}.json", "w").write(txt)
if MODE == "final":
    te = (PAIRS.portion.values != "TRAIN")
    out = PAIRS.loc[te, ["i", "k", "type", "portion", "formula", "family", "tanimoto", "U"]].copy()
    for lv, rec in RECS.items():
        out["s_" + lv] = rec["s"][te]; out["d_" + lv] = rec["dM2"][te]; out["dhat_" + lv] = rec["dhat"][te]; out["dref_" + lv] = rec["dref"][te]
    out.to_csv("results/e1_qm9_final_pairs.csv.gz", index=False, float_format="%.5f")
    with open("results/run_log.txt", "a") as fh:
        fh.write(f"{datetime.datetime.utcnow().isoformat()}Z e1_qm9.py --final sha256(json)={hashlib.sha256(txt.encode()).hexdigest()}\n")
print("wrote", MODE, hashlib.sha256(txt.encode()).hexdigest())
