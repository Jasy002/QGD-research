"""Statistical analysis of paired certificate counts (graph = formula-level cluster).

* ``paired_test_mc``: VERBATIM logic of ``analysis/QML/scripts/qml_eval.py::paired_test`` (10⁴ random sign flips,
  seed QSEED+99, add-one p-value; 10⁴ graph-cluster bootstrap resamples, percentile CI).  This is the procedure that
  produced the historical Holm p = 0.0005, which is the resolution floor 5/(10⁴+1).
* ``exact_signflip``: exact two-sided sign-flip p-value by enumerating the full null distribution (dynamic programme
  over integer per-graph differences; equivalent to all 2^(n_nonzero) sign patterns).  From
  ``analysis/QGD_FINAL_PAPER_BLUEPRINT/scripts/exact_signflip_check.py``.
* ``holm``: Holm step-down adjustment (verbatim logic of qml_eval.holm).
"""
from __future__ import annotations

from fractions import Fraction

import numpy as np

QSEED = 20260929


def graph_diff(inv, ng, ca, cb):
    return np.bincount(inv, weights=ca.astype(float), minlength=ng) - np.bincount(inv, weights=cb.astype(float), minlength=ng)


def paired_test_mc(inv, ca, cb, nperm=10000, nboot=10000, seed=QSEED + 99):
    ng = int(inv.max() + 1)
    da = graph_diff(inv, ng, ca, cb)
    obs = da.sum()
    rng = np.random.default_rng(seed)
    perm = (rng.choice([-1, 1], size=(nperm, ng)) * da[None, :]).sum(1)
    p = float((np.sum(np.abs(perm) >= abs(obs)) + 1) / (nperm + 1))
    bs = da[rng.integers(0, ng, size=(nboot, ng))].sum(1)
    return dict(diff=float(obs), p_perm=p, p_floor=1.0 / (nperm + 1),
                ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                graphs_better=int((da > 0).sum()), graphs_worse=int((da < 0).sum()))


def exact_signflip(da):
    """Exact two-sided p = P(|Σ ε_g d_g| ≥ |Σ d_g|) under independent fair signs ε_g (zero differences dropped)."""
    d = [int(round(x)) for x in da if round(x) != 0]
    obs = abs(sum(d))
    dist = {0: 1}
    for x in d:
        nd = {}
        for s, c in dist.items():
            nd[s + x] = nd.get(s + x, 0) + c
            nd[s - x] = nd.get(s - x, 0) + c
        dist = nd
    ext = sum(c for s, c in dist.items() if abs(s) >= obs)
    p = Fraction(ext, 2 ** len(d))
    return dict(p_exact=float(p), graphs_nonzero=len(d), diff=int(sum(d)))


def holm(ps: dict) -> dict:
    k = sorted(ps, key=ps.get)
    m = len(k)
    adj, run = {}, 0.0
    for r, key in enumerate(k):
        run = max(run, min(1.0, (m - r) * ps[key]))
        adj[key] = run
    return adj


def summarize(x) -> dict:
    x = np.asarray(x, float)
    return dict(n=int(len(x)), mean=float(x.mean()), sd=float(x.std(ddof=1)) if len(x) > 1 else None,
                min=float(x.min()), max=float(x.max()), median=float(np.median(x)))
