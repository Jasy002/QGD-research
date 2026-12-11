"""Q1-010: recompute the certification rule from stored per-edge inputs.

Rule, verbatim from output-final_aristotle/QGD_Delta_Reproducibility/src/certification.py:

    cert  = |dhat| > bound
    wrong = cert & ~((sign(dhat) == sign(dref)) & (dref != 0))
    cov   = s <= bound

Inputs: analysis/STAGE1_AUDIT/results/a2_cert_*.npz (per-edge dhat, dref, bound, s,
and the stored indicators cert/wrong/cov).

Outputs: Q1_UPGRADE/results/q1_010_cert_recompute.json and a markdown table on stdout.
"""
from __future__ import annotations

import glob
import json
import os

import numpy as np

ROOT = r"C:\AristotleProjects\drug000_full\output-final_aristotle"
RES = os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results")
OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"
MAIN_RESULTS = os.path.join(ROOT, "QGD_Delta_Reproducibility", "results", "main_results", "main_results.json")

MODEL_KEYS = {"B0": "B0", "Q1": "Q1", "B5MF": "B5MF", "B5WL": "B5WL", "B4": "B4", "B3": "B3"}


def load_main_results() -> dict:
    if not os.path.exists(MAIN_RESULTS):
        return {}
    with open(MAIN_RESULTS, encoding="utf-8") as fh:
        return json.load(fh)


def reported_counts(mr: dict) -> dict:
    """Extract n_cert / n_wrong per model from main_results.json (GFN2-xTB entries)."""
    out = {}
    models = mr.get("models", mr.get("results", {}))
    for key, entry in models.items():
        if not isinstance(entry, dict):
            continue
        sub = entry.get("GFN2-xTB", entry)
        if isinstance(sub, dict) and "n_cert" in sub:
            out[key] = {"n_cert": sub.get("n_cert"), "n_wrong": sub.get("n_wrong")}
    return out


def main() -> None:
    os.makedirs(OUTDIR, exist_ok=True)
    mr = load_main_results()
    rep = reported_counts(mr)
    rows = []
    for path in sorted(glob.glob(os.path.join(RES, "a2_cert_*.npz"))):
        name = os.path.basename(path)
        d = np.load(path, allow_pickle=True)
        dhat, dref, bound, s = d["dhat"], d["dref"], d["bound"], d["s"]
        cert_st = d["cert"].astype(bool)
        wrong_st = d["wrong"].astype(bool)
        cov_st = d["cov"].astype(bool)

        cert_re = np.abs(dhat) > bound
        wrong_re = cert_re & ~((np.sign(dhat) == np.sign(dref)) & (dref != 0))
        cov_re = s <= bound

        model = name.replace("a2_cert_", "").replace(".npz", "")
        row = {
            "file": name,
            "model": model,
            "n_edges": int(len(cert_st)),
            "n_graphs": int(d["inv"].max()) + 1,
            "cert_stored": int(cert_st.sum()),
            "cert_recomputed": int(cert_re.sum()),
            "cert_mismatches": int((cert_st != cert_re).sum()),
            "wrong_stored": int(wrong_st.sum()),
            "wrong_recomputed": int(wrong_re.sum()),
            "wrong_mismatches": int((wrong_st != wrong_re).sum()),
            "cov_stored_mean": float(cov_st.mean()),
            "cov_recomputed_mean": float(cov_re.mean()),
            "cov_mismatches": int((cov_st != cov_re).sum()),
            "reported": rep.get(model),
        }
        rows.append(row)

    with open(os.path.join(OUTDIR, "q1_010_cert_recompute.json"), "w", encoding="utf-8") as fh:
        json.dump({"main_results_file": MAIN_RESULTS, "rows": rows}, fh, indent=2)

    print("| model | edges | cert stored / recomputed | cert mism | wrong stored / recomputed | wrong mism | cov stored / recomputed | cov mism | reported n_cert / n_wrong |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        rp = r["reported"]
        rps = f"{rp['n_cert']} / {rp['n_wrong']}" if rp else "-"
        print(
            f"| {r['model']} | {r['n_edges']} | {r['cert_stored']} / {r['cert_recomputed']} | "
            f"{r['cert_mismatches']} | {r['wrong_stored']} / {r['wrong_recomputed']} | "
            f"{r['wrong_mismatches']} | {r['cov_stored_mean']:.6f} / {r['cov_recomputed_mean']:.6f} | "
            f"{r['cov_mismatches']} | {rps} |"
        )

    total_cert_mm = sum(r["cert_mismatches"] for r in rows)
    total_wrong_mm = sum(r["wrong_mismatches"] for r in rows)
    total_cov_mm = sum(r["cov_mismatches"] for r in rows)
    print()
    print(f"TOTAL: {len(rows)} files, cert mismatches {total_cert_mm}, wrong mismatches {total_wrong_mm}, cov mismatches {total_cov_mm}")


if __name__ == "__main__":
    main()
