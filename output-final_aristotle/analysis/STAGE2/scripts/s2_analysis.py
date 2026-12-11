"""STAGE 2 pre-specified analysis (protocol sections 7-13). Reads results/main, results/lowdata, s2_fixhp.json,
s2_fs1_recorded_model_shots.json; writes results/s2_summary.json and results/s2_tables.md; applies the section-13
status mapping mechanically.  usage (repo root): python analysis/STAGE2/scripts/s2_analysis.py"""
import os, sys, json, glob, re
import numpy as np
from scipy.stats import wilcoxon, spearmanr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_common as S

DELTA = 15
REPS = ["C11", "ND24", "U0", "MF", "Q", "C11+Q", "C11+MF", "C11+U0"]
PRIMARY = [("P1", "C11+Q", "C11"), ("P2", "C11+Q", "C11+MF"), ("P3", "C11+Q", "C11+U0"), ("P4", "Q", "C11"),
           ("P5", "Q", "MF"), ("P6", "Q", "U0"), ("P7", "U0", "ND24"), ("P8", "MF", "U0")]
IND, LDD = os.path.join(S.RES, "main"), os.path.join(S.RES, "lowdata")
C, ns, d, por, E, F, N, bc = S.load_all()
te = C["m_te"]
G_te = E.graph.values[te]
ug, ginv = np.unique(G_te, return_inverse=True)
NG = len(ug)
I_te = E.i.values[te]


def holm(ps):
    ps = np.asarray(ps, float); o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(o):
        run = max(run, min(1.0, (m - r) * ps[i])); adj[i] = run
    return adj


def boot_ci(x, seed=(S.S2SEED, 5), B=10000):
    x = np.asarray(x, float); rng = np.random.default_rng(list(seed))
    bs = x[rng.integers(0, len(x), size=(B, len(x)))].mean(1)
    return [float(np.quantile(bs, .025)), float(np.quantile(bs, .975))]


def wil(x):
    x = np.asarray(x, float)
    if np.all(x == 0):
        return 1.0
    return float(wilcoxon(x, zero_method="wilcox", alternative="two-sided").pvalue)


def two_level(ga, gb, seed=(S.S2SEED, 6), B=2000):
    """ga, gb: (draws, graphs) certificate counts; resample draws and graphs"""
    rng = np.random.default_rng(list(seed)); D = ga - gb; nd, ng = D.shape; out = np.empty(B)
    for b in range(B):
        di = rng.integers(0, nd, nd); gi = rng.integers(0, ng, ng)
        out[b] = D[np.ix_(di, gi)].sum(1).mean()
    return [float(np.quantile(out, .025)), float(np.quantile(out, .975))]


def classify(mean, padj, ci):
    if padj < 0.05 and mean >= DELTA and ci[0] > 0:
        return "supported"
    if padj < 0.05 and mean <= -DELTA and ci[1] < 0:
        return "negative"
    if ci[0] >= -DELTA and ci[1] <= DELTA:
        return "equivalent"
    return "inconclusive"


def desc(x):
    x = np.asarray(x, float)
    return dict(n=int(len(x)), mean=float(x.mean()), median=float(np.median(x)), sd=float(x.std(ddof=1)) if len(x) > 1 else None,
                iqr=[float(np.quantile(x, .25)), float(np.quantile(x, .75))], min=float(x.min()), max=float(x.max()))


def load_main():
    R = {}
    for p in sorted(glob.glob(os.path.join(IND, "d*_*.json"))):
        j, rep = re.match(r"d(\d+)_(.+)\.json", os.path.basename(p)).groups()
        r = json.load(open(p)); z = np.load(p[:-5] + ".npz")
        R.setdefault(rep, {})[int(j)] = (r, z)
    return R


def gcounts(cert):
    return np.bincount(ginv, weights=cert.astype(float), minlength=NG)


def contrasts(vals, gc, fam, draws):
    out = {}
    ps = []
    for name, a, b in fam:
        x = np.array([vals[a][j] - vals[b][j] for j in draws])
        ps.append(wil(x))
        out[name] = dict(a=a, b=b, diffs=x.tolist(), mean=float(x.mean()), sd=float(x.std(ddof=1)), ci95_draw_boot=boot_ci(x),
                         n_positive=int((x > 0).sum()), n_negative=int((x < 0).sum()), p_wilcoxon=ps[-1])
        if gc is not None:
            out[name]["ci95_two_level"] = two_level(np.array([gc[a][j] for j in draws]), np.array([gc[b][j] for j in draws]))
    adj = holm(ps)
    for (name, _, _), pa in zip(fam, adj):
        out[name]["p_holm"] = float(pa)
        out[name]["decision"] = classify(out[name]["mean"], pa, out[name]["ci95_draw_boot"])
    return out


def main():
    SUM = {}
    R = load_main()
    complete = sorted(set.intersection(*[set(R.get(r, {}).keys()) for r in REPS])) if all(r in R for r in REPS) else []
    SUM["draws_complete"] = complete
    draws = complete
    arms = ["MSE", "PD"]
    fix = json.load(open(os.path.join(S.RES, "s2_fixhp.json"))) if os.path.exists(os.path.join(S.RES, "s2_fixhp.json")) else {}
    SUM["representations"] = {}
    vals = {arm: {} for arm in arms}; gc = {arm: {} for arm in arms}
    for rep in REPS:
        SUM["representations"][rep] = {}
        for arm in arms:
            A_ = [R[rep][j][0]["arms"][arm] for j in draws]
            nc = np.array([a["n_cert"] for a in A_]); nw = np.array([a["n_wrong"] for a in A_])
            cov = np.array([a["graph_coverage"] for a in A_])
            vals[arm][rep] = {j: a["n_cert"] for j, a in zip(draws, A_)}
            gc[arm][rep] = {j: gcounts(R[rep][j][1][f"{arm}_cert"]) for j in draws}
            s = dict(cert=desc(nc), cert_rate=desc(nc / 1534), wrong=desc(nw),
                     pooled_wrong_rate=float(nw.sum() / max(nc.sum(), 1)), graph_coverage=desc(cov),
                     edge_coverage=desc([a["edge_coverage"] for a in A_]),
                     median_bound=desc([a["median_bound"] for a in A_]),
                     median_bound_over_2B=desc([a["median_bound_over_2B"] for a in A_]),
                     median_d_over_bound=desc([a["median_d_over_bound"] for a in A_]),
                     mae_pair_residual=desc([a["mae_pair_residual"] for a in A_]),
                     molecules_avoided=desc([a["molecules_avoided"] for a in A_]),
                     q=desc([a["q"] for a in A_]),
                     hp=[[a["m"], a["lam"]] for a in A_],
                     m_edge_rate=float(np.mean([a["m_edge"] for a in A_])), lam_edge_rate=float(np.mean([a["lam_edge"] for a in A_])),
                     seconds_per_fit=float(np.mean([R[rep][j][0]["seconds_total"] for j in draws])),
                     per_draw=nc.tolist())
            s["validity_gate"] = bool(s["graph_coverage"]["mean"] >= 0.93 and s["pooled_wrong_rate"] <= 0.01)
            SUM["representations"][rep][arm] = s
        if rep in fix and len(fix[rep]["runs"]) >= len(draws) and draws:
            fd = [j for j in draws if not fix[rep]["runs"][str(j)].get("infeasible")]
            fr = [fix[rep]["runs"][str(j)] for j in fd]
            nc = np.array([a["n_cert"] for a in fr])
            SUM["representations"][rep]["FIX"] = dict(hp=fix[rep]["hp"], cert=desc(nc), wrong=desc([a["n_wrong"] for a in fr]),
                                                      graph_coverage=desc([a["graph_coverage"] for a in fr]), per_draw=nc.tolist(),
                                                      feasible_draws=fd)
    # primary / secondary contrasts
    SUM["contrasts"] = {arm: contrasts(vals[arm], gc[arm], PRIMARY, draws) for arm in arms}
    # ---------------- instability diagnostics
    D = {}
    rng = np.random.default_rng([S.S2SEED, 7])
    for rep in REPS:
        dd = {}
        mse = np.array([vals["MSE"][rep][j] for j in draws], float)
        if "FIX" in SUM["representations"][rep]:
            fd = SUM["representations"][rep]["FIX"]["feasible_draws"]
            fx = np.array(SUM["representations"][rep]["FIX"]["per_draw"], float)
            ms_ = np.array([vals["MSE"][rep][j] for j in fd], float)
            bs = []
            for _ in range(5000):
                i = rng.integers(0, len(fd), len(fd)); bs.append(fx[i].std(ddof=1) / max(ms_[i].std(ddof=1), 1e-9))
            dd["D1_sd_fix_over_sd_mse"] = dict(n_feasible=len(fd), ratio=float(fx.std(ddof=1) / ms_.std(ddof=1)), ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))])
        pd_ = np.array([vals["PD"][rep][j] for j in draws], float)
        bs = []
        for _ in range(5000):
            i = rng.integers(0, len(draws), len(draws)); bs.append(pd_[i].std(ddof=1) / max(mse[i].std(ddof=1), 1e-9))
        dd["H6_sd_pd_over_sd_mse"] = dict(ratio=float(pd_.std(ddof=1) / mse.std(ddof=1)), ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                                          mean_change_pd_minus_mse=float((pd_ - mse).mean()), ci95_mean_change=boot_ci(pd_ - mse),
                                          p_wilcoxon_mean_change=wil(pd_ - mse))
        lam = np.array([R[rep][j][0]["arms"]["MSE"]["lam"] for j in draws])
        dd["D1_spearman_cert_loglambda"] = float(spearmanr(mse, np.log10(lam)).statistic) if len(set(lam)) > 1 else None
        prof = [R[rep][j][0]["arms"]["MSE"].get("lambda_profile_DIAGNOSTIC_ONLY") for j in draws]
        if all(prof):
            rngs = [max(p_["n_cert"] for p_ in pr if p_["n_cert"] is not None) - min(p_["n_cert"] for p_ in pr if p_["n_cert"] is not None) for pr in prof]
            dd["D2_lambda_profile_range"] = desc(rngs)
            tab = {}
            for k, p_ in enumerate(prof[0]):
                v = [pr[k]["n_cert"] for pr in prof if pr[k]["n_cert"] is not None]
                tab[str(p_["lam"])] = dict(desc(v), n_feasible=len(v)) if len(v) > 1 else dict(n_feasible=len(v))
            dd["D2_lambda_profile_table"] = tab
        # D3 calibration bootstrap
        within = []
        for j in draws:
            z = R[rep][j][1]
            gm, tr_ = z["MSE_gmax"], z["MSE_t_ratio"]
            r3 = np.random.default_rng([S.S2SEED, 4, j])
            cs = [int((tr_ > A_conf(gm[r3.integers(0, len(gm), len(gm))])).sum()) for _ in range(500)]
            within.append(np.var(cs, ddof=1))
        dd["D3_calibration"] = dict(mean_within_draw_var=float(np.mean(within)), across_draw_var=float(mse.var(ddof=1)),
                                    within_sd=float(np.sqrt(np.mean(within))), across_sd=float(mse.std(ddof=1)))
        A_ = [R[rep][j][0]["arms"]["MSE"] for j in draws]
        dd["D4"] = {k: float(spearmanr(mse, [a[k] for a in A_]).statistic) for k in ("mae_pair_residual", "q", "cv_mse", "median_bound")}
        D[rep] = dd
    # D5 draw composition
    tr_forms = set(d.chemformula.values[C["tr_edge_mol"]])
    comp = []
    for j in draws:
        sub = S.draw_subsample(C["train_idx"], j)
        comp.append(dict(fN=float((d.nN.values[sub] > 0).mean()), fO=float((d.nO.values[sub] > 0).mean()),
                         fF=float((d.nF.values[sub] > 0).mean()),
                         f_edgeformula=float(np.isin(d.chemformula.values[sub], list(tr_forms)).mean()),
                         f_heavy9=float((d.heavy.values[sub] == 9).mean())))
    for rep in REPS:
        mse = [vals["MSE"][rep][j] for j in draws]
        D[rep]["D5"] = {k: float(spearmanr(mse, [c[k] for c in comp]).statistic) for k in comp[0]}
    SUM["instability"] = D
    SUM["draw_composition"] = comp
    # ---------------- strata
    els = []
    for i in I_te:
        f = d.chemformula.values[i]
        hasN, hasO, hasF = ("N" in f), ("O" in f), ("F" in f)
        els.append("F" if hasF else ("CHNO" if hasN and hasO else ("CHN" if hasN else ("CHO" if hasO else "CH"))))
    els = np.array(els)
    strata = {}
    ps, keys = [], []
    for st in ["CH", "CHN", "CHO", "CHNO", "F"]:
        msk = els == st
        strata[st] = dict(n_pairs=int(msk.sum()))
        if msk.sum() == 0:
            continue
        cnt = {rep: {j: int(R[rep][j][1]["MSE_cert"][msk].sum()) for j in draws} for rep in ["Q", "MF", "C11", "C11+Q"]}
        strata[st]["mean_cert"] = {rep: float(np.mean(list(v.values()))) for rep, v in cnt.items()}
        for nm, a, b in (("Q-MF", "Q", "MF"), ("Q-C11", "Q", "C11"), ("C11+Q-C11", "C11+Q", "C11")):
            x = np.array([cnt[a][j] - cnt[b][j] for j in draws])
            strata[st][nm] = dict(mean=float(x.mean()), ci95=boot_ci(x), p=wil(x))
            ps.append(strata[st][nm]["p"]); keys.append((st, nm, b))
    adj = holm(ps)
    for (st, nm, b), pa in zip(keys, adj):
        r_ = strata[st][nm]; r_["p_holm"] = float(pa)
        thr = max(5.0, 0.05 * strata[st]["mean_cert"][b])
        r_["supported"] = bool(pa < 0.05 and r_["mean"] >= thr and r_["ci95"][0] > 0)
    SUM["strata"] = strata
    # ---------------- FS2
    fs2 = {}
    ps, keys = [], []
    for arm in arms:
        for rep in ["Q", "C11+Q"]:
            sh = [R[rep][j][0]["arms"][arm]["shots"][0] for j in draws]
            deg = np.array([vals[arm][rep][j] - s["n_cert"] for j, s in zip(draws, sh)])
            fs2[f"{arm}_{rep}"] = dict(shot_cert=desc([s["n_cert"] for s in sh]), shot_wrong=desc([s["n_wrong"] for s in sh]),
                                       shot_coverage=desc([s["graph_coverage"] for s in sh]), degradation=desc(deg),
                                       per_draw_shot=[s["n_cert"] for s in sh])
        for rep in ["C11+Q", "Q"]:
            x = np.array([R[rep][j][0]["arms"][arm]["shots"][0]["n_cert"] - vals[arm]["C11"][j] for j in draws])
            fs2[f"{arm}_{rep}(shot)-C11"] = dict(mean=float(x.mean()), ci95=boot_ci(x), p=wil(x))
            ps.append(fs2[f"{arm}_{rep}(shot)-C11"]["p"]); keys.append(f"{arm}_{rep}(shot)-C11")
        dq = np.array([vals[arm]["Q"][j] - R["Q"][j][0]["arms"][arm]["shots"][0]["n_cert"] for j in draws])
        dh = np.array([vals[arm]["C11+Q"][j] - R["C11+Q"][j][0]["arms"][arm]["shots"][0]["n_cert"] for j in draws])
        fs2[f"{arm}_degradation_Q_minus_hybrid"] = dict(mean=float((dq - dh).mean()), ci95=boot_ci(dq - dh), p=wil(dq - dh))
    for k, pa in zip(keys, holm(ps)):
        fs2[k]["p_holm"] = float(pa); fs2[k]["decision"] = classify(fs2[k]["mean"], pa, fs2[k]["ci95"])
    SUM["FS2"] = fs2
    # ---------------- FS1
    p1 = os.path.join(S.RES, "s2_fs1_recorded_model_shots.json")
    if os.path.exists(p1):
        f1 = json.load(open(p1)); fs1 = dict(noiseless=f1["noiseless"]["n_cert"])
        for sh in (1000, 10000):
            rr = [r for r in f1["runs"] if r["shots"] == sh]
            if rr:
                c = np.array([r["n_cert"] for r in rr])
                fs1[str(sh)] = dict(cert=desc(c), wrong_total=int(sum(r["n_wrong"] for r in rr)), coverage=desc([r["graph_coverage"] for r in rr]),
                                    frac_below_B0_287=float((c < 287).mean()), frac_below_C11_353=float((c < 353).mean()),
                                    frac_below_noiseless=float((c < f1["noiseless"]["n_cert"]).mean()), per_run=c.tolist(),
                                    median_bound=desc([r["median_bound"] for r in rr]))
        SUM["FS1"] = fs1
    # ---------------- low data
    LD = {}
    for p in sorted(glob.glob(os.path.join(LDD, "n*_d*_*.json"))):
        n, j, rep = re.match(r"n(\d+)_d(\d+)_(.+)\.json", os.path.basename(p)).groups()
        r = json.load(open(p))
        LD.setdefault(int(n), {}).setdefault(rep, {})[int(j)] = r["arms"]
    ld = {}
    for arm in arms:
        ps, keys = [], []
        for n in sorted(LD):
            dr = sorted(set.intersection(*[set(LD[n].get(r, {}).keys()) for r in REPS])) if all(r in LD[n] for r in REPS) else []
            if not dr:
                continue
            ld.setdefault(str(n), {})["draws"] = dr
            for rep in REPS:
                c = np.array([LD[n][rep][j][arm]["n_cert"] for j in dr])
                ld[str(n)].setdefault(arm, {})[rep] = dict(cert=desc(c), coverage=desc([LD[n][rep][j][arm]["graph_coverage"] for j in dr]),
                                                            pooled_wrong_rate=float(sum(LD[n][rep][j][arm]["n_wrong"] for j in dr) / max(c.sum(), 1)))
            for nm, a, b in (("Q-C11", "Q", "C11"), ("Q-MF", "Q", "MF")):
                x = np.array([LD[n][a][j][arm]["n_cert"] - LD[n][b][j][arm]["n_cert"] for j in dr])
                ld[str(n)][arm][nm] = dict(mean=float(x.mean()), ci95=boot_ci(x), p=wil(x), diffs=x.tolist())
                ps.append(ld[str(n)][arm][nm]["p"]); keys.append((str(n), nm))
        for (n, nm), pa in zip(keys, holm(ps)):
            r_ = ld[n][arm][nm]; r_["p_holm"] = float(pa); r_["decision"] = classify(r_["mean"], pa, r_["ci95"])
    if draws:
        for arm in arms:
            ld.setdefault("8000", {})[arm] = {rep: dict(cert=SUM["representations"][rep][arm]["cert"]) for rep in REPS}
    SUM["lowdata"] = ld
    # ---------------- status mapping (section 13)
    SUM["status"] = status(SUM)
    S.dump(SUM, os.path.join(S.RES, "s2_summary.json"))
    return SUM


def A_conf(scores):
    return S.A.conf_q(scores, 0.05)


def status(SUM):
    c = SUM["contrasts"]["MSE"]
    dec = {k: v["decision"] for k, v in c.items()}
    rs = SUM["representations"]
    why = []
    # A
    def beats_all(rep):
        ctrl = [r for r in ["C11", "ND24", "U0", "MF", "C11+MF", "C11+U0"] if r != rep]
        ok = []
        for r in ctrl:
            x = np.array(rs[rep]["MSE"]["per_draw"]) - np.array(rs[r]["MSE"]["per_draw"])
            ok.append(x.mean() >= DELTA and boot_ci(x)[0] > 0 and wil(x) * len(ctrl) < 0.05)
        return all(ok)
    A_ok = False
    for rep in ["Q", "C11+Q"]:
        if beats_all(rep) and rs[rep]["MSE"]["validity_gate"]:
            fs = SUM["FS2"].get(f"MSE_{rep}(shot)-C11", {})
            if fs.get("mean", -1) > 0:
                A_ok = True
    why.append(f"A condition met: {A_ok}")
    if A_ok:
        return dict(status="A", reasons=why, decisions=dec)
    # B
    B_ok = False
    ld = SUM.get("lowdata", {})
    sup = sum(1 for n in ("800", "2000", "4000") if n in ld and ld[n]["MSE"].get("Q-C11", {}).get("decision") == "supported"
              and ld[n]["MSE"].get("Q-MF", {}).get("decision") == "supported")
    st = [s for s, v in SUM["strata"].items() if v.get("Q-MF", {}).get("supported") and (v.get("Q-C11", {}).get("supported"))]
    B_ok = sup >= 2 or bool(st)
    why.append(f"B: low-data sizes with Q>C11 and Q>MF supported = {sup}; strata with quantum-specific support = {st}")
    if B_ok:
        return dict(status="B", reasons=why, decisions=dec)
    # C
    C_ok = dec["P1"] == "supported" and (dec["P2"] == "supported" or dec["P3"] == "supported")
    why.append(f"C: P1={dec['P1']}, P2={dec['P2']}, P3={dec['P3']}")
    if C_ok:
        return dict(status="C", reasons=why, decisions=dec)
    # D
    eqneg = lambda k: dec[k] in ("equivalent", "negative")
    D_ok = (eqneg("P2") or eqneg("P5")) and (eqneg("P3") or eqneg("P6"))
    why.append(f"D: P2={dec['P2']}, P5={dec['P5']}, P3={dec['P3']}, P6={dec['P6']}")
    if D_ok:
        return dict(status="D", reasons=why, decisions=dec)
    return dict(status="E", reasons=why, decisions=dec)


if __name__ == "__main__":
    s = main()
    print(json.dumps(dict(draws=s["draws_complete"], status=s["status"]), indent=1))
    for arm in ("MSE", "PD"):
        for rep in REPS:
            r = s["representations"][rep][arm]
            print(arm, rep, round(r["cert"]["mean"], 1), round(r["cert"]["sd"] or 0, 1), r["cert"]["min"], r["cert"]["max"],
                  round(r["graph_coverage"]["mean"], 3), round(r["pooled_wrong_rate"], 4), r["validity_gate"])
        for k, v in s["contrasts"][arm].items():
            print(arm, k, v["a"], "-", v["b"], round(v["mean"], 1), [round(x, 1) for x in v["ci95_draw_boot"]], round(v["p_holm"], 4), v["decision"])
