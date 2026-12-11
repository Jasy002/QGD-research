"""Pauli 1-norm (excluding identity) of the active-space Hamiltonian under Jordan-Wigner.
Closed formula checked against an explicit OpenFermion Jordan-Wigner transform on small spaces."""
import numpy as np

def pauli_norm_formula(h1, h2):
    # h1[p,q] spatial one-body; h2[p,q,r,s] chemists' (pq|rs), real orbitals
    n = h1.shape[0]
    t = h1 + np.einsum('pqrr->pq', h2) - 0.5 * np.einsum('prrq->pq', h2)
    lam_t = np.abs(t).sum()
    lam_v = 0.25 * np.abs(h2).sum()
    acc = 0.0
    for p in range(n):
        for r in range(p + 1, n):
            for q in range(n):
                for s in range(q + 1, n):
                    acc += abs(h2[p, q, r, s] - h2[p, s, r, q])
    return lam_t + lam_v + 0.5 * acc

def pauli_norm_openfermion(h1, h2):
    import openfermion as of
    n = h1.shape[0]
    # spin-orbital tensors, openfermion convention H = sum h_pq a+p aq + 1/2 sum h_pqrs a+p a+q ar as
    one = np.zeros((2 * n, 2 * n)); two = np.zeros((2 * n,) * 4)
    for p in range(n):
        for q in range(n):
            for s in range(2):
                one[2 * p + s, 2 * q + s] = h1[p, q]
    for p in range(n):
        for q in range(n):
            for r in range(n):
                for s in range(n):
                    v = h2[p, q, r, s]  # (pq|rs) = <pr|qs>
                    for a in range(2):
                        for b in range(2):
                            two[2 * p + a, 2 * r + b, 2 * s + b, 2 * q + a] = v
    op = of.InteractionOperator(0.0, one, 0.5 * two)
    q = of.jordan_wigner(of.get_fermion_operator(op))
    q.compress(1e-12)
    return sum(abs(c) for k, c in q.terms.items() if k != ())

if __name__ == "__main__":
    import sys, glob
    from pyscf import ao2mo
    f = sys.argv[1]
    d = np.load(f)
    h1, h2 = d["h1"], d["h2"]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else h1.shape[0]
    h1, h2 = h1[:k, :k], h2[:k, :k, :k, :k]
    print("formula", pauli_norm_formula(h1, h2))
    print("openfermion", pauli_norm_openfermion(h1, h2))
