"""Reproduce the frozen main evaluation (Table 2, Table 3 rows from the frozen draw, Table 6 secondary levels).

Default mode (≈1-2 min): rebuilds the frozen split and certification graphs from the raw QM9 table by executing the
frozen certifier, applies the frozen decision layer AND the independent decision layer to the stored per-molecule
Δ-predictions of every model, recomputes the paired graph-level tests (historical 10⁴-permutation procedure and the
exact sign-flip enumeration), Holm adjustment, bootstrap CIs and the Q1-MF prediction correlations, and checks every
number against the recorded output ``analysis/QML/results/qml_results.json``.

Options
  --refit             re-tune and refit the Q1 and B5-MF Δ-models (GFN2-xTB column) from the cached features with the
                      frozen grid / folds and check the predictions and certificate counts (≈10-20 min).
  --regen-features N  recompute QGD and mean-field features for N random featurised molecules from SMILES and compare
                      with the feature cache (≈N × 0.1 s).

usage (from QGD_Delta_Reproducibility/):  python scripts/reproduce_main_result.py [--refit] [--regen-features 300]
outputs: results/main_results/main_results.json, results/main_results/test_edge_certificates.csv,
         results/statistics/main_tests.json
"""
import argparse
import os
import time

import _bootstrap  # noqa: F401
import numpy as np
import pandas as pd

from utilities import RESULTS, check, dump_json, environment, load_json, repo_path, sha256_file
from data_loading import LEVELS, feature_cache, setup, stored_prediction
from preprocessing import leakage_checks, split_summary
from certification import frozen_assess, independent_certify
import statistics as ST

ap = argparse.ArgumentParser()
ap.add_argument("--refit", action="store_true")
ap.add_argument("--regen-features", type=int, default=0)
args = ap.parse_args()
t0 = time.time()

C = setup()
ns, E = C["ns"], C["E"]
d, por = ns["d"], ns["por"]
N = len(d)
F = feature_cache()
U = F["U"]
REC = load_json(repo_path("qml_results"))
BC = {lv: ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0] for lv in LEVELS}
MODELS = ["B0", "Q1", "B5MF", "B5WL", "B4", "B3", "CTRL_shuffled", "CTRL_randfeat"]
CHECKS = []
OUT = dict(env=environment(), inputs={}, dataset=split_summary(C), leakage=leakage_checks(C), models={}, checks=CHECKS)
for key in ("qm9_table", "frozen_certifier", "qml_results"):
    OUT["inputs"][key] = dict(path=os.path.relpath(repo_path(key), repo_path("")), sha256=sha256_file(repo_path(key)))
OUT["inputs"]["frozen_certifier_sha256_recorded"] = REC["s1_script_sha256"]
CHECKS.append(check("frozen certifier script sha256 == recorded", int(ns["S1_SHA256"] == REC["s1_script_sha256"]), 1))
CHECKS.append(check("TEST formula graphs", OUT["dataset"]["TEST"]["n_p1_graphs"], 181))
CHECKS.append(check("TEST isomer pairs (P1 edges)", OUT["dataset"]["TEST"]["n_p1_edges"], 1534))
CHECKS.append(check("TEST molecules in pairs", OUT["dataset"]["TEST"]["n_p1_molecules"], 2749))
CHECKS.append(check("CAL formula graphs", OUT["dataset"]["CAL"]["n_p1_graphs"], 143))

EDGE = {}
for j, lv in enumerate(LEVELS):
    for m in MODELS:
        if lv != "GFN2-xTB" and m.startswith("CTRL"):
            continue
        g = np.zeros(N) if m == "B0" else stored_prediction(m, U, N)[:, j]
        summ, rec = frozen_assess(C, BC[lv] - g)
        OUT["models"].setdefault(m, {})[lv] = summ
        EDGE[(m, lv)] = rec
        r = REC["models"][m][lv]["GM"]
        CHECKS.append(check(f"{m} {lv} n_cert", summ["n_cert"], r["n_cert"]))
        CHECKS.append(check(f"{m} {lv} n_wrong", summ["n_wrong"], r["n_wrong"]))
        CHECKS.append(check(f"{m} {lv} graph coverage", summ["graph_coverage"], r["graph_coverage"], 1e-12))
        if lv == "GFN2-xTB":
            ind, irec = independent_certify(E, d, BC[lv] - g, C["m_tr"], C["m_ca"], C["m_te"])
            summ["independent_layer"] = ind
            CHECKS.append(check(f"{m} independent layer: identical certificate set", int(np.array_equal(irec["cert"], rec["cert"])), 1))

# headline frozen-record values (manuscript, Part I of the closeout brief)
FROZEN = {"B0": (287, 2), "Q1": (352, 0), "B5MF": (358, 0), "B5WL": (523, 0), "B4": (505, 1), "B3": (615, 0)}
for m, (c, w) in FROZEN.items():
    CHECKS.append(check(f"frozen record {m} certificates", OUT["models"][m]["GFN2-xTB"]["n_cert"], c))
    CHECKS.append(check(f"frozen record {m} wrong", OUT["models"][m]["GFN2-xTB"]["n_wrong"], w))

# ---- paired tests (Q1 minus comparator), every level
TESTS = {}
for lv in LEVELS:
    inv = EDGE[("Q1", lv)]["inv"]
    T = {}
    for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
        T[comp] = ST.paired_test_mc(inv, EDGE[("Q1", lv)]["cert"], EDGE[(comp, lv)]["cert"])
        T[comp].update(ST.exact_signflip(ST.graph_diff(inv, int(inv.max() + 1), EDGE[("Q1", lv)]["cert"], EDGE[(comp, lv)]["cert"])))
    adj_mc = ST.holm({k: v["p_perm"] for k, v in T.items()})
    adj_ex = ST.holm({k: v["p_exact"] for k, v in T.items()})
    for k in T:
        T[k]["p_holm_mc"] = adj_mc[k]
        T[k]["p_holm_exact"] = adj_ex[k]
        r = REC["tests"][lv][k]
        CHECKS.append(check(f"test {lv} Q1-{k} diff", T[k]["diff"], r["diff"]))
        CHECKS.append(check(f"test {lv} Q1-{k} MC p (historical procedure)", T[k]["p_perm"], r["p_perm"], 1e-15))
        CHECKS.append(check(f"test {lv} Q1-{k} Holm MC p", T[k]["p_holm_mc"], r["p_holm"], 1e-15))
        CHECKS.append(check(f"test {lv} Q1-{k} bootstrap CI", T[k]["ci95"], r["ci95"], 0.0))
    TESTS[lv] = T
CHECKS.append(check("exact raw p Q1-B0 (GFN2-xTB) ~ 2.2e-6", round(TESTS["GFN2-xTB"]["B0"]["p_exact"], 7), 2.2e-6, 5e-8))
CHECKS.append(check("exact Holm p Q1-B0 (GFN2-xTB) ~ 4.39e-6", round(TESTS["GFN2-xTB"]["B0"]["p_holm_exact"], 8), 4.39e-6, 5e-9))
bp = load_json(repo_path("analysis/QGD_FINAL_PAPER_BLUEPRINT/results/exact_signflip_check.json"))
for k in bp["tests"]:
    CHECKS.append(check(f"exact p Q1-{k} == blueprint recomputation", TESTS["GFN2-xTB"][k]["p_exact"], bp["tests"][k]["p_exact_raw"], 1e-18 + 1e-9 * bp["tests"][k]["p_exact_raw"]))

# ---- correlations (molecule level on the 2,749 TEST-pair molecules; pair level on the 1,534 pairs)
te_mol = C["te_edge_mol"]
gq = stored_prediction("Q1", U, N)[:, 0]; gm = stored_prediction("B5MF", U, N)[:, 0]
It, Kt = EDGE[("Q1", "GFN2-xTB")]["i"], EDGE[("Q1", "GFN2-xTB")]["k"]
from scipy import stats as sps
OUT["correlation_Q1_MF"] = dict(molecule_pearson=float(np.corrcoef(gq[te_mol], gm[te_mol])[0, 1]),
                                molecule_spearman=float(sps.spearmanr(gq[te_mol], gm[te_mol])[0]), n_molecules=int(len(te_mol)),
                                pair_pearson=float(np.corrcoef(gq[It] - gq[Kt], gm[It] - gm[Kt])[0, 1]), n_pairs=int(len(It)))
CHECKS.append(check("molecule-level correlation Q1-MF rounds to 0.85", round(OUT["correlation_Q1_MF"]["molecule_pearson"], 2), 0.85))
CHECKS.append(check("pair-level correlation Q1-MF rounds to 0.73", round(OUT["correlation_Q1_MF"]["pair_pearson"], 2), 0.73))
a2 = load_json(repo_path("analysis/STAGE1_AUDIT/results/a3_statistics.json"))["correlation"]
CHECKS.append(check("molecule-level correlation == Stage-1 value", OUT["correlation_Q1_MF"]["molecule_pearson"], a2["molecule_level_pearson_Q1_B5MF"], 1e-9))

# ---- hyper-parameters of the stored models
OUT["selected_hyperparameters_GFN2"] = {m: REC["meta"][m]["hp"][0] for m in ("Q1", "B5MF", "B5WL", "B4")}

# ---- optional: refit from features
if args.refit:
    from classical_baselines import run_single
    pos = np.full(N, -1); pos[U] = np.arange(len(U))
    OUT["refit"] = {}
    for m, key in (("Q1", "QGD"), ("B5MF", "MF")):
        t = time.time()
        g, hp = run_single("rbf", F[key], pos, C["sub"], BC["GFN2-xTB"], C["fold"], C["tr_edge_mol"], U, N)
        gst = stored_prediction(m, U, N)[:, 0]
        summ, _ = frozen_assess(C, BC["GFN2-xTB"] - g)
        OUT["refit"][m] = dict(hp=hp, max_abs_pred_diff=float(np.nanmax(np.abs(g[U] - gst[U]))), n_cert=summ["n_cert"],
                               n_wrong=summ["n_wrong"], seconds=time.time() - t)
        CHECKS.append(check(f"refit {m}: selected hp == recorded", list(hp), REC["meta"][m]["hp"][0]))
        CHECKS.append(check(f"refit {m}: certificates", summ["n_cert"], FROZEN[m][0]))
        CHECKS.append(check(f"refit {m}: max |pred - stored| < 1e-6 kcal/mol", int(OUT["refit"][m]["max_abs_pred_diff"] < 1e-6), 1))
        print("refit", m, OUT["refit"][m], flush=True)

# ---- optional: regenerate features from SMILES
if args.regen_features:
    import qgd_features as QF
    import mean_field as MFm
    rng = np.random.default_rng(20261002)
    pick = np.sort(rng.choice(len(U), args.regen_features, replace=False))
    can = d.can.values
    dq = [float(np.max(np.abs(QF.qgd_features(can[U[j]]).astype(np.float32) - F["QGD"][j]))) for j in pick]
    dm = [float(np.max(np.abs(MFm.mf_features(can[U[j]]).astype(np.float32) - F["MF"][j]))) for j in pick]
    OUT["feature_regeneration"] = dict(n=int(len(pick)), seed=20261002, max_abs_diff_QGD=max(dq), max_abs_diff_MF=max(dm))
    CHECKS.append(check("regenerated QGD features == cache (max abs diff < 1e-5)", int(max(dq) < 1e-5), 1))
    CHECKS.append(check("regenerated MF features == cache (max abs diff < 1e-5)", int(max(dm) < 1e-5), 1))

OUT["all_checks_pass"] = bool(all(c["match"] for c in CHECKS))
OUT["n_checks"] = len(CHECKS)
OUT["seconds"] = time.time() - t0
dump_json(OUT, "main_results", "main_results.json")
dump_json(dict(source="reproduce_main_result.py", tests=TESTS,
               note="p_perm / p_holm_mc: historical 1e4 sign-flip Monte-Carlo (floor 1/10001; Holm floor 5/10001 = 0.0005). "
                    "p_exact / p_holm_exact: exact enumeration of the sign-flip null."), "statistics", "main_tests.json")
rows = []
for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3"):
    e = EDGE[(m, "GFN2-xTB")]
    rows.append(pd.DataFrame(dict(model=m, graph=e["graph"], i=e["i"], k=e["k"], dhat=e["dhat"], dref=e["dref"], bound=e["bound"],
                                  cert=e["cert"], wrong=e["wrong"], covered=e["cov"])))
pd.concat(rows).to_csv(os.path.join(RESULTS, "main_results", "test_edge_certificates.csv"), index=False, float_format="%.6f")
print({m: (OUT["models"][m]["GFN2-xTB"]["n_cert"], OUT["models"][m]["GFN2-xTB"]["n_wrong"]) for m in MODELS})
print("Q1-B0:", {k: TESTS["GFN2-xTB"]["B0"][k] for k in ("diff", "ci95", "p_perm", "p_holm_mc", "p_exact", "p_holm_exact")})
print("checks:", sum(c["match"] for c in CHECKS), "/", len(CHECKS), "ALL PASS" if OUT["all_checks_pass"] else "FAILURES:",
      [c["check"] for c in CHECKS if not c["match"]])
