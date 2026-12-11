"""FINAL stage: build the external molecule table X3 = PAF64 (FINAL_PROTOCOL.md §1) and run the software gate.

usage (from analysis/FINAL): python3 scripts/final_prep.py
Downloads (not committed; sha256 recorded in data/raw_sha256.json):
  PAF64 database, Karton et al., figshare 10.6084/m9.figshare.28147052 (GEOMS_SI.tar.gz)
Outputs:
  data/x3_molecules.csv   one row per PAF64 geometry: structure, descriptors, strata, GFN2-xTB energy, timings,
                          G4(MP2) reference (carried along for evaluation only), independence flags
  data/x3_prep_audit.json software gate, parsing and independence audit
The GFN2-xTB energies, descriptors and strata are computed from the geometry only. The reference column is never
read by the certification code (FINAL_PROTOCOL.md §10 checks this by a permutation test).
"""
import os, sys, re, json, time, tarfile, urllib.request
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
S2S = os.path.join(HERE, "..", "..", "S2", "scripts")
sys.path.insert(0, S2S)
from s2_common import parse_xyz_block, xtb_energy, mol_from_xyz, descriptors, sha256_file, EH  # noqa: E402  (frozen S2 code)
from rdkit import Chem, RDLogger  # noqa: E402
from rdkit.Chem import rdMolDescriptors  # noqa: E402

RDLogger.DisableLog("rdApp.*")
RAW = "data/raw"
os.makedirs(RAW, exist_ok=True)
ART = "https://api.figshare.com/v2/articles/28147052"
KJ = 4.184
AUDIT = {}

# ---------------- 0. software gate: recompute every X1 GFN2-xTB energy (FINAL_PROTOCOL §1) ----------------
X1 = pd.read_csv(os.path.join(HERE, "..", "..", "S2", "data", "x1_molecules.csv"))
xls = os.path.join(HERE, "..", "..", "S2", "data", "raw", "jp0c01777_si_002.xls")
if not os.path.exists(xls):  # S2 raw files are not committed; fetch the same file (same sha256 as S2_PROTOCOL §0)
    xls = os.path.join(RAW, "jp0c01777_si_002.xls")
    if not os.path.exists(xls):
        urllib.request.urlretrieve("https://ndownloader.figshare.com/files/23623235", xls)
assert sha256_file(xls) == "4990d0c2d2468fb22bf29f9bb87563ee744961741660d72c1415a9a3155abd00", "X1 xls hash mismatch"
x = pd.read_excel(xls)
x.columns = ["nheavy_pub", "name", "xyz", "E_G4MP2_0K", "ZPE_B3LYP", "E_B3LYP_631Gd", "E_wB97XD"]
dev = []
for i, r in x.iterrows():
    at, xyz = parse_xyz_block(r.xyz)
    dev.append(xtb_energy(at, xyz) - X1.E_xtb_Eh.values[i])
dev = np.abs(np.array(dev))
AUDIT["software_gate"] = dict(n_x1=int(len(dev)), max_abs_dev_Eh=float(dev.max()), tolerance_Eh=1e-7,
                              passed=bool(dev.max() <= 1e-7),
                              tblite=__import__("importlib.metadata").metadata.version("tblite"))
assert AUDIT["software_gate"]["passed"], AUDIT["software_gate"]
print("software gate passed", AUDIT["software_gate"], flush=True)

# ---------------- 1. download and unpack PAF64 ----------------
art = json.loads(urllib.request.urlopen(ART).read())
f0 = art["files"][0]
tgz = os.path.join(RAW, f0["name"])
if not os.path.exists(tgz):
    urllib.request.urlretrieve(f0["download_url"], tgz)
AUDIT["source"] = dict(doi=art.get("doi"), title=art["title"], file=f0["name"], figshare_file_id=f0["id"],
                       sha256=sha256_file(tgz), published=art.get("published_date"))
with tarfile.open(tgz) as t:
    t.extractall(RAW, filter="data")
G = os.path.join(RAW, "GEOMS_SI")

# ---------------- 2. reference values (kJ/mol, relative to the most stable isomer; H and F columns) ----------------
from pypdf import PdfReader  # noqa: E402
pdf = os.path.join(G, "G4MP2_Ref_PAF64_Database.pdf")
txt = "\n".join(pg.extract_text() or "" for pg in PdfReader(pdf).pages)
ref = {}
for m in re.finditer(r"(C\d+X\d+)_(\d+)[a-z]?\s+(-?\d+\.\d)\s+(-?\d+\.\d)", txt):
    key = (m.group(1), int(m.group(2)))
    assert key not in ref, key
    ref[key] = dict(H=float(m.group(3)), F=float(m.group(4)))
AUDIT["reference_parse"] = dict(n_rows=len(ref), header=txt.strip().splitlines()[1:4])


# ---------------- 3. structure, strata, GFN2-xTB ----------------
def read_xyz(path):
    L = [l for l in open(path).read().splitlines()]
    rows = [l.split() for l in L if re.match(r"^\s*[A-Z][a-z]?\s+-?\d+\.\d+\s+-?\d+\.\d+\s+-?\d+\.\d+\s*$", l)]
    return [r[0] for r in rows], np.array([[float(v) for v in r[1:4]] for r in rows])


def strata(m, at, xyz):
    heavy = np.array([a != "H" for a in at])
    P = xyz[heavy] - xyz[heavy].mean(0)
    nvec = np.linalg.svd(P, full_matrices=False)[2][-1]
    planar_dev = float(np.abs(P @ nvec).max())
    ri = m.GetRingInfo()
    sizes = [len(r) for r in ri.AtomRings()]
    hyb = [a.GetHybridization() for a in m.GetAtoms()]
    sp2sp = sum(h in (Chem.HybridizationType.SP2, Chem.HybridizationType.SP) for h in hyb)
    nb = any(len(r) != 6 and all(m.GetAtomWithIdx(i).GetSymbol() == "C" and
                                 m.GetAtomWithIdx(i).GetHybridization() == Chem.HybridizationType.SP2 for i in r)
             for r in ri.AtomRings())
    return dict(planar_dev_A=planar_dev, min_ring=min(sizes) if sizes else 0, max_ring=max(sizes) if sizes else 0,
                n_rings_sssr=len(sizes),
                s_strained=int(any(s in (3, 4) for s in sizes) or planar_dev > 0.5),
                s_polycyclic=int(len(sizes) >= 3), s_unusual_pi=int(nb),
                s_conjugated=int(sp2sp >= 0.5 * m.GetNumHeavyAtoms()),
                s_aromatic=int(rdMolDescriptors.CalcNumAromaticRings(m) > 0))


rows, problems = [], []
for sub, X in (("PAH64_Geoms_SI", "H"), ("PAF64_Geoms_SI", "F")):
    for fn in sorted(os.listdir(os.path.join(G, sub))):
        if not fn.endswith(".xyz"):
            continue
        mm = re.match(r"C(\d+)F(\d+)_(\d+)\.xyz$", fn)
        nc, nx, k = int(mm.group(1)), int(mm.group(2)), int(mm.group(3))
        at, xyz = read_xyz(os.path.join(G, sub, fn))
        cnt = {e: at.count(e) for e in set(at)}
        if cnt != {"C": nc, X: nx}:
            problems.append(dict(file=f"{sub}/{fn}", reason=f"atoms {cnt} != C{nc}{X}{nx}"))
            continue
        t = time.perf_counter(); e = xtb_energy(at, xyz); tx = time.perf_counter() - t
        t = time.perf_counter()
        try:
            m = mol_from_xyz(at, xyz)
        except Exception as ex:  # reported, never silent
            problems.append(dict(file=f"{sub}/{fn}", reason=f"bond perception failed: {ex}"))
            continue
        de = descriptors(m); st = strata(m, at, xyz); td = time.perf_counter() - t
        if de["nC"] != nc or de["n" + X] != nx:
            problems.append(dict(file=f"{sub}/{fn}", reason="perceived formula differs from xyz"))
            continue
        rk = (f"C{nc}X{nx}", k)
        if rk not in ref:
            problems.append(dict(file=f"{sub}/{fn}", reason=f"no reference row {rk}"))
            continue
        rows.append(dict(xid=f"X3-{X}-C{nc}X{nx}_{k}", source_file=f"{sub}/{fn}", half="PAH" if X == "H" else "PAF",
                         iso_id=k, E_xtb_Eh=e, t_xtb_s=tx, t_desc_s=td, **de, smiles=Chem.MolToSmiles(m), **st,
                         dE_G4MP2_kJ=ref[rk][X], dE_G4MP2_kcal=ref[rk][X] / KJ))
X3 = pd.DataFrame(rows)
AUDIT["parse_problems"] = problems
AUDIT["n_geometries_parsed"] = int(len(X3))
AUDIT["reference_rows_unused"] = sorted(f"{a}_{b}:{h}" for (a, b), v in ref.items() for h in "HF"
                                        if not ((X3.half == ("PAH" if h == "H" else "PAF")) &
                                                (X3.chemformula.str.startswith(a.split("X")[0])) & (X3.iso_id == b)).any())

# ---------------- 4. independence (canonical SMILES vs QM9, X1, X2; duplicates inside X3) ----------------
canon = lambda s: Chem.CanonSmiles(s) if isinstance(s, str) and s else None
q9 = pd.read_csv(os.path.join(HERE, "..", "..", "E0", "data", "qm9_molecules.csv"), usecols=["can", "chemformula"])
X2 = pd.read_csv(os.path.join(HERE, "..", "..", "S2", "data", "x2_molecules.csv"))
seen = {"QM9": set(map(canon, q9.can)), "X1": set(map(canon, X1.can)), "X2": set(map(canon, X2.can))}
X3["can_std"] = [canon(c) for c in X3.can]
for k, S in seen.items():
    X3["in_" + k] = X3.can_std.isin(S)
X3["dup_within_X3"] = X3.duplicated(["can_std"], keep=False)
X3["excluded_overlap"] = X3.in_QM9 | X3.in_X1 | X3.in_X2
AUDIT["independence"] = dict(
    n_in_QM9=int(X3.in_QM9.sum()), n_in_X1=int(X3.in_X1.sum()), n_in_X2=int(X3.in_X2.sum()),
    excluded=X3.loc[X3.excluded_overlap, ["xid", "smiles"]].values.tolist(),
    duplicates_within_X3=X3.loc[X3.dup_within_X3, ["xid", "can_std"]].values.tolist(),
    formulas_in_QM9=sorted(set(X3.chemformula) & set(q9.chemformula)),
    formulas_in_X1=sorted(set(X3.chemformula) & set(X1.chemformula)))
X3.to_csv("data/x3_molecules.csv", index=False, float_format="%.10f")
hashes = {os.path.relpath(os.path.join(dp, f), RAW): sha256_file(os.path.join(dp, f))
          for dp, _, fs in os.walk(RAW) for f in fs if not f.startswith("._")}
json.dump(dict(sorted(hashes.items())), open("data/raw_sha256.json", "w"), indent=1)
json.dump(AUDIT, open("data/x3_prep_audit.json", "w"), indent=1, default=str)
print("X3 parsed", len(X3), "problems", len(problems), "excluded", int(X3.excluded_overlap.sum()), flush=True)
