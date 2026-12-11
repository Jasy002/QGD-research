"""STAGE 2 finite-shot experiment FS1 (protocol section 10).
The RECORDED QGD-Delta model (frozen 8,000-molecule subsample, seed 20260929; recorded hyper-parameters m = 0.25,
lambda = 0.01; trained on exact simulated features) is deployed with finite-shot features for every edge molecule
(TRAIN-edge cross-fits, CAL edges, TEST edges): 1,000 shots/time point x 20 pre-specified seeds and 10,000 shots x 10
seeds. Seeds: numpy default_rng([20261001, 3, shots, rep, molecule_index]). No Python hash().
usage (repo root): python analysis/STAGE2/scripts/s2_shots_fs1.py"""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S
import s2_krr as K

M, LAM = 0.25, 0.01
sub = R.C["sub"]
rows = R.POS2[sub]; y = R.bc[sub]; fold = R.FOLD[sub]
out = dict(model="recorded Q1 (frozen subsample seed 20260929, m=0.25, lambda=0.01, exact-feature training)", runs=[])
# noiseless reference with the same code path
rep = K.Rep([R.FT["Q"]], rows)
pe = K.crossfit(rep, rows, y, fold, R.POS2[R.TR_EDGE], R.FOLD[R.TR_EDGE], M, LAM)
ev = K.fit_predict(rep, rows, y, M, [LAM], R.POS2[R.EVAL_MOLS])[0]
met, _ = R.evaluate_g(R.assemble(ev, pe))
out["noiseless"] = met
print("noiseless", met["n_cert"], met["n_wrong"], flush=True)
for shots, reps in ((1000, range(20)), (10000, range(10))):
    for r in reps:
        t = time.time()
        Xs = R.shot_features(shots, r)
        bl, dep = R.blocks_for("Q", Xs)
        rep2 = K.Rep(bl, rows)
        pe2 = K.crossfit(rep2, rows, y, fold, dep[R.TR_EDGE], R.FOLD[R.TR_EDGE], M, LAM)
        ev2 = K.fit_predict(rep2, rows, y, M, [LAM], dep[R.EVAL_MOLS])[0]
        ms, _ = R.evaluate_g(R.assemble(ev2, pe2))
        ms.update(shots=shots, shot_rep=r, seed=[S.S2SEED, 3, shots, r, "molecule index"], seconds=time.time() - t,
                  feature_rms_error_vs_exact=float(np.sqrt(np.mean((Xs - R.FT["Q"][R.POS2[R.EDGE_MOLS]]) ** 2))))
        out["runs"].append(ms)
        print(shots, r, ms["n_cert"], ms["n_wrong"], round(ms["graph_coverage"], 3), flush=True)
        S.dump(out, os.path.join(S.RES, "s2_fs1_recorded_model_shots.json"))
