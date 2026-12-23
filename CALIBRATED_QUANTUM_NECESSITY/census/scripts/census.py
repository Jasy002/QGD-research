#!/usr/bin/env python3
"""CQN Stage-1 census: advantage-eligible set estimation on Track A.

Implements PROTOCOL.md (frozen before this script was first run):
primary = leave-one-out split-conformal floors at coverage 0.95,
comparator NEVPT2(k_C); flags A*_lo / A* / A*_hi per decision;
phi_lo/phi_hi with Clopper-Pearson intervals; exploratory
sensitivities (coverage 0.90, CCSD(T) comparator, 200 nested
resplits, family leave-one-out). Stdlib only, seeded.

Definitions (per decision d, signed gaps in kcal/mol):
  m_d = |truth|, gS_d = comparator estimate, best_d = bS_d (LOO floor)
  A*    : 2*bhat_d < m_d <= 2*bS_d
  A*_lo : 2*bhat_d < |gS_d| - best_d  and  |gS_d| + best_d <= 2*bS_d
  A*_hi : 2*bhat_d < |gS_d| + best_d  and  |gS_d| - best_d <= 2*bS_d
"""
import csv
import json
import math
import random
import statistics
import sys
from itertools import combinations
from pathlib import Path

# Windows consoles default to cp1252 and cannot print ⊆; force UTF-8 output
# (I/O only - no effect on any computed value).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[3]
CQN = ROOT / "CALIBRATED_QUANTUM_NECESSITY/census"
SEED = 20261221


def conformal_floor(abs_errs, coverage):
    """Pilot rule: ceil((n+1)*coverage)-th smallest; inf if k > n (cov<1)."""
    e = sorted(x for x in abs_errs if x is not None)
    n = len(e)
    if n == 0:
        return math.inf
    if coverage >= 1.0:
        return e[-1]
    k = math.ceil((n + 1) * coverage)
    return math.inf if k > n else e[k - 1]


def binom_cdf_le(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def binom_sf_ge(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def _bisect(fn, target, increasing):
    lo, hi = 0.0, 1.0
    for _ in range(120):
        mid = (lo + hi) / 2
        val = fn(mid)
        if increasing:
            if val < target:
                lo = mid
            else:
                hi = mid
        else:
            if val < target:
                hi = mid
            else:
                lo = mid
    return (lo + hi) / 2


def cp_interval(k, n, alpha=0.05):
    """Two-sided Clopper-Pearson interval by binomial inversion."""
    if n == 0:
        return (0.0, 1.0)
    lo = 0.0 if k == 0 else _bisect(lambda p: binom_sf_ge(k, n, p), alpha / 2, True)
    hi = 1.0 if k == n else _bisect(lambda p: binom_cdf_le(k, n, p), alpha / 2, False)
    return (lo, hi)


def flags(m, gs, bhat, bS):
    best = bS
    astar = 2 * bhat < m <= 2 * bS
    alo = (2 * bhat < abs(gs) - best) and (abs(gs) + best <= 2 * bS)
    ahi = (2 * bhat < abs(gs) + best) and (abs(gs) - best <= 2 * bS)
    return alo, astar, ahi


def loo_floors(rows, err_key, coverage):
    errs = {r["id"]: r[err_key] for r in rows}
    out = {}
    for r in rows:
        others = [v for k, v in errs.items() if k != r["id"] and v is not None]
        out[r["id"]] = conformal_floor(others, coverage)
    return out


def analyse(rows, qerr, serr, coverage, label):
    """LOO-floor census on a row set. Returns (per-decision list, summary)."""
    bq = loo_floors(rows, qerr, coverage)
    bs = loo_floors(rows, serr, coverage)
    per = []
    for r in rows:
        gs = r["sota_gap"]
        if gs is None:
            continue
        alo, astar, ahi = flags(r["m"], gs, bq[r["id"]], bs[r["id"]])
        per.append({
            "id": r["id"], "m": r["m"], "bhat_loo": bq[r["id"]], "bS_loo": bs[r["id"]],
            "A_lo": alo, "A_star": astar, "A_hi": ahi,
            "quantum_covered": r[qerr] <= bq[r["id"]],
            "sota_covered": r[serr] <= bs[r["id"]],
        })
    n = len(per)
    def cnt(key):
        return sum(1 for p in per if p[key])
    summary = {
        "label": label, "coverage": coverage, "n": n,
        "n_lo": cnt("A_lo"), "n_star": cnt("A_star"), "n_hi": cnt("A_hi"),
        "phi_lo": cnt("A_lo") / n, "phi_star": cnt("A_star") / n, "phi_hi": cnt("A_hi") / n,
        "phi_lo_cp95": cp_interval(cnt("A_lo"), n),
        "phi_hi_cp95": cp_interval(cnt("A_hi"), n),
        "quantum_loo_coverage": cnt("quantum_covered") / n,
        "quantum_loo_coverage_cp95": cp_interval(cnt("quantum_covered"), n),
        "band_inclusions_ok": all(
            (not p["A_lo"] or p["A_star"]) and (not p["A_star"] or p["A_hi"]) for p in per),
    }
    return per, summary


def bootstrap_phi(per, reps=20000, seed=SEED):
    rng = random.Random(seed)
    n = len(per)
    los, his = [], []
    for _ in range(reps):
        sample = [per[rng.randrange(n)] for _ in range(n)]
        los.append(sum(p["A_lo"] for p in sample) / n)
        his.append(sum(p["A_hi"] for p in sample) / n)
    def pct(xs, q):
        xs = sorted(xs)
        return xs[min(len(xs) - 1, max(0, int(q * len(xs))))]
    return {"phi_lo_boot95": [pct(los, 0.025), pct(los, 0.975)],
            "phi_hi_boot95": [pct(his, 0.025), pct(his, 0.975)]}


def nested_resplits(rows, reps=200, seed=SEED):
    rng = random.Random(seed)
    hyd = [r for r in rows if r["superfamily"] == "hydride"]
    dia = [r for r in rows if r["superfamily"] == "diatomic"]
    covs, los, his, stars = [], [], [], []
    for _ in range(reps):
        h, d = hyd[:], dia[:]
        rng.shuffle(h); rng.shuffle(d)
        cal, evl = h[3:] + d[2:], h[:3] + d[:2]  # 15 cal / 5 eval, stratified
        bq = conformal_floor([r["qerr"] for r in cal], 0.90)
        bs = conformal_floor([r["serr"] for r in cal], 0.90)
        covs.append(sum(r["qerr"] <= bq for r in evl) / len(evl))
        fl = [flags(r["m"], r["sota_gap"], bq, bs) for r in evl]
        los.append(sum(f[0] for f in fl)); stars.append(sum(f[1] for f in fl)); his.append(sum(f[2] for f in fl))
    def summ(xs):
        return {"mean": statistics.mean(xs), "sd": statistics.pstdev(xs),
                "min": min(xs), "max": max(xs)}
    return {"coverage_q90_floor": summ(covs), "n_lo_dist": summ(los),
            "n_star_dist": summ(stars), "n_hi_dist": summ(his),
            "frac_reps_phi_lo_positive": sum(x > 0 for x in los) / reps,
            "frac_reps_phi_hi_positive": sum(x > 0 for x in his) / reps}


def transfer(rows):
    out = {}
    for cov in (0.95, 0.90):
        for name, cal_sup, test_sup in [("hyd_to_dia", "hydride", "diatomic"),
                                        ("dia_to_hyd", "diatomic", "hydride")]:
            cal = [r for r in rows if r["superfamily"] == cal_sup]
            test = [r for r in rows if r["superfamily"] == test_sup]
            b = conformal_floor([r["qerr"] for r in cal], cov)
            out[f"{name}_cov{int(cov*100)}"] = {
                "floor": b if math.isfinite(b) else None,
                "coverage": (sum(r["qerr"] <= b for r in test) / len(test))
                            if math.isfinite(b) else None,
            }
    return out


def load_rows():
    path = CQN / "data/census_trackA.csv"
    rows = []
    for r in csv.DictReader(path.open()):
        def f(key):
            return float(r[key]) if r[key] else None
        rows.append({
            "id": r["id"], "family": r["family"], "superfamily": r["superfamily"],
            "m": abs(float(r["truth_gap_kcal"])),
            "q_gap": f("quantum_casci_kq_gap_kcal"),
            "sota_gap": f("sota_nevpt2_gap_kcal"),
            "ccsd_gap": f("sota_ccsdt_gap_kcal"),
            "qerr": f("quantum_abs_error_kcal"),
            "serr": f("sota_nevpt2_abs_error_kcal"),
            "cerr": f("sota_ccsdt_abs_error_kcal"),
            "qerr_c": f("quantum_casscf_c_abs_error_kcal"),
            "qerr_m": f("quantum_casscf_m_abs_error_kcal"),
            "qerr_nevq": f("quantum_nevpt2_q_abs_error_kcal"),
        })
    return rows


def full_sample_floors(rows):
    out = {}
    for cov in (0.95, 0.90):
        out[f"cov{int(cov*100)}"] = {
            "CASCI_Q": conformal_floor([r["qerr"] for r in rows], cov),
            "NEVPT2_C": conformal_floor([r["serr"] for r in rows], cov),
            "CCSD(T)": conformal_floor([r["cerr"] for r in rows], cov),
        }
    return out


def sse17_secondary():
    """Exploratory/secondary: SSE17 classical floors from published deviations.

    Source CSV has signed deviations d = calc - ref per method (kcal/mol).
    Floors are full-sample conformal quantiles of |d|; no quantum errors
    exist for SSE17, so no phi is computed (cross-population context only).
    """
    src = ROOT / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/results/sse17_published.csv"
    lines = [ln for ln in src.read_text().splitlines() if not ln.startswith("#")]
    rows = list(csv.DictReader(lines))
    methods = [k for k in rows[0] if k not in ("id", "complex", "type", "dE_ref")]
    margins = [abs(float(r["dE_ref"])) for r in rows]
    out = {"n": len(rows), "methods": {}}
    for mname in methods:
        errs = [abs(float(r[mname])) for r in rows if r[mname] != ""]
        entry = {"n": len(errs), "mae": statistics.mean(errs)}
        for cov in (0.90, 1.0):  # cov0.95 is inf at n=17 (k=18>17); 1.0 = max |dev|
            fl = conformal_floor(errs, cov)
            entry[f"floor_cov{int(cov*100)}"] = fl
            entry[f"n_margin_le_2floor_cov{int(cov*100)}"] = sum(
                mg <= 2 * fl for mg in margins)
        out["methods"][mname] = entry
    out["margin_min"] = min(margins)
    out["margin_max"] = max(margins)
    return out


def mondrian_analysis(rows, coverage=0.90):
    """Exploratory: per-superfamily (Mondrian) LOO floors cov0.90."""
    per_all, groups = [], {}
    for sup in ("hydride", "diatomic"):
        sub = [r for r in rows if r["superfamily"] == sup]
        per, summ = analyse(sub, "qerr", "serr", coverage, f"mondrian_{sup}")
        per_all.extend(per)
        groups[sup] = summ
    return {
        "coverage": coverage,
        "groups": groups,
        "n_lo": sum(p["A_lo"] for p in per_all),
        "n_star": sum(p["A_star"] for p in per_all),
        "n_hi": sum(p["A_hi"] for p in per_all),
        "n": len(per_all),
    }


def quantum_model_sensitivity(rows):
    """T1: flags with alternative quantum-model floors (LOO cov0.95).

    CASSCF_C / CASSCF_M on all 20; NEVPT2_Q on the n=11 subset where the
    pilot computed it (k_Q <= 12). Comparator stays NEVPT2_C.
    """
    out = {}
    for label, key, subset in [
        ("CASSCF_C", "qerr_c", rows),
        ("CASSCF_M", "qerr_m", rows),
        ("NEVPT2_Q", "qerr_nevq", [r for r in rows if r["qerr_nevq"] is not None]),
    ]:
        _, s = analyse(subset, key, "serr", 0.95, f"quantum_{label}")
        out[label] = s
    return out


def calibration_sensitivity(rows, reps=2000, seed=SEED):
    """T2: bootstrap distribution of the cov0.95 full-sample quantum floor,
    and LOO-floor range (influence of single decisions, e.g. D08 max)."""
    rng = random.Random(seed)
    errs = [r["qerr"] for r in rows]
    boots = []
    for _ in range(reps):
        sample = [errs[rng.randrange(len(errs))] for _ in errs]
        boots.append(conformal_floor(sample, 0.95))
    boots.sort()
    # CQ1-B5 jackknife: leave-2-out cov0.90 floor distribution (190 pairs;
    # cov0.95 would be inf for n=18 remaining, hence cov0.90 here).
    loo2 = []
    for i, j in combinations(range(len(errs)), 2):
        rest = [e for k, e in enumerate(errs) if k not in (i, j)]
        loo2.append(conformal_floor(rest, 0.90))
    loo2.sort()
    loo = loo_floors(rows, "qerr", 0.95)
    return {
        "full_floor_cov95": conformal_floor(errs, 0.95),
        "bootstrap_median": boots[len(boots)//2],
        "bootstrap_p025": boots[int(0.025*len(boots))],
        "bootstrap_p975": boots[int(0.975*len(boots))],
        "loo_floor_min": min(loo.values()), "loo_floor_max": max(loo.values()),
        "loo_argmax_decision": max(loo, key=loo.get),
        "leave2out_cov90_floor_min": loo2[0],
        "leave2out_cov90_floor_median": loo2[len(loo2)//2],
        "leave2out_cov90_floor_max": loo2[-1],
    }


def floor_scaling_sensitivity(rows, per_primary):
    """T3: flags when primary LOO bhat is scaled by lambda (shift proxy)."""
    bq = {p["id"]: p["bhat_loo"] for p in per_primary}
    bs = {p["id"]: p["bS_loo"] for p in per_primary}
    gs = {r["id"]: r["sota_gap"] for r in rows}
    out = {}
    for lam in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
        fl = [flags(r["m"], r["sota_gap"], lam*bq[r["id"]], bs[r["id"]]) for r in rows]
        out[str(lam)] = {"lambda": lam,
                         "n_lo": sum(f[0] for f in fl),
                         "n_star": sum(f[1] for f in fl),
                         "n_hi": sum(f[2] for f in fl)}
    return out


def epsilon_budget(rows, per_primary):
    """T6 (partial): end-to-end shot-precision budget from pilot emulation.

    Census-side eps_needed per energy = max(0, (|gQ| - bhat_LOO95)/2), the
    largest per-energy radius at which the stop rule can fire (2*eps < |gQ|-b).
    Compared with the pilot's eps_required (cov0.90 LOO floors) and its
    exact-spectrum emulation probabilities (1000 reps/decision).
    """
    pilot = json.loads((ROOT / "output-final_aristotle/analysis/PILOT_QPE_FLOOR"
                        "/results/pilot_numbers.json").read_text())
    emu = json.loads((ROOT / "output-final_aristotle/analysis/PILOT_QPE_FLOOR"
                      "/results/qpe_emulation.json").read_text())
    bhat = {p["id"]: p["bhat_loo"] for p in per_primary}
    per = []
    for r in rows:
        pq = pilot["per_decision"][int(r["id"][1:]) - 1]["q"]
        eps_req = pq.get("eps_required")
        per.append({
            "id": r["id"],
            "eps_needed_census_cov95": max(0.0, (abs(r["q_gap"]) - bhat[r["id"]]) / 2),
            "pilot_status": pq.get("status"),
            "pilot_eps_required": eps_req if eps_req is not None and eps_req == eps_req and abs(eps_req) != float("inf") else None,
            "emulated_p_certified": emu[r["id"]]["p_certified"],
            "emulated_p_wrong_vs_fci": emu[r["id"]]["p_wrong_vs_fci"],
        })
    both = [(x["eps_needed_census_cov95"], x["pilot_eps_required"]) for x in per
            if x["pilot_eps_required"] is not None]
    mad = (math.fsum(abs(a - b) for a, b in both) / len(both)) if both else None
    return {
        "per_decision": per,
        "n_pilot_floor_limited": sum(1 for x in per if x["pilot_status"] == "floor-limited"),
        "n_census_floor_limited_cov95": sum(1 for x in per if x["eps_needed_census_cov95"] == 0.0),
        "mean_abs_diff_eps_vs_pilot_cov90": mad,
        "note": "pilot eps_required uses cov0.90 LOO floors; census uses cov0.95 (smaller eps_needed)",
    }


def main():
    rows = load_rows()
    for r in rows:  # sensitivity comparator keyed like primary
        r["qerr_ccsd"] = r["qerr"]
    per95, s95 = analyse(rows, "qerr", "serr", 0.95, "primary_LOO_cov95_NEVPT2")
    per90, s90 = analyse(rows, "qerr", "serr", 0.90, "sensitivity_LOO_cov90_NEVPT2")
    rows_cc = [dict(r, sota_gap=r["ccsd_gap"], serr=r["cerr"]) for r in rows if r["ccsd_gap"] is not None]
    _, s_cc = analyse(rows_cc, "qerr", "serr", 0.95, "sensitivity_LOO_cov95_CCSD(T)")

    fam_out = {}
    for fam in ("XH2", "XH", "A2", "AB"):
        sub = [r for r in rows if r["family"] != fam]
        _, s = analyse(sub, "qerr", "serr", 0.95, f"drop_{fam}")
        fam_out[f"drop_{fam}"] = s

    results = {
        "seed": SEED,
        "full_sample_floors": full_sample_floors(rows),
        "primary": s95,
        "primary_per_decision": per95,
        "sensitivity_cov90": s90,
        "sensitivity_ccsdt": s_cc,
        "bootstrap_primary": bootstrap_phi(per95),
        "nested_resplits_exploratory": nested_resplits(rows),
        "family_transfer_quantum": transfer(rows),
        "family_leave_one_out": fam_out,
        "sse17_secondary_exploratory": sse17_secondary(),
        "mondrian_cov90_exploratory": mondrian_analysis(rows),
        "quantum_model_sensitivity": quantum_model_sensitivity(rows),
        "calibration_sensitivity": calibration_sensitivity(rows),
        "floor_scaling_sensitivity": floor_scaling_sensitivity(rows, per95),
        "epsilon_budget_exploratory": epsilon_budget(rows, per95),
    }
    # Pilot cross-checks (floors_table cov90 full-sample values from pilot_numbers.json)
    fs = results["full_sample_floors"]["cov90"]
    assert abs(fs["CASCI_Q"] - 5.310883256890501) < 1e-9, fs
    assert abs(fs["NEVPT2_C"] - 1.793434424262415) < 1e-9, fs
    assert abs(fs["CCSD(T)"] - 1.4474873354833067) < 1e-9, fs
    assert s95["band_inclusions_ok"] and s90["band_inclusions_ok"]

    (CQN / "results").mkdir(parents=True, exist_ok=True)
    (CQN / "results/census_results.json").write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8", newline="\n")

    with (CQN / "results/per_decision_primary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "m_kcal", "bhat_loo95", "bS_loo95", "A_lo", "A_star", "A_hi",
                    "quantum_covered", "sota_covered"])
        for p in per95:
            w.writerow([p["id"], p["m"], p["bhat_loo"], p["bS_loo"], p["A_lo"], p["A_star"],
                        p["A_hi"], p["quantum_covered"], p["sota_covered"]])

    lines = [
        "# CQN census — headline results (see census_results.json for full record)",
        "",
        f"- Full-sample floors cov90 (pilot cross-check): CASCI_Q={fs['CASCI_Q']:.4f}, "
        f"NEVPT2_C={fs['NEVPT2_C']:.4f}, CCSD(T)={fs['CCSD(T)']:.4f} kcal/mol",
        f"- Full-sample floors cov95: CASCI_Q={results['full_sample_floors']['cov95']['CASCI_Q']:.4f}, "
        f"NEVPT2_C={results['full_sample_floors']['cov95']['NEVPT2_C']:.4f}, "
        f"CCSD(T)={results['full_sample_floors']['cov95']['CCSD(T)']:.4f}",
        f"- **Primary (LOO cov95, NEVPT2): A*_lo={s95['n_lo']}, A*={s95['n_star']}, "
        f"A*_hi={s95['n_hi']} of {s95['n']}**",
        f"- phi_lo={s95['phi_lo']:.3f} CP95={s95['phi_lo_cp95']}, "
        f"phi_hi={s95['phi_hi']:.3f} CP95={s95['phi_hi_cp95']}",
        f"- LOO quantum-floor coverage: {s95['quantum_loo_coverage']:.3f} "
        f"CP95={s95['quantum_loo_coverage_cp95']}",
        f"- Sensitivity cov90: A*_lo={s90['n_lo']}, A*={s90['n_star']}, A*_hi={s90['n_hi']}",
        f"- Sensitivity CCSD(T) comparator: A*_lo={s_cc['n_lo']}, A*={s_cc['n_star']}, A*_hi={s_cc['n_hi']} (n={s_cc['n']})",
        f"- Nested resplits (200, cov90): mean eval coverage={results['nested_resplits_exploratory']['coverage_q90_floor']['mean']:.3f}; "
        f"frac reps phi_lo>0: {results['nested_resplits_exploratory']['frac_reps_phi_lo_positive']:.3f}; "
        f"frac reps phi_hi>0: {results['nested_resplits_exploratory']['frac_reps_phi_hi_positive']:.3f}",
        f"- Family transfer (quantum, cov90; cov95 floors are infinite at n=9-11): hyd->dia="
        f"{results['family_transfer_quantum']['hyd_to_dia_cov90']['coverage']:.3f} "
        f"(floor {results['family_transfer_quantum']['hyd_to_dia_cov90']['floor']:.3f}), dia->hyd="
        f"{results['family_transfer_quantum']['dia_to_hyd_cov90']['coverage']:.3f} "
        f"(floor {results['family_transfer_quantum']['dia_to_hyd_cov90']['floor']:.3f})",
        "- Band inclusions A*_lo ⊆ A* ⊆ A*_hi verified per decision: True (primary and cov90).",
        f"- Mondrian exploratory (per-superfamily LOO cov0.90 floors): "
        f"A*_lo={results['mondrian_cov90_exploratory']['n_lo']}, "
        f"A*={results['mondrian_cov90_exploratory']['n_star']}, "
        f"A*_hi={results['mondrian_cov90_exploratory']['n_hi']} of 20",
        f"- Quantum-model sensitivity (LOO cov95 counts lo/star/hi): " +
        "; ".join(f"{k}={v['n_lo']}/{v['n_star']}/{v['n_hi']} (n={v['n']})"
                  for k, v in results['quantum_model_sensitivity'].items()),
        f"- Calibration bootstrap cov95 quantum floor: median "
        f"{results['calibration_sensitivity']['bootstrap_median']:.2f} "
        f"[p2.5 {results['calibration_sensitivity']['bootstrap_p025']:.2f}, "
        f"p97.5 {results['calibration_sensitivity']['bootstrap_p975']:.2f}]; "
        f"LOO floor range [{results['calibration_sensitivity']['loo_floor_min']:.2f}, "
        f"{results['calibration_sensitivity']['loo_floor_max']:.2f}]",
        f"- Floor-scaling (x lambda on bhat) star counts: " +
        ", ".join(f"{k}:{v['n_star']}" for k, v in results['floor_scaling_sensitivity'].items()),
        f"- Epsilon budget: census floor-limited (cov95) "
        f"{results['epsilon_budget_exploratory']['n_census_floor_limited_cov95']}/20 vs pilot "
        f"{results['epsilon_budget_exploratory']['n_pilot_floor_limited']}/20 (cov90); "
        f"mean |eps diff| = {results['epsilon_budget_exploratory']['mean_abs_diff_eps_vs_pilot_cov90']:.3f} kcal/mol",
        f"- SSE17 secondary (exploratory, classical only, n=17): cov0.90 floors "
        f"CCSD(T)={results['sse17_secondary_exploratory']['methods']['CCSD(T)']['floor_cov90']:.2f}, "
        f"CASPT2={results['sse17_secondary_exploratory']['methods']['CASPT2']['floor_cov90']:.2f}, "
        f"max|dev| CCSD(T)={results['sse17_secondary_exploratory']['methods']['CCSD(T)']['floor_cov100']:.2f} kcal/mol; "
        f"margins {results['sse17_secondary_exploratory']['margin_min']:.1f}–{results['sse17_secondary_exploratory']['margin_max']:.1f}; no phi (no quantum errors)",
    ]
    (CQN / "results/tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
