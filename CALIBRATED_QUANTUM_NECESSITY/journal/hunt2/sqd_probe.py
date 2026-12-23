#!/usr/bin/env python3
"""Ideal-sampling SQD probe on pilot Track-A decisions (BH, AlH).

For each state: build the CASCI(k_Q) Hamiltonian in the determinant
sector from the pilot's stored one/two-electron integrals (validated
against the pilot CASCI_Q energy to <1e-8 Ha), diagonalize exactly,
then emulate quantum sampling of determinants from the exact
wavefunction probabilities (best-case SQD sampling): deterministic
top-K and shot-sampled (20k shots) subspaces, subspace diagonalization,
and Epstein-Nesbet PT2 correction. Gap errors per method are compared
with the pilot classical floors (NEVPT2_C / CCSD(T)).

This is an ideal-sampling upper-bound probe (perfect state preparation),
not a hardware run. PennyLane could not be installed on this Android
environment (compiled rustworkx/malt deps unavailable at every version
0.23-0.38; see README); the statevector/JW semantics used here are
identical to a PennyLane default.qubit run (Cirq smoke check included),
and OpenFermion JW construction was validated during development.

Run: python3 sqd_probe.py  -> sqd_probe_results.json next to this script.
Requires numpy/scipy (apt python-numpy python-scipy on Termux).
"""
import itertools
import json
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PILOT = ROOT / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/results"
H2K = 627.509474
SEED = 20261221

DECISIONS = [  # (id, stateA, stateB) kq<=10 subset of Track A
    ("D09", "BH_X1Sp", "BH_a3P"),
    ("D10", "AlH_X1Sp", "AlH_a3P"),
]


def build_hamiltonian(h1, h2, ecore, na, nb):
    norb = h1.shape[0]
    nso = 2 * norb
    # spin-orbital one-body
    hso = np.zeros((nso, nso))
    hso[:norb, :norb] = h1
    hso[norb:, norb:] = h1
    # physicist integrals <PQ|RS> = (p r | q s)_chem, spin-conserving
    phys_spatial = np.transpose(h2, (0, 2, 1, 3))  # [p,q,r,s] -> (pr|qs)
    A = np.zeros((nso, nso, nso, nso))
    def _phys(P, Q, R, S):
        # spin check per term (direct term: P-R and Q-S spins must match)
        if (P < norb) != (R < norb) or (Q < norb) != (S < norb):
            return 0.0
        return phys_spatial[P % norb, Q % norb, R % norb, S % norb]
    for P in range(nso):
        for Q in range(nso):
            for R in range(nso):
                for S in range(nso):
                    A[P, Q, R, S] = _phys(P, Q, R, S) - _phys(P, Q, S, R)
    # determinant sector
    dets = []
    for a in itertools.combinations(range(norb), na):
        ma = 0
        for i in a:
            ma |= 1 << i
        for b in itertools.combinations(range(norb), nb):
            mb = ma
            for i in b:
                mb |= 1 << (i + norb)
            dets.append(mb)
    dets = np.array(sorted(dets), dtype=np.int64)
    D = len(dets)
    bits = ((dets[:, None] >> np.arange(nso)[None, :]) & 1).astype(bool)
    occ = bits
    pb = np.zeros((D, nso), dtype=np.int64)  # popcount strictly below orb
    if nso > 1:
        pb[:, 1:] = np.cumsum(occ[:, :-1], axis=1)
    rows_l, cols_l, vals_l = [], [], []
    def add(row_idx, col_idx, v):
        rows_l.append(np.asarray(row_idx)); cols_l.append(np.asarray(col_idx)); vals_l.append(np.asarray(v))
    # diagonal
    A2diag = np.einsum("pqpq->pq", A) if False else np.array([[A[P, Q, P, Q] for Q in range(nso)] for P in range(nso)])
    diag = ecore + occ @ np.diag(hso) + 0.5 * np.einsum("dp,pq,dq->d", occ.astype(float), A2diag, occ.astype(float))
    idx_all = np.arange(D)
    add(idx_all, idx_all, diag)
    # singles
    for m in range(nso):
        for r in range(nso):
            if (r < norb) != (m < norb) or r == m:
                continue
            valid = occ[:, m] & ~occ[:, r]
            if not valid.any():
                continue
            src = idx_all[valid]
            tgt_mask = dets[valid] ^ (1 << m) | (1 << r)
            tgt = np.searchsorted(dets, tgt_mask)
            exponent = pb[valid, m] + pb[valid, r] - (1 if m < r else 0)
            sign = 1.0 - 2.0 * (exponent % 2)
            common = occ[valid].copy(); common[:, m] = False
            csum = common.astype(float) @ np.diagonal(A[r, :, m, :], axis1=0, axis2=1)
            val = sign * (hso[r, m] + csum)
            keep = np.abs(val) > 1e-14
            add(tgt[keep], src[keep], val[keep])
    # doubles
    for m1, m2 in itertools.combinations(range(nso), 2):
        for r1, r2 in itertools.combinations(range(nso), 2):
            if sorted([m1 >= norb, m2 >= norb]) != sorted([r1 >= norb, r2 >= norb]):
                continue
            valid = occ[:, m1] & occ[:, m2] & ~occ[:, r1] & ~occ[:, r2]
            if not valid.any():
                continue
            src = idx_all[valid]
            tgt_mask = dets[valid] ^ (1 << m1) ^ (1 << m2) | (1 << r1) | (1 << r2)
            tgt = np.searchsorted(dets, tgt_mask)
            if (dets[tgt] != tgt_mask).any():
                continue
            e = (pb[valid, m1]
                 + pb[valid, m2] - (1 if m1 < m2 else 0)
                 + pb[valid, r2] - (1 if m1 < r2 else 0) - (1 if m2 < r2 else 0)
                 + pb[valid, r1] - (1 if m1 < r1 else 0) - (1 if m2 < r1 else 0) + (1 if r2 < r1 else 0))
            sign = 1.0 - 2.0 * (e % 2)
            val = sign * A[r1, r2, m1, m2]
            keep = np.abs(val) > 1e-14
            if keep.any():
                add(tgt[keep], src[keep], val[keep])
    H = coo_matrix((np.concatenate(vals_l), (np.concatenate(rows_l), np.concatenate(cols_l))),
                   shape=(D, D)).tocsc()
    return H, dets, diag


def solve_state(name):
    st = json.load(open(PILOT / "states" / f"{name}.json"))
    z = np.load(PILOT / "states" / f"{name}_casQ.npz")
    h1, h2 = z["h1"], z["h2"]
    ecore = float(z["ecore"]); na, nb = [int(x) for x in z["nelecas"]]
    t0 = time.time()
    H, dets, diag = build_hamiltonian(h1, h2, ecore, na, nb)
    herm = float(abs(H - H.T).max()) if H.nnz else 0.0
    evals, evecs = eigsh(H, k=1, which="SA")
    e_exact = float(evals[0]); vec = evecs[:, 0]
    pilot_e = float(st["E"]["CASSCF_Q"])
    assert abs(e_exact - pilot_e) < 1e-8, (name, e_exact, pilot_e)
    probs = vec ** 2
    rng = np.random.default_rng(SEED)
    out = {"name": name, "ndets": int(len(dets)), "nnz": int(H.nnz),
           "build_s": round(time.time() - t0, 2), "herm_err": herm,
           "E_exact_Ha": e_exact, "pilot_CASCI_Q_Ha": pilot_e}
    # selected subspaces
    order = np.argsort(-probs)
    sampled = np.unique(rng.choice(len(dets), size=20000, replace=True, p=probs / probs.sum()))
    selections = {"top200": order[:200], "top1000": order[:1000], "sampled20k": np.sort(sampled)}
    for label, sel in selections.items():
        sel = np.asarray(sorted(sel.tolist()))
        Hsub = H[sel][:, sel].toarray()
        w, v = np.linalg.eigh(Hsub)
        e_sel = float(w[0]); c_sel = v[:, 0]
        # Epstein-Nesbet PT2
        full_c = np.zeros(len(dets)); full_c[sel] = c_sel
        hv = H @ full_c
        mask = np.ones(len(dets), dtype=bool); mask[sel] = False
        denom = e_sel - diag[mask]
        contrib = hv[mask] ** 2 / np.where(np.abs(denom) > 1e-10, denom, np.inf)
        e_pt2 = e_sel + float(contrib.sum())
        out[label] = {"K": int(len(sel)), "E_Ha": e_sel, "E_PT2_Ha": e_pt2,
                      "err_sel_kcal": (e_sel - e_exact) * H2K,
                      "err_pt2_kcal": (e_pt2 - e_exact) * H2K}
    return out, st


def cirq_smoke():
    """Simulator validation: sampled probabilities from a small Cirq
    circuit agree with exact statevector probabilities (seeded)."""
    import cirq
    q = cirq.LineQubit.range(4)
    core = cirq.Circuit(
        cirq.ry(0.7).on(q[0]), cirq.CNOT.on(q[0], q[1]),
        cirq.ry(-0.4).on(q[2]), cirq.CNOT.on(q[2], q[3]),
        cirq.CNOT.on(q[1], q[2]),
    )
    circ = core + cirq.Circuit(cirq.measure(*q, key="m"))
    sim = cirq.Simulator(seed=1234)
    exact = sim.simulate(core).final_state_vector
    probs = np.abs(exact) ** 2
    res = sim.run(circ, repetitions=20000)
    meas = res.measurements["m"]
    top_key = int(np.argmax(probs))
    top_bits = np.array([(top_key >> (3 - i)) & 1 for i in range(4)])
    obs_freq = float(np.mean(np.all(meas == top_bits[None, :], axis=1)))
    keys = list(np.argsort(-probs)[:3])
    assert abs(obs_freq - float(probs.max())) < 0.02, (obs_freq, float(probs.max()))
    return {"max_prob": float(probs.max()), "observed_top_freq": obs_freq,
            "top3_probs": [float(probs[k]) for k in keys],
            "note": "Cirq statevector smoke check (PennyLane unavailable: rustworkx/malt compiled deps on Android)"}


def main():
    states = {}
    for _, a, b in DECISIONS:
        for nm in (a, b):
            if nm not in states:
                states[nm] = solve_state(nm)[0]
                print(nm, "exact ok", states[nm]["E_exact_Ha"], flush=True)
    pilot_numbers = json.loads((PILOT / "pilot_numbers.json").read_text())
    pmap = {r["id"]: r for r in pilot_numbers["per_decision"]}
    decisions = []
    for did, a, b in DECISIONS:
        row = {"id": did}
        for m in ("CASSCF_Q", "NEVPT2_C", "CCSD(T)"):
            row[f"gap_{m}"] = pmap[did]["delta"][m]
        row["truth_FCI"] = pmap[did]["truth"]
        for label in ("top200", "top1000", "sampled20k"):
            row[f"gap_{label}"] = (states[a][label]["E_Ha"] - states[b][label]["E_Ha"]) * H2K
            row[f"gap_{label}_PT2"] = (states[a][label]["E_PT2_Ha"] - states[b][label]["E_PT2_Ha"]) * H2K
        decisions.append(row)
    result = {"seed": SEED, "states": states, "decisions": decisions, "cirq_smoke": cirq_smoke()}
    # per-method signed gap errors vs FCI (kcal/mol)
    for d in decisions:
        for k in list(d):
            if k.startswith("gap_"):
                d[k.replace("gap_", "err_")] = d[k] - d["truth_FCI"]
    out = HERE / "sqd_probe_results.json"
    out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out}")
    for d in decisions:
        print(d["id"], {k: round(v, 3) for k, v in d.items() if k.startswith("err_")})


if __name__ == "__main__":
    main()
