"""STAGE-1 audit A5c: summary over all training subsamples examined (frozen subsample + audit seeds 1-6).
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py"""
import os, json, statistics as st
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
A = json.load(open(os.path.join(R, "a5_failure_first.json"))); B = json.load(open(os.path.join(R, "a5b_subsample_seeds.json")))
rows = [dict(subsample="frozen (seed 20260929)", Q1=A["Q1_retuned"], MF=A["B5MF_retuned"])]
for j in (1, 2):
    rows.append(dict(subsample=f"audit seed {j}", Q1=A[f"Q1_seed{j}"], MF=A[f"B5MF_seed{j}"]))
for j in range(3, 7):
    if f"seed{j}" in B:
        rows.append(dict(subsample=f"audit seed {j}", Q1=B[f"seed{j}"]["Q1"], MF=B[f"seed{j}"]["B5MF"]))
B0 = A["B0"]["n_cert"]
tab = [dict(subsample=r["subsample"], Q1_cert=r["Q1"]["n_cert"], Q1_wrong=r["Q1"]["n_wrong"], Q1_hp=r["Q1"]["hp"],
            MF_cert=r["MF"]["n_cert"], MF_wrong=r["MF"]["n_wrong"], MF_hp=r["MF"]["hp"],
            Q1_minus_B0=r["Q1"]["n_cert"] - B0, MF_minus_B0=r["MF"]["n_cert"] - B0, Q1_minus_MF=r["Q1"]["n_cert"] - r["MF"]["n_cert"]) for r in rows]
q = [t["Q1_cert"] for t in tab]; m = [t["MF_cert"] for t in tab]; dq = [t["Q1_minus_MF"] for t in tab]
S = dict(n_subsamples=len(tab), B0=B0,
         Q1=dict(mean=st.mean(q), sd=st.stdev(q), min=min(q), max=max(q), n_above_B0=sum(x > B0 for x in q)),
         MF=dict(mean=st.mean(m), sd=st.stdev(m), min=min(m), max=max(m), n_above_B0=sum(x > B0 for x in m)),
         Q1_minus_MF=dict(mean=st.mean(dq), sd=st.stdev(dq), min=min(dq), max=max(dq), n_positive=sum(x > 0 for x in dq)),
         Q1_lambda_0p001=[t["Q1_cert"] for t in tab if t["Q1_hp"][1] == 0.001], Q1_lambda_0p01=[t["Q1_cert"] for t in tab if t["Q1_hp"][1] == 0.01])
json.dump(dict(table=tab, summary=S), open(os.path.join(R, "a5c_subsample_summary.json"), "w"), indent=1)
for t in tab: print(t)
print(json.dumps(S, indent=1))
