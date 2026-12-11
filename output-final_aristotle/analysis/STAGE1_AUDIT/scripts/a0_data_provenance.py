"""STAGE-1 audit A0: rebuild the Delta-learning target and the reference from the PUBLIC raw sources and compare with the
committed analysis/E0/data/qm9_molecules.csv (independent code; does not run E0/prep_qm9.py).
Raw sources (downloaded by the auditor, not committed because of size):
  MultiXC-QM9 molecules_qm9.csv  (figshare article 20936530, file 37216291; figshare md5 6696711db58a450f17bb4d3071be54e0)
  QM9-G4(MP2) data_publication_main.v2.tar.gz (figshare article 7951892, file 15134663)
usage: python3 a0_data_provenance.py RAWDIR"""
import sys, os, json, hashlib, glob
import numpy as np, pandas as pd
RAW = sys.argv[1]
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
EV, EH = 23.0605, 627.5095
md5 = hashlib.md5(open(os.path.join(RAW, "molecules_qm9.csv"), "rb").read()).hexdigest()
mx = pd.read_csv(os.path.join(RAW, "molecules_qm9.csv"), usecols=lambda c: c in ("index", "smiles", "chemformula", "GFNXTB", "PBE_SZ", "PBE_DZP", "B3LYP(VWN5)_TZP"))
res = [p for p in glob.glob(os.path.join(RAW, "**", "result.csv"), recursive=True) if "atom_ref" not in p][0]
ato = glob.glob(os.path.join(RAW, "**", "atomization.csv"), recursive=True)[0]
g = pd.read_csv(res, usecols=["index", "Zero-point correction"]).merge(pd.read_csv(ato, usecols=["index", "G4MP2"]), on="index")
m = mx.merge(g, on="index", how="inner")
ref = (m["G4MP2"] + 0.9854 * m["Zero-point correction"]) * EH
b = -m["GFNXTB"] * EV - ref
d = pd.read_csv(os.path.join(ROOT, "analysis", "E0", "data", "qm9_molecules.csv"), usecols=["index", "chemformula", "ref_AE", "b_GFN2-xTB", "b_PBE/SZ", "b_B3LYP/TZP"])
j = d.merge(pd.DataFrame(dict(index=m["index"], ref2=ref, b2=b, f2=m["chemformula"],
                              bsz2=-m["PBE_SZ"] * EV - ref, btz2=-m["B3LYP(VWN5)_TZP"] * EV - ref)), on="index", how="left")
OUT = dict(multixc_csv_md5=md5, multixc_md5_matches_figshare=md5 == "6696711db58a450f17bb4d3071be54e0",
           n_multixc_rows=int(len(mx)), n_g4mp2_rows=int(len(g)), n_inner_join=int(len(m)), n_committed=int(len(d)),
           committed_all_found_in_rebuild=bool(j.ref2.notna().all()),
           max_abs_diff_ref_AE_kcal=float(np.max(np.abs(j.ref_AE - j.ref2))),
           max_abs_diff_b_GFN2xTB_kcal=float(np.max(np.abs(j["b_GFN2-xTB"] - j.b2))),
           max_abs_diff_b_PBE_SZ_kcal=float(np.max(np.abs(j["b_PBE/SZ"] - j.bsz2))),
           max_abs_diff_b_B3LYP_TZP_kcal=float(np.max(np.abs(j["b_B3LYP/TZP"] - j.btz2))),
           formula_agreement=float(np.mean(j.chemformula == j.f2)),
           GFN2_raw_error_stats_kcal=dict(mean=float(b.mean()), sd=float(b.std()), note="b = AE(GFN2-xTB, MultiXC, eV x 23.0605) - [AE(G4MP2, 0 K) + 0.9854 ZPE] x 627.5095"),
           rows_dropped_by_join=int(len(mx) - len(m)))
json.dump(OUT, open(os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results", "a0_data_provenance.json"), "w"), indent=1)
print(json.dumps(OUT, indent=1))
