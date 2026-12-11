#!/usr/bin/env python
"""Final claim/number/wording consistency audit of the submission documents (Part X of the close-out brief).

Checks
  1. every key number in the manuscript is formatted from the generated result files (no hand-typed value can drift);
  2. every number in the abstract also occurs in the body (abstract = results);
  3. the tables embedded in the manuscript are byte-identical to tables/*.md, and every figure file exists;
  4. forbidden wording: 'quantum advantage', 'molecular-pair representation' never; 'pre-registered'/'preregistered'
     only in an explicit negation; the historical p = 0.0005 only next to an explanation;
  5. removed / untraceable values do not occur;
  6. finite-shot setups A and B are never reported in the same sentence without both setup labels;
  7. the docx contains the same text body as the markdown (spot check of headline sentences).
Writes results/provenance/consistency_audit.json; exit code 1 if any check fails.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
FINAL = os.path.join(os.path.dirname(PKG), "QGD_Delta_Final")
R = lambda *p: json.load(open(os.path.join(PKG, "results", *p)))  # noqa: E731

checks = []


def chk(name, ok, detail=""):
    checks.append(dict(check=name, ok=bool(ok), detail=detail))


def main():
    ms = open(os.path.join(FINAL, "01_FINAL_MANUSCRIPT.md")).read()
    body_txt = re.sub(r"\s+", " ", ms)
    ab = re.search(r"## 2\. Abstract\n\n(.*?)\n\n\*\*Keywords", ms, re.S).group(1)
    ab1 = re.sub(r"\s+", " ", ab)
    rest = body_txt.replace(ab1, " ")

    M = R("main_results", "main_results.json")
    T = R("statistics", "main_tests.json")["tests"]
    X = R("statistics", "exact_signflip.json")
    C = R("controls", "controls.json")
    S2 = R("stage2", "stage2_summary.json")
    A = R("finite_shot", "finite_shot_setupA.json")
    B = R("finite_shot", "finite_shot_setupB.json")
    g = lambda m, lv="GFN2-xTB": M["models"][m][lv]  # noqa: E731
    d = M["dataset"]
    q = S2["representations"]["Q"]
    mf = S2["representations"]["MF"]
    t0 = T["GFN2-xTB"]["B0"]
    tmf = T["GFN2-xTB"]["B5MF"]

    # 1. numbers formatted from results must appear in the manuscript text
    expect = {
        "TEST graphs": f"{d['TEST']['n_p1_graphs']} formula",
        "TEST pairs": f"{d['TEST']['n_p1_edges']:,} isomer pairs",
        "TEST molecules": f"{d['TEST']['n_p1_molecules']:,} distinct molecules",
        "CAL graphs/pairs": f"{d['CAL']['n_p1_graphs']} CAL graphs ({d['CAL']['n_p1_edges']:,} pairs)",
        "TRAIN molecules": f"{d['TRAIN']['n_molecules']:,}",
        "B0 count": f"B0 certified {g('B0')['n_cert']} pairs ({g('B0')['n_wrong']} incorrect)",
        "Q1 count": f"QGD-Δ {g('Q1')['n_cert']} (0 incorrect)" if g("Q1")["n_wrong"] == 0 else "Q1",
        "Q1-B0 diff/CI": f"+{t0['diff']:.0f} certificates (95% graph-cluster bootstrap CI [{t0['ci95'][0]:.0f}, {t0['ci95'][1]:.0f}]",
        "exact raw p": f"p = {X['tests']['B0']['p_exact']:.1e}".replace("e-06", " × 10⁻⁶"),
        "exact Holm p (2 s.f.)": f"p = {X['tests']['B0']['p_exact_holm']:.1e}".replace("e-06", " × 10⁻⁶"),
        "exact Holm p (3 s.f.)": f"{X['tests']['B0']['p_exact_holm']:.2e}".replace("e-06", " × 10⁻⁶"),
        "MF count": f"certified {g('B5MF')['n_cert']} pairs",
        "Q1-MF": f"−{abs(tmf['diff']):.0f}, 95% CI [{tmf['ci95'][0]:.0f}, {tmf['ci95'][1]:.0f}], exact Holm p = {X['tests']['B5MF']['p_exact_holm']:.3f}".replace("[-", "[−"),
        "corr molecule": f"{M['correlation_Q1_MF']['molecule_pearson']:.2f}",
        "corr pair": f"r = {M['correlation_Q1_MF']['pair_pearson']:.2f}",
        "WL": f"Weisfeiler–Lehman kernel {g('B5WL')['n_cert']}",
        "FP": f"fingerprint kernel {g('B4')['n_cert']}",
        "GB": f"gradient boosting {g('B3')['n_cert']}",
        "B4 coverage": f"{C['caveats']['B4_undercoverage']['graph_coverage']:.3f}",
        "B3 ratio": f"{C['caveats']['B3_data_budget']['ratio']:.1f} times",
        "S2 MSE": f"{q['MSE']['mean']:.1f} ± {q['MSE']['sd']:.1f}",
        "S2 MSE above": f"{q['MSE']['n_above_B0']} of 20",
        "S2 PD": f"{q['PD']['mean']:.1f} ± {q['PD']['sd']:.1f}",
        "S2 MF MSE→PD": f"{mf['MSE']['mean']:.1f} ± {mf['MSE']['sd']:.1f}",
        "setup A": f"{A['mean']:.1f} ± {A['sd']:.1f}",
        "setup A range": f"{A['min']}–{A['max']}",
        "setup B 1000": f"{B['by_shots']['1000']['mean']:.2f} ± {B['by_shots']['1000']['sd']:.1f}",
        "setup B wrong": f"{100 * B['by_shots']['1000']['wrong_rate']:.1f}%",
        "setup B 10000": f"{B['by_shots']['10000']['mean']:.1f} ± {B['by_shots']['10000']['sd']:.1f}",
        "B3LYP reversal": f"−{abs(T['B3LYP/TZP']['B0']['diff']):.0f} [{T['B3LYP/TZP']['B0']['ci95'][0]:.0f}, {T['B3LYP/TZP']['B0']['ci95'][1]:.0f}]".replace("[-", "[−").replace(", -", ", −"),
        "PBE/DZP": f"+{T['PBE/DZP']['B0']['diff']:.0f} [{T['PBE/DZP']['B0']['ci95'][0]:.0f}, {T['PBE/DZP']['B0']['ci95'][1]:.0f}]",
        "PBE/SZ": f"+{T['PBE/SZ']['B0']['diff']:.0f} [{T['PBE/SZ']['B0']['ci95'][0]:.0f}, {T['PBE/SZ']['B0']['ci95'][1]:.0f}]",
        "molecules needed": f"{g('B0')['reference_molecules_needed']:,} to {g('Q1')['reference_molecules_needed']:,}",
        "xTB level check": f"{R('provenance', 'xtb_level_check.json')['median_abs_diff_kcal']:.4f} kcal/mol",
    }
    for k, s in expect.items():
        chk(f"number in manuscript: {k}", s in body_txt, s)

    # 2. abstract numbers occur in the body
    nums = set(re.findall(r"\d[\d,]*\.?\d*", ab1))
    missing = sorted(n for n in nums if n.strip(".,") not in rest)
    chk("every abstract number also occurs in the body", not missing, f"missing: {missing}")

    # 3. tables and figures
    sys.path.insert(0, HERE)
    from build_final_documents import TABLES as OLD_TABLES  # the tables of this (earlier) package; 4b/5c/6c/6d belong to QGD_Delta_Manuscript
    for fn in OLD_TABLES:
        if fn.endswith(".md"):
            chk(f"table embedded verbatim: {fn}", open(os.path.join(PKG, "tables", fn)).read().strip() in ms)
    for fig in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", ms):
        chk(f"figure exists: {fig}", os.path.exists(os.path.normpath(os.path.join(FINAL, fig))))

    # 4. wording, in the manuscript and in the final abstract section of 03
    a03 = open(os.path.join(FINAL, "03_FINAL_ABSTRACT.md")).read().split("## 4. Final abstract", 1)[1]
    for name, txt in (("01 manuscript", ms), ("03 final abstract", a03)):
        low = re.sub(r"\s+", " ", txt.lower())
        chk(f"{name}: no 'quantum advantage'", "quantum advantage" not in low)
        chk(f"{name}: no 'molecular-pair representation'", "molecular-pair representation" not in low and "pair representations" not in low)
        bad = [m.start() for m in re.finditer(r"pre-?registered", low)
               if "not described as formally preregistered" not in low[max(0, m.start() - 40): m.end() + 5]]
        chk(f"{name}: 'preregistered' only negated", not bad, f"positions {bad}")
    prose = re.sub(r"\s+", " ", "\n".join(ln for ln in ms.splitlines() if not ln.lstrip().startswith("|")))
    sents = re.split(r"(?<=[.;])\s", prose)
    bad = [s for s in sents if "0.0005" in s and not re.search(r"historical|abstract|floor", s, re.I)]
    chk("p = 0.0005 only with explanation", not bad, " | ".join(bad)[:300])

    # 5. removed values
    for pat in [r"\b392\b", r"291, 277", r"0\.002 kcal", r"\b228\b", r"\b321\b", r"\b307\b certificates? at"]:
        chk(f"removed value absent: {pat}", not re.search(pat, body_txt))

    # 6. finite-shot setups never mixed
    bad = [s for s in sents if (str(A["mean"]) in s and "19.15" in s) and not (("setup a" in s.lower() and "setup b" in s.lower()) or "separately reported settings" in s)]
    chk("setups A and B not mixed in one sentence without labels", not bad, " | ".join(bad)[:300])

    # 7. docx text
    from docx import Document
    doc = Document(os.path.join(FINAL, "02_FINAL_MANUSCRIPT.docx"))
    dtext = re.sub(r"\s+", " ", " ".join(p.text for p in doc.paragraphs))
    for s in ["B0 certified 287 pairs (2 incorrect) and QGD-Δ 352 (0 incorrect)", "status E", "Setup B"]:
        chk(f"docx contains: {s}", s in dtext)
    chk("docx has 7+ tables and 5 figures", len(doc.tables) >= 7 and len(doc.inline_shapes) == 5,
        f"{len(doc.tables)} tables, {len(doc.inline_shapes)} figures")

    ok = all(c["ok"] for c in checks)
    out = os.path.join(PKG, "results", "provenance", "consistency_audit.json")
    json.dump(dict(all_pass=ok, n_checks=len(checks), checks=checks), open(out, "w"), indent=1, ensure_ascii=False)
    for c in checks:
        if not c["ok"]:
            print("FAIL", c["check"], c["detail"])
    print(f"consistency audit: {sum(c['ok'] for c in checks)}/{len(checks)} pass")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
