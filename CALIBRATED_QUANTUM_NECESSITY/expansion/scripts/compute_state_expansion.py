"""Compute the full method ladder for one expansion state.

Batch list frozen in ../EXPANSION_ADDENDUM.md; state definitions in
states_expansion.py (pilot file imported, never edited).

usage: python compute_state.py STATE_NAME
Writes results/states/STATE_NAME.json and results/states/STATE_NAME_casQ.npz
All energies in Hartree.  Wall times in seconds (8-core node, OMP threads as set by caller).
"""
import json, os, sys, time
import numpy as np
from scipy.optimize import minimize
from pyscf import gto, scf, mcscf, mp, cc, symm, lib
from pyscf import mrpt
import states_expansion as ST

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results", "states")
os.makedirs(OUT, exist_ok=True)
lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))


def build_mol(sd, params):
    k = sd["kind"]
    a, b = sd["atoms"]
    if k == "diatomic":
        atom = f"{a} 0 0 0; {b} 0 0 {params[0]:.8f}"
        sym = sd["group"]
    elif k == "bent":
        R, th = params
        h = np.deg2rad(th / 2.0)
        atom = (f"{a} 0 0 0; H 0 {R*np.sin(h):.8f} {R*np.cos(h):.8f}; "
                f"H 0 {-R*np.sin(h):.8f} {R*np.cos(h):.8f}")
        sym = "C2v"
    elif k == "linear":
        R = params[0]
        atom = f"{a} 0 0 0; H 0 0 {R:.8f}; H 0 0 {-R:.8f}"
        sym = "D2h"
    return gto.M(atom=atom, basis=ST.BASIS, charge=sd["charge"], spin=sd["spin"],
                 symmetry=sym, verbose=0, max_memory=12000)


def run_hf(sd, mol):
    """Return (mf, irrep_counts) for the targeted configuration (ROHF/RHF)."""
    irrep = sd["irrep"]
    if irrep is not None:
        na = sum(v[0] for v in irrep.values()); nb = sum(v[1] for v in irrep.values())
        hf_spin = na - nb
    else:
        hf_spin = sd["spin"]
    if hf_spin != mol.spin:  # open-shell singlet: orbitals from the high-spin configuration
        molh = mol.copy(); molh.spin = hf_spin; molh.build()
    else:
        molh = mol
    if hf_spin == 0:
        mf = scf.RHF(molh)
        if irrep is not None:
            mf.irrep_nelec = {k: v[0] + v[1] for k, v in irrep.items()}
    else:
        mf = scf.ROHF(molh)
        if irrep is not None:
            mf.irrep_nelec = dict(irrep)
    mf.conv_tol = 1e-10
    mf.max_cycle = 200
    mf.kernel()
    if not mf.converged:
        mf = scf.newton(mf); mf.kernel()
    return mf


def wfnsym_of(mf):
    orbsym = mf.mo_coeff.orbsym
    occ = mf.mo_occ
    s = 0
    for o, ir in zip(occ, orbsym):
        if abs(o - 1.0) < 1e-6:
            s ^= int(ir)
    return symm.irrep_id2name(mf.mol.groupname, s)


def casscf(sd, mol, mf, ncas, nelecas, wfnsym, mo=None, maxiter=200):
    S2 = sd["spin"] / 2.0
    nel = mol.nelectron - 2 * sd["ncore"]  # unused, sanity
    mc = mcscf.CASSCF(mf, ncas, nelecas)
    mc.fcisolver.wfnsym = wfnsym
    mc.fix_spin_(ss=S2 * (S2 + 1))
    mc.conv_tol = 1e-9
    mc.max_cycle_macro = maxiter
    mc.fcisolver.max_memory = 20000
    if mo is None:
        mo = mf.mo_coeff
    mc.kernel(mo)
    return mc


def nelecas_tuple(sd, mol, ne_act):
    S = sd["spin"]
    return ((ne_act + S) // 2, (ne_act - S) // 2)


def state_energy_casscf(sd, params):
    mol = build_mol(sd, params)
    mf = run_hf(sd, mol)
    wsym = sd["wfnsym"] or wfnsym_of(mf)
    ne, no = sd["cas_c"]
    mc = casscf(sd, mol, mf, no, nelecas_tuple(sd, mol, ne), wsym)
    return mc.e_tot


def optimise_geometry(sd):
    if sd["name"] == "CH2_T_at_S":
        ref = json.load(open(os.path.join(OUT, "CH2_S_bent.json")))
        return ref["geometry"], 0.0, []
    x0 = np.array(sd["guess"], float)
    t = time.time()
    hist = []
    def f(x):
        e = state_energy_casscf(sd, x)
        hist.append((list(map(float, x)), float(e)))
        return e
    scale = np.array([0.02] + [3.0] * (len(x0) - 1))
    simplex = [x0] + [x0 + np.eye(len(x0))[i] * scale[i] for i in range(len(x0))]
    res = minimize(f, x0, method="Nelder-Mead",
                   options=dict(xatol=1e-4, fatol=1e-8, initial_simplex=simplex, maxiter=200))
    return list(map(float, res.x)), time.time() - t, hist


def timed(fn):
    t = time.time()
    try:
        v = fn()
    except Exception as e:  # record failures honestly
        return None, time.time() - t, repr(e)
    return v, time.time() - t, None


def main(name):
    sd = ST.S[name]
    geom, t_geo, hist = optimise_geometry(sd)
    mol = build_mol(sd, geom)
    out = dict(name=name, geometry=geom, t_geomopt=t_geo, geomopt_evals=len(hist),
               nao=mol.nao, ncore=sd["ncore"], spin=sd["spin"], charge=sd["charge"],
               cas_c=sd["cas_c"], kq=sd["kq"], single_ref=sd["single_ref"], E={}, T={}, err={})
    mf, t, e = timed(lambda: run_hf(sd, mol))
    wsym = sd["wfnsym"] or wfnsym_of(mf)
    out["wfnsym"] = wsym
    out["hf_converged"] = bool(mf.converged)
    nc = sd["ncore"]
    if sd["single_ref"]:
        out["E"]["HF"] = float(mf.e_tot); out["T"]["HF"] = t
        # MP2 and CCSD(T)
        if sd["spin"] == 0:
            def _mp2():
                return mp.MP2(mf, frozen=nc).run().e_tot
            def _cc():
                c = cc.CCSD(mf, frozen=nc); c.conv_tol = 1e-9; c.max_cycle = 300; c.kernel()
                return c.e_tot + c.ccsd_t(), c.e_tot, bool(c.converged)
        else:
            umf = scf.addons.convert_to_uhf(mf)
            def _mp2():
                return mp.UMP2(umf, frozen=nc).run().e_tot
            def _cc():
                c = cc.UCCSD(umf, frozen=nc); c.conv_tol = 1e-9; c.max_cycle = 300; c.kernel()
                return c.e_tot + c.ccsd_t(), c.e_tot, bool(c.converged)
        v, t, e = timed(_mp2); out["E"]["MP2"] = v; out["T"]["MP2"] = t; out["err"]["MP2"] = e
        v, t, e = timed(_cc)
        if v is not None:
            out["E"]["CCSD(T)"], out["E"]["CCSD"], out["ccsd_converged"] = v
        out["T"]["CCSD(T)"] = t; out["err"]["CCSD(T)"] = e
    # CASSCF / NEVPT2 at the classical (full-valence) active space
    ne, no = sd["cas_c"]
    t0 = time.time()
    mcC = casscf(sd, mol, mf, no, nelecas_tuple(sd, mol, ne), wsym)
    out["E"]["CASSCF_C"] = float(mcC.e_tot); out["T"]["CASSCF_C"] = time.time() - t0
    out["casC_converged"] = bool(mcC.converged)
    v, t, e = timed(lambda: mcC.e_tot + mrpt.NEVPT(mcC).kernel())
    out["E"]["NEVPT2_C"] = None if v is None else float(v)
    out["T"]["NEVPT2_C"] = t + out["T"]["CASSCF_C"]; out["err"]["NEVPT2_C"] = e
    # larger active spaces (the 'quantum' active space kq and an intermediate one)
    nact_all = mol.nao - nc
    kq = min(sd["kq"], nact_all)
    kmid = (no + kq) // 2
    for lab, k in [("CASSCF_M", kmid), ("CASSCF_Q", kq)]:
        t0 = time.time()
        mc = casscf(sd, mol, mf, k, nelecas_tuple(sd, mol, ne), wsym, mo=mcC.mo_coeff)
        out["E"][lab] = float(mc.e_tot); out["T"][lab] = time.time() - t0
        out[lab + "_k"] = k; out[lab + "_converged"] = bool(mc.converged)
        if lab == "CASSCF_Q":
            mcQ = mc
    if kq <= 12:
        v, t, e = timed(lambda: mcQ.e_tot + mrpt.NEVPT(mcQ).kernel())
        out["E"]["NEVPT2_Q"] = None if v is None else float(v)
        out["T"]["NEVPT2_Q"] = t + out["T"]["CASSCF_Q"]; out["err"]["NEVPT2_Q"] = e
    # spectrum of the quantum active-space Hamiltonian (what QPE samples from)
    S2 = sd["spin"] / 2.0
    ci_q = mcscf.CASCI(mf, kq, nelecas_tuple(sd, mol, ne))
    ci_q.fcisolver.wfnsym = wsym
    ci_q.fix_spin_(ss=S2 * (S2 + 1))
    ci_q.fcisolver.nroots = 6
    ci_q.fcisolver.max_memory = 20000
    t0 = time.time()
    ci_q.kernel(mcQ.mo_coeff)
    out["T"]["CASCI_Q_6roots"] = time.time() - t0
    es = np.atleast_1d(ci_q.e_tot)
    cis = ci_q.ci if isinstance(ci_q.ci, (list, tuple)) else [ci_q.ci]
    c0 = np.asarray(cis[0]).ravel()
    idx = int(np.argmax(np.abs(c0)))
    w = [float(np.asarray(c).ravel()[idx] ** 2) for c in cis]
    out["casQ_roots"] = list(map(float, es))
    out["casQ_leaddet_weights"] = w
    h1, ecore = ci_q.get_h1eff(mcQ.mo_coeff)
    h2 = ci_q.get_h2eff(mcQ.mo_coeff)
    from pyscf import ao2mo
    h2 = ao2mo.restore(1, h2, kq)
    np.savez_compressed(os.path.join(OUT, name + "_casQ.npz"), h1=h1, h2=h2, ecore=ecore,
                        nelecas=np.array(nelecas_tuple(sd, mol, ne)))
    # frozen-core FCI in the full basis = decision truth within this model
    t0 = time.time()
    fci = mcscf.CASCI(mf, nact_all, nelecas_tuple(sd, mol, ne))
    fci.fcisolver.wfnsym = wsym
    fci.fix_spin_(ss=S2 * (S2 + 1))
    fci.fcisolver.max_memory = 50000
    fci.fcisolver.conv_tol = 1e-9
    fci.kernel(mcC.mo_coeff)
    out["E"]["FCI"] = float(fci.e_tot); out["T"]["FCI"] = time.time() - t0
    out["fci_nact"] = nact_all
    json.dump(out, open(os.path.join(OUT, name + ".json"), "w"), indent=1)
    print(name, "done", out["E"])


if __name__ == "__main__":
    main(sys.argv[1])
