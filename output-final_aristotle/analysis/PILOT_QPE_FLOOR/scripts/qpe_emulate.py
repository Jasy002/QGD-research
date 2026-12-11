"""Exact-spectrum emulation of ideal (noise-free, fault-tolerant) QPE statistics for each decision.

For each state, the k_Q active-space Hamiltonian spectrum (6 lowest roots in the target symmetry
and spin) and the weight of the leading determinant in each root are taken from the computed
results. The trial state is the leading determinant of the ground root. The weight not covered
by the 6 roots is placed far above the spectrum, which is conservative for the ground-state
estimator because it never lands near the ground state.

Textbook QPE with grid spacing equal to the target precision eps returns a grid point whose
offset from the exact eigenphase follows the Fejer (sinc^2) kernel, in the large-register limit.
Per energy, M shots are taken. Estimator: the lowest outcome supported by >= 2 shots within
+-1.5 grid spacings; the estimate is the median of the shots in that window.

Adaptive protocol and thresholds: identical to analyze.py (pre-registered).
"""
import json, math, os, sys
import numpy as np
import analyze as AN
from pauli_norm import pauli_norm_formula

H2K = AN.H2K
RNG = np.random.default_rng(20261001)
KWIN = 60


def sample_qpe(roots_kcal, weights, eps, M):
    w = np.array(weights, float)
    w_rest = max(0.0, 1.0 - w.sum())
    E = np.array(roots_kcal, float)
    probs = np.append(w, w_rest); probs /= probs.sum()
    Efull = np.append(E, E[-1] + 300.0)
    js = RNG.choice(len(Efull), size=M, p=probs)
    out = np.empty(M)
    u = RNG.random()  # the phase grid is not aligned with the eigenvalues: random offset
    for i, j in enumerate(js):
        x = Efull[j] / eps + u
        k0 = math.floor(x)
        ks = np.arange(k0 - KWIN, k0 + KWIN + 1)
        d = x - ks
        p = np.sinc(d) ** 2
        p /= p.sum()
        out[i] = (RNG.choice(ks, p=p) - u) * eps
    return out


def estimate(samples, eps):
    s = np.sort(samples)
    for v in s:
        win = s[np.abs(s - v) <= 1.5 * eps]
        if len(win) >= 2:
            return float(np.median(win))
    return float(s[0])


def shots_needed(rounds_budget, delta=AN.DELTA, wmin=0.5):
    # P(no shot in ground state) <= delta/(4*rounds) assuming leading-determinant weight >= wmin
    return int(math.ceil(math.log(4 * rounds_budget / delta) / -math.log(1 - wmin)))


def emulate_decision(stA, stB, bq, truth, nrep=1000, eps0=AN.EPS0, eps_min=AN.EPS_MIN):
    rA = (np.array(stA["casQ_roots"]) - stA["casQ_roots"][0]) * H2K
    rB = (np.array(stB["casQ_roots"]) - stB["casQ_roots"][0]) * H2K
    offA, offB = stA["casQ_roots"][0] * H2K, stB["casQ_roots"][0] * H2K
    dq = offA - offB
    Rmax = int(math.ceil(math.log2(eps0 / eps_min))) + 1
    M = shots_needed(Rmax)
    stats = dict(certified=0, floor=0, unresolved=0, wrong_vs_exact_cas=0, wrong_vs_fci=0,
                 rounds=[], cost_rel=[])
    for _ in range(nrep):
        eps, s, R = eps0, 0.0, 0
        while True:
            R += 1
            s += 1.0 / eps
            eA = estimate(sample_qpe(rA, stA["casQ_leaddet_weights"], eps, M), eps) + offA
            eB = estimate(sample_qpe(rB, stB["casQ_leaddet_weights"], eps, M), eps) + offB
            dh = eA - eB
            hw = 2 * eps
            if abs(dh) - hw > bq:
                stats["certified"] += 1
                if np.sign(dh) != np.sign(dq):
                    stats["wrong_vs_exact_cas"] += 1
                if np.sign(dh) != np.sign(truth):
                    stats["wrong_vs_fci"] += 1
                break
            if abs(dh) + hw <= bq:
                stats["floor"] += 1
                break
            if eps / 2 < eps_min:
                stats["unresolved"] += 1
                break
            eps /= 2
        stats["rounds"].append(R)
        stats["cost_rel"].append(s / (1.0 / AN.EPS_CHEM))
    M_uni = shots_needed(1)
    return dict(M_adaptive=M, M_uniform=M_uni, nrep=nrep,
                p_certified=stats["certified"] / nrep, p_floor=stats["floor"] / nrep,
                p_unresolved=stats["unresolved"] / nrep,
                p_wrong_vs_exact_cas=stats["wrong_vs_exact_cas"] / nrep,
                p_wrong_vs_fci=stats["wrong_vs_fci"] / nrep,
                mean_rounds=float(np.mean(stats["rounds"])),
                mean_cost_ratio_vs_uniform=float(np.mean(stats["cost_rel"])) * M / M_uni)


def lambdas(S):
    out = {}
    for name in S:
        f = os.path.join(AN.RES, "states", name + "_casQ.npz")
        if os.path.exists(f):
            d = np.load(f)
            out[name] = float(pauli_norm_formula(d["h1"], d["h2"]))
    return out


if __name__ == "__main__":
    S = AN.load_states()
    rows = AN.decision_table(S)
    lam = lambdas(S)
    res = {}
    for r in rows:
        bq = AN.loo_floor(rows, AN.QUANTUM, r["id"])
        em = emulate_decision(S[r["A"]], S[r["B"]], bq, r["truth"])
        # absolute query counts per energy at uniform chemical accuracy (eps in hartree)
        eps_ha = AN.EPS_CHEM / H2K
        q_uni = sum(math.pi * lam[x] / (2 * eps_ha) for x in (r["A"], r["B"]))
        em.update(lambda_A=lam[r["A"]], lambda_B=lam[r["B"]], bq=bq,
                  walk_queries_uniform_per_shot_both_states=q_uni)
        res[r["id"]] = em
        print(r["id"], json.dumps(em))
    json.dump(res, open(os.path.join(AN.RES, "qpe_emulation.json"), "w"), indent=1)
