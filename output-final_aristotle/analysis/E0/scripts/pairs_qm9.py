"""Construct MultiXC-QM9 pair groups (protocol section 6). Output: data/qm9_pairs.csv"""
import numpy as np, pandas as pd, multiprocessing as mp
from rdkit import Chem, DataStructs, RDLogger
from rdkit.Chem import rdFingerprintGenerator, MACCSkeys
RDLogger.DisableLog("rdApp.*")
SEED = 20260927
NANCH = 4000
d = pd.read_csv("data/qm9_molecules.csv")
DESC = ["nC", "nN", "nO", "nF", "nH", "rings", "arom", "rotb", "hbd", "hba", "fsp3", "b1", "b2", "b3", "ba"]
cal = d.split == "cal"
mu, sd = d.loc[cal, DESC].mean(), d.loc[cal, DESC].std().replace(0, 1)
Z = ((d[DESC] - mu) / sd).values.astype(np.float32)
gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
FPM, FPK = [], []
for s in d.smiles:
    m = Chem.MolFromSmiles(s)
    FPM.append(gen.GetFingerprint(m)); FPK.append(MACCSkeys.GenMACCSKeys(m))
can = d.can.values
form = d.chemformula.values

def work(args):
    half_idx, anchors, seed = args
    rng = np.random.default_rng(seed)
    out = []
    hm = [FPM[j] for j in half_idx]; hk = [FPK[j] for j in half_idx]
    Zh = Z[half_idx]
    pos = {j: p for p, j in enumerate(half_idx)}
    byform = pd.Series(np.arange(len(half_idx))).groupby(form[half_idx]).apply(list).to_dict()
    for a in anchors:
        pa = pos[a]
        sims = {"Morgan": np.array(DataStructs.BulkTanimotoSimilarity(FPM[a], hm)),
                "MACCS": np.array(DataStructs.BulkTanimotoSimilarity(FPK[a], hk)),
                "Descriptor": -np.sqrt(((Zh - Z[a]) ** 2).sum(1))}
        valid = can[half_idx] != can[a]
        for met, s in sims.items():
            s2 = np.where(valid, s, -np.inf)
            order = np.argsort(-s2, kind="stable")
            nval = valid.sum()
            A = order[0]
            B = order[rng.integers(10, 100)]
            C = order[rng.integers(nval // 2, nval)]
            while True:
                D = rng.integers(len(half_idx))
                if valid[D]: break
            for grp, p in (("A", A), ("B", B), ("C", C), ("D", D)):
                out.append((a, half_idx[p], met, grp, float(s[p]), sims["Morgan"][p]))
        iso = [p for p in byform[form[a]] if valid[p]]
        if len(iso) >= 10:
            sm = sims["Morgan"][iso]
            o = np.argsort(-sm, kind="stable")
            for grp, p in (("A_iso", iso[o[0]]), ("C_iso", iso[o[-1]]), ("D_iso", iso[rng.integers(len(iso))])):
                out.append((a, half_idx[p], "Morgan", grp, float(sims["Morgan"][p]), sims["Morgan"][p]))
    return out

if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    jobs = []
    for half in ("cal", "test"):
        idx = np.where(d.split == half)[0]
        anchors = rng.choice(idx, NANCH, replace=False)
        for c, chunk in enumerate(np.array_split(anchors, 16)):
            jobs.append((idx, chunk, SEED + 1000 * (half == "test") + c))
    with mp.Pool(8) as pool:
        res = pool.map(work, jobs)
    rows = [r for rr in res for r in rr]
    P = pd.DataFrame(rows, columns=["i", "k", "metric", "group", "similarity", "morgan_sim"])
    # unordered de-duplication within (metric, group)
    P["lo"] = P[["i", "k"]].min(1); P["hi"] = P[["i", "k"]].max(1)
    P = P.drop_duplicates(["lo", "hi", "metric", "group"]).drop(columns=["lo", "hi"])
    P["split"] = d.split.values[P.i.values]
    P.to_csv("data/qm9_pairs.csv", index=False)
    print(P.groupby(["split", "metric", "group"]).size().to_string())
