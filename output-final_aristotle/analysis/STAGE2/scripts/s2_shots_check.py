"""STAGE 2 engineering check for FS1 (NOT a protocol experiment; see STAGE2_RESULTS.md, deviations/engineering notes).
Purpose: exclude an implementation error behind the FS1 collapse by checking (a) convergence towards the noiseless
result as shots grow (100,000 shots, 1 realisation, seed rep 0), and (b) the per-column shot-noise-to-signal ratio
(RMS shot error of a feature divided by that feature's SD over the training subsample) at 1,000 shots.
usage (repo root): python analysis/STAGE2/scripts/s2_shots_check.py"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S
import s2_krr as K

M, LAM = 0.25, 0.01
sub = R.C["sub"]; rows = R.POS2[sub]; y = R.bc[sub]; fold = R.FOLD[sub]
out = {}
ex = R.FT["Q"][R.POS2[R.EDGE_MOLS]].astype(np.float64)
sd_train = R.FT["Q"][rows].astype(np.float64).std(0)
X1 = R.shot_features(1000, 0).astype(np.float64)
rms = np.sqrt(((X1 - ex) ** 2).mean(0))
ok = sd_train > 1e-9
ratio = rms[ok] / sd_train[ok]
blk = np.tile(np.r_[np.zeros(10), np.ones(4), 2 * np.ones(4)], 8)[ok]
out["noise_to_signal_1000_shots"] = dict(median=float(np.median(ratio)), max=float(ratio.max()),
                                         frac_cols_gt_0p1=float((ratio > 0.1).mean()), frac_cols_gt_0p5=float((ratio > 0.5).mean()),
                                         by_block_median={b: float(np.median(ratio[blk == i])) for i, b in enumerate(["P(N=k)", "element", "bond"])})
# squared-distance inflation in the kernel metric: E||x_shot - x_exact||^2 (standardised) vs median pair distance
Z = lambda X: (X[:, ok] - R.FT["Q"][rows].astype(np.float64).mean(0)[ok]) / sd_train[ok]
d2 = ((Z(X1) - Z(ex)) ** 2).sum(1)
rep = K.Rep([R.FT["Q"]], rows)
out["standardised_sq_shift_1000_shots"] = dict(median=float(np.median(d2)), median_pair_sq_distance_training=rep.med,
                                               ratio=float(np.median(d2) / rep.med))
for shots in (100000,):
    Xs = R.shot_features(shots, 0)
    bl, dep = R.blocks_for("Q", Xs)
    rep2 = K.Rep(bl, rows)
    pe2 = K.crossfit(rep2, rows, y, fold, dep[R.TR_EDGE], R.FOLD[R.TR_EDGE], M, LAM)
    ev2 = K.fit_predict(rep2, rows, y, M, [LAM], dep[R.EVAL_MOLS])[0]
    ms, _ = R.evaluate_g(R.assemble(ev2, pe2))
    out[f"shots_{shots}_rep0"] = ms
    print(shots, ms["n_cert"], ms["n_wrong"], ms["graph_coverage"], flush=True)
S.dump(out, os.path.join(S.RES, "s2_fs1_engineering_check.json"))
print(out)
