"""Shared statistics for E0 (protocol section 7)."""
import numpy as np
from scipy.stats import spearmanr, rankdata
SEED = 20260927
NBOOT = 2000

def q(x, p):
    return float(np.quantile(x, p)) if len(x) else np.nan

def describe(x):
    x = np.asarray(x, float)
    if len(x) == 0:
        return dict(n=0)
    return dict(n=int(len(x)), median=q(x, .5), mean=float(x.mean()), q25=q(x, .25), q75=q(x, .75),
                iqr=q(x, .75) - q(x, .25), q90=q(x, .9), q95=q(x, .95), q99=q(x, .99), max=float(x.max()))

def wmedian_sorted(vals_sorted, w_sorted):
    c = np.cumsum(w_sorted)
    if c[-1] <= 0:
        return np.nan
    return vals_sorted[np.searchsorted(c, 0.5 * c[-1])]

def cliffs_delta(a, b, maxn=4000, rng=None):
    rng = rng or np.random.default_rng(SEED)
    a = np.asarray(a); b = np.asarray(b)
    if len(a) > maxn: a = rng.choice(a, maxn, replace=False)
    if len(b) > maxn: b = rng.choice(b, maxn, replace=False)
    r = rankdata(np.concatenate([a, b]))
    ra = r[:len(a)].sum()
    u = ra - len(a) * (len(a) + 1) / 2
    return float(2 * u / (len(a) * len(b)) - 1)   # >0 means a tends to be larger

def boot_ratio_anchor(A_by_anchor, D_by_anchor, nboot=NBOOT, seed=SEED):
    """Ratio of medians, cluster bootstrap over anchors. Inputs: dict anchor -> value."""
    keys = sorted(set(A_by_anchor) & set(D_by_anchor))
    a = np.array([A_by_anchor[k] for k in keys]); d = np.array([D_by_anchor[k] for k in keys])
    est = np.median(a) / np.median(d)
    rng = np.random.default_rng(seed)
    bs = np.empty(nboot)
    n = len(keys)
    for t in range(nboot):
        ix = rng.integers(0, n, n)
        bs[t] = np.median(a[ix]) / np.median(d[ix])
    return float(est), float(np.quantile(bs, .025)), float(np.quantile(bs, .975)), n

def boot_spearman_anchor(anchor, sim, y, nboot=NBOOT, seed=SEED):
    est = spearmanr(sim, y).statistic
    rng = np.random.default_rng(seed)
    ua, inv = np.unique(anchor, return_inverse=True)
    groups = [np.where(inv == g)[0] for g in range(len(ua))]
    bs = np.empty(nboot)
    for t in range(nboot):
        ix = np.concatenate([groups[g] for g in rng.integers(0, len(ua), len(ua))])
        bs[t] = spearmanr(sim[ix], y[ix]).statistic
    return float(est), float(np.quantile(bs, .025)), float(np.quantile(bs, .975))
