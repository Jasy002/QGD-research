"""Single-target (GFN2-xTB) re-implementation of qml_main.run_kernel for audit experiments. Uses the unchanged
QML-stage krr.py (same grid, same formula-grouped folds, same cross-fitting of TRAIN-edge molecules).
validate(): must reproduce the stored preds_Q1 / preds_B5MF GFN2-xTB column exactly before any audit result is used."""
import numpy as np
import krr


def run_single(kind, X, pos, train_mols, y, fold, tr_edge, U, N, hp=None, grid=None):
    old = krr.GAMMA_MULT
    if grid is not None:
        krr.GAMMA_MULT = grid
    try:
        rep = krr.Rep(kind, X, pos[train_mols])
        Y = y[train_mols][:, None]
        if hp is None:
            best, _ = krr.tune(rep, pos[train_mols], Y, fold[train_mols])
            hp = best[0]
        h, lam = hp
        g = np.full(N, np.nan)
        g[U] = krr.fit_predict(rep, pos[train_mols], Y, h, lam, pos[U])[:, 0]
        for f in np.unique(fold[tr_edge]):
            trm = fold[train_mols] != f
            pm = tr_edge[fold[tr_edge] == f]
            g[pm] = krr.fit_predict(rep, pos[train_mols[trm]], Y[trm], h, lam, pos[pm])[:, 0]
    finally:
        krr.GAMMA_MULT = old
    return g, tuple(float(x) for x in hp)
