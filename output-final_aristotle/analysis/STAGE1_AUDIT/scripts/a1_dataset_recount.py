"""STAGE-1 audit A1: independent re-implementation (does NOT import the frozen S1 code) of the formula-level split and
of the P1 graph rule, to recount TEST formula graphs / isomer pairs directly from analysis/E0/data/qm9_molecules.csv,
plus a dataset census (element/size restrictions, duplicates, portions).
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py"""
import hashlib, json, os, collections
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs, RDLogger
from rdkit.Chem import rdFingerprintGenerator
RDLogger.DisableLog("rdApp.*")
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
OUT = os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results", "a1_dataset_recount.json")
SEED, CAP, MINISO = 20260928, 10, 5          # values documented in S1_PROTOCOL.md

path = os.path.join(ROOT, "analysis", "E0", "data", "qm9_molecules.csv")
sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
d = pd.read_csv(path)
form, can = d.chemformula.values, d.can.values
R = dict(qm9_molecules_csv_sha256=sha, n_molecules=int(len(d)), n_formulas=int(len(set(form))),
         n_unique_canonical_smiles=int(len(set(can))),
         n_molecules_sharing_canonical_smiles=int((pd.Series(can).map(pd.Series(can).value_counts()) > 1).sum()),
         elements_present={e: int((d["n" + e] > 0).sum()) for e in "CHNOF"},
         heavy_atoms=dict(min=int(d.heavy.min()), max=int(d.heavy.max()),
                          counts={int(k): int(v) for k, v in d.heavy.value_counts().sort_index().items()}),
         nan_in_bias={c: int(d[c].isna().sum()) for c in d.columns if c.startswith("b_")})
# qm9_ok_mask: molecules dropped by RDKit parsing in E0
ok = np.load(os.path.join(ROOT, "analysis", "E0", "data", "qm9_ok_mask.npy"))
R["e0_rdkit_parse_ok"] = dict(total=int(len(ok)), ok=int(ok.sum()), dropped=int((~ok).sum()))

# independent portion assignment (sha256 first byte mod 8: <2 TRAIN, <5 CAL, else TEST)
def portion(f):
    b = hashlib.sha256(f"{SEED}|S1|{f}".encode()).digest()[0] % 8
    return "TRAIN" if b < 2 else "CAL" if b < 5 else "TEST"
pf = {f: portion(f) for f in set(form)}
por = np.array([pf[f] for f in form])
R["portions"] = {p: dict(molecules=int((por == p).sum()), formulas=int(sum(1 for f in pf if pf[f] == p))) for p in ("TRAIN", "CAL", "TEST")}

gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
def hseed(s):
    return int(hashlib.sha256(s.encode()).hexdigest()[:8], 16)

def p1_edges(p):
    idx = np.where(por == p)[0]
    groups = pd.Series(idx).groupby(form[idx]).apply(lambda v: np.array(v.values))
    FP = {}
    out = []
    for f in sorted(groups.index):
        S = groups[f]
        if len(S) < MINISO:
            continue
        rng = np.random.default_rng(hseed(f"{SEED}|S1G|{f}|main{p}"))
        anchors = rng.choice(S, min(CAP, len(S)), replace=False)
        for j in S:
            if j not in FP:
                FP[j] = gen.GetFingerprint(Chem.MolFromSmiles(d.smiles.values[j]))
        for a in anchors:
            iso = S[can[S] != can[a]]
            if len(iso) == 0:
                continue
            sims = np.array(DataStructs.BulkTanimotoSimilarity(FP[a], [FP[j] for j in iso]))
            k = iso[np.lexsort((iso, -sims))[0]]
            out.append((min(a, k), max(a, k), f))
    E = pd.DataFrame(out, columns=["lo", "hi", "formula"]).drop_duplicates()
    sz = E.groupby("formula").size()
    E = E[E.formula.map(sz) >= 2]
    return E, groups

for p in ("CAL", "TEST"):
    E, groups = p1_edges(p)
    elig = sum(1 for f in groups.index if len(groups[f]) >= MINISO)
    R[f"P1_{p}"] = dict(formulas_in_portion=int(len(groups)), formulas_with_ge5_molecules=int(elig),
                        graphs=int(E.formula.nunique()), pairs=int(len(E)),
                        unique_molecules=int(len(set(E.lo) | set(E.hi))),
                        edges_per_graph=dict(min=int(E.groupby("formula").size().min()), max=int(E.groupby("formula").size().max()),
                                             mean=float(E.groupby("formula").size().mean())),
                        total_possible_isomer_pairs_in_graph_formulas=int(sum(len(groups[f]) * (len(groups[f]) - 1) // 2 for f in E.formula.unique())))
    if p == "TEST":
        E.to_csv(os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results", "a1_test_p1_edges.csv"), index=False)
json.dump(R, open(OUT, "w"), indent=1)
print(json.dumps(R, indent=1))
