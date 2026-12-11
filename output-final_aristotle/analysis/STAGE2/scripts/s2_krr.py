"""STAGE 2 kernel ridge regression: identical learner to the frozen krr.py (RBF on standardised features,
gamma = m / median squared distance over the training draw, Cholesky KRR with target-mean centring), extended with
  * block-equalised concatenation for hybrid representations (each block rescaled so that it contributes the same
    expected squared distance; for a single block this is a constant factor absorbed by the median heuristic, so the
    single-block learner is exactly the frozen one),
  * one tuning pass that records BOTH selection criteria on the same fold fits:
      MSE-CV  - molecule-level squared error on held-out formula folds (the frozen criterion),
      PD-CV   - pair-difference squared error on the TRAIN P1 isomer edges whose formula is held out
                (decision-aligned: the certification layer only sees differences g_i - g_k),
  * caching of the fold predictions for the TRAIN-edge molecules, which are exactly the frozen cross-fitted predictions.
"""
import numpy as np
from scipy.linalg import cho_factor, cho_solve, LinAlgError

GRID_M = [2.0 ** k for k in range(-6, 2)]          # 1/64 ... 2   (frozen: 0.25 ... 4)
GRID_L = [10.0 ** k for k in range(-5, 1)]         # 1e-5 ... 1   (frozen: 1e-3 ... 1)
FROZEN_M = [0.25, 0.5, 1.0, 2.0, 4.0]
FROZEN_L = [1e-3, 1e-2, 1e-1, 1.0]


class Rep:
    def __init__(self, blocks, fit_rows):
        """blocks: list of arrays (n_rows x d_b) aligned on rows; fit_rows: training-draw rows (for statistics)"""
        cols = []
        for X in blocks:
            X = X.astype(np.float64)
            mu, sd = X[fit_rows].mean(0), X[fit_rows].std(0)
            keep = sd > 1e-9
            Z = (X[:, keep] - mu[keep]) / sd[keep]
            cols.append(Z / np.sqrt(keep.sum()) if len(blocks) > 1 else Z)   # single block: bit-identical to frozen
        self.X = np.hstack(cols).astype(np.float32)
        rng = np.random.default_rng(0)
        a, b = rng.choice(fit_rows, 4000), rng.choice(fit_rows, 4000)
        self.med = float(np.median(((self.X[a] - self.X[b]) ** 2).sum(1)))
        self.sq = (self.X.astype(np.float64) ** 2).sum(1)
        self.dim = self.X.shape[1]

    def gram(self, ia, ib, m):
        ab = (self.X[ia] @ self.X[ib].T).astype(np.float64)
        D = np.maximum(self.sq[ia][:, None] + self.sq[ib][None, :] - 2 * ab, 0)
        return np.exp(-(m / self.med) * D)


def tune(rep, rows, y, fold, pe_rows, pe_fold, pe_y, e_i, e_k, grid_m=GRID_M, grid_l=GRID_L):
    """rows/y/fold: training draw. pe_rows/pe_fold/pe_y: TRAIN-edge molecules (rows, fold, target).
    e_i, e_k: TRAIN P1 edges as indices into the pe arrays. Returns dict with both CV tables and the fold
    predictions of the TRAIN-edge molecules for every grid point."""
    sse = np.zeros((len(grid_m), len(grid_l)))
    pd = np.zeros_like(sse)
    xfit = np.full((len(grid_m), len(grid_l), len(pe_rows)), np.nan)
    folds = np.unique(np.r_[fold, pe_fold])
    efold = pe_fold[e_i]
    for a, m in enumerate(grid_m):
        for f in folds:
            tr, va = fold != f, fold == f
            pm = pe_fold == f
            Ktr = rep.gram(rows[tr], rows[tr], m)
            Kva = rep.gram(rows[va], rows[tr], m)
            Kpe = rep.gram(pe_rows[pm], rows[tr], m) if pm.any() else None
            mu = y[tr].mean()
            for b, lam in enumerate(grid_l):
                if not np.isfinite(sse[a, b]):
                    continue
                K = Ktr.copy(); K[np.diag_indices_from(K)] += lam
                try:
                    alpha = cho_solve(cho_factor(K, lower=True, check_finite=False), y[tr] - mu, check_finite=False)
                except LinAlgError:          # numerically not positive definite -> grid point infeasible (Deviation 1)
                    sse[a, b] = np.inf
                    continue
                sse[a, b] += ((Kva @ alpha + mu - y[va]) ** 2).sum()
                if Kpe is not None:
                    xfit[a, b, pm] = Kpe @ alpha + mu
    for a in range(len(grid_m)):
        for b in range(len(grid_l)):
            r = pe_y - xfit[a, b]
            pd[a, b] = ((r[e_i] - r[e_k]) ** 2).sum() if np.isfinite(sse[a, b]) else np.inf
    return dict(mse=sse / len(rows), pd=pd / len(e_i), xfit=xfit, grid_m=list(grid_m), grid_l=list(grid_l))


def select(table, rank=0):
    """rank-th best feasible grid point (first minimum in grid order on ties)"""
    order = np.argsort(table.ravel(), kind="stable")
    a, b = np.unravel_index(int(order[rank]), table.shape)
    return int(a), int(b)


def fit_predict(rep, rows, y, m, lams, pred_rows, chunk=4000):
    """one Gram, several ridge values; returns array (len(lams), len(pred_rows))"""
    K0 = rep.gram(rows, rows, m)
    mu = y.mean()
    out = np.empty((len(lams), len(pred_rows)))
    Kp = np.vstack([rep.gram(pred_rows[s:s + chunk], rows, m) for s in range(0, len(pred_rows), chunk)])
    for j, lam in enumerate(lams):
        K = K0.copy(); K[np.diag_indices_from(K)] += lam
        try:
            alpha = cho_solve(cho_factor(K, lower=True, check_finite=False), y - mu, check_finite=False)
        except LinAlgError:
            out[j] = np.nan; continue
        out[j] = Kp @ alpha + mu
    return out


def crossfit(rep, rows, y, fold, pe_rows, pe_fold, m, lam):
    """frozen cross-fitting of TRAIN-edge molecules (used when features at prediction time differ, e.g. shots)"""
    g = np.full(len(pe_rows), np.nan)
    for f in np.unique(pe_fold):
        tr = fold != f; pm = pe_fold == f
        g[pm] = fit_predict(rep, rows[tr], y[tr], m, [lam], pe_rows[pm])[0]
    return g
