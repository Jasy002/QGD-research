"""E0 analysis for GMTKN55 (items = reactions / relative energies). Protocol sections 5-10.
Writes results/gmtkn55_results.json, results/gmtkn55_sweep.csv, results/gmtkn55_pairs_test_primary.csv"""
import json, numpy as np, pandas as pd
from scipy.stats import spearmanr
from e0_stats import *
It = pd.read_csv("data/gmtkn55_items.csv")
P = pd.read_csv("data/gmtkn55_pairs.csv")
Dv = pd.read_csv("data/gmtkn55_deviations.csv")
Dv["item"] = Dv.subset + ":" + Dv.rxn.astype(str)
item_ix = {it: j for j, it in enumerate(It.item)}
cal = (It.split == "cal").values
sub = It.subset.values
subs = np.unique(sub)
sub_ix = np.array([np.searchsorted(subs, s) for s in sub])
refv = It.ref.values
PRIMARY = [("PBE", "D3(BJ)"), ("TPSS", "D3(BJ)"), ("B3LYP", "D3(BJ)"), ("PBE0", "D3(BJ)"), ("B2PLYP", "D3(BJ)")]
SENS = [(f, "without") for f, _ in PRIMARY]
Pt = P[P.split == "test"].reset_index(drop=True)
Pc = P[P.split == "cal"].reset_index(drop=True)
si, sk = sub_ix[Pt.i.values], sub_ix[Pt.k.values]
LOG125 = np.log(1.25)
crosscat = (Pt.hier == "X").values
Dscale = crosscat & (Pt.scale_logratio.values <= LOG125)
meanscale = np.log10(np.maximum(0.5 * (np.abs(refv[Pt.i.values]) + np.abs(refv[Pt.k.values])), 1e-3))
rng0 = np.random.default_rng(SEED)
W = rng0.multinomial(len(subs), np.ones(len(subs)) / len(subs), size=NBOOT).astype(float)  # subset multiplicities

def bias_vector(f, v):
    x = Dv[(Dv.functional == f) & (Dv.variant == v)]
    b = np.full(len(It), np.nan)
    b[[item_ix[t] for t in x.item]] = x.dev.values
    return b

def matched_weights(maskA, maskD):
    """post-hoc: weights for D pairs so their mean-scale histogram matches that of A pairs"""
    bins = np.arange(-3, 3.01, 0.1)
    hA, _ = np.histogram(meanscale[maskA], bins); hD, _ = np.histogram(meanscale[maskD], bins)
    ratio = np.where(hD > 0, hA / np.maximum(hD, 1), 0)
    idx = np.clip(np.digitize(meanscale, bins) - 1, 0, len(bins) - 2)
    return ratio[idx]

def ratio_boot(db, maskA, maskD, wD=None):
    a_ord = np.argsort(db[maskA]); a_v = db[maskA][a_ord]; a_s = si[maskA][a_ord]
    d_ord = np.argsort(db[maskD]); d_v = db[maskD][d_ord]; d_s = si[maskD][d_ord]; d_k = sk[maskD][d_ord]
    wd0 = np.ones(len(d_v)) if wD is None else wD[maskD][d_ord]
    est = wmedian_sorted(a_v, np.ones(len(a_v))) / wmedian_sorted(d_v, wd0)
    bs = np.array([wmedian_sorted(a_v, w[a_s]) / wmedian_sorted(d_v, wd0 * w[d_s] * w[d_k]) for w in W])
    bs = bs[np.isfinite(bs)]
    return float(est), float(np.quantile(bs, .025)), float(np.quantile(bs, .975))

def spearman_boot(sim, db, nb=200):
    est = spearmanr(sim, db).statistic
    out = []
    for w in W[:nb]:
        keep = (w[si] > 0) & (w[sk] > 0)
        out.append(spearmanr(sim[keep], db[keep]).statistic)
    return float(est), float(np.quantile(out, .025)), float(np.quantile(out, .975))

def level(f, v, full=True):
    b = bias_vector(f, v)
    ab = np.abs(b)
    Bg = {"q99": q(ab[cal], .99), "q95": q(ab[cal], .95), "max": float(np.nanmax(ab[cal]))}
    Bf = {}
    for s in subs:
        m = cal & (sub == s)
        Bf[s] = float(np.nanmax(ab[m])) if m.sum() < 20 else q(ab[m], .99)
    Bfi = np.array([Bf[s] for s in sub])
    db = np.abs(b[Pt.i.values] - b[Pt.k.values])
    dbc = np.abs(b[Pc.i.values] - b[Pc.k.values])
    A = (Pt.hier == "A").values; Bm = (Pt.hier == "B").values; C = (Pt.hier == "C").values; D = np.ones(len(Pt), bool)
    Acal = (Pc.hier == "A").values
    dA = q(dbc[Acal], .95); dA99 = q(dbc[Acal], .99)
    loc = Bfi[Pt.i.values] + Bfi[Pt.k.values]
    res = dict(level=f + "-" + v, B_q99=Bg["q99"], B_q95=Bg["q95"], B_max=Bg["max"],
               test_coverage_B_q99=float(np.mean(ab[~cal] <= Bg["q99"])), d_A=dA, d_A_q99=dA99,
               tau_g=dA / (2 * Bg["q99"]), tau_g_Bmax=dA / (2 * Bg["max"]), tau_g_q99edge=dA99 / (2 * Bg["q99"]),
               tau_l=float(np.median(dA / loc[A])), coverage=float(np.mean(db[A] <= dA)), coverage_q99edge=float(np.mean(db[A] <= dA99)))
    R = ratio_boot(db, A, D); res.update(R_A=R[0], R_A_lo=R[1], R_A_hi=R[2])
    Rs = ratio_boot(db, A, Dscale); res.update(R_scale=Rs[0], R_scale_lo=Rs[1], R_scale_hi=Rs[2])
    if not full:
        return res, b, db
    wm = matched_weights(A, crosscat)
    Rm = ratio_boot(db, A, crosscat, wD=wm); res.update(posthoc_R_scale_level_matched=Rm[0], posthoc_R_scale_level_matched_lo=Rm[1], posthoc_R_scale_level_matched_hi=Rm[2])
    # within-subset scale-matched: A vs B pairs inside the same subset
    RB = ratio_boot(db, A, Bm); res.update(R_A_vs_B=RB[0], R_A_vs_B_lo=RB[1], R_A_vs_B_hi=RB[2])
    RC = ratio_boot(db, Bm | A, C); res.update(R_samesubset_vs_samecat=RC[0])
    rho = db / (2 * Bg["q99"]); rl = db / loc
    res["groups"] = {g: describe(db[m]) for g, m in (("A", A), ("B", Bm), ("C", C), ("D", D), ("D_scale", Dscale))}
    res["rho"] = {g: describe(rho[m]) for g, m in (("A", A), ("B", Bm), ("C", C), ("D", D), ("D_scale", Dscale))}
    res["rho_loc"] = {g: describe(rl[m]) for g, m in (("A", A), ("B", Bm), ("C", C), ("D", D), ("D_scale", Dscale))}
    res["cliffs_A_vs_D"] = cliffs_delta(db[A], db[D])
    hcode = Pt.hier.map({"A": 3, "B": 2, "C": 1, "X": 0}).values
    res["metrics"] = {}
    for met, sim in (("hierarchy", hcode), ("jaccard", Pt.jaccard.values), ("composition_cosine", Pt.comp_cos.values)):
        top = sim >= np.quantile(sim, 0.99) if met != "hierarchy" else A
        if met == "jaccard":
            top = sim > 0   # >99% of pairs have Jaccard 0: "top" = any shared species
        rr = ratio_boot(db, top, D)
        sp = spearman_boot(sim, db)
        res["metrics"][met] = dict(n_top=int(top.sum()), R=rr[0], R_lo=rr[1], R_hi=rr[2], spearman=sp[0], spearman_lo=sp[1], spearman_hi=sp[2])
    # composition similarity *within the same category but different subset* (is it more than family membership?)
    # families
    fams = {}
    for s in subs:
        a = A & (Pt.subset_i.values == s) if "subset_i" in Pt else A & (sub[Pt.i.values] == s)
        dd = (sub[Pt.i.values] == s) | (sub[Pt.k.values] == s)
        n = int(a.sum())
        # local-envelope comparison inside the family
        fams[s] = dict(category=It.category[It.subset == s].iloc[0], nA=n, nB=int((Bm & (sub[Pt.i.values] == s)).sum()),
                       medA=float(np.median(db[a])) if n else np.nan, medD=float(np.median(db[dd])),
                       R_A=float(np.median(db[a]) / np.median(db[dd])) if n >= 30 else np.nan,
                       R_A_vs_B=float(np.median(db[a]) / np.median(db[Bm & (sub[Pt.i.values] == s)])) if n >= 30 and (Bm & (sub[Pt.i.values] == s)).sum() >= 30 else np.nan,
                       B_f=Bf[s], tau_l_f=float(np.median(dA / loc[a])) if n else np.nan,
                       median_rho_loc_A=float(np.median(rl[a])) if n else np.nan,
                       LOFO_R_A=float(np.median(db[A & ~dd]) / np.median(db[~dd])))
        # leave-subset-out calibration of the edge bound
        cmask = Acal & (sub[Pc.i.values] != s)
        dL = q(dbc[cmask], .95)
        fams[s]["LOSO_d_A"] = dL
        fams[s]["LOSO_coverage"] = float(np.mean(db[a] <= dL)) if n else np.nan
    res["families"] = fams
    # pooled leave-subset-out coverage
    cov = [(fams[s]["LOSO_coverage"], fams[s]["nA"]) for s in subs if fams[s]["nA"] > 0]
    res["LOSO_coverage_pooled"] = float(sum(c * n for c, n in cov) / sum(n for _, n in cov))
    # size / energy regimes
    na = It.natoms_gross.values
    qa = np.quantile(na, [1 / 3, 2 / 3])
    sb = np.digitize(0.5 * (na[Pt.i.values] + na[Pt.k.values]), qa)
    res["size"] = {str(t): dict(nA=int((A & (sb == t)).sum()), R_A=float(np.median(db[A & (sb == t)]) / np.median(db[D & (sb == t)])) if (A & (sb == t)).sum() >= 30 else np.nan) for t in range(3)}
    qe = np.quantile(np.abs(refv), [.25, .5, .75])
    eb = np.digitize(0.5 * (np.abs(refv[Pt.i.values]) + np.abs(refv[Pt.k.values])), qe)
    res["energy_scale"] = {str(t): dict(nA=int((A & (eb == t)).sum()), R_A=float(np.median(db[A & (eb == t)]) / np.median(db[D & (eb == t)])) if (A & (eb == t)).sum() >= 30 else np.nan) for t in range(4)}
    # outliers
    med = np.nanmedian(b[cal]); mad = np.nanmedian(np.abs(b[cal] - med))
    fl = np.abs(0.6745 * (b - med) / mad) > 5
    keep = ~fl[Pt.i.values] & ~fl[Pt.k.values]
    thr = q(db[D], .75) + 3 * (q(db[D], .75) - q(db[D], .25))
    res["outliers"] = dict(n_flagged_items=int(fl.sum()), R_A_minus_flagged_items=float(np.median(db[A & keep]) / np.median(db[D & keep])),
                           R_scale_minus_flagged_items=float(np.median(db[A & keep]) / np.median(db[Dscale & keep])),
                           pair_threshold=thr, frac_A_flagged=float(np.mean(db[A] > thr)),
                           R_A_minus_flagged_pairs=float(np.median(db[A & (db <= thr)]) / np.median(db[D & (db <= thr)])))
    # decision impact
    gap = np.abs(refv[Pt.i.values] - refv[Pt.k.values])[A]
    viol = db[A] > dA
    bg = 2 * Bg["q99"]; bl = loc[A]
    newly_g = (gap > dA) & (gap <= bg); newly_l = (gap > dA) & (gap <= bl)
    res["decision"] = dict(n=int(A.sum()), median_gap=float(np.median(gap)), cert_indep_global=float(np.mean(gap > bg)), cert_indep_local=float(np.mean(gap > bl)),
                           cert_edge=float(np.mean(gap > dA)), newly_vs_global=float(np.mean(newly_g)), newly_vs_local=float(np.mean(newly_l)),
                           wrong_among_newly_global=float(np.mean(viol[newly_g])) if newly_g.any() else np.nan,
                           wrong_among_newly_local=float(np.mean(viol[newly_l])) if newly_l.any() else np.nan,
                           edge_violation_rate=float(np.mean(viol)))
    return res, b, db

out = {}
prim_rows = []
for f, v in PRIMARY + SENS:
    r, b, db = level(f, v)
    out[f + "-" + v] = r
    if (f, v) in PRIMARY:
        prim_rows.append(pd.DataFrame(dict(dataset="GMTKN55", level=f + "-" + v, item_i=It.item.values[Pt.i], item_k=It.item.values[Pt.k],
                                           subset_i=sub[Pt.i], subset_k=sub[Pt.k], relation=Pt.hier.map({"A": "A same subset+shared species", "B": "B same subset", "C": "C same category", "X": "different category"}),
                                           jaccard=Pt.jaccard, composition_cosine=Pt.comp_cos, b_i=b[Pt.i], b_k=b[Pt.k], abs_diff_bias=db,
                                           rho=db / (2 * r["B_q99"]))))
    print(f, v, "done", flush=True)
# fidelity stability of pairwise differential bias across primary levels (A pairs)
A = (Pt.hier == "A").values
mat = {}
for f, v in PRIMARY:
    b = bias_vector(f, v); mat[f] = (b[Pt.i.values] - b[Pt.k.values])[A]
names = list(mat)
out["fidelity_stability_spearman_absdiff_A"] = {a: {c: float(spearmanr(np.abs(mat[a]), np.abs(mat[c])).statistic) for c in names} for a in names}
out["fidelity_stability_pearson_signed_A"] = {a: {c: float(np.corrcoef(mat[a], mat[c])[0, 1]) for c in names} for a in names}
json.dump(out, open("results/gmtkn55_results.json", "w"), indent=1, default=float)
pd.concat(prim_rows).to_csv("results/gmtkn55_pairs_test_primary.csv", index=False, float_format="%.4f")
# descriptive sweep over all functional/variant combinations
rows = []
combos = Dv.groupby(["functional", "variant"]).size().index
for f, v in combos:
    b = bias_vector(f, v)
    if np.isnan(b).mean() > 0.01:
        continue
    r, _, _ = level(f, v, full=False)
    rows.append(dict(functional=f, variant=v, B_q99=r["B_q99"], d_A=r["d_A"], tau_g=r["tau_g"], tau_l=r["tau_l"], coverage=r["coverage"], R_A=r["R_A"], R_A_hi=r["R_A_hi"], R_scale=r["R_scale"], R_scale_hi=r["R_scale_hi"]))
pd.DataFrame(rows).to_csv("results/gmtkn55_sweep.csv", index=False)
print("sweep", len(rows))
