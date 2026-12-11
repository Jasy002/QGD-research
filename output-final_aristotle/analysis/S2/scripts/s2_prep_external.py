"""Stage 2: build the external molecule tables (S2_PROTOCOL.md §0, §1, §2).

usage (from analysis/S2): python3 scripts/s2_prep_external.py
Downloads (not committed; sha256 checked):
  X1 = PDS(10-14), Dandu et al. JPCA 2020 SI jp0c01777_si_002.xls   (figshare file 23623235)
  X2 = C8H8 isomers, Karton & Martin Mol Phys 2012 (figshare 10.6084/m9.figshare.22976018: *.xyz + Readme.txt)
Outputs: data/x1_molecules.csv, data/x2_molecules.csv (structure, descriptors, GFN2-xTB energy, timing, reference)
The GFN2-xTB energies and descriptors are computed from geometry only; reference columns are carried along for
evaluation and never used by the certification code.
"""
import os, sys, io, re, json, time, collections, urllib.request
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s2_common import parse_xyz_block, xtb_energy, mol_from_xyz, descriptors, sha256_file, EH  # noqa

RAW = "data/raw"
os.makedirs(RAW, exist_ok=True)
X1_URL, X1_SHA = "https://ndownloader.figshare.com/files/23623235", "4990d0c2d2468fb22bf29f9bb87563ee744961741660d72c1415a9a3155abd00"
X2_ART = "https://api.figshare.com/v2/articles/22976018"


def fetch(url, path):
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    return path


def compute(at, xyz, name=None):
    t = time.perf_counter(); e = xtb_energy(at, xyz); tx = time.perf_counter() - t
    t = time.perf_counter(); m = mol_from_xyz(at, xyz, name); de = descriptors(m); td = time.perf_counter() - t
    from rdkit import Chem
    de["smiles"] = Chem.MolToSmiles(m)
    return e, tx, td, de


# ---------------- X1 ----------------
p = fetch(X1_URL, f"{RAW}/jp0c01777_si_002.xls")
assert sha256_file(p) == X1_SHA, "X1 file hash mismatch"
x = pd.read_excel(p)
x.columns = ["nheavy_pub", "name", "xyz", "E_G4MP2_0K", "ZPE_B3LYP", "E_B3LYP_631Gd", "E_wB97XD"]
rows = []
for i, r in x.iterrows():
    at, xyz = parse_xyz_block(r.xyz)
    e, tx, td, de = compute(at, xyz, r["name"])
    rows.append(dict(xid=f"X1-{i:03d}", name=r["name"], nheavy_pub=int(r.nheavy_pub), E_xtb_Eh=e, t_xtb_s=tx, t_desc_s=td, **de,
                     E_G4MP2_elec_Eh=r.E_G4MP2_0K - 0.9854 * r.ZPE_B3LYP, E_G4MP2_0K_Eh=r.E_G4MP2_0K, ZPE_B3LYP_Eh=r.ZPE_B3LYP))
X1 = pd.DataFrame(rows)
assert (X1.heavy == X1.nheavy_pub).all(), "heavy-atom count mismatch"
X1.to_csv("data/x1_molecules.csv", index=False, float_format="%.10f")
print("X1", len(X1), X1.chemformula.nunique(), flush=True)

# ---------------- X2 ----------------
art = json.loads(urllib.request.urlopen(X2_ART).read())
files = {f["name"]: f["download_url"] for f in art["files"]}
readme = open(fetch(files["Readme.txt"], f"{RAW}/c8h8_Readme.txt")).read()
ref = {int(a): float(b) for a, b in re.findall(r"^\s*(\d+)\s+([\d.]+)\s*$", readme, flags=re.M)}
rows = []
for k in sorted(ref):
    pth = fetch(files[f"{k}.xyz"], f"{RAW}/c8h8_{k}.xyz")
    at, xyz = parse_xyz_block(open(pth).read())
    e, tx, td, de = compute(at, xyz)
    rows.append(dict(xid=f"X2-{k:02d}", c8h8_id=k, E_xtb_Eh=e, t_xtb_s=tx, t_desc_s=td, **de, dE_W1F12_kcal=ref[k]))
X2 = pd.DataFrame(rows)
X2.to_csv("data/x2_molecules.csv", index=False, float_format="%.10f")
hashes = {f: sha256_file(os.path.join(RAW, f)) for f in sorted(os.listdir(RAW))}
json.dump(hashes, open("data/raw_sha256.json", "w"), indent=1, sort_keys=True)
print("X2", len(X2), X2.chemformula.unique(), flush=True)

# ---------------- X1 experimental enthalpies (SI Table S2; descriptive reference-uncertainty audit R2) ----------------
from pypdf import PdfReader  # noqa: E402
pdf = fetch("https://ndownloader.figshare.com/files/23623232", f"{RAW}/jp0c01777_si_001.pdf")
txt = "\n".join(pg.extract_text() or "" for pg in PdfReader(pdf).pages)
seg = re.sub(r"\s+", " ", txt[txt.find("Table S2"):txt.find("Table S3")])
starts = [m.start() for m in re.finditer(r"(?<= )(\d{1,3}) (1[0-4]) (C\d+H\d+(?:[NOF]\d*)*) ", seg)]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
exp = {}
for a, b in zip(starts, starts[1:] + [len(seg)]):
    m = re.match(r"(\d{1,3}) (1[0-4]) (C\d+H\d+(?:[NOF]\d*)*) (.+?) (-?\d+\.?\d*) (-?\d+\.?\d*) (-?\d+\.?\d*) (-?\d+\.?\d*)\s*(?:S\d+.*)?$",
                 seg[a:b].strip())
    if m:
        g = m.groups()
        exp[norm(g[3])] = dict(si_row=int(g[0]), si_formula=g[2], dHf_exp=float(g[4]), dHf_G4MP2=float(g[5]), exp_minus_G4MP2=float(g[6]))
E = pd.DataFrame([dict(xid=r.xid, name=r["name"], chemformula=r.chemformula, **exp[norm(r["name"])]) for _, r in X1.iterrows()
                  if norm(r["name"]) in exp])
assert (E.si_formula.str.replace(r"([A-Z])1(?=[A-Z]|$)", r"\1", regex=True) == E.chemformula).mean() > 0.9
E.to_csv("data/x1_experiment.csv", index=False)
hashes = {f: sha256_file(os.path.join(RAW, f)) for f in sorted(os.listdir(RAW))}
json.dump(hashes, open("data/raw_sha256.json", "w"), indent=1, sort_keys=True)
print("X1 experiment rows matched", len(E))
