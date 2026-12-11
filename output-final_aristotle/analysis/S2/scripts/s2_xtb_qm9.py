"""GFN2-xTB (tblite) single points on the original QM9 B3LYP/6-31G(2df,p) geometries for every molecule of
analysis/E0/data/qm9_molecules.csv. Produces the calibration-side values of the Stage-2 level "xTB[tblite]",
computed with exactly the same software and settings as the external molecules.

usage: python3 scripts/s2_xtb_qm9.py /path/to/qm9_xyz_dir   (dsgdb9nsd.xyz.tar.bz2, figshare file 3195389, extracted)
output: data/qm9_xtb_tblite.csv (index, E_xtb_Eh, seconds)
"""
import sys, os, time
import numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s2_common import read_qm9_xyz, xtb_energy  # noqa

XYZ = sys.argv[1]


def one(i):
    at, xyz = read_qm9_xyz(os.path.join(XYZ, f"dsgdb9nsd_{i:06d}.xyz"))
    t = time.perf_counter()
    try:
        e = xtb_energy(at, xyz)
    except Exception:
        e = float("nan")
    return i, e, time.perf_counter() - t


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    idx = pd.read_csv(os.path.join(os.path.dirname(__file__), "..", "..", "E0", "data", "qm9_molecules.csv"), usecols=["index"])["index"].values
    with Pool(8) as p:
        res = p.map(one, idx, chunksize=200)
    out = pd.DataFrame(res, columns=["index", "E_xtb_Eh", "seconds"])
    out.to_csv(os.path.join(os.path.dirname(__file__), "..", "data", "qm9_xtb_tblite.csv"), index=False, float_format="%.10f")
    print(len(out), int(out.E_xtb_Eh.isna().sum()), float(out.seconds.sum()))
