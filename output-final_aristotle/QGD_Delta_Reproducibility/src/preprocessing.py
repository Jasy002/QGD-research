"""Preprocessing: the TRAIN-fitted linear bond-count correction that defines the Δ-learning target, and split /
leakage summaries.  ``bond_correct`` is the independent Stage-1 re-implementation (audit_common.bond_correct), which
is checked against the frozen ``correct`` in ``tests/test_data_split.py``."""
from __future__ import annotations

import numpy as np

from utilities import add_upstream_to_syspath

add_upstream_to_syspath()
from audit_common import BOND, bond_correct  # noqa: E402,F401  (re-export)


def split_summary(C) -> dict:
    ns, E = C["ns"], C["E"]
    d, por, form = ns["d"], ns["por"], ns["form"]
    out = {p: dict(n_formulas=int(len(set(form[por == p]))), n_molecules=int((por == p).sum())) for p in ("TRAIN", "CAL", "TEST")}
    for name, m in (("TRAIN", C["m_tr"]), ("CAL", C["m_ca"]), ("TEST", C["m_te"])):
        out[name].update(n_p1_graphs=int(len(set(E.graph.values[m]))), n_p1_edges=int(m.sum()),
                         n_p1_molecules=int(len(np.unique(np.r_[E.i.values[m], E.k.values[m]]))))
    return out


def leakage_checks(C) -> dict:
    ns, E = C["ns"], C["E"]
    por, form = ns["por"], ns["form"]
    sub = C["sub"]
    fsets = {p: set(form[por == p]) for p in ("TRAIN", "CAL", "TEST")}
    I, K = E.i.values, E.k.values
    return dict(
        formulas_disjoint=all(len(fsets[a] & fsets[b]) == 0 for a, b in (("TRAIN", "CAL"), ("TRAIN", "TEST"), ("CAL", "TEST"))),
        delta_training_rows_all_TRAIN=bool(np.all(por[sub] == "TRAIN")),
        test_edge_molecules_in_training=int(len(set(C["te_edge_mol"]) & set(sub))),
        cal_molecules_in_training=int(len(set(C["cal_mol"]) & set(sub))),
        edges_within_portion=bool((por[I] == por[K]).all()),
        test_pairs_same_formula=bool((form[I[C["m_te"]]] == form[K[C["m_te"]]]).all()),
        frozen_leak_flags=ns["LEAK"],
    )
