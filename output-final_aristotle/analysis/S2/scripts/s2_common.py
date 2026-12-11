"""Stage 2 shared helpers: geometry I/O, GFN2-xTB single points (tblite), molecular descriptors identical to
analysis/E0/scripts/prep_qm9.py, and hashing. Nothing here reads a reference energy."""
import hashlib
import numpy as np
from rdkit import Chem, RDLogger
from rdkit.Chem import rdMolDescriptors, Lipinski, rdDetermineBonds
from rdkit.Chem.Scaffolds import MurckoScaffold

RDLogger.DisableLog("rdApp.*")
BOHR_PER_ANG = 1 / 0.52917721092
EH = 627.5095          # kcal/mol per Hartree (same constant as prep_qm9.py)
Z = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9}


def sha256_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def read_qm9_xyz(path):
    L = open(path).read().replace("*^", "e").splitlines()
    n = int(L[0])
    at = [l.split()[0] for l in L[2:2 + n]]
    xyz = np.array([[float(v) for v in l.split()[1:4]] for l in L[2:2 + n]])
    return at, xyz


def parse_xyz_block(txt):
    """xyz text block: first line = atom count, second = comment (ignored), then 'El x y z'"""
    L = [l for l in str(txt).strip().splitlines()]
    n = int(L[0].split()[0])
    rows = [l.split() for l in L[2:2 + n]]
    at = [r[0] for r in rows]
    xyz = np.array([[float(v) for v in r[1:4]] for r in rows])
    assert len(at) == n
    return at, xyz


def xtb_energy(at, xyz):
    """GFN2-xTB total energy (Hartree), tblite, neutral closed shell, no solvent"""
    from tblite.interface import Calculator
    c = Calculator("GFN2-xTB", np.array([Z[a] for a in at]), xyz * BOHR_PER_ANG)
    c.set("verbosity", 0)
    return float(c.singlepoint().get("energy"))


# bond-order templates used ONLY when rdDetermineBonds fails (the connectivity still comes from the geometry and
# must match the template exactly). Listed in S2_REPORT.md section V.
TEMPLATES = {"Dinitromethyl benzene": "Cc1ccc([N+](=O)[O-])c([N+](=O)[O-])c1"}  # geometry = 4-methyl-1,2-dinitrobenzene


def mol_from_xyz(at, xyz, name=None):
    """connectivity + bond orders from geometry (rdDetermineBonds, total charge 0); returns sanitized mol without H"""
    blk = f"{len(at)}\n\n" + "\n".join(f"{a} {x:.6f} {y:.6f} {z:.6f}" for a, (x, y, z) in zip(at, xyz))
    if name in TEMPLATES:
        from rdkit.Chem import AllChem
        m = Chem.MolFromXYZBlock(blk)
        rdDetermineBonds.DetermineConnectivity(m)
        m = Chem.RemoveHs(m, sanitize=False)
        t = Chem.MolFromSmiles(TEMPLATES[name])
        AllChem.AssignBondOrdersFromTemplate(t, m)   # raises unless the geometry connectivity matches the template
        return t
    last = None
    for kw in (dict(), dict(useHueckel=True), dict(covFactor=1.25), dict(covFactor=1.35)):
        m = Chem.MolFromXYZBlock(blk)
        try:
            rdDetermineBonds.DetermineBonds(m, charge=0, **kw)
            break
        except ValueError as ex:
            last = ex
    else:
        raise last
    m = Chem.RemoveHs(m)
    Chem.SanitizeMol(m)
    return m


def descriptors(m):
    """exactly the per-molecule quantities of prep_qm9.py (element counts, bond counts, rings, ...)"""
    mh = Chem.AddHs(m)
    el = {e: 0 for e in "CHNOF"}
    for a in mh.GetAtoms():
        el[a.GetSymbol()] = el.get(a.GetSymbol(), 0) + 1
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
    return dict(can=Chem.MolToSmiles(m), nC=el["C"], nH=el["H"], nN=el["N"], nO=el["O"], nF=el["F"],
                rings=ri, arom=arom, rotb=rdMolDescriptors.CalcNumRotatableBonds(m),
                hbd=Lipinski.NumHDonors(m), hba=Lipinski.NumHAcceptors(m),
                fsp3=rdMolDescriptors.CalcFractionCSP3(m), b1=bt["SINGLE"], b2=bt["DOUBLE"], b3=bt["TRIPLE"], ba=bt["AROMATIC"],
                heavy=m.GetNumHeavyAtoms(), scaffold=scaf, family=ecls + "|" + rcls,
                chemformula=hill(el))


def hill(el):
    """Hill-order formula string, same convention as the QM9 'chemformula' column (CH4, H3N, C2H6O, ...)"""
    order = ["C", "H", "F", "N", "O"] if el.get("C", 0) else ["H", "F", "N", "O"]
    return "".join(e + (str(el[e]) if el[e] > 1 else "") for e in order if el.get(e, 0))
