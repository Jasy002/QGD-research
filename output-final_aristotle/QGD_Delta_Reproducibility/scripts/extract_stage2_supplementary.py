#!/usr/bin/env python
"""Re-derive the pre-specified Stage-2 results that the first close-out manuscript did not report.

These experiments were run (and recorded) by the original Stage-2 code; nothing is re-fitted here. The script
  * re-derives every per-draw number from the per-draw result files in analysis/STAGE2/results/{main,lowdata}/,
  * checks the re-derived summaries against the recorded aggregate analysis/STAGE2/results/s2_summary.json,
  * copies the recorded paired contrasts / Holm p-values / decisions (computed by s2_analysis.py) verbatim,
  * checks a few headline values against the narrative report analysis/STAGE2/STAGE2_RESULTS.md (typed expectations,
    each with the line it comes from),
and writes results/stage2/stage2_supplementary.json.

Experiments covered (Stage-2 protocol analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md):
  FS2   (§10)   each training draw's own exact-feature model deployed on one 1,000-shot realisation
               (seed default_rng([20261001, 3, 1000, 1000 + j, molecule_index])), Q and C11+Q, both selection arms;
  E6    (§7.7)  low-data regime: nested subsets n = 800 / 2,000 / 4,000 of each draw;
  E7    (§7.8)  molecular-class strata of the TEST graphs (CH, CHN, CHO, CHNO, F-containing);
  D1-D3 (§8)    instability diagnostics for QGD-Δ (hyper-parameter fixing, λ-profile, calibration bootstrap);
  engineering check of FS1 (100,000 shots; not a protocol experiment).

usage (from QGD_Delta_Reproducibility/):  python scripts/extract_stage2_supplementary.py
"""
from __future__ import annotations

import json
import os
import sys

import _bootstrap  # noqa: F401
import numpy as np

from utilities import RESULTS, load_json, repo_path

S2DIR = repo_path("analysis/STAGE2/results")
SUM = load_json(os.path.join(S2DIR, "s2_summary.json"))
ENG = load_json(os.path.join(S2DIR, "s2_fs1_engineering_check.json"))
REPS = ["C11", "ND24", "U0", "MF", "Q", "C11+Q", "C11+MF", "C11+U0"]
checks = []


def chk(name, observed, expected, tol=0.0):
    ok = abs(float(observed) - float(expected)) <= tol
    checks.append(dict(check=name, observed=observed, expected=expected, tol=tol, match=bool(ok)))
    return ok


def summ(x):
    x = np.asarray(x, float)
    return dict(n=int(len(x)), mean=float(x.mean()), sd=float(x.std(ddof=1)), min=float(x.min()), max=float(x.max()))


def main():
    out = dict(source_summary="analysis/STAGE2/results/s2_summary.json",
               source_per_draw="analysis/STAGE2/results/main/d{jj}_{rep}.json, analysis/STAGE2/results/lowdata/n{n}_d{jj}_{rep}.json",
               protocol="analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md")

    # ------------------------------------------------------------------ FS2
    fs2 = {}
    for arm in ("MSE", "PD"):
        for rep in ("Q", "C11+Q"):
            shot_c, shot_w, shot_cov, noiseless = [], [], [], []
            for j in range(20):
                d = load_json(os.path.join(S2DIR, "main", f"d{j:02d}_{rep}.json"))
                a = d["arms"][arm]
                s = a["shots"][0]
                shot_c.append(s["n_cert"]); shot_w.append(s["n_wrong"]); shot_cov.append(s["graph_coverage"])
                noiseless.append(a["n_cert"])
                assert d["shot_seed"][:4] == [20261001, 3, 1000, 1000 + j]
            rec = SUM["FS2"][f"{arm}_{rep}"]
            chk(f"FS2 {arm} {rep}: per-draw shot certificates == recorded", int(shot_c == rec["per_draw_shot"]), 1)
            chk(f"FS2 {arm} {rep}: mean", np.mean(shot_c), rec["shot_cert"]["mean"], 1e-9)
            chk(f"FS2 {arm} {rep}: degradation mean", np.mean(noiseless) - np.mean(shot_c), rec["degradation"]["mean"], 1e-9)
            fs2[f"{arm}_{rep}"] = dict(arm=arm, rep=rep, noiseless=summ(noiseless), shot_cert=summ(shot_c),
                                      per_draw_shot=shot_c, per_draw_wrong=shot_w, wrong_total=int(sum(shot_w)),
                                      wrong_rate=float(sum(shot_w) / max(1, sum(shot_c))),
                                      coverage_mean=float(np.mean(shot_cov)),
                                      n_below_B0=int(sum(c < 287 for c in shot_c)))
        for k in (f"{arm}_Q(shot)-C11", f"{arm}_C11+Q(shot)-C11", f"{arm}_degradation_Q_minus_hybrid"):
            fs2[k] = SUM["FS2"][k]
    fs2["seed_policy"] = "default_rng([20261001, 3, 1000, 1000 + j, molecule_index]); one realisation per training draw j"
    fs2["training"] = "each Stage-2 draw's own model trained on EXACT features (both selection arms); deployed on 1,000-shot features"
    out["FS2"] = fs2

    # ------------------------------------------------------------------ low-data regime
    low = {}
    for n in ("800", "2000", "4000"):
        low[n] = {}
        for arm in ("MSE", "PD"):
            row = {}
            for rep in REPS:
                c, cov = [], []
                for j in range(20):
                    d = load_json(os.path.join(S2DIR, "lowdata", f"n{n}_d{j:02d}_{rep}.json"))
                    c.append(d["arms"][arm]["n_cert"]); cov.append(d["arms"][arm]["graph_coverage"])
                rec = SUM["lowdata"][n][arm][rep]
                chk(f"low-data n={n} {arm} {rep}: mean", np.mean(c), rec["cert"]["mean"], 1e-9)
                row[rep] = dict(cert=summ(c), coverage_mean=float(np.mean(cov)))
            for k in ("Q-C11", "Q-MF"):
                row[k] = SUM["lowdata"][n][arm][k]
            low[n][arm] = row
    out["lowdata"] = low

    # ------------------------------------------------------------------ strata, instability, status, engineering check
    out["strata"] = SUM["strata"]
    inst = SUM["instability"]["Q"]
    out["instability_Q"] = dict(
        D1_sd_fix_over_sd_mse=inst["D1_sd_fix_over_sd_mse"],
        D2_lambda_profile_range=inst["D2_lambda_profile_range"],
        D3_calibration=inst["D3_calibration"],
        H6_sd_pd_over_sd_mse=inst["H6_sd_pd_over_sd_mse"])
    out["status"] = SUM["status"]
    out["FS1_engineering_check"] = dict(
        shots_100000_rep0=dict(n_cert=ENG["shots_100000_rep0"]["n_cert"], n_wrong=ENG["shots_100000_rep0"]["n_wrong"]),
        noise_to_signal_1000_shots=ENG["noise_to_signal_1000_shots"],
        standardised_sq_shift_ratio=ENG["standardised_sq_shift_1000_shots"]["ratio"],
        note="engineering diagnostic, not a protocol experiment (analysis/STAGE2/results/s2_fs1_engineering_check.json)")

    # ------------------------------------------------------------------ narrative-report expectations (STAGE2_RESULTS.md)
    # each expectation is copied from the line of the narrative report quoted in the check name
    chk("STAGE2_RESULTS §7 FS2 'Q, MSE arm ... 11.6 ± 5.0'", round(fs2["MSE_Q"]["shot_cert"]["mean"], 1), 11.6)
    chk("STAGE2_RESULTS §7 FS2 'Q, MSE arm ... ± 5.0'", round(fs2["MSE_Q"]["shot_cert"]["sd"], 1), 5.0)
    chk("STAGE2_RESULTS §7 FS2 'Q, PD arm ... 19.6 ± 9.7'", round(fs2["PD_Q"]["shot_cert"]["mean"], 1), 19.6)
    chk("STAGE2_RESULTS §7 FS2 'Q, PD arm ... ± 9.7'", round(fs2["PD_Q"]["shot_cert"]["sd"], 1), 9.7)
    chk("STAGE2_RESULTS §7 FS2 'C11⊕Q, MSE arm ... 11.7'", round(fs2["MSE_C11+Q"]["shot_cert"]["mean"], 1), 11.7)
    chk("STAGE2_RESULTS §7 FS2 'C11⊕Q, PD arm ... 16.8'", round(fs2["PD_C11+Q"]["shot_cert"]["mean"], 1), 16.8)
    chk("STAGE2_RESULTS §8 low-data 'n=4000 MSE Q 232.2'", round(low["4000"]["MSE"]["Q"]["cert"]["mean"], 1), 232.2)
    chk("STAGE2_RESULTS §8 low-data 'n=4000 MSE Q − MF −59.8'", round(low["4000"]["MSE"]["Q-MF"]["mean"], 1), -59.8)
    chk("STAGE2_RESULTS §8 low-data 'n=800 PD Q − MF +4.5'", round(low["800"]["PD"]["Q-MF"]["mean"], 1), 4.5)
    chk("STAGE2_RESULTS §9 strata 'Q − MF negative in all five strata'",
        int(all(out["strata"][s]["Q-MF"]["mean"] < 0 for s in out["strata"])), 1)
    chk("STAGE2_RESULTS §9 strata 'no stratum supported'",
        int(not any(out["strata"][s][c]["supported"] for s in out["strata"] for c in ("Q-MF", "Q-C11", "C11+Q-C11"))), 1)
    chk("STAGE2_RESULTS E4 'λ-profile range 359 certificates for Q'", round(inst["D2_lambda_profile_range"]["mean"]), 359)
    chk("STAGE2_RESULTS E4 'calibration-bootstrap SD (53) ≥ across-draw SD (40)'", round(inst["D3_calibration"]["within_sd"]), 53)
    chk("STAGE2_RESULTS E4 'fixing hp barely reduces SD (0.91)'", round(inst["D1_sd_fix_over_sd_mse"]["ratio"], 2), 0.91)
    chk("STAGE2_RESULTS §7 engineering '100,000 shots gives 131 / 1 wrong'", ENG["shots_100000_rep0"]["n_cert"], 131)
    chk("recorded Stage-2 status E", int(SUM["status"]["status"] == "E"), 1)

    out["checks"] = checks
    out["all_checks_pass"] = all(c["match"] for c in checks)
    out["n_checks"] = len(checks)
    os.makedirs(os.path.join(RESULTS, "stage2"), exist_ok=True)
    with open(os.path.join(RESULTS, "stage2", "stage2_supplementary.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    bad = [c["check"] for c in checks if not c["match"]]
    print(f"FS2 Q MSE {fs2['MSE_Q']['shot_cert']['mean']:.1f} ± {fs2['MSE_Q']['shot_cert']['sd']:.1f}; "
          f"PD {fs2['PD_Q']['shot_cert']['mean']:.1f} ± {fs2['PD_Q']['shot_cert']['sd']:.1f}")
    print(f"checks: {len(checks) - len(bad)} / {len(checks)}", "ALL PASS" if not bad else bad)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
