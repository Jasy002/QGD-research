"""Build the per-molecule MultiXC-QM9 / G4(MP2) bias table (protocol sections 2-5).
Inputs (downloaded, not committed):
  MXC = MultiXC-QM9 molecules_qm9.csv (atomization energies, eV, negative sign), DOI 10.11583/DTU.c.6185986
  G4  = QM9-G4(MP2) data_publication/{result.csv, atomization.csv} (Hartree), DOI 10.6084/m9.figshare.7951892
Outputs: data/qm9_molecules.csv (descriptors, family, split, reference, primary-level biases)
         data/qm9_bias_all_levels.npy + data/qm9_levels.txt (all levels, for the descriptive sweep; not committed)
"""
import sys, re, zlib, numpy as np, pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import Descriptors, rdMolDescriptors, Lipinski
from rdkit.Chem.Scaffolds import MurckoScaffold
RDLogger.DisableLog("rdApp.*")
MXC, G4DIR = sys.argv[1], sys.argv[2]
EV, EH = 23.0605, 627.5095
SEED = 20260927
d = pd.read_csv(MXC)
g = pd.read_csv(G4DIR + "/result.csv")
a = pd.read_csv(G4DIR + "/atomization.csv")
g = g[["index", "Zero-point correction"]].merge(a[["index", "G4MP2", "MP2/6-31g(d)", "CCSD(T)/6-31g(d)", "B3LYP/6-31g(2df,p)"]], on="index")
d = d.merge(g, on="index", how="inner")
ref_scaled = (d["G4MP2"] + 0.9854 * d["Zero-point correction"]) * EH
ref_unscaled = (d["G4MP2"] + d["Zero-point correction"]) * EH
levels = [c for c in d.columns if c.endswith(("_SZ", "_DZP", "_TZP"))] + ["GFNXTB"]
allb = np.empty((len(d), len(levels) + 3), dtype=np.float32)
for j, c in enumerate(levels):
    allb[:, j] = -d[c].values * EV - ref_scaled.values
extra = {"MP2/6-31G(d)": "MP2/6-31g(d)", "CCSD(T)/6-31G(d)": "CCSD(T)/6-31g(d)", "B3LYP/6-31G(2df,p)[G16]": "B3LYP/6-31g(2df,p)"}
for j, (k, c) in enumerate(extra.items()):
    allb[:, len(levels) + j] = d[c].values * EH - ref_scaled.values
names = levels + list(extra)
np.save("data/qm9_bias_all_levels.npy", allb)
open("data/qm9_levels.txt", "w").write("\n".join(names))

rows = []
for smi in d["smiles"]:
    m = Chem.MolFromSmiles(smi)
    if m is None:
        rows.append(None); continue
    mh = Chem.AddHs(m)
    el = {e: 0 for e in "CHNOF"}
    for at in mh.GetAtoms():
        el[at.GetSymbol()] = el.get(at.GetSymbol(), 0) + 1
    bt = {"SINGLE": 0, "DOUBLE": 0, "TRIPLE": 0, "AROMATIC": 0}
    for b in m.GetBonds():
        bt[str(b.GetBondType())] = bt.get(str(b.GetBondType()), 0) + 1
    ri = m.GetRingInfo().NumRings()
    arom = rdMolDescriptors.CalcNumAromaticRings(m)
    try:
        scaf = MurckoScaffold.MurckoScaffoldSmiles(mol=MurckoScaffold.MakeScaffoldGeneric(MurckoScaffold.GetScaffoldForMol(m)))
    except Exception:
        scaf = ""
    ecls = "F" if el["F"] > 0 else "CH" + ("N" if el["N"] else "") + ("O" if el["O"] else "")
    rcls = "acyclic" if ri == 0 else ("aromatic" if arom > 0 else "ring")
    rows.append(dict(can=Chem.MolToSmiles(m), nC=el["C"], nH=el["H"], nN=el["N"], nO=el["O"], nF=el["F"],
                     rings=ri, arom=arom, rotb=rdMolDescriptors.CalcNumRotatableBonds(m),
                     hbd=Lipinski.NumHDonors(m), hba=Lipinski.NumHAcceptors(m),
                     fsp3=rdMolDescriptors.CalcFractionCSP3(m), b1=bt["SINGLE"], b2=bt["DOUBLE"], b3=bt["TRIPLE"], ba=bt["AROMATIC"],
                     heavy=m.GetNumHeavyAtoms(), scaffold=scaf, family=ecls + "|" + rcls))
ok = np.array([r is not None for r in rows])
X = pd.DataFrame([r for r in rows if r is not None])
out = pd.concat([d.loc[ok, ["index", "smiles", "chemformula"]].reset_index(drop=True), X], axis=1)
out["ref_AE"] = ref_scaled.values[ok]
out["ref_AE_unscaledZPE"] = ref_unscaled.values[ok]
prim = {"GFNXTB": "GFN2-xTB", "PBE_SZ": "PBE/SZ", "PBE_DZP": "PBE/DZP", "B3LYP(VWN5)_TZP": "B3LYP/TZP"}
for c, nm in prim.items():
    out["b_" + nm] = allb[ok, names.index(c)]
    out["bU_" + nm] = (-d.loc[ok, c].values * EV - ref_unscaled.values[ok])
for k in extra:
    out["b_" + k] = allb[ok, names.index(k)]
key = np.where(out["rings"] > 0, "S:" + out["scaffold"], "F:" + out["chemformula"])
out["group_key"] = key
out["split"] = ["cal" if (zlib.crc32((str(SEED) + k).encode()) % 2 == 0) else "test" for k in key]
np.save("data/qm9_ok_mask.npy", ok)
out.to_csv("data/qm9_molecules.csv", index=False)
print(len(d), ok.sum(), out.split.value_counts().to_dict(), out.family.nunique())
