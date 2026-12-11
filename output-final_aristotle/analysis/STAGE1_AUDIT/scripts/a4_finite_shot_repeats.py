"""STAGE-1 audit A4: finite-shot audit.
(1) Reproduction check: with the stored finite-shot features (data/features_noise.npz) and the stored Q1 hyper-parameters,
    the audit KRR runner must reproduce the stored Q1_shots1000 predictions and 246 certificates.
(2) Seed determinism: compute_features.py seeds each molecule's sampler with np.random.default_rng([QSEED, i, hash(mode) % 100000]);
    Python's str hash is salted per interpreter (PYTHONHASHSEED), so the recorded draw cannot be regenerated.
(3) Repeated independent finite-shot realisations (1,000 shots per time point, fully fixed seeds), each propagated through the
    unchanged Q1 training (stored hyper-parameters, as in the frozen noise stage) and the certification layer.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py [NREP] [SHOTS]"""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A
import qgd
from krr_runner import run_single

NREP = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SHOTS = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
C, ns, d, por, E, F = A.load()
U = F["U"]; N = len(d)
pos = np.full(N, -1); pos[U] = np.arange(len(U))
CAN = d.can.values
bc = A.bond_correct(d, por, "GFN2-xTB")
m_tr, m_ca, m_te = C["m_tr"], C["m_ca"], C["m_te"]
HPQ = (0.25, 0.01)
FN = np.load(os.path.join(A.QML, "data", "features_noise.npz"))
idx = FN["idx"]


def evaluate(X):
    g, _ = run_single("rbf", X, pos, C["sub"], bc, C["fold"], C["tr_edge_mol"], U, N, hp=HPQ)
    r, rec = A.independent_certify(E, d, bc - g, m_tr, m_ca, m_te)
    return g, r, rec


def feat(args):
    i, r = args
    rng = np.random.default_rng([20260929, int(i), 7000 + r, SHOTS])
    return qgd.qgd_features(CAN[i], shots=SHOTS, rng=rng).astype(np.float32)


if __name__ == "__main__":
    OUT = dict(shots=SHOTS, n_molecules_sampled=int(len(idx)))
    tag = "" if SHOTS == 1000 else f"_s{SHOTS}"
    if SHOTS == 1000:
        X = F["QGD"].copy(); X[pos[idx]] = FN["shots1000"]
        g, r, rec = evaluate(X)
        gst = A.load_pred(A.QML, "Q1_shots1000", U, N)[:, 0]
        OUT["reproduce_stored"] = dict(n_cert=r["n_cert"], n_wrong=r["n_wrong"], max_abs_pred_diff=float(np.nanmax(np.abs(g[U] - gst[U]))))
        print("stored-feature reproduction", OUT["reproduce_stored"], flush=True)
        B0, _ = A.independent_certify(E, d, bc, m_tr, m_ca, m_te)
        OUT["B0_n_cert"] = B0["n_cert"]
    reps = []
    for r_ in range(NREP):
        t = time.time()
        with Pool(8) as p:
            Fs = np.array(p.map(feat, [(i, r_) for i in idx], chunksize=64))
        ts = time.time() - t
        X = F["QGD"].copy(); X[pos[idx]] = Fs
        g, res, rec = evaluate(X)
        reps.append(dict(rep=r_, n_cert=res["n_cert"], n_wrong=res["n_wrong"], graph_coverage=res["graph_coverage"], q=res["q"], sim_seconds=ts,
                         total_seconds=time.time() - t))
        print(reps[-1], flush=True)
    c = np.array([x["n_cert"] for x in reps])
    OUT["repeats"] = reps
    OUT["summary"] = dict(n=int(len(c)), mean=float(c.mean()), sd=float(c.std(ddof=1)) if len(c) > 1 else None, min=int(c.min()), max=int(c.max()),
                          t_ci95_mean=[float(c.mean() - 2.262 * c.std(ddof=1) / np.sqrt(len(c))), float(c.mean() + 2.262 * c.std(ddof=1) / np.sqrt(len(c)))] if len(c) == 10 else None,
                          wrong_total=int(sum(x["n_wrong"] for x in reps)), frac_reps_below_B0_287=float(np.mean(c < 287)))
    json.dump(OUT, open(os.path.join(A.RES, f"a4_finite_shot_repeats{tag}.json"), "w"), indent=1)
    print(json.dumps(OUT["summary"], indent=1))
