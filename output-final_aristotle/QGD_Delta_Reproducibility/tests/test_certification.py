"""Conformal certification layer: rank rule, and agreement of the frozen and independent implementations."""
import math

import numpy as np
import pytest

from certification import conf_q, frozen_assess, independent_certify


def test_conformal_rank_rule():
    s = np.arange(1, 144)  # 143 calibration graphs, as in the frozen evaluation
    k = math.ceil((143 + 1) * 0.95)
    assert k == 137
    assert conf_q(s, 0.05) == 137.0
    assert conf_q(np.arange(1, 10), 0.05) == float("inf")  # too few calibration graphs -> no certificate possible


def test_certification_decision_rule_synthetic():
    """certify iff |dhat| > sigma*q; wrong iff sign disagreement (or zero reference gap)."""
    dhat = np.array([5.0, -5.0, 0.5, 3.0])
    dref = np.array([4.0, 2.0, 0.4, 0.0])
    bound = np.array([1.0, 1.0, 1.0, 1.0])
    cert = np.abs(dhat) > bound
    wrong = cert & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))
    assert cert.tolist() == [True, True, False, True]
    assert wrong.tolist() == [False, True, False, True]


@pytest.mark.slow
@pytest.mark.parametrize("model,expected", [("B0", (287, 2)), ("Q1", (352, 0)), ("B5MF", (358, 0))])
def test_frozen_and_independent_layers_agree(frozen, model, expected):
    from data_loading import stored_prediction
    C, BC, U, N = frozen["C"], frozen["BC"], frozen["U"], frozen["N"]
    g = np.zeros(N) if model == "B0" else stored_prediction(model, U, N)[:, 0]
    summ, rec = frozen_assess(C, BC["GFN2-xTB"] - g)
    assert (summ["n_cert"], summ["n_wrong"]) == expected
    assert summ["n_cal_graphs"] == 143 and summ["conformal_rank"] == 137
    ind, irec = independent_certify(C["E"], C["ns"]["d"], BC["GFN2-xTB"] - g, C["m_tr"], C["m_ca"], C["m_te"])
    assert np.array_equal(irec["cert"], rec["cert"])
