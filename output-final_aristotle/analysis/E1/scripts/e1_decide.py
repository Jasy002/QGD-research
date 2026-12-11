"""Apply the pre-registered E1 criteria (E1_PROTOCOL.md sections 8-9) to the final result files.
usage from analysis/E1: python3 scripts/e1_decide.py   -> results/e1_decision.json"""
import json, re

Q = json.load(open("results/e1_qm9_final.json"))
G = json.load(open("results/e1_gmtkn55_final.json"))
PRIMARY = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
GPRIM = ["PBE-D3(BJ)", "TPSS-D3(BJ)", "B3LYP-D3(BJ)", "PBE0-D3(BJ)", "B2PLYP-D3(BJ)"]


def le(x, t):
    return x is not None and x <= t


def ge(x, t):
    return x is not None and x >= t


per = {}
for lv in PRIMARY:
    L = Q["levels"][lv]; P1 = L["corrected"]["P1"]; P2 = L["corrected"]["P2"]; m = P1["M2"]
    lofo = [v["coverage"] for v in P1["LOFO"].values()]
    per[lv] = dict(
        A=ge(m["coverage"]["clu_hi"], 0.95) and ge(m["coverage"]["clu_lo"], 0.92),
        C=le(m["R"]["median"], 0.6),
        D=ge(m["frac_new"], 0.05),
        E=le(m["fcr"]["est"], 0.05) and le(m["fcr"]["clu_hi"], 0.10),
        F=P1["G2"]["n"] >= 200 and ge(P1["G2"]["coverage"]["est"], 0.90) and len(lofo) > 0 and min(lofo) >= 0.85,
        G=m["median_d"] < 0.85 * P2["M2"]["median_d"],
        H=le(L["graph"]["bonf"]["frac_graphs_any_violation"]["est"], 0.05) and ge(L["graph"]["bonf"]["frac_new_of_test_P1"], 0.02))
crit = {c: sum(per[lv][c] for lv in PRIMARY) >= 3 for c in "ACDEFGH"}
crit["B"] = all(Q["leakage"].values()) and all(G["leakage"].values())
runs = [l for l in open("results/run_log.txt") if "e1_qm9.py --final" in l]
hq = [re.search(r"sha256\(json\)=(\w+)", l).group(1) for l in runs]
rung = [l for l in open("results/run_log.txt") if "e1_gmtkn55.py --final" in l]
hg = [re.search(r"sha256\(json\)=(\w+)", l).group(1) for l in rung]
crit["I"] = len(hq) >= 2 and len(set(hq)) == 1 and len(hg) >= 2 and len(set(hg)) == 1
gper = {}
for lv in GPRIM:
    m = G["levels"][lv]["P1"]["M2"]
    gper[lv] = dict(cov=ge(m["coverage"]["est"], 0.90), tight=le(m["R"]["median"], 0.6), gain=ge(m["frac_new"], 0.05), safe=le(m["fcr"]["est"], 0.05))
gsec = {c: sum(gper[lv][c] for lv in GPRIM) >= 4 for c in ("cov", "tight", "gain", "safe")}
gpass = all(gsec.values())
if not (crit["A"] and crit["C"] and crit["D"] and crit["B"] and crit["I"]):
    dec = "ABANDON"
elif not (crit["E"] and crit["F"] and crit["G"]):
    dec = "REFORMULATE"
elif not crit["H"]:
    dec = "CONTINUE - STATISTICAL THEORY"
elif not gpass:
    dec = "CONTINUE - EMPIRICAL VALIDATION"
else:
    dec = "CONTINUE - FULL CERTIFICATION GRAPH"
out = dict(per_level=per, criteria=crit, gmtkn55_per_level=gper, gmtkn55_criteria=gsec, gmtkn55_pass=gpass, decision=dec,
           n_final_runs=dict(qm9=len(hq), gmtkn55=len(hg)))
json.dump(out, open("results/e1_decision.json", "w"), indent=1, sort_keys=True)
print(json.dumps(out, indent=1, sort_keys=True))
