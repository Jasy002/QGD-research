"""STAGE-1 audit A6: independent check of the quantum-dynamics feature map (does not reuse qgd.hamiltonian / probs_exact).
For a sample of QM9 molecules: builds H(x) from Kronecker products of Pauli matrices, evolves |0...0> with scipy expm,
recomputes Born probabilities and the 144 features, compares with qgd.qgd_features (stored features too);
checks mean-field ODE step-size convergence; checks U=0 equivalence; checks qubit count = heavy-atom count;
records simulator facts (dense eigendecomposition, complex128, no shots, no noise) and Trotter resource estimates.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a6_quantum_component_check.py"""
import os, sys, json, time
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A
import qgd
from rdkit import Chem

C, ns, d, por, E, F = A.load()
U = F["U"]; N = len(d)
pos = np.full(N, -1); pos[U] = np.arange(len(U))
rng = np.random.default_rng(2026)
sample = rng.choice(U, 12, replace=False)
X_ = np.array([[0, 1], [1, 0]], complex); Z_ = np.diag([1.0, -1.0]).astype(complex); I2 = np.eye(2, dtype=complex)


def op(single, u, n):
    # qubit u = bit u of the basis index (little-endian, as in qgd.bits)
    out = np.array([[1.0 + 0j]])
    for q in reversed(range(n)):
        out = np.kron(out, single if q == u else I2)
    return out


def my_features(smi):
    m = Chem.MolFromSmiles(smi)
    heavy = [a for a in m.GetAtoms() if a.GetAtomicNum() > 1]
    idx = {a.GetIdx(): t for t, a in enumerate(heavy)}
    els = [a.GetSymbol() for a in heavy]
    nh = [a.GetTotalNumHs(includeNeighbors=True) for a in heavy]
    edges = [(idx[b.GetBeginAtomIdx()], idx[b.GetEndAtomIdx()], b.GetBondTypeAsDouble()) for b in m.GetBonds()]
    n = len(els)
    delta = np.array([{"C": 0.0, "N": 0.5, "O": 1.0, "F": 1.5}[e] + 0.25 * h for e, h in zip(els, nh)])
    nop = [(op(I2, u, n) - op(Z_, u, n)) / 2 for u in range(n)]
    H = sum(0.5 * op(X_, u, n) for u in range(n)) - sum(delta[u] * nop[u] for u in range(n)) \
        + sum(w * nop[u] @ nop[v] for u, v, w in edges)
    psi0 = np.zeros(2 ** n, complex); psi0[0] = 1
    feats = []
    for t in np.arange(1, 9) * 0.5:
        psi = expm(-1j * H * t) @ psi0
        p = np.abs(psi) ** 2
        Nexp = np.array([bin(b).count("1") for b in range(2 ** n)])
        pk = np.array([p[Nexp == k].sum() for k in range(10)])
        occ = np.array([[(b >> u) & 1 for u in range(n)] for b in range(2 ** n)], float)
        nm = p @ occ
        el = [nm[[i for i, e in enumerate(els) if e == E_]].mean() if E_ in els else 0.0 for E_ in ["C", "N", "O", "F"]]
        bo = []
        for o in [1.0, 1.5, 2.0, 3.0]:
            es = [(u, v) for u, v, w in edges if w == o]
            bo.append(np.mean([p @ (occ[:, u] * occ[:, v]) for u, v in es]) if es else 0.0)
        feats.append(np.r_[pk, el, bo])
    return np.concatenate(feats), n, m.GetNumHeavyAtoms()


OUT = dict(sample_size=int(len(sample)), molecules=[])
for i in sample:
    smi = d.can.values[i]
    t = time.time(); mine, n, nheavy = my_features(smi); t_mine = time.time() - t
    theirs = qgd.qgd_features(smi)
    stored = F["QGD"][pos[i]]
    els, nh, edges = qgd.mol_graph(smi)
    Om, de, Uu = qgd.params(els, nh)
    mf1 = qgd.meanfield(n, Om, de, Uu, edges, dt=0.005); mf2 = qgd.meanfield(n, Om, de, Uu, edges, dt=0.0005)
    P = qgd.probs_exact(n, Om, de, Uu, edges)
    OUT["molecules"].append(dict(smiles=smi, qubits=n, heavy_atoms=nheavy,
                                 max_abs_diff_independent_vs_qgd=float(np.max(np.abs(mine - theirs))),
                                 max_abs_diff_stored_float32_vs_qgd=float(np.max(np.abs(stored - theirs))),
                                 meanfield_dt_convergence_max_abs=float(np.max(np.abs(mf1 - mf2))),
                                 max_abs_exact_minus_meanfield_occupation=float(np.max(np.abs(P @ qgd.bits(n) - mf1))),
                                 trotter=qgd.trotter_resources(smi), seconds_independent=t_mine))
# U = 0 equivalence on the sample
diffs = []
for i in sample[:6]:
    els, nh, edges = qgd.mol_graph(d.can.values[i]); n = len(els); Om, de, _ = qgd.params(els, nh)
    fq = qgd.features_from_probs(qgd.probs_exact(n, Om, de, 0.0, edges), els, edges)
    fm = qgd.features_from_marginals(qgd.meanfield(n, Om, de, 0.0, edges), els, edges)
    diffs.append(float(np.max(np.abs(fq - fm))))
OUT["U0_exact_vs_meanfield_feature_max_abs"] = max(diffs)
# qubit count = heavy atoms for every universe molecule (stored nq)
heavy = d.heavy.values[U]
OUT["nq_equals_heavy_atom_count_all_universe"] = bool(np.all(F["nq"] == heavy))
OUT["nq_range_universe"] = [int(F["nq"].min()), int(F["nq"].max())]
# Trotter resources over 2000 random universe molecules (gate-model equivalent; nothing was run on hardware)
tr = [qgd.trotter_resources(d.can.values[i]) for i in rng.choice(U, 2000, replace=False)]
OUT["trotter_estimate_2000_random"] = {k: dict(mean=float(np.mean([x[k] for x in tr])), max=int(np.max([x[k] for x in tr]))) for k in tr[0]}
OUT["simulator"] = dict(method="dense Hermitian eigendecomposition (numpy.linalg.eigh) for n<=10, scipy expm_multiply for n>10",
                        dtype="complex128 amplitudes; features stored as float32", shots="none (exact Born probabilities) in the primary model",
                        noise="none in the primary model", qiskit_used=False, hardware_used=False,
                        memory_statevector_bytes_n9=int(16 * 2 ** 9), memory_dense_H_bytes_n9=int(16 * 4 ** 9),
                        memory_statevector_bytes_n14=int(16 * 2 ** 14))
json.dump(OUT, open(os.path.join(A.RES, "a6_quantum_component_check.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in OUT.items() if k != "molecules"}, indent=1))
print([(m["qubits"], m["max_abs_diff_independent_vs_qgd"], m["max_abs_diff_stored_float32_vs_qgd"], m["meanfield_dt_convergence_max_abs"], m["max_abs_exact_minus_meanfield_occupation"]) for m in OUT["molecules"]])
