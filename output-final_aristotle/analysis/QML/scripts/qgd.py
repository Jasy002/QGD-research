"""Quantum graph-dynamics (QGD) feature map and its matched classical (mean-field) limit.

H(x) = (Omega/2) sum_u X_u - sum_u delta_u n_u + U sum_{(u,v) in E} w_uv n_u n_v ,  n_u = (1 - Z_u)/2
one qubit per heavy atom, |0...0> initial state, Z-basis readout at TIMES.
All parameters are fixed a priori (QML_PROTOCOL.md section 2); nothing here is tuned on data.
"""
import numpy as np
from rdkit import Chem
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

DELTA = {"C": 0.0, "N": 0.5, "O": 1.0, "F": 1.5}
ETA, OMEGA, UINT = 0.25, 1.0, 1.0
TIMES = np.arange(1, 9) * 0.5
ELEMS = ["C", "N", "O", "F"]
BORDERS = [1.0, 1.5, 2.0, 3.0]
KMAX = 10  # P(N = k), k = 0..9
NFEAT_PER_T = KMAX + len(ELEMS) + len(BORDERS)


def mol_graph(smiles):
    """heavy-atom graph; explicit H atoms (e.g. stereo imine [H]) are folded into the attached-H count"""
    m = Chem.MolFromSmiles(smiles)
    heavy = [a.GetIdx() for a in m.GetAtoms() if a.GetAtomicNum() > 1]
    mp = {j: t for t, j in enumerate(heavy)}
    els = [m.GetAtomWithIdx(j).GetSymbol() for j in heavy]
    nh = np.array([m.GetAtomWithIdx(j).GetTotalNumHs(includeNeighbors=True) for j in heavy], float)
    edges = [(mp[b.GetBeginAtomIdx()], mp[b.GetEndAtomIdx()], float(b.GetBondTypeAsDouble())) for b in m.GetBonds()
             if b.GetBeginAtomIdx() in mp and b.GetEndAtomIdx() in mp]
    return els, nh, edges


def params(els, nh, scale=(1.0, 1.0, 1.0)):
    so, sd, su = scale
    delta = sd * (np.array([DELTA[e] for e in els]) + ETA * nh)
    return OMEGA * so, delta, UINT * su


_BITS = {}


def bits(n):
    if n not in _BITS:
        b = np.arange(2 ** n)
        _BITS[n] = ((b[:, None] >> np.arange(n)[None, :]) & 1).astype(float)
    return _BITS[n]


def diag_energy(n, delta, U, edges):
    B = bits(n)
    dg = -B @ delta
    for u, v, w in edges:
        dg = dg + U * w * B[:, u] * B[:, v]
    return dg


def hamiltonian(n, Om, delta, U, edges, sparse=False):
    dim = 2 ** n
    dg = diag_energy(n, delta, U, edges)
    rows, cols = [], []
    idx = np.arange(dim)
    for u in range(n):
        rows.append(idx); cols.append(idx ^ (1 << u))
    rows = np.concatenate(rows); cols = np.concatenate(cols)
    vals = np.full(len(rows), Om / 2)
    Hs = csr_matrix((vals, (rows, cols)), shape=(dim, dim)) + csr_matrix((dg, (idx, idx)), shape=(dim, dim))
    return Hs if sparse else Hs.toarray()


def probs_exact(n, Om, delta, U, edges, times=TIMES):
    """|<b|exp(-iHt)|0>|^2 for every basis state b and every t; shape (T, 2^n)"""
    if n <= 10:
        H = hamiltonian(n, Om, delta, U, edges)
        lam, V = np.linalg.eigh(H)
        c = V[0, :]  # <eigen|0> (real)
        amp = V @ (c[:, None] * np.exp(-1j * lam[:, None] * times[None, :]))  # (2^n, T)
        return (np.abs(amp) ** 2).T
    H = hamiltonian(n, Om, delta, U, edges, sparse=True)
    psi0 = np.zeros(2 ** n, complex); psi0[0] = 1.0
    out = expm_multiply(-1j * H, psi0, start=0.0, stop=times[-1], num=len(times) + 1, endpoint=True)
    # expm_multiply grid includes t=0; our TIMES are equally spaced from dt
    grid = np.linspace(0.0, times[-1], len(times) + 1)
    sel = [int(np.argmin(np.abs(grid - t))) for t in times]
    assert np.allclose(grid[sel], times)
    return np.abs(out[sel]) ** 2


def features_from_probs(P, els, edges):
    """P: (T, 2^n) distributions over bitstrings -> (T*NFEAT_PER_T,) feature vector"""
    n = len(els)
    B = bits(n)
    N = B.sum(1).astype(int)
    out = []
    for p in P:
        pk = np.bincount(N, weights=p, minlength=KMAX)[:KMAX]
        nm = p @ B  # <n_u>
        el = [nm[[i for i, e in enumerate(els) if e == E]].mean() if E in els else 0.0 for E in ELEMS]
        bo = []
        for o in BORDERS:
            es = [(u, v) for u, v, w in edges if w == o]
            bo.append(np.mean([p @ (B[:, u] * B[:, v]) for u, v in es]) if es else 0.0)
        out.append(np.r_[pk, el, bo])
    return np.concatenate(out)


def features_from_marginals(M, els, edges):
    """mean-field (product-state) readout: M (T, n) excitation probabilities <n_u>; product distribution"""
    out = []
    for nm in M:
        pk = np.zeros(len(els) + 1); pk[0] = 1.0
        for q in nm:  # Poisson-binomial
            pk = np.r_[pk[0] * (1 - q), pk[1:] * (1 - q) + pk[:-1] * q] if len(pk) > 1 else pk
        pk = np.r_[pk, np.zeros(max(0, KMAX - len(pk)))][:KMAX]
        el = [nm[[i for i, e in enumerate(els) if e == E]].mean() if E in els else 0.0 for E in ELEMS]
        bo = []
        for o in BORDERS:
            es = [(u, v) for u, v, w in edges if w == o]
            bo.append(np.mean([nm[u] * nm[v] for u, v in es]) if es else 0.0)
        out.append(np.r_[pk, el, bo])
    return np.concatenate(out)


def meanfield(n, Om, delta, U, edges, times=TIMES, dt=0.005):
    """product-state (Gutzwiller) dynamics of the same H: dS_u/dt = B_u x S_u, B_u = (Om, 0, h_u),
    h_u = delta_u - U sum_v w_uv <n_v>; returns <n_u>(t), shape (T, n)."""
    W = np.zeros((n, n))
    for u, v, w in edges:
        W[u, v] += w; W[v, u] += w
    S = np.zeros((n, 3)); S[:, 2] = 1.0

    def f(S):
        nv = (1 - S[:, 2]) / 2
        h = delta - U * (W @ nv)
        Bf = np.stack([np.full(n, Om), np.zeros(n), h], 1)
        return np.cross(Bf, S)
    out, t, k = [], 0.0, 0
    nsteps = int(round(times[-1] / dt))
    targets = set(int(round(x / dt)) for x in times)
    for step in range(1, nsteps + 1):
        k1 = f(S); k2 = f(S + dt / 2 * k1); k3 = f(S + dt / 2 * k2); k4 = f(S + dt * k3)
        S = S + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if step in targets:
            out.append((1 - S[:, 2]) / 2)
    return np.array(out)


def qgd_features(smiles, times=TIMES, shots=None, readout=0.0, param_noise=0.0, n_real=10, rng=None, U=None):
    els, nh, edges = mol_graph(smiles)
    n = len(els)
    if param_noise > 0:
        P = 0
        for _ in range(n_real):
            Om, de, Uu = params(els, nh, tuple(1 + param_noise * rng.standard_normal(3)))
            P = P + probs_exact(n, Om, de, Uu if U is None else U, edges, times)
        P = P / n_real
    else:
        Om, de, Uu = params(els, nh)
        P = probs_exact(n, Om, de, Uu if U is None else U, edges, times)
    if shots is not None or readout > 0:
        P = sample_probs(P, n, shots, readout, rng)
    return features_from_probs(P, els, edges)


def sample_probs(P, n, shots, readout, rng):
    """finite shots (multinomial) and independent readout bit flips; returns empirical distributions"""
    B = bits(n).astype(int)
    out = np.zeros_like(P)
    for t, p in enumerate(P):
        p = np.clip(p, 0, None); p = p / p.sum()
        if shots is None:  # exact readout-noise channel
            q = p.copy()
            for u in range(n):
                q = (1 - readout) * q + readout * q[np.arange(len(q)) ^ (1 << u)]
            out[t] = q
            continue
        idx = rng.choice(len(p), size=shots, p=p)
        if readout > 0:
            flips = (rng.random((shots, n)) < readout).astype(int)
            idx = idx ^ (flips @ (1 << np.arange(n)))
        out[t] = np.bincount(idx, minlength=len(p)) / shots
    return out


def mf_features(smiles, times=TIMES):
    els, nh, edges = mol_graph(smiles)
    Om, de, Uu = params(els, nh)
    return features_from_marginals(meanfield(len(els), Om, de, Uu, edges, times), els, edges)


def trotter_resources(smiles, t_max=TIMES[-1], steps_per_unit=10):
    """gate-model resource estimate for a first-order Trotter circuit of the same evolution"""
    els, nh, edges = mol_graph(smiles)
    n = len(els)
    # greedy edge colouring gives the number of parallel RZZ layers
    colors = []
    for u, v, w in edges:
        for c in colors:
            if all(u not in e and v not in e for e in c):
                c.append((u, v)); break
        else:
            colors.append([(u, v)])
    r = int(np.ceil(steps_per_unit * t_max))
    depth = r * (1 + 1 + len(colors) * 3)  # RX layer, RZ layer, each RZZ = CNOT-RZ-CNOT
    return dict(qubits=n, trotter_steps=r, two_qubit_gates=2 * len(edges) * r, depth=depth)
