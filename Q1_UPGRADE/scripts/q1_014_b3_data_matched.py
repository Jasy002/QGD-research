"""Q1-014: data-matched gradient-boosting baseline.

The published B3 baseline trained histogram gradient boosting on all 34,610 TRAIN molecules
(analysis/QML/scripts/qml_main.py::run_b3). This script repeats run_b3 verbatim but with the
SAME 8,000-molecule training subsample used by every kernel model (C["sub"], seed 20260929),
then applies the unchanged frozen B0 decision layer and counts certificates.

Validation: the same evaluation path with g = 0 must reproduce B0 = 287 (2 wrong).

Reads only; writes only into Q1_UPGRADE/results/.
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
QML_SCRIPTS = r"C:\AristotleProjects\drug000_full\output-final_aristotle\analysis\QML\scripts"
sys.path.insert(0, QML_SCRIPTS)
from qml_common import setup, DATA, QSEED, LEVELS, PRIMARY_LEVEL  # noqa: E402

OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"


def main() -> None:
    t0 = time.time()
    C = setup()
    ns, E = C["ns"], C["E"]
    d, por = ns["d"], ns["por"]
    N = len(d)
    F = np.load(os.path.join(DATA, "features_ideal.npz"))
    U = F["U"]
    pos = np.full(N, -1)
    pos[U] = np.arange(len(U))
    BC = {lv: ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0] for lv in LEVELS}
    fold = C["fold"]
    sub, tr_edge = C["sub"], C["tr_edge_mol"]

    from sklearn.ensemble import HistGradientBoostingRegressor

    b3idx, B3 = F["b3idx"], F["B3"].astype(np.float64)
    B3[~np.isfinite(B3)] = np.nan
    p3 = np.full(N, -1)
    p3[b3idx] = np.arange(len(b3idx))
    trainm = sub  # DATA-MATCHED: 8,000 molecules instead of all 34,610
    g = np.full((N, len(LEVELS)), np.nan)

    def model():
        return HistGradientBoostingRegressor(
            max_iter=600, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
            validation_fraction=0.1, random_state=QSEED,
        )

    for j, lv in enumerate(LEVELS):
        y = BC[lv]
        m = model().fit(B3[p3[trainm]], y[trainm])
        g[U, j] = m.predict(B3[p3[U]])
        for f in np.unique(fold[tr_edge]):
            tm = trainm[fold[trainm] != f]
            pm = tr_edge[fold[tr_edge] == f]
            g[pm, j] = model().fit(B3[p3[tm]], y[tm]).predict(B3[p3[pm]])
        print("B3_8k", lv, round(time.time() - t0, 1), flush=True)

    lv = PRIMARY_LEVEL
    LJ = LEVELS.index(lv)
    props = {}

    def assess(gvec):
        bcq = BC[lv] - gvec
        out, rec = ns["evaluate"](E, bcq, C["m_tr"], C["m_ca"], C["m_te"], por == "CAL", full=False)
        te = np.where(C["m_te"])[0]
        dh, dr, sig, q = rec["dhat"][te], rec["dref"][te], rec["sig"][te], rec["qGM"]
        dd = sig * q
        cert = np.abs(dh) > dd
        wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
        inv = E.graph.values[te]
        ug, ginv = np.unique(inv, return_inverse=True)
        gcov = np.bincount(ginv, weights=(~(rec["s"][te] <= dd)).astype(float), minlength=len(ug)) == 0
        return dict(n_cert=int(cert.sum()), n_wrong=int(wrong.sum()),
                    graph_coverage=float(gcov.mean()), n_graphs=int(len(ug)))

    props["B0_check"] = assess(np.zeros(N))
    props["B3_sub8k"] = assess(g[:, LJ])
    props["elapsed_s"] = round(time.time() - t0, 1)
    props["n_train"] = int(len(sub))
    props["comparisons"] = {
        "B0_stored": 287, "Q1_stored": 352, "B3_full_34610_stored": 615,
        "MF_stored": 358, "WL_stored": 523,
    }
    os.makedirs(OUTDIR, exist_ok=True)
    np.savez_compressed(os.path.join(OUTDIR, "preds_B3_sub8k.npz"), g=g[U])
    with open(os.path.join(OUTDIR, "q1_014_b3_data_matched.json"), "w", encoding="utf-8") as fh:
        json.dump(props, fh, indent=2)
    print(json.dumps(props, indent=2))


if __name__ == "__main__":
    main()
