"""Produce every number used in the pilot report (results/pilot_numbers.json and results/tables.md)."""
import json, os, math
import numpy as np
import analyze as AN

FAM = {"XH2": ["D01", "D02", "D03", "D04", "D05", "D06", "D07", "D20"], "XH": ["D08", "D09", "D10"],
       "A2": ["D11", "D12", "D13", "D14", "D15"], "AB": ["D16", "D17", "D18", "D19"]}
HARD = ["D05", "D06", "D07", "D08", "D11", "D12", "D13", "D14", "D15", "D16", "D17", "D18", "D19"]


def fmt(x, d=2):
    if x is None:
        return "–"
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    if isinstance(x, float) and not math.isfinite(x):
        return "∞"
    return f"{x:.{d}f}" if isinstance(x, (float, np.floating)) else str(x)


def frac(t):
    k, n = t
    lo, hi = AN.cp_interval(k, n)
    return f"{k}/{n} = {100*k/n:.0f}% [95% CI {100*lo:.0f}–{100*hi:.0f}%]"


def precision_curve(rows, qmethod=AN.QUANTUM, coverage=AN.COVERAGE):
    eps_grid = [8, 4, 2, 1, 0.5, 0.25, 0.1, 0.05, 0.01, 0.0]
    out = []
    for eps in eps_grid:
        cert_floor, cert_floor_ok, naive, naive_wrong = 0, 0, 0, 0
        for r in rows:
            dq = r["delta"].get(qmethod)
            if dq is None:
                continue
            bq = AN.loo_floor(rows, qmethod, r["id"], coverage)
            ok = np.sign(dq) == np.sign(r["truth"])
            if abs(dq) - 2 * eps > bq:
                cert_floor += 1; cert_floor_ok += int(ok)
            if abs(dq) - 2 * eps > 0:  # treats the active-space answer as the truth (ignores the floor)
                naive += 1; naive_wrong += int(not ok)
        out.append(dict(eps=eps, certified_with_floor=cert_floor, certified_with_floor_correct=cert_floor_ok,
                        naive_certified=naive, naive_certified_wrong=naive_wrong))
    return out


def gb_boundary(rows, qmethod=AN.QUANTUM, coverage=AN.COVERAGE):
    """Is g > b a useful boundary?  g = |truth|, b = LOO floor of the quantum treatment."""
    tab = {"g>b": [0, 0], "g<=b": [0, 0]}  # [sign correct at infinite precision, wrong]
    detail = []
    for r in rows:
        dq = r["delta"].get(qmethod)
        if dq is None:
            continue
        bq = AN.loo_floor(rows, qmethod, r["id"], coverage)
        g = abs(r["truth"])
        ok = bool(np.sign(dq) == np.sign(r["truth"]))
        key = "g>b" if g > bq else "g<=b"
        tab[key][0 if ok else 1] += 1
        detail.append(dict(id=r["id"], g=g, b=bq, model_error=dq - r["truth"], sign_ok=ok,
                           certifiable=abs(dq) > bq))
    return tab, detail


def coverage_checks(rows, m):
    errs = AN.errors(rows, m)
    ids = [k for k, v in errs.items() if v is not None]
    loo_cov = np.mean([abs(errs[i]) <= AN.loo_floor(rows, m, i) for i in ids]) if ids else None
    hyd = [i for i in ids if i in FAM["XH2"] + FAM["XH"]]
    dia = [i for i in ids if i in FAM["A2"] + FAM["AB"]]
    def transfer(cal, test):
        if not cal or not test:
            return None
        b = AN.conformal_floor([abs(errs[i]) for i in cal])
        return float(np.mean([abs(errs[i]) <= b for i in test])), b
    return dict(loo_coverage=None if loo_cov is None else float(loo_cov),
                hydrides_to_diatomics=transfer(hyd, dia), diatomics_to_hydrides=transfer(dia, hyd))


def active_space_floor(rows):
    out = {}
    for m in ["CASSCF_C", "CASSCF_M", "CASSCF_Q", "NEVPT2_C", "NEVPT2_Q", "CCSD(T)"]:
        e = [abs(v) for v in AN.errors(rows, m).values() if v is not None]
        if e:
            out[m] = dict(n=len(e), median=float(np.median(e)), mean=float(np.mean(e)), max=float(np.max(e)))
    return out


def sensitivity(rows):
    variants = []
    for cov in [0.8, 0.9, 1.0]:
        for tol in [0.0, 0.5, 1.0]:
            for qm in ["CASSCF_M", "CASSCF_Q", "NEVPT2_Q"]:
                for emin in [0.1, 0.5]:
                    sub = [r for r in rows if qm in r["delta"]]
                    s = AN.summarise(sub, coverage=cov, tol=tol, qmethod=qm, eps_min=emin)
                    variants.append(dict(coverage=cov, tol=tol, qmethod=qm, eps_min=emin, n=s["n"],
                                         unresolved=s["frac_unresolved_after_ladder"][0],
                                         quantum_only=s["frac_quantum_only_correct"][0],
                                         quantum_only_any=s["frac_quantum_only_any"][0],
                                         q_cert=s["frac_quantum_certifiable"][0],
                                         wrong_classical=len(s["wrong_classical"]),
                                         wrong_quantum=len(s["wrong_quantum"])))
    fam = []
    for f, ids in list(FAM.items()) + [("hard-only", None)]:
        if f == "hard-only":
            sub = [r for r in rows if r["id"] in HARD]
        else:
            sub = [r for r in rows if r["id"] not in ids]
        s = AN.summarise(sub)
        fam.append(dict(dropped=f if f != "hard-only" else "(keep only hard)", n=s["n"],
                        unresolved=s["frac_unresolved_after_ladder"][0],
                        quantum_only=s["frac_quantum_only_correct"][0],
                        q_cert=s["frac_quantum_certifiable"][0]))
    return variants, fam


def main():
    S = AN.load_states()
    rows = AN.decision_table(S)
    main = AN.summarise(rows)
    floors = AN.floors_table(rows)
    curve = precision_curve(rows)
    gb, gb_detail = gb_boundary(rows)
    cov = {m: coverage_checks(rows, m) for m in ["CASSCF_Q", "CCSD(T)", "NEVPT2_C", "MP2", "HF"]}
    asf = active_space_floor(rows)
    variants, fam = sensitivity(rows)
    sse = AN.sse17_analysis()
    sse80 = AN.sse17_analysis(coverage=0.8)
    sse100 = AN.sse17_analysis(coverage=1.0)
    em = json.load(open(os.path.join(AN.RES, "qpe_emulation.json"))) if os.path.exists(os.path.join(AN.RES, "qpe_emulation.json")) else {}
    # KC2 inputs
    bq_all = floors.get("CASSCF_Q", {}).get("floor_q90_all")
    bcl = min(floors["CCSD(T)"]["floor_q90_all"], floors["NEVPT2_C"]["floor_q90_all"])
    out = dict(main={k: v for k, v in main.items() if k not in ("classical", "quantum")},
               floors=floors, precision_curve=curve, gb_table=gb, gb_detail=gb_detail,
               coverage=cov, active_space_floor=asf, sensitivity=variants, family=fam,
               sse17=sse, sse17_cov80=sse80, sse17_cov100=sse100, kc2=dict(bq=bq_all, best_classical=bcl),
               per_decision=[], emulation=em)
    for r in rows:
        c, q = main["classical"][r["id"]], main["quantum"][r["id"]]
        out["per_decision"].append(dict(
            id=r["id"], desc=r["desc"], category=r["category"], truth=r["truth"],
            delta={m: r["delta"].get(m) for m in ["HF", "MP2", "CCSD(T)", "CASSCF_C", "NEVPT2_C", "CASSCF_M", "CASSCF_Q", "NEVPT2_Q"]},
            ladder_stop=c["stop"], ladder_correct=c["correct"], ladder_cost_s=c["cost"], fci_cost_s=c["cost_ref"],
            q=q, kq=r["kq"], kc=r["kc"], w0=r["weights"]))
    json.dump(out, open(os.path.join(AN.RES, "pilot_numbers.json"), "w"), indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else str(o))
    # ---------------- markdown tables
    L = []
    L.append("## Track A: per-decision results (kcal/mol; Δ = E(A) − E(B); truth = frozen-core FCI/cc-pVDZ)\n")
    L.append("| id | decision | FCI Δ | HF | MP2 | CCSD(T) | NEVPT2(k_C) | QPE-CAS(k_Q) | model error of QPE | ladder stops at | QPE b_Q | QPE status | ε needed (per energy) | adaptive/uniform QPE cost |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in out["per_decision"]:
        q = d["q"]
        L.append("| {id} | {desc} | {t} | {hf} | {mp2} | {cc} | {nv} | {qq} | {me} | {st} | {bq} | {qs} | {en} | {cr} |".format(
            id=d["id"], desc=d["desc"], t=fmt(d["truth"]), hf=fmt(d["delta"]["HF"]), mp2=fmt(d["delta"]["MP2"]),
            cc=fmt(d["delta"]["CCSD(T)"]), nv=fmt(d["delta"]["NEVPT2_C"]), qq=fmt(d["delta"]["CASSCF_Q"]),
            me=fmt(q["model_error"]), st=(d["ladder_stop"] or "unresolved") + ("" if d["ladder_correct"] in (None, True) else " (WRONG)"),
            bq=fmt(q["bq"]), qs=q["status"] + ("" if q["correct"] in (None, True) else " (WRONG)"),
            en=fmt(q["eps_required"]), cr=fmt(q["cost_ratio_vs_uniform"])))
    L.append("\n## Track A: calibrated floors (90% split-conformal quantile over all decisions; kcal/mol)\n")
    L.append("| method | n | MAE | median | max | 90% floor | sign errors |")
    L.append("|---|---|---|---|---|---|---|")
    for m, f in floors.items():
        L.append(f"| {m} | {f['n']} | {fmt(f['mae'])} | {fmt(f['median'])} | {fmt(f['max'])} | {fmt(f['floor_q90_all'])} | {f['sign_errors']} |")
    L.append("\n## Track A: main fractions\n")
    for k in ["frac_settled_initial", "frac_needing_refinement", "frac_unresolved_after_ladder", "frac_quantum_certifiable",
              "frac_quantum_only_correct", "frac_floor_limited"]:
        L.append(f"* {k}: {frac(main[k])}")
    L.append(f"* one-sided 95% upper bound of quantum-only fraction (KC1): {100*main['kc1_upper']:.1f}%")
    L.append(f"* adaptive/uniform QPE cost (certified decisions): median {fmt(main['adaptive_over_uniform_qpe_median'])}, range {main['adaptive_over_uniform_qpe_range']}")
    L.append(f"* adaptive classical / FCI wall time: median {fmt(main['adaptive_classical_over_ref_median'],3)}, range {main['adaptive_classical_over_ref_range']}")
    L.append(f"* wrong classical certifications: {main['wrong_classical']}; wrong QPE certifications: {main['wrong_quantum']}")
    L.append("\n## Track A: precision sweep (deterministic, worst-case ±2ε on the energy difference)\n")
    L.append("| ε per energy | certified with floor | of which correct | certified ignoring floor | of which WRONG |")
    L.append("|---|---|---|---|---|")
    for c in curve:
        L.append(f"| {c['eps']} | {c['certified_with_floor']} | {c['certified_with_floor_correct']} | {c['naive_certified']} | {c['naive_certified_wrong']} |")
    L.append(f"\n## g > b boundary test: {gb}\n")
    L.append("## Floor versus active-space size (|error| of the energy difference, kcal/mol)\n")
    for m, v in asf.items():
        L.append(f"* {m}: n={v['n']}, median {fmt(v['median'])}, mean {fmt(v['mean'])}, max {fmt(v['max'])}")
    L.append("\n## Coverage checks\n")
    for m, v in cov.items():
        L.append(f"* {m}: {v}")
    L.append("\n## Sensitivity (quantum-only correct count per variant)\n")
    L.append("| coverage | τ | quantum treatment | ε_min | n | unresolved by ladder | QPE-certified | quantum-only (correct) | wrong classical | wrong QPE |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for v in variants:
        L.append(f"| {v['coverage']} | {v['tol']} | {v['qmethod']} | {v['eps_min']} | {v['n']} | {v['unresolved']} | {v['q_cert']} | {v['quantum_only']} | {v['wrong_classical']} | {v['wrong_quantum']} |")
    L.append("\n| family dropped | n | unresolved | QPE-certified | quantum-only |")
    L.append("|---|---|---|---|---|")
    for v in fam:
        L.append(f"| {v['dropped']} | {v['n']} | {v['unresolved']} | {v['q_cert']} | {v['quantum_only']} |")
    L.append("\n## Track B (SSE17, published): per-method floors and certified decisions (90% LOO floors)\n")
    L.append("| method | MAE | max | 90% floor | certified (of 17) | certified correct | sign errors | unresolved |")
    L.append("|---|---|---|---|---|---|---|---|")
    for m, v in sse["methods"].items():
        L.append(f"| {m} | {fmt(v['mae'])} | {fmt(v['maxabs'])} | {fmt(v['floor_q90'])} | {v['certified']} | {v['certified_correct']} | {v['sign_errors']} | {','.join(v['unresolved'])} |")
    if em:
        L.append("\n## Exact-spectrum QPE emulation (1000 repetitions per decision)\n")
        L.append("| id | b_Q | P(certified) | P(floor-limited) | P(unresolved) | P(wrong vs exact CAS) | P(wrong vs FCI) | mean rounds | mean adaptive/uniform cost | λ_A, λ_B (Ha) | uniform walk queries per shot (both states) |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for k, v in em.items():
            L.append(f"| {k} | {fmt(v['bq'])} | {fmt(v['p_certified'],3)} | {fmt(v['p_floor'],3)} | {fmt(v['p_unresolved'],3)} | {fmt(v['p_wrong_vs_exact_cas'],3)} | {fmt(v['p_wrong_vs_fci'],3)} | {fmt(v['mean_rounds'])} | {fmt(v['mean_cost_ratio_vs_uniform'])} | {fmt(v['lambda_A'],1)}, {fmt(v['lambda_B'],1)} | {v['walk_queries_uniform_per_shot_both_states']:.2e} |")
    open(os.path.join(AN.RES, "tables.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
