"""Stage-1 GMTKN55 descriptive check (S1_PROTOCOL.md §5, not decision-bearing): leave-one-subset-out graph-max
calibration with unit = subset. Pairs, features and the TRAIN/CAL/TEST item split are those of E1 (read-only).
Graph of a subset = up to 10 same-subset pairs (seeded by subset name) among non-TRAIN items.
usage from analysis/S1: python3 scripts/s1_gmtkn55.py"""
import sys, os, json, hashlib
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "E1", "scripts"))
from e1_common import h2, conf_quantile, clopper_pearson  # noqa

SEED = 20260928
E0 = "../E0/data/"
PRIMARY = [("PBE", "D3(BJ)"), ("TPSS", "D3(BJ)"), ("B3LYP", "D3(BJ)"), ("PBE0", "D3(BJ)"), ("B2PLYP", "D3(BJ)")]
It = pd.read_csv(E0 + "gmtkn55_items.csv")
P = pd.read_csv(E0 + "gmtkn55_pairs.csv", usecols=["i", "k", "split", "hier", "jaccard", "comp_cos"])
Dv = pd.read_csv(E0 + "gmtkn55_deviations.csv"); Dv["item"] = Dv.subset + ":" + Dv.rxn.astype(str)
por = np.where(It.split.values == "cal", np.where([h2(t) == 0 for t in It.item], "TRAIN", "CAL"), "TEST").astype(object)
P = P[(por[P.i.values] == por[P.k.values]) & P.hier.isin(["A", "B"]).values].reset_index(drop=True)
P["portion"] = por[P.i.values]
sub = It.subset.values; ref = It.ref.values.astype(float); natoms = It.natoms_gross.values.astype(float)
P["subset"] = sub[P.i.values]
# graphs: up to 10 non-TRAIN same-subset pairs per subset
G = []
for s_ in sorted(set(P.subset)):
    idx = np.where((P.subset.values == s_) & (P.portion.values != "TRAIN"))[0]
    if len(idx) < 2:
        continue
    rng = np.random.default_rng(int(hashlib.sha256(f"{SEED}|S1GM|{s_}".encode()).hexdigest()[:8], 16))
    G.append(rng.choice(idx, min(10, len(idx)), replace=False))
gidx = np.concatenate(G); gsub = P.subset.values[gidx]
I, K = P.i.values, P.k.values


def bias(f, v):
    x = Dv[(Dv.functional == f) & (Dv.variant == v)]
    b = np.full(len(It), np.nan); ix = {t: j for j, t in enumerate(It.item)}
    b[[ix[t] for t in x.item]] = x.dev.values
    return b


out = dict(note="descriptive only; unit = GMTKN55 subset; theta fitted on E1 TRAIN items (other items of the same subsets)",
           n_graphs=len(G), levels={})
for f, v in PRIMARY:
    b = bias(f, v); Eh = ref + b
    phi = np.column_stack([np.ones(len(P)), P.jaccard.values, (P.jaccard.values > 0).astype(float), P.comp_cos.fillna(0).values,
                           np.log1p(np.abs(Eh[I])) + np.log1p(np.abs(Eh[K])), np.abs(np.log((np.abs(Eh[I]) + 0.1) / (np.abs(Eh[K]) + 0.1))),
                           np.log(np.nan_to_num(natoms[I], nan=1.0) + np.nan_to_num(natoms[K], nan=1.0))])
    s = np.abs(b[I] - b[K]); ok = np.isfinite(s) & np.isfinite(phi).all(1)
    tr = ok & (P.portion.values == "TRAIN")
    theta, *_ = np.linalg.lstsq(phi[tr], np.log(s[tr] + 0.1), rcond=None)
    r = s / np.exp(phi @ theta)
    gi = gidx[ok[gidx]]; gs = P.subset.values[gi]
    Rg = pd.Series(r[gi]).groupby(gs).max()
    cov = []
    for s_ in Rg.index:
        q = conf_quantile(Rg.drop(s_).values, 0.05)
        cov.append(bool(Rg[s_] <= q))
    x = int(sum(cov)); n = len(cov)
    B = conf_quantile(np.abs(b[(por == "CAL") & np.isfinite(b)]), 0.025)
    qall = conf_quantile(Rg.values, 0.05)
    dd = np.exp(phi[gi] @ theta) * qall
    out["levels"][f + "-" + v] = dict(n_graphs=n, loso_graph_coverage=x / n, cp=clopper_pearson(x, n),
                                      median_R_fullcal=float(np.median(dd / (2 * B))),
                                      failed_subsets=[s_ for s_, c in zip(Rg.index, cov) if not c])
json.dump(out, open("results/s1_gmtkn55.json", "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
