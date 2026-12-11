"""E0 analysis for MultiXC-QM9 vs G4(MP2). Writes results/qm9_*.csv|json. Protocol sections 5-10."""
import json, numpy as np, pandas as pd
from scipy.stats import spearmanr
from e0_stats import *
d = pd.read_csv("data/qm9_molecules.csv")
P = pd.read_csv("data/qm9_pairs.csv")
PRIMARY = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
SECONDARY = ["MP2/6-31G(d)", "CCSD(T)/6-31G(d)"]
cal = (d.split == "cal").values
fam = d.family.values
X = d[["nC", "nH", "nN", "nO", "nF"]].values.astype(float)
ref = d.ref_AE.values

def envelopes(b):
    ab = np.abs(b)
    Bg = {"q99": q(ab[cal], .99), "q95": q(ab[cal], .95), "max": float(ab[cal].max())}
    Bf = {}
    for f in np.unique(fam):
        m = cal & (fam == f)
        if m.sum() == 0:
            continue   # no calibration molecule in this family: global envelope is used
        Bf[f] = float(ab[m].max()) if m.sum() < 20 else q(ab[m], .99)
    Bfi = np.array([Bf.get(f, Bg["q99"]) for f in fam])
    return Bg, Bf, Bfi

def flag_items(b):
    med = np.median(b[cal]); mad = np.median(np.abs(b[cal] - med))
    return np.abs(0.6745 * (b - med) / mad) > 5

def level_analysis(name, b, metrics=("Morgan", "MACCS", "Descriptor"), full=True):
    Bg, Bf, Bfi = envelopes(b)
    res = {"level": name, "B_q99": Bg["q99"], "B_q95": Bg["q95"], "B_max": Bg["max"],
           "test_coverage_B_q99": float(np.mean(np.abs(b[~cal]) <= Bg["q99"]))}
    Pl = P.copy()
    Pl["db"] = np.abs(b[Pl.i.values] - b[Pl.k.values])
    Pl["rho"] = Pl.db / (2 * Bg["q99"])
    Pl["rho_loc"] = Pl.db / (Bfi[Pl.i.values] + Bfi[Pl.k.values])
    Pl["gap"] = np.abs(ref[Pl.i.values] - ref[Pl.k.values])
    for met in metrics:
        c = Pl[(Pl.split == "cal") & (Pl.metric == met)]
        t = Pl[(Pl.split == "test") & (Pl.metric == met)]
        dA = q(c[c.group == "A"].db.values, .95)
        dA99 = q(c[c.group == "A"].db.values, .99)
        tA = t[t.group == "A"]
        A_by = dict(zip(tA.i, tA.db)); D_by = dict(zip(t[t.group == "D"].i, t[t.group == "D"].db))
        R, lo, hi, n = boot_ratio_anchor(A_by, D_by)
        tt = t[t.group.isin(list("ABCD"))]
        sp = boot_spearman_anchor(tt.i.values, tt.similarity.values, tt.db.values, nboot=500) if full or met == "Morgan" else (np.nan,) * 3
        res[met] = dict(d_A=dA, d_A_q99=dA99, tau_g_q99edge=dA99 / (2 * Bg["q99"]), coverage_q99edge=float(np.mean(tA.db <= dA99)), tau_g=dA / (2 * Bg["q99"]), tau_g_Bmax=dA / (2 * Bg["max"]), tau_g_Bq95=dA / (2 * Bg["q95"]),
                        tau_l=float(np.median(dA / (Bfi[tA.i.values] + Bfi[tA.k.values]))),
                        coverage=float(np.mean(tA.db <= dA)), R_A=R, R_A_lo=lo, R_A_hi=hi, n_anchor=n,
                        spearman=sp[0], spearman_lo=sp[1], spearman_hi=sp[2],
                        cliffs_A_vs_D=cliffs_delta(tA.db.values, t[t.group == "D"].db.values),
                        groups={g: describe(t[t.group == g].db.values) for g in ["A", "B", "C", "D", "A_iso", "C_iso", "D_iso"] if (t.group == g).any()},
                        rho={g: describe(t[t.group == g].rho.values) for g in ["A", "B", "C", "D", "A_iso", "D_iso"] if (t.group == g).any()},
                        rho_loc={g: describe(t[t.group == g].rho_loc.values) for g in ["A", "B", "C", "D", "A_iso", "D_iso"] if (t.group == g).any()})
    t = Pl[(Pl.split == "test") & (Pl.metric == "Morgan")]
    c = Pl[(Pl.split == "cal") & (Pl.metric == "Morgan")]
    ai = t[t.group == "A_iso"]; di = t[t.group == "D_iso"]; ci = t[t.group == "C_iso"]
    Ri = boot_ratio_anchor(dict(zip(ai.i, ai.db)), dict(zip(di.i, di.db)))
    Ric = boot_ratio_anchor(dict(zip(ai.i, ai.db)), dict(zip(ci.i, ci.db)))
    dAiso = q(c[c.group == "A_iso"].db.values, .95)
    dAiso99 = q(c[c.group == "A_iso"].db.values, .99)
    res["iso"] = dict(d_Aiso_q99=dAiso99, tau_g_iso_q99edge=dAiso99 / (2 * Bg["q99"]), coverage_iso_q99edge=float(np.mean(ai.db <= dAiso99)),
                      tau_l_iso=float(np.median(dAiso / (Bfi[ai.i.values] + Bfi[ai.k.values]))),R_iso=Ri[0], R_iso_lo=Ri[1], R_iso_hi=Ri[2], n=Ri[3], R_iso_vs_least=Ric[0], R_iso_vs_least_lo=Ric[1], R_iso_vs_least_hi=Ric[2],
                      d_Aiso=dAiso, tau_g_iso=dAiso / (2 * Bg["q99"]), coverage_iso=float(np.mean(ai.db <= dAiso)))
    if not full:
        return res, Pl
    # isomer-restricted Spearman (composition held fixed)
    ti = t[t.group.isin(["A_iso", "C_iso", "D_iso"])]
    res["iso"]["spearman"] = boot_spearman_anchor(ti.i.values, ti.similarity.values, ti.db.values, nboot=500)
    # families (anchor family), LOFO, size and energy-scale regimes (Morgan)
    tA = t[t.group == "A"]; tD = t[t.group == "D"]
    famres = {}
    for f in np.unique(fam):
        a = tA[fam[tA.i.values] == f]; dd = tD[fam[tD.i.values] == f]
        ia = ai[fam[ai.i.values] == f]; idd = di[fam[di.i.values] == f]
        famres[f] = dict(nA=len(a), R_A=float(np.median(a.db) / np.median(dd.db)) if len(a) >= 30 and len(dd) >= 30 else np.nan,
                         medA=float(np.median(a.db)) if len(a) else np.nan, medD=float(np.median(dd.db)) if len(dd) else np.nan,
                         R_iso=float(np.median(ia.db) / np.median(idd.db)) if len(ia) >= 30 else np.nan, n_iso=len(ia),
                         B_f=Bf.get(f, np.nan))
        m = fam[tA.i.values] != f; m2 = fam[tD.i.values] != f
        famres[f]["LOFO_R_A"] = float(np.median(tA.db[m]) / np.median(tD.db[m2]))
        cA = c[(c.group == "A") & (fam[c.i.values] != f)]
        famres[f]["LOFO_coverage"] = float(np.mean(a.db <= q(cA.db.values, .95))) if len(a) else np.nan
        cI = c[(c.group == "A_iso") & (fam[c.i.values] != f)]
        famres[f]["LOFO_coverage_iso"] = float(np.mean(ia.db <= q(cI.db.values, .95))) if len(ia) else np.nan
    res["families"] = famres
    heavy = d.heavy.values
    res["size"] = {str(h): dict(nA=int((heavy[tA.i.values] == h).sum()),
                                R_A=float(np.median(tA.db[heavy[tA.i.values] == h]) / np.median(tD.db[heavy[tD.i.values] == h])) if (heavy[tA.i.values] == h).sum() >= 30 else np.nan,
                                R_iso=float(np.median(ai.db[heavy[ai.i.values] == h]) / np.median(di.db[heavy[di.i.values] == h])) if (heavy[ai.i.values] == h).sum() >= 30 else np.nan)
                   for h in range(1, 10)}
    qs = np.quantile(ref[cal], [.25, .5, .75])
    ebin = np.digitize(ref, qs)
    res["energy_scale"] = {str(e): dict(nA=int((ebin[tA.i.values] == e).sum()),
                                        R_A=float(np.median(tA.db[ebin[tA.i.values] == e]) / np.median(tD.db[ebin[tD.i.values] == e])),
                                        R_iso=float(np.median(ai.db[ebin[ai.i.values] == e]) / np.median(di.db[ebin[di.i.values] == e])))
                           for e in range(4)}
    # outlier sensitivity
    fl = flag_items(b)
    keep = lambda df: df[~fl[df.i.values] & ~fl[df.k.values]]
    res["outliers"] = dict(n_flagged=int(fl.sum()))
    A2, D2 = keep(tA), keep(tD)
    res["outliers"]["R_A_minus_flagged_items"] = float(np.median(A2.db) / np.median(D2.db))
    res["outliers"]["R_iso_minus_flagged_items"] = float(np.median(keep(ai).db) / np.median(keep(di).db))
    thr = q(tD.db.values, .75) + 3 * (q(tD.db.values, .75) - q(tD.db.values, .25))
    res["outliers"]["pair_threshold"] = thr
    res["outliers"]["R_A_minus_flagged_pairs"] = float(np.median(tA.db[tA.db <= thr]) / np.median(tD.db[tD.db <= thr]))
    res["outliers"]["frac_A_pairs_flagged"] = float(np.mean(tA.db > thr))
    # decision impact (section 10)
    dA = res["Morgan"]["d_A"]
    di_ = {}
    for lab, df, dd in (("A", tA, dA), ("A_iso", ai, dAiso)):
        bnd_g = 2 * Bg["q99"]; bnd_l = Bfi[df.i.values] + Bfi[df.k.values]
        gap = df.gap.values; viol = df.db.values > dd
        di_[lab] = dict(n=len(df), d=dd, twoB=bnd_g, median_gap=float(np.median(gap)),
                        cert_indep_global=float(np.mean(gap > bnd_g)), cert_indep_local=float(np.mean(gap > bnd_l)),
                        cert_edge=float(np.mean(gap > dd)),
                        newly_vs_global=float(np.mean((gap > dd) & (gap <= bnd_g))),
                        newly_vs_local=float(np.mean((gap > dd) & (gap <= bnd_l))),
                        wrong_among_newly_global=float(np.mean(viol[(gap > dd) & (gap <= bnd_g)])) if ((gap > dd) & (gap <= bnd_g)).any() else np.nan,
                        edge_violation_rate=float(np.mean(viol)))
    res["decision"] = di_
    return res, Pl

out = {}
pair_rows = []
for lv in PRIMARY + SECONDARY:
    b = d["b_" + lv].values
    r, Pl = level_analysis(lv, b)
    out[lv] = r
    tt = Pl[Pl.split == "test"]
    pair_rows.append(pd.DataFrame(dict(dataset="MultiXC-QM9", level=lv, molecule_i=d["index"].values[tt.i], molecule_k=d["index"].values[tt.k],
                                       smiles_i=d.can.values[tt.i], smiles_k=d.can.values[tt.k], similarity_metric=tt.metric, similarity_score=tt.similarity,
                                       morgan_tanimoto=tt.morgan_sim, group=tt.group,
                                       family_i=fam[tt.i], family_k=fam[tt.k], same_formula=d.chemformula.values[tt.i] == d.chemformula.values[tt.k],
                                       b_i=d["b_" + lv].values[tt.i], b_k=d["b_" + lv].values[tt.k], abs_diff_bias=tt.db, rho=tt.rho, rho_loc=tt.rho_loc)))
    print(lv, "done", flush=True)
# ZPE sensitivity
out["ZPE_unscaled_sensitivity"] = {}
for lv in PRIMARY:
    b = d["bU_" + lv].values
    r, _ = level_analysis(lv, b, metrics=("Morgan",), full=False)
    out["ZPE_unscaled_sensitivity"][lv] = dict(tau_g=r["Morgan"]["tau_g"], R_A=r["Morgan"]["R_A"], R_iso=r["iso"]["R_iso"])
# POST-HOC (deviation, labelled): composition-corrected residual bias, atom-additive fit on calibration molecules only
out["posthoc_composition_corrected"] = {}
for lv in PRIMARY + SECONDARY:
    b = d["b_" + lv].values
    coef, *_ = np.linalg.lstsq(X[cal], b[cal], rcond=None)
    r, _ = level_analysis(lv + " [atom-corrected]", b - X @ coef, metrics=("Morgan", "MACCS", "Descriptor"), full=True)
    r["atom_coef_CHNOF"] = coef.tolist()
    out["posthoc_composition_corrected"][lv] = r
    print(lv, "corrected done", flush=True)
# POST-HOC (deviation, labelled): bond-additive correction (atom counts + bond-type counts + rings), calibration molecules only
XB = d[["nC", "nH", "nN", "nO", "nF", "b1", "b2", "b3", "ba", "rings"]].values.astype(float)
out["posthoc_bond_additive_corrected"] = {}
for lv in PRIMARY + SECONDARY:
    b = d["b_" + lv].values
    coef, *_ = np.linalg.lstsq(XB[cal], b[cal], rcond=None)
    r, _ = level_analysis(lv + " [bond-additive-corrected]", b - XB @ coef, metrics=("Morgan", "MACCS", "Descriptor"), full=True)
    out["posthoc_bond_additive_corrected"][lv] = r
    print(lv, "BAC done", flush=True)
pp = pd.concat(pair_rows)
pp[pp.level.isin(["PBE/DZP", "B3LYP/TZP"])].to_csv("results/qm9_pairs_test_PBE-DZP_B3LYP-TZP.csv", index=False, float_format="%.3f")
pp.to_csv("results/qm9_pairs_test_primary.csv.gz", index=False, float_format="%.4f")
json.dump(out, open("results/qm9_results.json", "w"), indent=1, default=float)
