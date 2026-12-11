#!/usr/bin/env python3
"""Assert every tagged number of FINAL_ABSTRACT_FACT_SHEET.md against the machine-readable result files.

Each check: (displayed text, source file, key path, formatter). The value read from the file is formatted and must
equal the displayed text, and the displayed text must occur verbatim in the fact sheet. Exit code 1 on any failure.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FINAL = os.path.dirname(HERE)
ANALYSIS = os.path.dirname(FINAL)
SRC = {
    "F": os.path.join(FINAL, "results", "final.json"),
    "T": os.path.join(FINAL, "results", "final_timing.json"),
    "S1": os.path.join(ANALYSIS, "S1", "results", "s1_qm9_final.json"),
    "S2": os.path.join(ANALYSIS, "S2", "results", "s2_final.json"),
}
DATA = {k: json.load(open(v)) for k, v in SRC.items()}
SHEET = open(os.path.join(FINAL, "FINAL_ABSTRACT_FACT_SHEET.md"), encoding="utf-8").read()


def get(src, path):
    o = DATA[src]
    for p in path.split("|"):
        o = o[int(p)] if isinstance(o, list) else o[p]
    return o


f3 = lambda x: f"{x:.3f}"
f2 = lambda x: f"{x:.2f}"
f4 = lambda x: f"{x:.4f}"
pct1 = lambda x: f"{100 * x:.1f} %"
i = lambda x: str(int(x))
s = str
L1 = "levels|{}|bond|P1|GM"

CHECKS = [
    ("36801", "F", "calibration_cost_reference_evaluations|total", i),
    ("181 test formula graphs", "S1", L1.format("GFN2-xTB") + "|graph_coverage|n", lambda x: f"{x} test formula graphs"),
    ("40 formula graphs", "S2", "external_methods|X1A|GM|graph_coverage|n", lambda x: f"{x} formula graphs"),
    ("16 formula graphs", "F", "x3A_metrics|GM|n_graphs", lambda x: f"{x} formula graphs"),
    ("72 edges", "F", "x3A_metrics|GM|n_edges", lambda x: f"{x} edges"),
    ("16–35", "F", "shift|heavy_range_x3", lambda x: f"{int(x[0])}–{int(x[1])}"),
    ("0.211", "F", "power|power_at_090", f3),
    ("0.189", "F", "power|p_value", f3),
    ("0.199", "F", "power|min_detectable_deviation", f3),
    ("169 graphs", "F", "power|n_graphs_required_for_power08_at_090", lambda x: f"{x} graphs"),
    ("C, strong", "F", "shift|classification", lambda x: f"{x}, strong"),
    ("0.211", "F", "shift|nn_tanimoto_x3_to_qm9cal|median", f3),
]
for lev, cov, fn, w in [("B3LYP/TZP", "0.923", "0.229", "0"), ("GFN2-xTB", "0.934", "0.171", "2"),
                        ("PBE/DZP", "0.967", "0.141", "0"), ("PBE/SZ", "0.945", "0.023", "0")]:
    row = f"| {lev} | {cov} | {fn} | {w} |"
    CHECKS.append((row, "S1", L1.format(lev), lambda g, lev=lev: (
        f"| {lev} | {g['graph_coverage']['est']:.3f} | {g['frac_new']:.3f} | {g['n_wrong']} |")))
CHECKS += [
    ("0.95", "S2", "external_methods|X1A|GM|graph_coverage|est", f2),
    ("0.975", "S2", "external_methods|X1A|GM|edge_coverage|est", f3),
    ("4 certificates with 0 wrong", "S2", "external_methods|X1A|GM",
     lambda g: f"{g['n_cert']} certificates with {g['n_wrong']} wrong"),
    ("0.875 (14/16)", "F", "x3A_metrics|GM",
     lambda g: f"{g['graph_coverage']:.3f} ({g['graphs_covered']}/{g['n_graphs']})"),
    ("[0.617, 0.984]", "F", "x3A_metrics|GM|graph_coverage_cp", lambda c: f"[{c[0]:.3f}, {c[1]:.3f}]"),
    ("0.958", "F", "x3A_metrics|GM|edge_coverage", f3),
    ("[0.887, 1.0]", "F", "x3A_metrics|GM|edge_coverage_boot95", lambda c: f"[{c[0]:.3f}, {c[1]:.1f}]"),
    ("11 certified edges, 10 of them", "F", "x3A_metrics|GM",
     lambda g: f"{g['n_cert']} certified edges, {g['n_new_vs_2B']} of them"),
    ("0 wrong certificates; false-certification rate 0.0", "F", "x3A_metrics|GM",
     lambda g: f"{g['n_wrong']} wrong certificates; false-certification rate {g['fcr']:.1f}"),
    ("0.285", "F", "x3A_metrics|GM|fcr_cp|1", f3),
    ("median d/(2B) 0.328 and mean 0.320", "F", "x3A_metrics|GM",
     lambda g: f"median d/(2B) {g['median_R']:.3f} and mean {g['mean_R']:.3f}"),
    ("The 3 uncovered edges", "F", "x3A_failures|by_method|GM",
     lambda g: f"The {g['n_uncovered']} uncovered edges"),
    ("BF also gives 11 certificates", "F", "gm_vs_bf|n_cert_BF", lambda x: f"BF also gives {x} certificates"),
    ("11.27 (BF)", "F", "gm_vs_bf|median_d_BF", lambda x: f"{x:.2f} (BF)"),
    ("11.33 (GM)", "F", "gm_vs_bf|median_d_GM", lambda x: f"{x:.2f} (GM)"),
    ("= false", "F", "gm_vs_bf|meaningful_GM_advantage", lambda x: f"= {str(x).lower()}"),
    ("BF gave\n  7 certificates and GM gave 4", "F", "gm_vs_bf|s2_frozen|X1A",
     lambda g: f"BF gave\n  {g['n_cert_BF']} certificates and GM gave {g['n_cert_GM']}"),
    ("93 expensive evaluations for GM vs 106 for 2B and 108 for uniform", "F", "utility|X3A",
     lambda u: f"{u['GM']['N_evals']} expensive evaluations for GM vs {u['2B']['N_evals']} for 2B and "
               f"{u['N_all']} for uniform"),
    ("12.3 % fewer than 2B", "F", "utility|X3A|GM|gross_saving_vs_2B", lambda x: f"{pct1(x)} fewer than 2B"),
    ("12.08 s", "T", "x3_total_overhead_s", lambda x: f"{x:.2f} s"),
    ("0.0199", "T", "overhead_in_reference_units", f4),
    ("12.2 %", "T", "net_saving_vs_2B", pct1),
    ("2831 deployments", "F", "", None),  # computed below
    ("X1-A 3.2 %", "S2", "utility|X1A|GM|saving_vs_2B", lambda x: f"X1-A {pct1(x)}"),
    ("B3LYP/TZP 31.1 %", "S2", "utility|QM9TEST_B3LYP/TZP|GM|saving_vs_2B", lambda x: f"B3LYP/TZP {pct1(x)}"),
    ("GFN2-xTB 16.1 %", "S2", "utility|QM9TEST_GFN2-xTB|GM|saving_vs_2B", lambda x: f"GFN2-xTB {pct1(x)}"),
    ("PBE/DZP 17.2 %", "S2", "utility|QM9TEST_PBE/DZP|GM|saving_vs_2B", lambda x: f"PBE/DZP {pct1(x)}"),
    ("PBE/SZ 1.8 %", "S2", "utility|QM9TEST_PBE/SZ|GM|saving_vs_2B", lambda x: f"PBE/SZ {pct1(x)}"),
    ("median 0.753, q95 1.686, maximum\n  1.826 kcal/mol, with 0 order flips", "F", "reference|s2_frozen_G4MP2_vs_W1F12",
     lambda r: f"median {r['abs_u']['median']:.3f}, q95 {r['u95']:.3f}, maximum\n  {r['u_max']:.3f} kcal/mol, "
               f"with {r['n_order_flips']} order flips"),
    ("0.866", "F", "decision_input|x2EdgeCov", f3),
    ("2 certificates wrong vs W1-F12", "S2", "external_methods|X2ALL|GM|n_wrong",
     lambda x: f"{x} certificates wrong vs W1-F12"),
    ("**B: RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD**", "F", "status_before_rerun_check",
     lambda x: f"**{x}: RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD**"),
]

fail = 0
for disp, src, path, fmt in CHECKS:
    if disp == "2831 deployments":
        cal = get("F", "calibration_cost_reference_evaluations|total")
        avoided = get("F", "utility|X3A|GM|avoided_vs_2B")
        val = f"{round(cal / avoided)} deployments"
        ok_val = val == disp and f"36801 / {avoided}" in SHEET
    else:
        val = fmt(get(src, path))
        ok_val = val == disp
    ok_sheet = disp in SHEET
    status = "OK " if ok_val and ok_sheet else "FAIL"
    if status == "FAIL":
        fail += 1
    print(f"{status} {src}:{path or '(derived)'} -> {val!r} (sheet: {ok_sheet})")
print(f"{len(CHECKS) - fail}/{len(CHECKS)} checks passed")
sys.exit(1 if fail else 0)
