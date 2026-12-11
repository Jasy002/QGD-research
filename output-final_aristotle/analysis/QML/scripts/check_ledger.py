"""Re-check every [auto] number in QML_CLAIM_LEDGER.md / QML_ABSTRACT.md against the result JSON files.
Exits with status 1 on any mismatch."""
import json, os, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
def J(name):
    with open(os.path.join(R, name)) as f:
        return json.load(f)

fv, res, ext = J("frozen_verification.json"), J("qml_results.json"), J("qml_external.json")
sec, ka = J("qml_secondary_tests.json"), J("qml_kernel_audit.json")
M = res["models"]; T = res["tests"]["GFN2-xTB"]
gm = lambda m: M[m]["GFN2-xTB"]["GM"]
fails = []
def chk(cid, cond, msg):
    print(("OK   " if cond else "FAIL ") + cid + ": " + msg)
    if not cond: fails.append(cid)
close = lambda a, b, tol: abs(a - b) <= tol

chk("L01", fv.get("all_match") is True, "frozen B0 reproduction all_match")
chk("L02", res["n_test_graphs"] == 181 and res["n_test_edges"] == 1534
    and all(M[m]["GFN2-xTB"]["leak"]["cal_test_graphs_disjoint"] for m in ["B0", "Q1", "B5MF", "B5WL", "B4", "B3"]),
    "181 graphs / 1534 edges / cal-test disjoint")
exp = {"B0": (287, 2), "Q1": (352, 0), "B5MF": (358, 0), "B5WL": (523, 0), "B4": (505, 1), "B3": (615, 0)}
for m, (c, w) in exp.items():
    chk("L07", (gm(m)["n_cert"], gm(m)["n_wrong"]) == (c, w), f"{m} certs/wrong = {c}/{w}")
chk("L08", T["B0"]["diff"] == 65 and T["B0"]["ci95"] == [39.0, 92.0] and close(T["B0"]["p_holm"], 0.0005, 5e-5),
    "Q1-B0 +65 [39,92] p_holm 0.0005")
chk("L09", T["B5MF"]["diff"] == -6 and T["B5MF"]["ci95"] == [-26.0, 14.0] and close(T["B5MF"]["p_holm"], 0.62, 0.01),
    "Q1-B5MF -6 [-26,14] p 0.62")
for m, d in [("B5WL", -171), ("B4", -153), ("B3", -263)]:
    chk("L10", T[m]["diff"] == d and close(T[m]["p_holm"], 0.0005, 5e-5), f"Q1-{m} {d} p_holm 0.0005")
g = gm("Q1")
chk("L11", close(g["graph_coverage"], 0.961, 5e-4) and close(g["graph_coverage_cp"][0], 0.922, 5e-4)
    and close(g["graph_coverage_cp"][1], 0.984, 5e-4), "Q1 coverage 0.961 [0.922,0.984]")
chk("L11", all(gm(m)["graph_coverage_cp"][0] <= 0.95 <= gm(m)["graph_coverage_cp"][1] for m in exp if m != "B4")
    and gm("B4")["graph_coverage_cp"][1] < 0.95 and close(gm("B4")["graph_coverage"], 0.906, 5e-4),
    "0.95 inside CP interval for all models except B4 (B4 upper CP < 0.95)")
for m, n in [("B0", 2256), ("Q1", 2155), ("B5MF", 2145), ("B3", 1719)]:
    chk("L12", gm(m)["reference_molecules_needed"] == n and gm(m)["reference_molecules_total"] == 2749,
        f"{m} needs {n}/2749 references")
for m, v in [("B0", 3.39), ("Q1", 2.72), ("B5MF", 2.79), ("B3", 1.44)]:
    chk("L13", close(M[m]["GFN2-xTB"]["pred"]["mae_pair_residual"], v, 0.005), f"{m} MAE {v}")
for m, c in [("Q1_shots1000", 246), ("Q1_shots10000", 321), ("Q1_analog", 307)]:
    chk("L14", gm(m)["n_cert"] == c, f"{m} {c}")
chk("L14", gm("Q1_shots1000")["n_cert"] < gm("B0")["n_cert"], "1000 shots below B0")
chk("L15", gm("CTRL_shuffled")["n_cert"] == 200 and gm("CTRL_randfeat")["n_cert"] == 208, "controls 200/208")
x1 = ext["sets"]["X1A"]
chk("L16", x1["B0"]["n_test_graphs"] == 40 and x1["B0"]["n_test_edges"] == 79
    and x1["B0"]["GM"]["n_cert"] == 4 and x1["Q1"]["GM"]["n_cert"] == 3, "X1 B0 4 / Q1 3 (40 graphs, 79 edges)")
x2 = ext["sets"]["X2ALL"]
chk("L17", (x2["B0"]["GM"]["n_cert"], x2["B0"]["GM"]["n_wrong"]) == (180, 2)
    and (x2["Q1"]["GM"]["n_cert"], x2["Q1"]["GM"]["n_wrong"]) == (211, 1)
    and (x2["B3"]["GM"]["n_cert"], x2["B3"]["GM"]["n_wrong"]) == (531, 0) and x2["B0"]["n_test_graphs"] == 1,
    "X2 B0 180/2, Q1 211/1, B3 531/0, one graph")
s = sec
chk("L18", s["Q1_T2 vs B5MF_T2"]["cert_a"] == 420 and s["Q1_T2 vs B5MF_T2"]["cert_b"] == 385
    and s["Q1_n2000 vs B5MF_n2000"]["diff"] == -27 and s["Q1_gridx vs B5MF_gridx"]["diff"] == -44,
    "post-hoc T2 +35; n2000 -27; gridx -44")
chk("L19", close(ka["alignment"]["Q1"], 0.041, 5e-4) and close(ka["alignment"]["B5MF"], 0.043, 5e-4)
    and close(ka["alignment"]["B5WL"], 0.044, 5e-4) and close(ka["pred_corr_test_mols"]["Q1_vs_B5MF"], 0.85, 0.005),
    "alignment 0.041/0.043/0.044; corr 0.85")
chk("L20", ext["qubits_x"] == {"min": 8, "max": 14}, "X1 qubits 8-14")

print("\n%d failures" % len(fails))
sys.exit(1 if fails else 0)
