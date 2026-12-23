#!/usr/bin/env python3
"""Molecular quantum-data probe: ground-vs-excited discrimination.

Unknown copies are molecular CASCI(k_Q) states (pilot BH/AlH singlets:
ground vs first excited root in the same (na, nb) sector, identified by
matching the pilot's CASCI_Q root energies). Compare:
  (a) coherent swap test vs the known ground state: acceptance
      p = (1+F)/2 with F=1 (ground) vs F=0 (orthogonal excited), so the
      all-accept rule needs N with 2^-N < 0.01  ->  N=7 copies.
  (b) classical determinant-basis sampling: i.i.d. samples from the
      determinant distributions p (ground) and q (excited); sample
      complexity from the Chernoff information
      C = -log min_{0<=lam<=1} sum_i p_i^lam q_i^(1-lam),
      N_classical ~= log(100)/C for 1% error (asymptotic Chernoff bound).

Reuses the validated determinant-sector Hamiltonian builder from
sqd_probe.py. Run: python3 molecular_qdata_probe.py
"""
import json
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import eigsh

import sqd_probe as SQ

HERE = Path(__file__).resolve().parent
PILOT = SQ.PILOT


def chernoff(p, q):
    lam = np.linspace(0.01, 0.99, 99)
    # sum p^lam q^(1-lam), guarding zeros
    vals = []
    for L in lam:
        vals.append(float(np.sum(np.power(p, L) * np.power(q, 1 - L))))
    i = int(np.argmin(vals))
    return -float(np.log(vals[i])), float(lam[i])


def analyse_state(name):
    st = json.load(open(PILOT / "states" / f"{name}.json"))
    z = np.load(PILOT / "states" / f"{name}_casQ.npz")
    H, dets, diag = SQ.build_hamiltonian(z["h1"], z["h2"], float(z["ecore"]),
                                         int(z["nelecas"][0]), int(z["nelecas"][1]))
    k = 24
    evals, evecs = eigsh(H, k=k, which="SA")
    order = np.argsort(evals)
    evals, evecs = evals[order], evecs[:, order]
    roots = st["casQ_roots"]
    # ground = lowest; excited = eigenvector whose energy matches roots[1] (same symmetry sector in pilot)
    e0 = float(evals[0])
    assert abs(e0 - float(roots[0])) < 1e-8, (name, e0, roots[0])
    j = int(np.argmin(np.abs(evals - float(roots[1]))))
    e1 = float(evals[j])
    assert abs(e1 - float(roots[1])) < 1e-8, (name, e1, roots[1], evals.tolist())
    p = evecs[:, 0] ** 2
    q = evecs[:, j] ** 2
    overlap = float(abs(np.vdot(evecs[:, 0], evecs[:, j])) ** 2)
    C, lam = chernoff(p, q)
    n_classical = float(np.log(100.0) / C) if C > 0 else float("inf")
    # classical fidelity (Bhattacharyya) between determinant distributions
    bc = float(np.sum(np.sqrt(p * q)))
    return {
        "state": name, "ndets": int(len(dets)),
        "E_ground_Ha": e0, "E_excited_Ha": e1,
        "E_excited_gap_kcal": (e1 - e0) * SQ.H2K,
        "overlap_ground_excited": overlap,
        "chernoff_information": C, "chernoff_lambda": lam,
        "N_classical_1pct_Chernoff": n_classical,
        "N_coherent_swap_1pct": 7,
        "ratio_classical_over_coherent": n_classical / 7.0,
        "bhattacharyya_coeff_detdistributions": bc,
    }


def main():
    rows = [analyse_state(nm) for nm in ("BH_X1Sp", "AlH_X1Sp")]
    spin_rows = [spin_discrimination(nm) for nm in ("BH_X1Sp", "AlH_X1Sp")]
    result = {"seed": SQ.SEED, "states": rows, "spin_discrimination": spin_rows,
              "note": ("Coherent: all-accept swap rule, p_acc=(1+F)/2, F=1 vs 0 -> N=7 for 1% error. "
                       "Classical: determinant-basis i.i.d. sampling, Chernoff asymptotic N=log(100)/C. "
                       "Ideal state preparation assumed for both (exact CASCI vectors).")}
    out = HERE / "molecular_qdata_results.json"
    out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(r["state"], "gap_kcal", round(r["E_excited_gap_kcal"], 3),
              "overlap", f"{r['overlap_ground_excited']:.2e}",
              "C", round(r["chernoff_information"], 5),
              "N_classical", round(r["N_classical_1pct_Chernoff"], 1),
              "ratio", round(r["ratio_classical_over_coherent"], 2))
    for r in spin_rows:
        print("SPIN", r["state"], "gap_kcal", round(r["singlet_triplet_gap_kcal"], 3),
              "BC", round(r["bhattacharyya_coeff"], 4), "C", round(r["chernoff_information"], 5),
              "N_classical", round(r["N_classical_1pct_Chernoff"], 1),
              "ratio", round(r["ratio_classical_over_coherent"], 2),
              "hardestBC", round(r["hardest_partner"]["BC"], 4))
    print(f"wrote {out}")




def spin2_expectation(vec, dets, norb):
    """<S^2> for a sector vector: Sz fixed by sector; apply S- S+ via
    beta->alpha flips (S+ then S-), S^2 = Sz(Sz+1) + S- S+ (for the
    S- S+ ordering accumulated here we compute S+ first then S-,
    giving <S^2> = Sz(Sz+1) + <S- S+> with Sz from the sector counts
    inferred from the first determinant)."""
    dets = list(dets)
    idx = {m: i for i, m in enumerate(dets)}
    na = sum(1 for i in range(norb) if dets[0] >> i & 1)
    nb = sum(1 for i in range(norb, 2 * norb) if dets[0] >> i & 1)
    sz = (na - nb) / 2.0
    # apply S+ : sum_p a^dag_{p,alpha} a_{p,beta}
    def apply_Splus(v):
        out = np.zeros_like(v)
        for j, mk in enumerate(dets):
            if v[j] == 0:
                continue
            for p in range(norb):
                if (mk >> (p + norb)) & 1 and not (mk >> p) & 1:
                    mm = mk ^ (1 << (p + norb)) | (1 << p)
                    # phase: sign from annihilating beta p then creating alpha p
                    def phase(mask, orb):
                        return -1.0 if (bin(mask & ((1 << orb) - 1)).count("1") % 2) else 1.0
                    ph = phase(mk, p + norb) * phase(mk ^ (1 << (p + norb)), p)
                    out[idx[mm]] += ph * v[j]
        return out
    def apply_Sminus(v):
        out = np.zeros_like(v)
        for j, mk in enumerate(dets):
            if v[j] == 0:
                continue
            for p in range(norb):
                if (mk >> p) & 1 and not (mk >> (p + norb)) & 1:
                    mm = mk ^ (1 << p) | (1 << (p + norb))
                    def phase(mask, orb):
                        return -1.0 if (bin(mask & ((1 << orb) - 1)).count("1") % 2) else 1.0
                    ph = phase(mk, p) * phase(mk ^ (1 << p), p + norb)
                    out[idx[mm]] += ph * v[j]
        return out
    # note: apply_Splus maps sector (na,nb) -> (na+1,nb-1); our dets list is
    # only the (na,nb) sector, so S+ images leave the sector. Work instead
    # with S- S+ acting within sector via intermediate dict over all masks:
    return None  # replaced by spin_discrimination below (dict-based)


def spin_discrimination(name):
    """Singlet ground vs lowest triplet (m=0) eigenstate of the same
    sector Hamiltonian (same MO basis): determinant distributions,
    Chernoff sample complexity of classical discrimination."""
    st = json.load(open(PILOT / "states" / f"{name}.json"))
    z = np.load(PILOT / "states" / f"{name}_casQ.npz")
    norb = int(z["h1"].shape[0]); na, nb = [int(x) for x in z["nelecas"]]
    H, dets, diag = SQ.build_hamiltonian(z["h1"], z["h2"], float(z["ecore"]), na, nb)
    dets = list(dets)
    evals, evecs = eigsh(H, k=24, which="SA")
    order = np.argsort(evals); evals, evecs = evals[order], evecs[:, order]
    # <S^2> via dict-based S- S+ within full mask space
    idx = {m: i for i, m in enumerate(dets)}
    def phase(mask, orb):
        return -1.0 if (bin(mask & ((1 << orb) - 1)).count("1") % 2) else 1.0
    def apply_Sminus_Splus(v):
        # intermediate masks (na+1, nb-1) handled via dict accumulations
        inter = {}
        for j, mk in enumerate(dets):
            if v[j] == 0: continue
            for p in range(norb):
                if (mk >> (p + norb)) & 1 and not (mk >> p) & 1:
                    ph = phase(mk, p + norb) * phase(mk ^ (1 << (p + norb)), p)
                    mm = mk ^ (1 << (p + norb)) | (1 << p)
                    inter[mm] = inter.get(mm, 0.0) + ph * v[j]
        out = np.zeros_like(v)
        for mm, amp in inter.items():
            for p in range(norb):
                if (mm >> p) & 1 and not (mm >> (p + norb)) & 1:
                    ph = phase(mm, p) * phase(mm ^ (1 << p), p + norb)
                    back = mm ^ (1 << p) | (1 << (p + norb))
                    if back in idx:
                        out[idx[back]] += ph * amp
        return out
    sz = (na - nb) / 2.0
    s2 = []
    for j in range(evecs.shape[1]):
        v = evecs[:, j]
        s2.append(float(sz * (sz + 1) + np.vdot(v, apply_Sminus_Splus(v)).real))
    # triplet m=0: lowest eigenstate with <S^2> close to 2
    cand = [j for j in range(len(evals)) if abs(s2[j] - 2.0) < 0.05]
    assert cand, (name, s2[:8])
    jt = cand[0]
    p = evecs[:, 0] ** 2; q = evecs[:, jt] ** 2
    C, lam = chernoff(p, q)
    bc = float(np.sum(np.sqrt(p * q)))
    n_cl = float(np.log(100.0) / C) if C > 0 else float("inf")
    # hardest-to-distinguish partner among scanned states (max BC vs ground)
    bcs = []
    for j in range(evecs.shape[1]):
        if j == 0: continue
        bcs.append((float(np.sum(np.sqrt(p * (evecs[:, j] ** 2)))), j, float(evals[j]), float(s2[j])))
    bcs.sort(reverse=True)
    return {
        "state": name, "singlet_E_Ha": float(evals[0]),
        "triplet_m0_E_Ha": float(evals[jt]), "triplet_index": int(jt),
        "singlet_triplet_gap_kcal": float((evals[jt] - evals[0]) * SQ.H2K),
        "overlap_singlet_triplet": float(abs(np.vdot(evecs[:, 0], evecs[:, jt])) ** 2),
        "chernoff_information": C, "chernoff_lambda": lam,
        "N_classical_1pct_Chernoff": n_cl, "N_coherent_swap_1pct": 7,
        "ratio_classical_over_coherent": n_cl / 7.0,
        "bhattacharyya_coeff": bc,
        "hardest_partner": {"BC": bcs[0][0], "index": int(bcs[0][1]),
                            "E_Ha": bcs[0][2], "S2": bcs[0][3]},
        "S2_first8": [round(x, 4) for x in s2[:8]],
    }


if __name__ == "__main__":
    main()
