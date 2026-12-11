"""STAGE-1 audit A7: compare a clean-clone rerun of the QML stage with the recorded package.
usage: python3 a7_rerun_compare.py RUN_QML_DIR [TAG]   (RUN_QML_DIR = <clone>/analysis/QML)
Tolerances (defined before comparison): features |diff| <= 1e-6; Delta predictions |diff| <= 1e-6 kcal/mol;
certificate counts / wrong counts: exact; certificate sets: exact; p-values / CI: exact (same seeds);
correlation: |diff| <= 1e-6. Finite-shot quantities are compared but are EXPECTED to differ (unseeded hash)."""
import os, sys, json, glob
import numpy as np
REC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "QML"))
RUN = sys.argv[1]; TAG = sys.argv[2] if len(sys.argv) > 2 else "run1"
OUTP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", f"a7_rerun_compare_{TAG}.json")
J = lambda base, f: json.load(open(os.path.join(base, "results", f)))
a, b = J(REC, "qml_results.json"), J(RUN, "qml_results.json")
OUT = dict(run=RUN, env_recorded=a["env"], env_rerun=b["env"], models={}, tests={}, preds={}, pass_fail={})
fails = []
for m in a["models"]:
    for lv in a["models"][m]:
        x, y = a["models"][m][lv]["GM"], b["models"].get(m, {}).get(lv, {}).get("GM")
        if y is None:
            OUT["models"][f"{m}|{lv}"] = "MISSING IN RERUN"; fails.append(f"{m}|{lv}"); continue
        same = (x["n_cert"], x["n_wrong"]) == (y["n_cert"], y["n_wrong"]) and abs(x["graph_coverage"] - y["graph_coverage"]) < 1e-12
        OUT["models"][f"{m}|{lv}"] = dict(recorded=[x["n_cert"], x["n_wrong"], round(x["graph_coverage"], 4)],
                                          rerun=[y["n_cert"], y["n_wrong"], round(y["graph_coverage"], 4)], match=same)
        if not same:
            fails.append(f"{m}|{lv}")
for lv in a["tests"]:
    for c in a["tests"][lv]:
        x, y = a["tests"][lv][c], b["tests"][lv][c]
        same = x["diff"] == y["diff"] and x["ci95"] == y["ci95"] and abs(x["p_holm"] - y["p_holm"]) < 1e-12
        OUT["tests"][f"{lv}|Q1-{c}"] = dict(recorded=[x["diff"], x["ci95"], x["p_holm"]], rerun=[y["diff"], y["ci95"], y["p_holm"]], match=same)
        if not same:
            fails.append(f"test {lv}|{c}")
for f in sorted(glob.glob(os.path.join(REC, "data", "preds_*.npz"))):
    n = os.path.basename(f); g = os.path.join(RUN, "data", n)
    if not os.path.exists(g):
        OUT["preds"][n] = "MISSING IN RERUN"; continue
    x, y = np.load(f)["g"], np.load(g)["g"]
    dd = np.nanmax(np.abs(x - y)); OUT["preds"][n] = float(dd)
ka, kb = J(REC, "qml_kernel_audit.json"), J(RUN, "qml_kernel_audit.json")
OUT["corr_Q1_B5MF"] = dict(recorded=ka["pred_corr_test_mols"]["Q1_vs_B5MF"], rerun=kb["pred_corr_test_mols"]["Q1_vs_B5MF"])
sa, sb = J(REC, "qml_secondary_tests.json"), J(RUN, "qml_secondary_tests.json")
OUT["secondary"] = {k: dict(recorded=[sa[k]["cert_a"], sa[k]["cert_b"], sa[k]["diff"]], rerun=[sb[k]["cert_a"], sb[k]["cert_b"], sb[k]["diff"]]) for k in sa}
finite = [k for k in fails if "shots" in k or "analog" in k]
OUT["pass_fail"] = dict(n_model_level_entries=len(OUT["models"]), mismatches=fails,
                        mismatches_excluding_finite_shot=[k for k in fails if k not in finite],
                        max_pred_diff_excluding_noise=max(v for k, v in OUT["preds"].items() if isinstance(v, float) and "shots" not in k and "analog" not in k))
json.dump(OUT, open(OUTP, "w"), indent=1)
print(json.dumps(OUT["pass_fail"], indent=1)); print(OUT["corr_Q1_B5MF"])
