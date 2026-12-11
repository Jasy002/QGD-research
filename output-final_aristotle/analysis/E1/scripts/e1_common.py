"""Shared E1 statistics (E1_PROTOCOL.md section 6-7)."""
import math, hashlib
import numpy as np
from scipy.stats import beta, binom

E1SEED = 20260928
NBOOT = 2000
ALPHA = 0.05
ALPHA_GRID = [0.01, 0.02, 0.05, 0.10, 0.20]


def h2(key, salt=""):
    """deterministic hash bit used for all E1 group-level splits"""
    return hashlib.sha256((str(E1SEED) + "|" + salt + "|" + str(key)).encode()).digest()[0] % 2


def conf_rank(n, a):
    """rank k = ceil((n+1)(1-a)); the conformal threshold is the k-th smallest of n scores (inf if k > n)"""
    return math.ceil((n + 1) * (1 - a) - 1e-12)


def conf_quantile(scores, a):
    s = np.sort(np.asarray(scores, float))
    k = conf_rank(len(s), a)
    return float(s[k - 1]) if 1 <= k <= len(s) else float("inf")


def clopper_pearson(x, n, conf=0.95):
    lo = 0.0 if x == 0 else float(beta.ppf((1 - conf) / 2, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(1 - (1 - conf) / 2, x + 1, n - x))
    return lo, hi


class ClusterBoot:
    """cluster bootstrap of ratio estimators sum(num)/sum(den) (percentile CI)"""

    def __init__(self, clusters, nboot=NBOOT, seed=E1SEED):
        self.u, self.inv = np.unique(np.asarray(clusters).astype(str), return_inverse=True)
        rng = np.random.default_rng(seed)
        self.W = rng.multinomial(len(self.u), np.ones(len(self.u)) / len(self.u), size=nboot).astype(float)

    def agg(self, x):
        return np.bincount(self.inv, weights=np.asarray(x, float), minlength=len(self.u))

    def ratio(self, num, den):
        n_, d_ = self.agg(num), self.agg(den)
        est = n_.sum() / d_.sum() if d_.sum() > 0 else float("nan")
        bn, bd = self.W @ n_, self.W @ d_
        ok = bd > 0
        bs = bn[ok] / bd[ok]
        if len(bs) == 0:
            return dict(est=float(est), lo=float("nan"), hi=float("nan"), se=float("nan"))
        return dict(est=float(est), lo=float(np.quantile(bs, .025)), hi=float(np.quantile(bs, .975)), se=float(bs.std()))


def rate_summary(flags, mask, cb, conf_name="rate"):
    """flags, mask: boolean arrays over pairs; rate = sum(flags & mask)/sum(mask)"""
    flags = np.asarray(flags, bool); mask = np.asarray(mask, bool)
    n = int(mask.sum()); x = int((flags & mask).sum())
    out = dict(n=n, x=x)
    if n == 0:
        out.update(est=None, cp_lo=None, cp_hi=None, clu_lo=None, clu_hi=None)
        return out
    cp = clopper_pearson(x, n)
    r = cb.ratio(flags & mask, mask)
    out.update(est=x / n, cp_lo=cp[0], cp_hi=cp[1], clu_lo=r["lo"], clu_hi=r["hi"])
    p = x / n
    if 0 < p < 1 and r["se"] > 0:
        deff = r["se"] ** 2 / (p * (1 - p) / n)
        out.update(design_effect=float(deff), n_eff=float(n / deff))
    return out


def power_binom(n, p0=0.95, p1=0.90, level=0.05):
    """exact one-sided binomial test of H0: coverage >= p0; power when true coverage is p1"""
    n = int(max(1, round(n)))
    c = int(binom.ppf(level, n, p0))
    while c >= 0 and binom.cdf(c, n, p0) > level:
        c -= 1
    if c < 0:
        return 0.0
    return float(binom.cdf(c, n, p1))


def describe(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if len(x) == 0:
        return dict(n=0)
    q = lambda p: float(np.quantile(x, p))
    return dict(n=int(len(x)), median=q(.5), mean=float(x.mean()), q25=q(.25), q75=q(.75), q90=q(.9), q95=q(.95),
                frac_lt_1=float(np.mean(x < 1)), frac_lt_075=float(np.mean(x < .75)), frac_lt_05=float(np.mean(x < .5)))


def has_cycle(nodes, edges):
    """Kahn's algorithm on the directed graph (u -> v); True iff a directed cycle exists"""
    nodes = list(nodes)
    indeg = {v: 0 for v in nodes}
    adj = {v: [] for v in nodes}
    for u, v in edges:
        adj[u].append(v); indeg[v] += 1
    stack = [v for v in nodes if indeg[v] == 0]
    seen = 0
    while stack:
        u = stack.pop(); seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    return seen < len(nodes)
