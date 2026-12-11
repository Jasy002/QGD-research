"""Finite-shot results for setups A and B (Table 5; source data of Figure 5a, b).  Setups are reported SEPARATELY and never
pooled.  Setup C (Table 5c; Figure 5c) is read from the Stage-2 records by extract_stage2_supplementary.py.

Setup A — trained AND deployed on 1,000-shot features (Stage-1 audit, a4_finite_shot_repeats.py; 10 seeded runs).
Setup B — trained on EXACT features, deployed on shot features (Stage-2 FS1, s2_shots_fs1.py; 20 seeded runs at 1,000
          shots, 10 at 10,000 shots).

Default mode (seconds): re-derives the summary statistics from the recorded per-realisation files and checks them.
Options
  --rerun-a R [R ...]   regenerate setup-A realisation(s) R with the original seeded sampler and the original training /
                        certification code (≈80 s each) and compare with the recorded counts.
  --rerun-b R [R ...]   regenerate setup-B 1,000-shot realisation(s) R with the original Stage-2 code path (≈30 s each).
usage (from QGD_Delta_Reproducibility/):  python scripts/reproduce_finite_shot.py [--rerun-a 0] [--rerun-b 0]
output: results/finite_shot/finite_shot_setupA.json, results/finite_shot/finite_shot_setupB.json
"""
import argparse
import os
import sys

import _bootstrap  # noqa: F401
import numpy as np

from utilities import check, dump_json, load_json, repo_path
from finite_shot import setup_a, setup_b

ap = argparse.ArgumentParser()
ap.add_argument("--rerun-a", type=int, nargs="*", default=[])
ap.add_argument("--rerun-b", type=int, nargs="*", default=[])
args = ap.parse_args()

A = setup_a()
B = setup_b()
CA, CB = [], []
CA.append(check("setup A: 10 realisations", A["n_realisations"], 10))
CA.append(check("setup A mean 242.9", round(A["mean"], 1), 242.9))
CA.append(check("setup A sd 26.0", round(A["sd"], 1), 26.0))
CA.append(check("setup A: all realisations below B0 (287)", A["n_below_B0"], 10))
b1 = B["by_shots"]["1000"]
CB.append(check("setup B: 20 realisations at 1,000 shots", b1["n_realisations"], 20))
CB.append(check("setup B mean 19.1", round(b1["mean"], 1), 19.1))   # 19.15 is stored; see note
CB.append(check("setup B sd 7.8", round(b1["sd"], 1), 7.8))
CB.append(check("setup B wrong-certificate rate ~15%", round(100 * b1["wrong_rate"]), 15))
CB.append(check("setup B noiseless reference through same code path = 352", B["noiseless_same_code_path"], 352))
rec = load_json(repo_path("analysis/STAGE2/results/s2_summary.json"))["FS1"]["1000"]
CB.append(check("setup B per-run counts == Stage-2 summary", b1["per_run_cert"], rec["per_run"]))
B["note_rounding"] = ("mean = 19.15 exactly (383/20); reported as 19.1 in the frozen record (round-half-to-even of the "
                      "two-decimal value); 19.2 would be the round-half-up value. Both are within the reported precision.")

if args.rerun_a:
    sys.argv = ["a4_finite_shot_repeats.py", "1", "1000"]   # module reads NREP/SHOTS from argv at import
    sys.path.insert(0, repo_path("stage1_scripts"))
    from multiprocessing import Pool
    import a4_finite_shot_repeats as A4
    A["reruns"] = []
    for r in args.rerun_a:
        with Pool(8) as p:
            Fs = np.array(p.map(A4.feat, [(i, r) for i in A4.idx], chunksize=64))
        X = A4.F["QGD"].copy(); X[A4.pos[A4.idx]] = Fs
        _, res, _ = A4.evaluate(X)
        A["reruns"].append(dict(rep=r, n_cert=res["n_cert"], n_wrong=res["n_wrong"], recorded=A["per_run_cert"][r]))
        CA.append(check(f"setup A rerun {r} certificates", res["n_cert"], A["per_run_cert"][r]))
        CA.append(check(f"setup A rerun {r} wrong", res["n_wrong"], A["per_run_wrong"][r]))
        print("A", A["reruns"][-1], flush=True)

if args.rerun_b:
    sys.path.insert(0, repo_path("stage2_scripts"))
    import s2_run as R
    import s2_krr as K
    M, LAM = 0.25, 0.01
    sub = R.C["sub"]; rows = R.POS2[sub]; y = R.bc[sub]; fold = R.FOLD[sub]
    B["reruns"] = []
    for r in args.rerun_b:
        Xs = R.shot_features(1000, r)
        bl, dep = R.blocks_for("Q", Xs)
        rep2 = K.Rep(bl, rows)
        pe2 = K.crossfit(rep2, rows, y, fold, dep[R.TR_EDGE], R.FOLD[R.TR_EDGE], M, LAM)
        ev2 = K.fit_predict(rep2, rows, y, M, [LAM], dep[R.EVAL_MOLS])[0]
        ms, _ = R.evaluate_g(R.assemble(ev2, pe2))
        B["reruns"].append(dict(rep=r, n_cert=ms["n_cert"], n_wrong=ms["n_wrong"], recorded=b1["per_run_cert"][r]))
        CB.append(check(f"setup B rerun {r} certificates", ms["n_cert"], b1["per_run_cert"][r]))
        CB.append(check(f"setup B rerun {r} wrong", ms["n_wrong"], b1["per_run_wrong"][r]))
        print("B", B["reruns"][-1], flush=True)

A["checks"], B["checks"] = CA, CB
A["all_checks_pass"] = all(c["match"] for c in CA); B["all_checks_pass"] = all(c["match"] for c in CB)
A["DO_NOT_POOL_WITH"] = "setup B"; B["DO_NOT_POOL_WITH"] = "setup A"
dump_json(A, "finite_shot", "finite_shot_setupA.json")
dump_json(B, "finite_shot", "finite_shot_setupB.json")
print("A:", round(A["mean"], 1), "+/-", round(A["sd"], 1), "| B(1000):", b1["mean"], "+/-", round(b1["sd"], 1), "wrong rate", round(b1["wrong_rate"], 3))
print("checks A:", sum(c["match"] for c in CA), "/", len(CA), "B:", sum(c["match"] for c in CB), "/", len(CB),
      [c for c in CA + CB if not c["match"]])
