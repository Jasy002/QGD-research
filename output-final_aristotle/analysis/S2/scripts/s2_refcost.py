"""Measured LOWER BOUND on the cost of one reference (G4(MP2)) evaluation (S2_PROTOCOL.md §5).

G4(MP2) contains, among other steps, a B3LYP/6-31G(2df,p) optimisation + frequencies, a CCSD(T)/6-31G(d) single
point, an MP2/G3LargeXP single point and HF extrapolations. Only the frozen-core CCSD(T)/6-31G(d) step is timed
here (PySCF, this machine, 8 threads), so the true G4(MP2) cost is strictly larger.
Also times one GFN2-xTB single point of the same molecule for the cost ratio.

usage: python3 scripts/s2_refcost.py /path/to/qm9_xyz_dir ; output results/s2_refcost.json
"""
import os, sys, json, time, platform
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s2_common import read_qm9_xyz, parse_xyz_block, xtb_energy  # noqa
from pyscf import gto, scf, cc, lib

XYZ = sys.argv[1]
mols = []
at, xyz = read_qm9_xyz(os.path.join(XYZ, "dsgdb9nsd_039105.xyz"))            # QM9, C7H10O2, 9 heavy atoms
mols.append(("QM9-39105 C7H10O2", at, xyz))
x = pd.read_excel("data/raw/jp0c01777_si_002.xls")
at, xyz = parse_xyz_block(x.iloc[0, 2])                                          # X1-000, 1-decene, 10 heavy atoms
mols.append(("X1-000 C10H20 (" + str(x.iloc[0, 1]) + ")", at, xyz))
out = dict(threads=lib.num_threads(), cpu_count=os.cpu_count(), python=platform.python_version(),
           pyscf=__import__("pyscf").__version__, molecules=[])
for name, at, xyz in mols:
    t0 = time.perf_counter(); ex = xtb_energy(at, xyz); txtb = time.perf_counter() - t0
    m = gto.M(atom=[[a, tuple(p)] for a, p in zip(at, xyz)], basis="6-31G(d)", cart=True, verbose=0)
    t0 = time.perf_counter(); mf = scf.RHF(m).run(); thf = time.perf_counter() - t0
    t0 = time.perf_counter(); mc = cc.CCSD(mf).set(frozen=sum(1 for a in at if a != "H")); mc.run(); tccsd = time.perf_counter() - t0
    t0 = time.perf_counter(); et = mc.ccsd_t(); tt = time.perf_counter() - t0
    out["molecules"].append(dict(name=name, n_atoms=len(at), nao=m.nao, t_xtb_s=txtb, t_hf_s=thf, t_ccsd_s=tccsd, t_triples_s=tt,
                                 t_ccsdt_total_s=thf + tccsd + tt, e_ccsdt=float(mc.e_tot + et)))
    print(out["molecules"][-1], flush=True)
json.dump(out, open("results/s2_refcost.json", "w"), indent=1)
