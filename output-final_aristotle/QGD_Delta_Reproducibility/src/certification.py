"""Conformal certification layer.

Two implementations are exposed and are required to agree (tests/test_certification.py):

1. ``frozen_assess``: the FROZEN B0 decision layer — the unmodified ``evaluate`` function of
   ``analysis/S1/scripts/s1_qm9.py`` — exactly as called by ``analysis/QML/scripts/qml_eval.py::assess``.
2. ``independent_certify``: the independent Stage-1 re-implementation
   (``analysis/STAGE1_AUDIT/scripts/audit_common.py``).

Decision rule for a test pair (i, k) in formula graph G:
    s_ik = |r̂_i − r̂_k|  (pair residual after bond correction and Δ-prediction; used only for calibration/coverage)
    σ_ik = exp(φ_ikᵀ θ),  θ = least squares of log(s + 0.1) on TRAIN pairs (10 classical pair descriptors)
    q    = ⌈(n_cal + 1)(1 − α)⌉-th smallest of the CAL graph maxima max_(i,k)∈G s_ik / σ_ik   (α = 0.05)
    certify iff |Δ̂_ik| > σ_ik · q,   where Δ̂_ik is computable from approximate energies only;
    a certificate is "wrong" iff sign(Δ̂_ik) ≠ sign(Δ_ref,ik) or Δ_ref,ik = 0 (reference = electronic G4(MP2)).
"""
from __future__ import annotations

import numpy as np

from utilities import add_upstream_to_syspath

add_upstream_to_syspath()
from audit_common import independent_certify, conf_q, graph_diff, FEATURES  # noqa: E402,F401


def frozen_assess(C, bcq):
    """Apply the frozen ``evaluate`` (graph-max split conformal, α = 0.05) to corrected per-molecule errors ``bcq``.
    Returns summary dict and per-test-edge arrays (identical logic to qml_eval.assess, GM method)."""
    ns, E = C["ns"], C["E"]
    por = ns["por"]
    out, rec = ns["evaluate"](E, bcq, C["m_tr"], C["m_ca"], C["m_te"], por == "CAL", full=False)
    te = np.where(C["m_te"])[0]
    s, sig, dh, dr, q = rec["s"][te], rec["sig"][te], rec["dhat"][te], rec["dref"][te], rec["qGM"]
    dd = sig * q
    cert = np.abs(dh) > dd
    wrong = cert & ~((np.sign(dh) == np.sign(dr)) & (dr != 0))
    cov = s <= dd
    G = E.graph.values[te]
    ug, ginv = np.unique(G, return_inverse=True)
    ng = len(ug)
    gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
    I, K = E.i.values[te], E.k.values[te]
    uncert = np.unique(np.r_[I[~cert], K[~cert]])
    allm = np.unique(np.r_[I, K])
    summ = dict(q_GM=float(q), n_cert=int(cert.sum()), n_wrong=int(wrong.sum()), graph_coverage=float(gcov.mean()),
                graph_coverage_x=int(gcov.sum()), graph_coverage_cp=list(ns["clopper_pearson"](int(gcov.sum()), ng)),
                edge_coverage=float(cov.mean()), median_bound_kcal=float(np.median(dd)),
                reference_molecules_needed=int(len(uncert)), reference_molecules_total=int(len(allm)),
                mae_pair_residual=float(np.mean(s)), n_test_graphs=int(ng), n_test_edges=int(len(te)),
                n_cal_graphs=int(out["n_cal_graphs"]), conformal_rank=int(out["rank_GM"]))
    return summ, dict(cert=cert, wrong=wrong, cov=cov, bound=dd, dhat=dh, dref=dr, s=s, graph=G, inv=ginv, i=I, k=K)
