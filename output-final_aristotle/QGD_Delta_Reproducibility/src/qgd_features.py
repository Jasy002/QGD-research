"""QGD feature map (re-export of the original ``analysis/QML/scripts/qgd.py``; nothing is re-implemented).

H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_(u,v)∈E w_uv n_u n_v,   n_u = (1 − Z_u)/2,
one qubit per heavy atom, δ_u = δ(element) + η·(attached H), w_uv = bond order, |0…0⟩ initial state,
exact state-vector evolution (dense eigendecomposition for n ≤ 10), Z-basis readout at t = 0.5, 1.0, …, 4.0.
Per time point: P(N = k) for k = 0..9, mean occupation per element (C, N, O, F) and mean ⟨n_u n_v⟩ per bond order
(1, 1.5, 2, 3) → 18 features × 8 times = 144 features per molecule.  All parameters fixed a priori (no training)."""
from utilities import add_upstream_to_syspath

add_upstream_to_syspath()
from qgd import (DELTA, ETA, OMEGA, UINT, TIMES, ELEMS, BORDERS, KMAX, NFEAT_PER_T,  # noqa: E402,F401
                 mol_graph, params, hamiltonian, probs_exact, features_from_probs, qgd_features, trotter_resources)
