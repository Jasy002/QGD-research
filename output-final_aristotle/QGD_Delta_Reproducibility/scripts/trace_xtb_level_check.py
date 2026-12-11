"""Provenance trace of the GFN2-xTB level-identity check quoted in the manuscript (closeout correction item 6).

The quantity is NOT a Stage-1 pair-gap result.  It comes from the classical S2 stage (analysis/S2/S2_PROTOCOL.md §2,
analysis/S2/S2_REPORT.md): GFN2-xTB single points recomputed with tblite on the original QM9 geometries
(analysis/S2/data/qm9_xtb_tblite.csv, produced by analysis/S2/scripts/s2_xtb_qm9.py) are compared with the MultiXC-QM9
GFN2-xTB values used throughout the study.  Because the two programs use different atomic reference energies, the
comparison is made on per-molecule energies CENTRED WITHIN EACH MOLECULAR FORMULA (isomer-relative energies), over the
TRAIN-portion molecules belonging to formulas with at least two TRAIN molecules.

Recorded statement: "median |difference of demeaned values| 0.0016 kcal/mol, RMS 0.021 kcal/mol over 34,593 TRAIN-formula
molecules".  No script in the repository recorded the computation; this script re-derives it read-only.

usage (from QGD_Delta_Reproducibility/):  python scripts/trace_xtb_level_check.py
output: results/provenance/xtb_level_check.json
"""
import hashlib

import _bootstrap  # noqa: F401
import numpy as np
import pandas as pd

from utilities import check, dump_json, repo_path, sha256_file

HARTREE_KCAL = 627.5094740631
SEED = 20260928
d = pd.read_csv(repo_path("qm9_table"))
t = pd.read_csv(repo_path("xtb_tblite"))
hb = lambda s: hashlib.sha256(s.encode()).digest()
por = {f: ("TRAIN" if hb(f"{SEED}|S1|{f}")[0] % 8 < 2 else "CAL" if hb(f"{SEED}|S1|{f}")[0] % 8 < 5 else "TEST") for f in set(d.chemformula)}
d["portion"] = d.chemformula.map(por)
m = d.merge(t, on="index", how="inner")
x = m[m.portion == "TRAIN"].copy()
x = x[x.groupby("chemformula")["index"].transform("size") >= 2]
x["AE_multixc"] = x["ref_AE"] + x["b_GFN2-xTB"]           # MultiXC GFN2-xTB atomisation energy (kcal/mol)
x["mE_tblite"] = -x["E_xtb_Eh"] * HARTREE_KCAL              # −E_total; equals AE up to a formula-constant
g = x.groupby("chemformula")
diff = (x.AE_multixc - g.AE_multixc.transform("mean")) - (x.mE_tblite - g.mE_tblite.transform("mean"))
out = dict(source_statement="analysis/S2/S2_PROTOCOL.md (section 2, level transfer checks)",
           inputs={k: dict(path=repo_path(k).split("request-project/")[-1], sha256=sha256_file(repo_path(k))) for k in ("qm9_table", "xtb_tblite")},
           n_molecules=int(len(x)), n_formulas=int(x.chemformula.nunique()),
           median_abs_diff_kcal=float(np.median(np.abs(diff))), rms_diff_kcal=float(np.sqrt(np.mean(diff ** 2))),
           max_abs_diff_kcal=float(np.max(np.abs(diff))),
           definition="per-molecule GFN2-xTB energies centred within formula; tblite (QM9 geometries) vs MultiXC-QM9; TRAIN formulas with >= 2 molecules",
           NOT="a Stage-1 pair-gap statistic")
C = [check("n molecules 34,593", out["n_molecules"], 34593),
     check("median |diff| rounds to 0.0016 kcal/mol", round(out["median_abs_diff_kcal"], 4), 0.0016),
     check("RMS rounds to 0.021 kcal/mol", round(out["rms_diff_kcal"], 3), 0.021)]
out["checks"] = C
out["all_checks_pass"] = all(c["match"] for c in C)
dump_json(out, "provenance", "xtb_level_check.json")
print({k: out[k] for k in ("n_molecules", "n_formulas", "median_abs_diff_kcal", "rms_diff_kcal", "max_abs_diff_kcal")}, out["all_checks_pass"])
