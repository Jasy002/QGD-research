"""STAGE 2 instability diagnostic D1 (protocol section 8): FIX arm. For each representation the hyper-parameters are
fixed to the MODAL MSE-CV selection over the 20 training draws (training-fold information only; ties -> larger lambda,
then larger m) and every draw is refitted without tuning. Compares across-draw SD with the tuned arm.
usage (repo root, after s2_main.py): python analysis/STAGE2/scripts/s2_fixhp.py"""
import os, sys, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_run as R
import s2_common as S
import s2_krr as K

IND = os.path.join(S.RES, "main")
OUTP = os.path.join(S.RES, "s2_fixhp.json")
OUT = json.load(open(OUTP)) if os.path.exists(OUTP) else {}
for rep in ["Q", "MF", "U0", "ND24", "C11", "C11+Q", "C11+MF", "C11+U0"]:
    sel = [tuple((lambda a: (a["m"], a["lam"]))(json.load(open(os.path.join(IND, f"d{j:02d}_{rep}.json")))["arms"]["MSE"]))
           for j in range(S.N_DRAWS)]
    cnt = collections.Counter(sel)
    top = max(cnt.values())
    m, lam = max([k for k, v in cnt.items() if v == top], key=lambda k: (k[1], k[0]))
    OUT.setdefault(rep, dict(hp=[m, lam], selections=[list(s) for s in sel], runs={}))
    for j in range(S.N_DRAWS):
        if str(j) in OUT[rep]["runs"]:
            continue
        sub = S.draw_subsample(R.C["train_idx"], j)
        rows = R.POS2[sub]; y = R.bc[sub]; fold = R.FOLD[sub]
        rp = K.Rep([R.FT[b] for b in R.REPS[rep]], rows)
        pe = K.crossfit(rp, rows, y, fold, R.POS2[R.TR_EDGE], R.FOLD[R.TR_EDGE], m, lam)
        ev = K.fit_predict(rp, rows, y, m, [lam], R.POS2[R.EVAL_MOLS])[0]
        if not (np.all(np.isfinite(ev)) and np.all(np.isfinite(pe))):
            OUT[rep]["runs"][str(j)] = dict(infeasible=True); S.dump(OUT, OUTP); continue
        met, _ = R.evaluate_g(R.assemble(ev, pe))
        OUT[rep]["runs"][str(j)] = met
        S.dump(OUT, OUTP)
        print(rep, j, m, lam, met["n_cert"], met["n_wrong"], flush=True)
