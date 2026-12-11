"""E1 secondary dataset: GMTKN55 (E1_PROTOCOL.md). usage from analysis/E1: python3 scripts/e1_gmtkn55.py --dev | --final"""
import sys, json, hashlib, datetime
import numpy as np, pandas as pd
from e1_common import *

MODE = "final" if "--final" in sys.argv else "dev"
E0 = "../E0/data/"
PRIMARY = [("PBE", "D3(BJ)"), ("TPSS", "D3(BJ)"), ("B3LYP", "D3(BJ)"), ("PBE0", "D3(BJ)"), ("B2PLYP", "D3(BJ)")]
FEATURES = ["const", "jaccard", "shared", "comp_cos", "logscale_sum", "logscale_ratio", "log_natoms"]

It = pd.read_csv(E0 + "gmtkn55_items.csv")
P = pd.read_csv(E0 + "gmtkn55_pairs.csv", usecols=["i", "k", "split", "hier", "jaccard", "comp_cos"])  # scale_logratio NOT read (uses reference)
Dv = pd.read_csv(E0 + "gmtkn55_deviations.csv")
Dv["item"] = Dv.subset + ":" + Dv.rxn.astype(str)
por = np.where(It.split.values == "cal", np.where([h2(t) == 0 for t in It.item], "TRAIN", "CAL"), "TEST").astype(object)
if MODE == "dev":
    keep = It.split.values == "cal"
    cm = por == "CAL"
    por[cm] = np.where([h2(t, "dev") == 0 for t in It.item[cm]], "CAL", "TEST")
    por[~keep] = "DROPPED"
It["portion"] = por
pi, pk = por[P.i.values], por[P.k.values]
P = P[(pi == pk) & (pi != "DROPPED")].reset_index(drop=True)
P["portion"] = por[P.i.values]
rng = np.random.default_rng(E1SEED)
same = P.hier.isin(["A", "B"]).values
parts = [P[same].assign(type="P1")]
for p in ("TRAIN", "CAL", "TEST"):
    cand = np.where((~same) & (P.portion.values == p))[0]
    parts.append(P.iloc[np.sort(rng.choice(cand, min(20000, len(cand)), replace=False))].assign(type="P3"))
P = pd.concat(parts, ignore_index=True)
LEAK = dict(features_allowed=len({"scale_logratio", "ref", "b", "s"} & set(FEATURES)) == 0,
            pairs_within_portion=bool((por[P.i.values] == por[P.k.values]).all()),
            items_disjoint=len(set(It.item[por == "TEST"]) & set(It.item[(por == "TRAIN") | (por == "CAL")])) == 0)
I, K = P.i.values, P.k.values
ref = It.ref.values.astype(float)
sub = It.subset.values
natoms = It.natoms_gross.values.astype(float)


def bias(f, v):
    x = Dv[(Dv.functional == f) & (Dv.variant == v)]
    b = np.full(len(It), np.nan)
    ix = {t: j for j, t in enumerate(It.item)}
    b[[ix[t] for t in x.item]] = x.dev.values
    return b


def run_level(f, v, a=ALPHA):
    b = bias(f, v)
    Eh = ref + b
    phi = np.column_stack([np.ones(len(P)), P.jaccard.values, (P.jaccard.values > 0).astype(float), P.comp_cos.fillna(0).values,
                           np.log1p(np.abs(Eh[I])) + np.log1p(np.abs(Eh[K])),
                           np.abs(np.log((np.abs(Eh[I]) + 0.1) / (np.abs(Eh[K]) + 0.1))),
                           np.log(np.nan_to_num(natoms[I], nan=1.0) + np.nan_to_num(natoms[K], nan=1.0))])
    s = np.abs(b[I] - b[K]); dhat = Eh[I] - Eh[K]; dref = ref[I] - ref[K]
    ok = np.isfinite(s) & np.isfinite(phi).all(1)
    calit = (por == "CAL") & np.isfinite(b)
    B = conf_quantile(np.abs(b[calit]), a / 2)
    res = dict(B=B, B_test_item_coverage=float(np.mean(np.abs(b[(por == "TEST") & np.isfinite(b)]) <= B)))
    for T in ("P1", "P3"):
        m = lambda p: ok & (P.type.values == T) & (P.portion.values == p)
        tr, ca, te = m("TRAIN"), m("CAL"), m("TEST")
        theta, *_ = np.linalg.lstsq(phi[tr], np.log(s[tr] + 0.1), rcond=None)
        sig = np.exp(phi @ theta); r = s / sig
        qhat = conf_quantile(r[ca], a)
        cb = ClusterBoot(sub[I[te]])
        out = dict(n_train=int(tr.sum()), n_cal=int(ca.sum()), n_test=int(te.sum()), qhat=qhat, theta=dict(zip(FEATURES, map(float, theta))),
                   n_test_subsets=int(len(set(sub[I[te]]))))
        for name, dd in (("M0", np.full(len(s), 2 * B)), ("M1", np.full(len(s), float(np.quantile(s[ca], 1 - a)))), ("M2", sig * qhat)):
            cov = s <= dd; cert = np.abs(dhat) > dd
            wrong = cert & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0)); new = cert & (np.abs(dhat) <= 2 * B)
            out[name] = dict(coverage=rate_summary(cov[te], np.ones(te.sum(), bool), cb), R=describe(dd[te] / (2 * B)),
                             frac_cert=float(cert[te].mean()), frac_new=float(new[te].mean()), n_new=int(new[te].sum()),
                             fcr=rate_summary(wrong[te], cert[te], cb), fcr_new=rate_summary(wrong[te], new[te], cb))
        if T == "P1":
            subs_te = sub[I[te]]
            loso = {}
            for sname in sorted(set(subs_te)):
                tm = te & (sub[I] == sname)
                if tm.sum() < 30:
                    continue
                qs = conf_quantile(r[ca & (sub[I] != sname)], a)
                loso[sname] = dict(n=int(tm.sum()), coverage=float(np.mean(s[tm] <= sig[tm] * qs)))
            out["LOSO"] = loso
            covs = [x["coverage"] for x in loso.values()]
            out["LOSO_summary"] = dict(n_subsets=len(covs), min=float(min(covs)) if covs else None,
                                       frac_ge_090=float(np.mean(np.array(covs) >= 0.9)) if covs else None)
            persub = {}
            dd = sig * qhat
            for sname in sorted(set(subs_te)):
                tm = te & (sub[I] == sname)
                persub[sname] = dict(n=int(tm.sum()), coverage=float(np.mean(s[tm] <= dd[tm])))
            out["by_subset"] = persub
        res[T] = out
    return res


RESULT = dict(mode=MODE, alpha=ALPHA, seed=E1SEED, features=FEATURES, leakage=LEAK,
              data_sha256={f: hashlib.sha256(open(E0 + f, "rb").read()).hexdigest() for f in ("gmtkn55_items.csv", "gmtkn55_pairs.csv", "gmtkn55_deviations.csv")},
              portions={p: int((por == p).sum()) for p in ("TRAIN", "CAL", "TEST")},
              pair_counts={f"{a}|{b}": int(n) for (a, b), n in P.groupby(["portion", "type"]).size().items()}, levels={})
for f, v in PRIMARY:
    RESULT["levels"][f + "-" + v] = run_level(f, v)
    print(f, "done", flush=True)


def J(x):
    if isinstance(x, dict):
        return {str(k): J(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [J(v) for v in x]
    if isinstance(x, (np.floating, float)):
        x = float(x)
        return None if not np.isfinite(x) else float(f"{x:.10g}")
    if isinstance(x, np.integer):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return x


txt = json.dumps(J(RESULT), indent=1, sort_keys=True)
open(f"results/e1_gmtkn55_{MODE}.json", "w").write(txt)
if MODE == "final":
    with open("results/run_log.txt", "a") as fh:
        fh.write(f"{datetime.datetime.utcnow().isoformat()}Z e1_gmtkn55.py --final sha256(json)={hashlib.sha256(txt.encode()).hexdigest()}\n")
print("wrote", MODE, hashlib.sha256(txt.encode()).hexdigest())
