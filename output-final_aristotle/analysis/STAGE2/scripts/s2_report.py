"""Renders results/s2_summary.json into markdown tables (results/s2_tables.md) used by STAGE2_RESULTS.md.
usage (repo root): python analysis/STAGE2/scripts/s2_report.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_common as S

s = json.load(open(os.path.join(S.RES, "s2_summary.json")))
tim = json.load(open(os.path.join(S.RES, "s2_feature_timing.json")))
REPS = ["C11", "ND24", "U0", "MF", "Q", "C11+Q", "C11+MF", "C11+U0"]
L = []
f = lambda x, k=1: "–" if x is None else (f"{x:.{k}f}" if isinstance(x, float) else str(x))
L.append(f"Draws complete: {len(s['draws_complete'])} ({s['draws_complete'][0]}–{s['draws_complete'][-1]})\n")
for arm in ("MSE", "PD"):
    L.append(f"\n### Certification over training draws — {arm}-CV arm (n_train = 8,000)\n")
    L.append("| Representation | mean | median | SD | IQR | min | max | cert. rate | wrong (total) | pooled wrong rate | graph cov. mean [min] | edge cov. | median bound (kcal/mol) | bound/2B | median \\|d̂\\|/bound | test MAE | molecules avoided | m-edge | λ-edge | gate |")
    L.append("|---|" + "---|" * 19)
    for rep in REPS:
        r = s["representations"][rep][arm]; c = r["cert"]
        L.append(f"| {rep} | {f(c['mean'])} | {f(c['median'])} | {f(c['sd'])} | {f(c['iqr'][0],0)}–{f(c['iqr'][1],0)} | {f(c['min'],0)} | {f(c['max'],0)} | "
                 f"{f(r['cert_rate']['mean'],3)} | {int(r['wrong']['mean']*r['wrong']['n'])} | {f(r['pooled_wrong_rate'],4)} | "
                 f"{f(r['graph_coverage']['mean'],3)} [{f(r['graph_coverage']['min'],3)}] | {f(r['edge_coverage']['mean'],3)} | {f(r['median_bound']['mean'],2)} | "
                 f"{f(r['median_bound_over_2B']['mean'],3)} | {f(r['median_d_over_bound']['mean'],3)} | {f(r['mae_pair_residual']['mean'],3)} | "
                 f"{f(r['molecules_avoided']['mean'])} | {f(r['m_edge_rate'],2)} | {f(r['lam_edge_rate'],2)} | {'pass' if r['validity_gate'] else 'FAIL'} |")
    L.append(f"\n#### Contrasts — {arm} arm (paired over draws; Wilcoxon two-sided; Holm over P1–P8; δ = 15)\n")
    L.append("| ID | contrast | mean diff | SD | 95 % CI (draw bootstrap) | 95 % CI (draws × graphs) | +/− draws | p | p (Holm) | decision |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for k, v in s["contrasts"][arm].items():
        L.append(f"| {k} | {v['a']} − {v['b']} | {f(v['mean'])} | {f(v['sd'])} | [{f(v['ci95_draw_boot'][0])}, {f(v['ci95_draw_boot'][1])}] | "
                 f"[{f(v['ci95_two_level'][0])}, {f(v['ci95_two_level'][1])}] | {v['n_positive']}/{v['n_negative']} | {v['p_wilcoxon']:.2g} | {v['p_holm']:.2g} | **{v['decision']}** |")
L.append("\n### Per-draw certificates (MSE arm)\n")
L.append("| draw | " + " | ".join(REPS) + " |")
L.append("|---|" + "---|" * len(REPS))
for i, j in enumerate(s["draws_complete"]):
    L.append(f"| {j} | " + " | ".join(str(s["representations"][r]["MSE"]["per_draw"][i]) for r in REPS) + " |")
L.append("\n### Per-draw certificates (PD arm)\n")
L.append("| draw | " + " | ".join(REPS) + " |")
L.append("|---|" + "---|" * len(REPS))
for i, j in enumerate(s["draws_complete"]):
    L.append(f"| {j} | " + " | ".join(str(s["representations"][r]["PD"]["per_draw"][i]) for r in REPS) + " |")
L.append("\n### Selected hyper-parameters (MSE arm; (m, λ) per draw)\n")
for rep in REPS:
    L.append(f"* {rep}: " + ", ".join(f"({h[0]:g}, {h[1]:g})" for h in s["representations"][rep]["MSE"]["hp"]))
L.append("\n### Instability diagnostics\n")
L.append("| Representation | SD MSE | FIX hp | FIX mean | FIX SD | SD ratio FIX/MSE [95 % CI] | SD ratio PD/MSE [95 % CI] | mean PD−MSE [95 % CI] | ρ(cert, log λ) | λ-profile range mean [max] | calib. within-draw SD | across-draw SD | ρ(cert, MAE) | ρ(cert, q̂) | ρ(cert, CV-MSE) |")
L.append("|---|" + "---|" * 15)
for rep in REPS:
    D = s["instability"][rep]; r = s["representations"][rep]
    fx = r.get("FIX"); d1 = D.get("D1_sd_fix_over_sd_mse"); h6 = D["H6_sd_pd_over_sd_mse"]; d2 = D.get("D2_lambda_profile_range", {})
    L.append(f"| {rep} | {f(r['MSE']['cert']['sd'])} | {tuple(fx['hp']) if fx else '–'} | {f(fx['cert']['mean']) if fx else '–'} | {f(fx['cert']['sd']) if fx else '–'} | "
             f"{f(d1['ratio'],2) + ' [' + f(d1['ci95'][0],2) + ', ' + f(d1['ci95'][1],2) + ']' if d1 else '–'} | "
             f"{f(h6['ratio'],2)} [{f(h6['ci95'][0],2)}, {f(h6['ci95'][1],2)}] | {f(h6['mean_change_pd_minus_mse'])} [{f(h6['ci95_mean_change'][0])}, {f(h6['ci95_mean_change'][1])}] | "
             f"{f(D['D1_spearman_cert_loglambda'],2)} | {f(d2.get('mean'))} [{f(d2.get('max'),0)}] | {f(D['D3_calibration']['within_sd'])} | {f(D['D3_calibration']['across_sd'])} | "
             f"{f(D['D4']['mae_pair_residual'],2)} | {f(D['D4']['q'],2)} | {f(D['D4']['cv_mse'],2)} |")
L.append("\nD5 (Spearman ρ of certificates with draw composition):\n")
L.append("| Representation | " + " | ".join(s["draw_composition"][0].keys()) + " |")
L.append("|---|" + "---|" * len(s["draw_composition"][0]))
for rep in REPS:
    L.append(f"| {rep} | " + " | ".join(f(v, 2) for v in s["instability"][rep]["D5"].values()) + " |")
L.append("\nλ-profile (diagnostic only; certificates at the selected m for every λ, mean over draws):\n")
for rep in REPS:
    t = s["instability"][rep].get("D2_lambda_profile_table", {})
    L.append(f"* {rep}: " + ", ".join(f"λ={k}: {f(v.get('mean'))} (n={v['n_feasible']})" for k, v in t.items()))
L.append("\n### Molecular-class strata (MSE arm)\n")
L.append("| stratum | pairs | mean cert Q / MF / C11 / C11+Q | Q−MF [CI] p_Holm | Q−C11 [CI] p_Holm | C11+Q−C11 [CI] p_Holm | supported? |")
L.append("|---|---|---|---|---|---|---|")
for st, v in s["strata"].items():
    if "mean_cert" not in v:
        L.append(f"| {st} | {v['n_pairs']} | – | – | – | – | – |"); continue
    mc = v["mean_cert"]
    cell = lambda k: f"{f(v[k]['mean'])} [{f(v[k]['ci95'][0])}, {f(v[k]['ci95'][1])}] {v[k]['p_holm']:.2g}"
    sup = [k for k in ("Q-MF", "Q-C11", "C11+Q-C11") if v[k]["supported"]]
    L.append(f"| {st} | {v['n_pairs']} | {f(mc['Q'])} / {f(mc['MF'])} / {f(mc['C11'])} / {f(mc['C11+Q'])} | {cell('Q-MF')} | {cell('Q-C11')} | {cell('C11+Q-C11')} | {', '.join(sup) or 'none'} |")
L.append("\n### Finite shots\n")
if "FS1" in s:
    F1 = s["FS1"]
    L.append(f"FS1 (recorded model, noiseless {F1['noiseless']}):\n")
    L.append("| shots/time point | realisations | mean | SD | median | min | max | wrong (total) | coverage mean | frac < B0 287 | frac < C11 353 | per realisation |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for sh in ("1000", "10000"):
        if sh in F1:
            v = F1[sh]; c = v["cert"]
            L.append(f"| {sh} | {c['n']} | {f(c['mean'])} | {f(c['sd'])} | {f(c['median'])} | {f(c['min'],0)} | {f(c['max'],0)} | {v['wrong_total']} | {f(v['coverage']['mean'],3)} | {f(v['frac_below_B0_287'],2)} | {f(v['frac_below_C11_353'],2)} | {v['per_run']} |")
L.append("\nFS2 (draw-linked 1,000-shot deployment):\n")
L.append("| arm / model | noiseless → shot mean | shot SD | shot min–max | degradation mean [SD] | shot wrong mean | shot coverage mean |")
L.append("|---|---|---|---|---|---|---|")
for arm in ("MSE", "PD"):
    for rep in ("Q", "C11+Q"):
        v = s["FS2"][f"{arm}_{rep}"]
        L.append(f"| {arm} {rep} | {f(s['representations'][rep][arm]['cert']['mean'])} → {f(v['shot_cert']['mean'])} | {f(v['shot_cert']['sd'])} | {f(v['shot_cert']['min'],0)}–{f(v['shot_cert']['max'],0)} | "
                 f"{f(v['degradation']['mean'])} [{f(v['degradation']['sd'])}] | {f(v['shot_wrong']['mean'],2)} | {f(v['shot_coverage']['mean'],3)} |")
L.append("\n| FS2 contrast | mean | 95 % CI | p | p (Holm, 4 tests) | decision |")
L.append("|---|---|---|---|---|---|")
for k, v in s["FS2"].items():
    if "(shot)" in k:
        L.append(f"| {k} | {f(v['mean'])} | [{f(v['ci95'][0])}, {f(v['ci95'][1])}] | {v['p']:.2g} | {v['p_holm']:.2g} | {v['decision']} |")
for arm in ("MSE", "PD"):
    v = s["FS2"][f"{arm}_degradation_Q_minus_hybrid"]
    L.append(f"| {arm}: degradation(Q) − degradation(C11+Q) | {f(v['mean'])} | [{f(v['ci95'][0])}, {f(v['ci95'][1])}] | {v['p']:.2g} | – | – |")
L.append("\n### Low-data regime\n")
ld = s["lowdata"]
for arm in ("MSE", "PD"):
    L.append(f"\n{arm} arm — mean certificates (SD) by training size:\n")
    L.append("| n | draws | " + " | ".join(REPS) + " | Q−C11 [CI] p_Holm decision | Q−MF [CI] p_Holm decision |")
    L.append("|---|---|" + "---|" * (len(REPS) + 2))
    for n in ("800", "2000", "4000", "8000"):
        if n not in ld or arm not in ld[n]:
            continue
        v = ld[n][arm]
        cells = " | ".join(f"{f(v[r]['cert']['mean'])} ({f(v[r]['cert']['sd'])})" for r in REPS)
        cc = lambda k: (f"{f(v[k]['mean'])} [{f(v[k]['ci95'][0])}, {f(v[k]['ci95'][1])}] {v[k]['p_holm']:.2g} {v[k]['decision']}" if k in v else "(main run)")
        nd = len(ld[n].get("draws", s["draws_complete"]))
        L.append(f"| {n} | {nd} | {cells} | {cc('Q-C11')} | {cc('Q-MF')} |")
    L.append(f"\n{arm} arm — coverage / pooled wrong rate:\n")
    for n in ("800", "2000", "4000"):
        if n in ld and arm in ld[n]:
            v = ld[n][arm]
            L.append(f"* n={n}: " + ", ".join(f"{r} {f(v[r]['coverage']['mean'],3)}/{f(v[r]['pooled_wrong_rate'],4)}" for r in REPS))
L.append("\n### Cost\n")
L.append(f"Feature cost (single process, CPU-s per molecule, 200-molecule sample): {json.dumps(tim['cpu_seconds_per_molecule_single_process'])}; C11 is read from the table (≈0).")
L.append("Mean wall-clock seconds per complete fit (tuning 48 grid points × 5 folds + final fits + diagnostics), MSE arm: " +
         ", ".join(f"{r} {f(s['representations'][r]['MSE']['seconds_per_fit'],0)}" for r in REPS))
L.append(f"\n### Status (mechanical §13 mapping)\n\n{json.dumps(s['status'], indent=1)}")
open(os.path.join(S.RES, "s2_tables.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
