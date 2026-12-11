"""unit tests for qgd.py (run: python3 test_qgd.py)"""
import time, numpy as np, qgd
smi = "CC(=O)Nc1ccon1"  # 9 heavy atoms
els, nh, edges = qgd.mol_graph(smi); n = len(els)
Om, de, U = qgd.params(els, nh)
P = qgd.probs_exact(n, Om, de, U, edges)
assert np.allclose(P.sum(1), 1), "normalisation"
# sparse Krylov path == dense path
Hs = qgd.hamiltonian(n, Om, de, U, edges, sparse=True)
from scipy.sparse.linalg import expm_multiply
psi0 = np.zeros(2**n, complex); psi0[0] = 1
out = expm_multiply(-1j*Hs, psi0, start=0, stop=4.0, num=9, endpoint=True)
assert np.allclose(np.abs(out[1:])**2, P, atol=1e-8), "krylov vs eigh"
# non-interacting limit: mean-field is exact
P0 = qgd.probs_exact(n, Om, de, 0.0, edges)
M0 = qgd.meanfield(n, Om, de, 0.0, edges)
assert np.allclose(P0 @ qgd.bits(n), M0, atol=1e-6), "MF exact at U=0"
f0q = qgd.features_from_probs(P0, els, edges); f0m = qgd.features_from_marginals(M0, els, edges)
assert np.allclose(f0q, f0m, atol=1e-6), "features equal at U=0"
# interacting: mean-field differs
M1 = qgd.meanfield(n, Om, de, U, edges)
print("max |<n>_Q - <n>_MF| at U=1:", np.abs(P @ qgd.bits(n) - M1).max())
t = time.time(); [qgd.qgd_features(smi) for _ in range(20)]; print("QGD s/mol (n=9):", (time.time()-t)/20)
t = time.time(); [qgd.mf_features(smi) for _ in range(5)]; print("MF s/mol:", (time.time()-t)/5)
rng = np.random.default_rng(0)
f = qgd.qgd_features(smi, shots=1000, readout=0.02, param_noise=0.05, rng=rng)
print("noisy vs ideal feature max diff", np.abs(f - qgd.qgd_features(smi)).max(), qgd.trotter_resources(smi))
print("OK")
