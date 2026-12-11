"""Statistical procedures: exact sign-flip enumeration, Holm adjustment, historical Monte-Carlo test, and the exact
recomputation of the headline p-value from the per-edge certificate table."""
import itertools
import os

import numpy as np
import pandas as pd
import pytest

import statistics as _std  # noqa: F401  (make sure the stdlib module is not shadowed by mistake)
from importlib import util as _u

_spec = _u.spec_from_file_location("qgd_statistics", os.path.join(os.path.dirname(__file__), "..", "src", "statistics.py"))
ST = _u.module_from_spec(_spec)
_spec.loader.exec_module(ST)
PKG = os.path.join(os.path.dirname(__file__), "..")


def brute_force_p(d):
    d = [x for x in d if x != 0]
    obs = abs(sum(d))
    hits = sum(abs(sum(s * x for s, x in zip(signs, d))) >= obs for signs in itertools.product([-1, 1], repeat=len(d)))
    return hits / 2 ** len(d)


@pytest.mark.parametrize("seed", range(20))
def test_exact_signflip_matches_brute_force(seed):
    rng = np.random.default_rng(seed)
    d = rng.integers(-4, 6, size=rng.integers(1, 13))
    assert ST.exact_signflip(d)["p_exact"] == pytest.approx(brute_force_p(list(d)), abs=0, rel=1e-12)


def test_exact_signflip_simple_cases():
    assert ST.exact_signflip([1])["p_exact"] == 1.0
    assert ST.exact_signflip([1, 1, 1])["p_exact"] == pytest.approx(2 / 8)
    assert ST.exact_signflip([0, 0, 2])["graphs_nonzero"] == 1


def test_holm_step_down():
    adj = ST.holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj["a"] == pytest.approx(0.03)
    assert adj["c"] == pytest.approx(0.06)
    assert adj["b"] == pytest.approx(0.06)  # monotone: max(0.06, 1*0.04)
    assert ST.holm({"a": 0.9, "b": 0.8})["a"] == 1.0 or ST.holm({"a": 0.9, "b": 0.8})["a"] <= 1.0


def test_mc_pvalue_floor_is_historical_0_0005():
    """Five comparators x add-one floor 1/(10^4+1) = 0.00049995 -> reported as p = 0.0005."""
    floor = 1 / (10000 + 1)
    assert 5 * floor == pytest.approx(0.0004999500049995)
    assert round(5 * floor, 4) == 0.0005


def _graph_diff_from_csv(a, b):
    E = pd.read_csv(os.path.join(PKG, "results", "main_results", "test_edge_certificates.csv"))
    A = E[E.model == a].reset_index(drop=True)
    B = E[E.model == b].reset_index(drop=True)
    assert (A.graph.values == B.graph.values).all() and (A.i.values == B.i.values).all()
    ug, inv = np.unique(A.graph.values, return_inverse=True)
    return inv, A.cert.values.astype(bool), B.cert.values.astype(bool), len(ug)


def test_headline_counts_from_edge_table():
    E = pd.read_csv(os.path.join(PKG, "results", "main_results", "test_edge_certificates.csv"))
    g = E.groupby("model").agg(c=("cert", "sum"), w=("wrong", "sum"))
    expected = {"B0": (287, 2), "Q1": (352, 0), "B5MF": (358, 0), "B5WL": (523, 0), "B4": (505, 1), "B3": (615, 0)}
    for m, (c, w) in expected.items():
        assert (int(g.loc[m, "c"]), int(g.loc[m, "w"])) == (c, w), m
    assert E[E.model == "Q1"].graph.nunique() == 181 and (E.model == "Q1").sum() == 1534


def test_exact_p_and_holm_recomputed_from_edge_table():
    inv, q, b0, ng = _graph_diff_from_csv("Q1", "B0")
    da = ST.graph_diff(inv, ng, q, b0)
    r = ST.exact_signflip(da)
    assert r["diff"] == 65 and r["graphs_nonzero"] == 90
    assert r["p_exact"] == pytest.approx(2.1954587318174498e-06, rel=1e-12)
    ps = {}
    for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
        inv, q, c, ng = _graph_diff_from_csv("Q1", comp)
        ps[comp] = ST.exact_signflip(ST.graph_diff(inv, ng, q, c))["p_exact"]
    adj = ST.holm(ps)
    assert adj["B0"] == pytest.approx(4.3909174636348996e-06, rel=1e-12)
    assert adj["B5MF"] == pytest.approx(0.6224108401708023, rel=1e-9)


def test_historical_mc_procedure_and_bootstrap_ci():
    inv, q, b0, ng = _graph_diff_from_csv("Q1", "B0")
    r = ST.paired_test_mc(inv, q, b0)
    assert r["diff"] == 65 and r["ci95"] == [39.0, 92.0]
    assert r["p_perm"] == pytest.approx(1 / 10001)
