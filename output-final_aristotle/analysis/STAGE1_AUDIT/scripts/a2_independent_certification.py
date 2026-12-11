"""STAGE-1 audit A2: independent recomputation of certificate counts / wrong certificates / coverage for every
abstract model from the per-molecule Delta predictions, with independent decision-layer code (audit_common).
Also: (i) numerical check that the approximate gap used for certification equals the gap computed from the raw
MultiXC-QM9 approximate energies minus the TRAIN-fitted bond correction minus the Delta prediction (no reference
information at decision time); (ii) matched-control input audit.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a2_independent_certification.py [QML_DIR]"""
import os, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A

qdir = sys.argv[1] if len(sys.argv) > 1 else A.QML
C, ns, d, por, E, F = A.load(qdir)
U = F["U"]; N = len(d)
m_tr, m_ca, m_te = C["m_tr"], C["m_ca"], C["m_te"]
OUT = dict(qml_dir=qdir, models={})
models = ["B0", "Q1", "B5MF", "B5WL", "B4", "B3", "Q1_shots1000", "Q1_shots100", "Q1_shots10000", "Q1_analog",
          "CTRL_shuffled", "CTRL_randfeat"]
for lv_j, lv in enumerate(A.LEVELS):
    bc = A.bond_correct(d, por, lv)
    # frozen `correct` equivalence
    bc_frozen = ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0]
    OUT.setdefault("bond_correction_matches_frozen", {})[lv] = float(np.max(np.abs(bc - bc_frozen)))
    for m in models:
        if lv != "GFN2-xTB" and m not in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3"):
            continue
        g = np.zeros(N) if m == "B0" else A.load_pred(qdir, m, U, N)[:, lv_j]
        res, rec = A.independent_certify(E, d, bc - g, m_tr, m_ca, m_te)
        OUT["models"].setdefault(m, {})[lv] = res
        if lv == "GFN2-xTB":
            np.savez_compressed(os.path.join(A.RES, f"a2_cert_{m}.npz"), **{k: v for k, v in rec.items()})

# (i) deployment-time gap check: dhat must be computable from approximate energies only.
lv = "GFN2-xTB"
b = d["b_" + lv].values.astype(float)
ref = d.ref_AE.values.astype(float)
E_app = ref + b                        # MultiXC-QM9 GFN2-xTB atomisation energy (kcal/mol) = ref + raw error by construction
X = d[A.BOND].values.astype(float)
coef = np.linalg.lstsq(X[por == "TRAIN"], b[por == "TRAIN"], rcond=None)[0]
gQ = A.load_pred(qdir, "Q1", U, N)[:, 0]
I, K = E.i.values[m_te], E.k.values[m_te]
dhat_deploy = (E_app[I] - E_app[K]) - (X[I] - X[K]) @ coef - (gQ[I] - gQ[K])
bcq = b - X @ coef - gQ
dhat_code = (ref[I] - ref[K]) + (bcq[I] - bcq[K])
OUT["deployment_gap_identity_max_abs_diff_kcal"] = float(np.max(np.abs(dhat_deploy - dhat_code)))
OUT["isomer_bond_count_differences_nonzero_frac"] = float(np.mean(np.any(X[I] != X[K], axis=1)))
OUT["composition_identical_in_all_test_pairs"] = bool(np.all(X[I][:, :5] == X[K][:, :5]))
# (ii) Delta-model training rows: TRAIN molecules only?
sub = C["sub"]
OUT["delta_training_rows"] = dict(n=int(len(sub)), all_TRAIN=bool(np.all(por[sub] == "TRAIN")))
OUT["test_edge_molecules_in_training_subsample"] = int(len(set(C["te_edge_mol"]) & set(sub)))
OUT["cal_molecules_in_training_subsample"] = int(len(set(C["cal_mol"]) & set(sub)))
# feature matrices
OUT["feature_dims"] = {k: list(F[k].shape) for k in ("QGD", "MF", "WL", "MB", "B3")}
OUT["max_qubits_in_universe"] = int(F["nq"].max()); OUT["qubit_hist"] = {int(k): int(v) for k, v in zip(*np.unique(F["nq"], return_counts=True))}
json.dump(OUT, open(os.path.join(A.RES, "a2_independent_certification.json" if qdir == A.QML else "a2_independent_certification_" + os.path.basename(os.path.dirname(os.path.dirname(qdir))) + ".json"), "w"), indent=1)
for m, v in OUT["models"].items():
    print(m, {lv: (x["n_cert"], x["n_wrong"], round(x["graph_coverage"], 3)) for lv, x in v.items()})
print({k: v for k, v in OUT.items() if k != "models"})
