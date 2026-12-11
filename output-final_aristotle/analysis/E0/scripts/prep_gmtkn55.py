"""GMTKN55 items, families, split, composition vectors and all test-test pairs (protocol sections 4-6)."""
import tarfile, glob, os, re, zlib, itertools, numpy as np, pandas as pd
SEED = 20260927
CAT = {}
for s in "W4-11 G21EA G21IP DIPCS10 PA26 SIE4x4 ALKBDE10 YBDE18 AL2X6 HEAVYSB11 NBPRC ALK8 RC21 G2RC BH76RC FH51 TAUT15 DC13".split(): CAT[s] = "1 basic/small"
for s in "MB16-43 DARC RSE43 BSR36 CDIE20 ISO34 ISOL24 C60ISO PArel".split(): CAT[s] = "2 large/isomerisation"
for s in "BH76 BHPERI BHDIV10 INV24 BHROT27 PX13 WCPT18".split(): CAT[s] = "3 barrier heights"
for s in "RG18 ADIM6 S22 S66 HEAVY28 WATER27 CARBHB12 PNICO23 HAL59 AHB21 CHB6 IL16".split(): CAT[s] = "4 intermolecular NCI"
for s in "IDISP ICONF ACONF Amino20x4 PCONF21 MCONF SCONF UPU23 BUT14DIOL".split(): CAT[s] = "5 intramolecular NCI"
assert len(CAT) == 55
ref = pd.read_csv("data/gmtkn55_reference.csv")
ref["category"] = ref.subset.map(CAT)
assert ref.category.notna().all()
# element counts per species from geometries
comp = {}
for t in glob.glob("data/gmtkn55_geom/*.tar"):
    with tarfile.open(t) as tf:
        for m in tf.getmembers():
            if m.name.endswith("struc.xyz"):
                parts = m.name.split("/")
                sub, sp = parts[0], parts[-2]
                lines = tf.extractfile(m).read().decode("latin-1").splitlines()
                n = int(lines[0].split()[0])
                el = {}
                for ln in lines[2:2 + n]:
                    e = ln.split()[0].capitalize()
                    el[e] = el.get(e, 0) + 1
                comp[(sub, sp)] = el
comp_lower = {(a, b.lower()): v for (a, b), v in comp.items()}
elements = sorted({e for v in comp.values() for e in v})
vec, natoms, missing = [], [], 0
for _, r in ref.iterrows():
    v = np.zeros(len(elements))
    for sp, nu in zip(r.systems.split(), r.stoich.split()):
        el = comp.get((r.subset, sp)) or comp.get(("BH76", sp)) or comp_lower.get(("BH76", sp.lower()))
        if el is None:
            missing += 1; continue
        for e, c in el.items():
            v[elements.index(e)] += abs(float(nu)) * c
    vec.append(v); natoms.append(v.sum())
print("species without geometry:", missing)
V = np.array(vec)
ref["natoms_gross"] = natoms
ref["item"] = ref.subset + ":" + ref.rxn.astype(str)
ref["split"] = ["cal" if zlib.crc32((str(SEED) + it).encode()) % 2 == 0 else "test" for it in ref.item]
ref.to_csv("data/gmtkn55_items.csv", index=False)
np.save("data/gmtkn55_compvec.npy", V)
# all unordered pairs within each half
Vn = V / np.maximum(np.linalg.norm(V, axis=1, keepdims=True), 1e-12)
species = [set(r.subset + ":" + s for s in r.systems.split()) for _, r in ref.iterrows()]
rows = []
for half in ("cal", "test"):
    idx = np.where(ref.split == half)[0]
    for a, b in itertools.combinations(idx, 2):
        ra, rb = ref.iloc[a], ref.iloc[b]
        same_sub = ra.subset == rb.subset
        shared = len(species[a] & species[b])
        jac = shared / len(species[a] | species[b])
        if same_sub and shared > 0: g = "A"
        elif same_sub: g = "B"
        elif ra.category == rb.category: g = "C"
        else: g = "X"   # different category
        rows.append((a, b, half, g, jac, float(Vn[a] @ Vn[b])))
P = pd.DataFrame(rows, columns=["i", "k", "split", "hier", "jaccard", "comp_cos"])
P["scale_logratio"] = np.abs(np.log(np.maximum(np.abs(ref.ref.values[P.i]), 1e-3) / np.maximum(np.abs(ref.ref.values[P.k]), 1e-3)))
P.to_csv("data/gmtkn55_pairs.csv", index=False)
print(P.groupby(["split", "hier"]).size().to_string())
