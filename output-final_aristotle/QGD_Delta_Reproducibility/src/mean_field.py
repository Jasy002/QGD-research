"""Matched classical control: mean-field (product-state) approximation of the SAME Hamiltonian, with the same
readout map evaluated on the product distribution (re-export of ``analysis/QML/scripts/qgd.py``).

Each spin S_u obeys dS_u/dt = B_u × S_u with B_u = (Ω, 0, h_u), h_u = δ_u − U Σ_v w_uv ⟨n_v⟩ (RK4, dt = 0.005);
P(N = k) is the Poisson-binomial distribution of the marginals and ⟨n_u n_v⟩ is replaced by ⟨n_u⟩⟨n_v⟩.
It is therefore a mean-field approximation of the same dynamics, not "the same dynamics"."""
from utilities import add_upstream_to_syspath

add_upstream_to_syspath()
from qgd import meanfield, mf_features, features_from_marginals  # noqa: E402,F401
