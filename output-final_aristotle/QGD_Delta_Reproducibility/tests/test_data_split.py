"""Formula-level split, certification-graph counts and leakage checks on the rebuilt frozen split."""
import numpy as np
import pytest

from preprocessing import bond_correct, leakage_checks, split_summary


@pytest.mark.slow
def test_split_counts(frozen):
    s = split_summary(frozen["C"])
    assert s["TEST"]["n_p1_graphs"] == 181
    assert s["TEST"]["n_p1_edges"] == 1534
    assert s["TEST"]["n_p1_molecules"] == 2749
    assert s["CAL"]["n_p1_graphs"] == 143


@pytest.mark.slow
def test_no_leakage(frozen):
    L = leakage_checks(frozen["C"])
    assert L["formulas_disjoint"]
    assert L["delta_training_rows_all_TRAIN"]
    assert L["test_edge_molecules_in_training"] == 0
    assert L["cal_molecules_in_training"] == 0
    assert L["edges_within_portion"]
    assert L["test_pairs_same_formula"]


@pytest.mark.slow
def test_training_subsample_size_and_seed(frozen):
    C = frozen["C"]
    assert len(C["sub"]) == 8000
    assert len(np.unique(C["sub"])) == 8000


@pytest.mark.slow
def test_independent_bond_correction_matches_frozen(frozen):
    C = frozen["C"]
    ns = C["ns"]
    d, por = ns["d"], ns["por"]
    ours = bond_correct(d, por, "GFN2-xTB")
    ours = ours[0] if isinstance(ours, tuple) else ours
    assert np.allclose(ours, frozen["BC"]["GFN2-xTB"], atol=1e-8)
