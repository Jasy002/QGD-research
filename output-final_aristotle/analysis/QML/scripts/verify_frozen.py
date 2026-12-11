"""Phase 0: frozen-package verification. Re-runs the frozen B0 (GM), B1 (M0 = 2B) and B2 (BF) evaluations through the
unmodified frozen code and compares with analysis/S1/results/s1_qm9_final.json. Also caches arrays for the QML stage."""
import os, sys, json, hashlib, pickle
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frozen_b0
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
ns = frozen_b0.load()
fr = json.load(open(os.path.join(ROOT, "analysis/S1/results/s1_qm9_final.json")))
out = dict(s1_script_sha256=ns["S1_SHA256"], s1_lines_executed=ns["S1_LINES_EXECUTED"],
           data_sha256=hashlib.sha256(open(os.path.join(ROOT, "analysis/E0/data/qm9_molecules.csv"), "rb").read()).hexdigest(),
           frozen_data_sha256=fr["data_sha256"]["qm9_molecules.csv"], leakage=ns["LEAK"], levels={})
E = ns["EDGES"]
ok_all = True
for lv in ns["PRIMARY"]:
    res, recs, bc = ns["run_main"](lv, "bond", types=("P1",), full=False)
    p, f = res["P1"], fr["levels"][lv]["bond"]["P1"]
    row = {}
    for m in ("M0", "BF", "GM"):
        a = dict(gcov=p[m]["graph_coverage"]["est"], ncert=p[m]["n_cert"], nwrong=p[m]["n_wrong"], nnew=p[m]["n_new"])
        b = dict(gcov=f[m]["graph_coverage"]["est"], ncert=f[m]["n_cert"], nwrong=f[m]["n_wrong"], nnew=f[m]["n_new"])
        mt = all(abs(a[k] - b[k]) <= 1e-8 for k in a)  # frozen JSON stores floats rounded to 10 d.p.
        row[m] = dict(reproduced=a, frozen=b, match=mt)
        ok_all &= mt
    row["qGM"] = dict(reproduced=p["q_GM"], frozen=f["q_GM"], match=abs(p["q_GM"] - f["q_GM"]) < 1e-8)
    ok_all &= row["qGM"]["match"]
    out["levels"][lv] = row
out["all_match"] = bool(ok_all)
os.makedirs(os.path.join(ROOT, "analysis/QML/results"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "analysis/QML/results/frozen_verification.json"), "w"), indent=1, default=str)
print(json.dumps({lv: {m: out["levels"][lv][m]["match"] for m in ("M0", "BF", "GM", "qGM")} for lv in out["levels"]}), out["all_match"])
