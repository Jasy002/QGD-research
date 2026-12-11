"""STAGE-1 audit A3b: split-variability sensitivity. The 324 non-TRAIN P1 formula graphs (143 CAL + 181 TEST) are
repeatedly re-partitioned at random into a calibration half and an evaluation half (formula-level, 200 repetitions);
Delta-models (trained on TRAIN only) and the TRAIN-fitted scale model are unchanged. For each split the graph-max
quantile is recomputed on the calibration half and certificates / wrong certificates / graph coverage are counted on
the evaluation half. This quantifies how much of the observed Q1-B0 and Q1-B5MF differences depends on the single
frozen CAL/TEST draw. Exploratory audit analysis; it does not replace the frozen primary analysis.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a3b_resplit.py"""
import os, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A

C, ns, d, por, E, F = A.load()
U = F["U"]; N = len(d)
m_tr = C["m_tr"]; m_nt = C["m_ca"] | C["m_te"]
bc = A.bond_correct(d, por, "GFN2-xTB")
I, K, G = E.i.values, E.k.values, E.graph.values
ref = d.ref_AE.values.astype(float)
PHI = E[A.FEATURES].values.astype(float)
FORM = E.formula.values
nt = np.where(m_nt)[0]
forms = np.unique(FORM[nt])
finv = np.searchsorted(forms, FORM[nt])
MODELS = ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")
pre = {}
for m in MODELS:
    g = np.zeros(N) if m == "B0" else A.load_pred(A.QML, m, U, N)[:, 0]
    bcq = bc - g
    s = np.abs(bcq[I] - bcq[K]); dhat = (ref[I] - ref[K]) + (bcq[I] - bcq[K]); dref = ref[I] - ref[K]
    th = np.linalg.lstsq(PHI[m_tr], np.log(s[m_tr] + 0.1), rcond=None)[0]
    sig = np.exp(PHI @ th)
    r = (s / sig)[nt]
    gmax = np.full(len(forms), -np.inf); np.maximum.at(gmax, finv, r)
    wrong_if = ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))
    pre[m] = (gmax, np.abs(dhat[nt]), sig[nt], wrong_if[nt], r)
rng = np.random.default_rng(4242)
NREP = 200
rows = []
for t in range(NREP):
    p = rng.permutation(len(forms)); calf = np.zeros(len(forms), bool); calf[p[:143]] = True   # same CAL size as frozen
    ev = ~calf[finv]
    row = {}
    for m, (gmax, adh, sg, wi, r) in pre.items():
        q = A.conf_q(gmax[calf], 0.05)
        cert = (adh > sg * q) & ev
        viol = (r > q) & ev
        gv = np.zeros(len(forms)); np.add.at(gv, finv, viol)
        row[m] = (int(cert.sum()), int((cert & wi).sum()), float(np.mean(gv[~calf] == 0)))
    rows.append(row)
OUT = dict(n_rep=NREP, n_graphs_total=int(len(forms)), n_cal=143, n_eval=int(len(forms) - 143), models={}, diffs={})
for m in MODELS:
    c = np.array([r[m][0] for r in rows]); w = np.array([r[m][1] for r in rows]); cv = np.array([r[m][2] for r in rows])
    OUT["models"][m] = dict(cert_mean=float(c.mean()), cert_sd=float(c.std()), cert_min=int(c.min()), cert_max=int(c.max()),
                            wrong_mean=float(w.mean()), wrong_max=int(w.max()), frac_splits_any_wrong=float(np.mean(w > 0)),
                            graph_cov_mean=float(cv.mean()), graph_cov_min=float(cv.min()))
for a, b in (("Q1", "B0"), ("Q1", "B5MF"), ("Q1", "B5WL"), ("Q1", "B4"), ("Q1", "B3"), ("B5MF", "B0")):
    dd = np.array([r[a][0] - r[b][0] for r in rows])
    OUT["diffs"][f"{a}-{b}"] = dict(mean=float(dd.mean()), sd=float(dd.std()), q025=float(np.quantile(dd, .025)), q975=float(np.quantile(dd, .975)),
                                    frac_positive=float(np.mean(dd > 0)), frac_negative=float(np.mean(dd < 0)))
json.dump(OUT, open(os.path.join(A.RES, "a3b_resplit.json"), "w"), indent=1)
print(json.dumps(OUT, indent=1))
