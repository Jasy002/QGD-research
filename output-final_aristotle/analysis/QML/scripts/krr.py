"""Kernel ridge regression with formula-grouped CV tuning (identical machinery for every kernel model)."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve

GAMMA_MULT = [0.25, 0.5, 1.0, 2.0, 4.0]
LAMBDAS = [1e-3, 1e-2, 1e-1, 1.0]
TANI_POW = [1, 2, 3, 4, 6]      # Tanimoto kernel: exponent plays the role of the bandwidth (same grid size)


class Rep:
    """a representation + kernel family. 'rbf': standardised features, gamma = mult / median sq. distance (TRAIN).
    'tanimoto': binary fingerprints, K = T^p."""

    def __init__(self, kind, X, fit_rows):
        self.kind = kind
        if kind == "rbf":
            X = X.astype(np.float64)
            mu, sd = X[fit_rows].mean(0), X[fit_rows].std(0)
            keep = sd > 1e-9
            self.X = ((X[:, keep] - mu[keep]) / sd[keep]).astype(np.float32)
            rng = np.random.default_rng(0)
            a, b = rng.choice(fit_rows, 4000), rng.choice(fit_rows, 4000)
            self.med = float(np.median(((self.X[a] - self.X[b]) ** 2).sum(1)))
            self.sq = (self.X.astype(np.float64) ** 2).sum(1)
            self.grid = GAMMA_MULT
        else:
            self.X = X.astype(np.float32)
            self.cnt = self.X.sum(1).astype(np.float64)
            self.grid = TANI_POW

    def gram(self, ia, ib, h):
        A, B = self.X[ia], self.X[ib]
        ab = (A @ B.T).astype(np.float64)
        if self.kind == "rbf":
            D = np.maximum(self.sq[ia][:, None] + self.sq[ib][None, :] - 2 * ab, 0)
            return np.exp(-(h / self.med) * D)
        T = ab / np.maximum(self.cnt[ia][:, None] + self.cnt[ib][None, :] - ab, 1e-12)
        return T ** h


def fit_predict(rep, tr, Y, h, lam, pred, chunk=4000):
    """train on rows tr (targets Y: (len(tr), L)), return predictions for rows pred"""
    K = rep.gram(tr, tr, h)
    K[np.diag_indices_from(K)] += lam
    mu = Y.mean(0)
    c = cho_factor(K, lower=True, check_finite=False)
    alpha = cho_solve(c, Y - mu, check_finite=False)
    out = np.empty((len(pred), Y.shape[1]))
    for s in range(0, len(pred), chunk):
        out[s:s + chunk] = rep.gram(pred[s:s + chunk], tr, h) @ alpha + mu
    return out


def tune(rep, rows, Y, fold):
    """5-fold formula-grouped CV over (h, lam); returns best (h, lam) per target column and the CV table"""
    L = Y.shape[1]
    sse = {}
    for h in rep.grid:
        for f in np.unique(fold):
            tr, va = rows[fold != f], rows[fold == f]
            Ktr = rep.gram(tr, tr, h); Kva = rep.gram(va, tr, h)
            mu = Y[fold != f].mean(0)
            for lam in LAMBDAS:
                K = Ktr.copy(); K[np.diag_indices_from(K)] += lam
                c = cho_factor(K, lower=True, check_finite=False)
                p = Kva @ cho_solve(c, Y[fold != f] - mu, check_finite=False) + mu
                sse[(h, lam)] = sse.get((h, lam), 0) + ((p - Y[fold == f]) ** 2).sum(0)
    best = []
    for j in range(L):
        k = min(sse, key=lambda key: sse[key][j])
        best.append(k)
    table = {f"{h}|{lam}": (v / len(rows)).tolist() for (h, lam), v in sse.items()}
    return best, table
