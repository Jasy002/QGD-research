"""State and decision definitions for the 20-decision pilot.

Every number produced from these definitions is computed in this project with PySCF
(cc-pVDZ, frozen core).  Nothing here is taken from the literature: the state labels are
standard spectroscopic labels used only to identify which electronic configuration is
targeted.  The decision "truth" is frozen-core FCI in the same basis at geometries that
are optimised (per state) at the CASSCF(full-valence)/cc-pVDZ level.
"""

BASIS = "cc-pvdz"

# geometry kinds: 'diatomic' (A-B along z, param R), 'bent' (X with two H, params R, theta),
# 'linear' (H-X-H along z, param R)
# irrep_nelec: None -> aufbau occupation decided by the HF solver
#              dict  -> explicit (alpha, beta) per irrep (D2h or C2v labels, z = molecular axis)
# single_ref: whether HF/MP2/CCSD(T) can represent the state with a single determinant

S = {}

def st(name, kind, atoms, charge, spin, ncore, cas_c, kq, irrep=None, single_ref=True,
       wfnsym=None, guess=None, group=None):
    S[name] = dict(name=name, kind=kind, atoms=atoms, charge=charge, spin=spin, ncore=ncore,
                   cas_c=cas_c, kq=kq, irrep=irrep, single_ref=single_ref, wfnsym=wfnsym,
                   guess=guess, group=group)

# ---------------- XH2 singlet/triplet and bent/linear ----------------
for X, ch, nc, rg, ag in [("C", 0, 1, 1.10, 105.0), ("Si", 0, 5, 1.50, 95.0),
                          ("N", 1, 1, 1.05, 110.0), ("P", 1, 5, 1.42, 95.0)]:
    tag = f"{X}H2" + ("+" if ch else "")
    st(f"{tag}_S_bent", "bent", (X, "H"), ch, 0, nc, (6, 6), 12, guess=(rg, ag))
    st(f"{tag}_T_bent", "bent", (X, "H"), ch, 2, nc, (6, 6), 12, guess=(rg, 130.0))
for X, ch, nc, rg in [("C", 0, 1, 1.07), ("N", 1, 1, 1.03)]:
    tag = f"{X}H2" + ("+" if ch else "")
    st(f"{tag}_T_lin", "linear", (X, "H"), ch, 2, nc, (6, 6), 12, guess=(rg,))
# BH2 doublet bent vs linear
st("BH2_D_bent", "bent", ("B", "H"), 0, 1, 1, (5, 6), 12, guess=(1.19, 128.0))
st("BH2_D_lin", "linear", ("B", "H"), 0, 1, 1, (5, 6), 12, guess=(1.17,))

# ---------------- XH diatomics (C2v, z axis) ----------------
st("NH_X3Sm", "diatomic", ("N", "H"), 0, 2, 1, (6, 5), 10, guess=(1.04,),
   irrep={"A1": (3, 3), "B1": (1, 0), "B2": (1, 0)}, group="C2v")
# a1Delta: open-shell singlet (A2 component) -> not single-determinant
st("NH_a1D", "diatomic", ("N", "H"), 0, 0, 1, (6, 5), 10, guess=(1.04,),
   irrep={"A1": (3, 3), "B1": (1, 0), "B2": (1, 0)}, single_ref=False, wfnsym="A2", group="C2v")
st("BH_X1Sp", "diatomic", ("B", "H"), 0, 0, 1, (4, 5), 10, guess=(1.24,),
   irrep={"A1": (3, 3)}, group="C2v")
st("BH_a3P", "diatomic", ("B", "H"), 0, 2, 1, (4, 5), 10, guess=(1.20,),
   irrep={"A1": (3, 2), "B1": (1, 0)}, group="C2v")
st("AlH_X1Sp", "diatomic", ("Al", "H"), 0, 0, 5, (4, 5), 10, guess=(1.65,),
   irrep={"A1": (5, 5), "B1": (1, 1), "B2": (1, 1)}, group="C2v")
st("AlH_a3P", "diatomic", ("Al", "H"), 0, 2, 5, (4, 5), 10, guess=(1.60,),
   irrep={"A1": (5, 4), "B1": (2, 1), "B2": (1, 1)}, group="C2v")

# ---------------- homonuclear diatomics (D2h, z axis) ----------------
st("C2_X1Sgp", "diatomic", ("C", "C"), 0, 0, 2, (8, 8), 16, guess=(1.25,),
   irrep={"Ag": (2, 2), "B1u": (2, 2), "B2u": (1, 1), "B3u": (1, 1)}, group="D2h")
st("C2_a3Pu", "diatomic", ("C", "C"), 0, 2, 2, (8, 8), 16, guess=(1.31,),
   irrep={"Ag": (3, 2), "B1u": (2, 2), "B3u": (1, 1), "B2u": (1, 0)}, group="D2h")
st("C2_b3Sgm", "diatomic", ("C", "C"), 0, 2, 2, (8, 8), 16, guess=(1.37,),
   irrep={"Ag": (3, 3), "B1u": (2, 2), "B3u": (1, 0), "B2u": (1, 0)}, group="D2h")
st("B2_X3Sgm", "diatomic", ("B", "B"), 0, 2, 2, (6, 8), 16, guess=(1.60,),
   irrep={"Ag": (2, 2), "B1u": (2, 2), "B3u": (1, 0), "B2u": (1, 0)}, group="D2h")
st("B2_5Sum", "diatomic", ("B", "B"), 0, 4, 2, (6, 8), 16, guess=(1.55,),
   irrep={"Ag": (3, 2), "B1u": (2, 1), "B3u": (1, 0), "B2u": (1, 0)}, group="D2h")
_si_core = {"Ag": (3, 3), "B1u": (3, 3), "B2u": (1, 1), "B3u": (1, 1), "B2g": (1, 1), "B3g": (1, 1)}
def _add(base, extra):
    d = dict(base)
    for k, (a, b) in extra.items():
        a0, b0 = d.get(k, (0, 0))
        d[k] = (a0 + a, b0 + b)
    return d
st("Si2_X3Sgm", "diatomic", ("Si", "Si"), 0, 2, 10, (8, 8), 16, guess=(2.25,),
   irrep=_add(_si_core, {"Ag": (2, 2), "B1u": (1, 1), "B3u": (1, 0), "B2u": (1, 0)}), group="D2h")
st("Si2_3Pu", "diatomic", ("Si", "Si"), 0, 2, 10, (8, 8), 16, guess=(2.15,),
   irrep=_add(_si_core, {"Ag": (2, 1), "B1u": (1, 1), "B3u": (1, 1), "B2u": (1, 0)}), group="D2h")

# ---------------- heteronuclear 8-valence-electron diatomics (C2v) ----------------
for AB, ch, nc, r1, r2 in [(("B", "N"), 0, 2, 1.33, 1.28), (("C", "N"), 1, 2, 1.17, 1.25),
                           (("Be", "O"), 0, 2, 1.33, 1.46)]:
    tag = AB[0] + AB[1] + ("+" if ch else "")
    st(f"{tag}_3P", "diatomic", AB, ch, 2, nc, (8, 8), 16, guess=(r1,),
       irrep={"A1": (5, 4), "B1": (1, 1), "B2": (1, 0)}, group="C2v")
    st(f"{tag}_1Sp", "diatomic", AB, ch, 0, nc, (8, 8), 16, guess=(r2,),
       irrep={"A1": (4, 4), "B1": (1, 1), "B2": (1, 1)}, group="C2v")
_sic_core = {"A1": (4, 4), "B1": (1, 1), "B2": (1, 1)}
st("SiC_3P", "diatomic", ("Si", "C"), 0, 2, 6, (8, 8), 16, guess=(1.72,),
   irrep=_add(_sic_core, {"A1": (3, 2), "B1": (1, 1), "B2": (1, 0)}), group="C2v")
st("SiC_3Sm", "diatomic", ("Si", "C"), 0, 2, 6, (8, 8), 16, guess=(1.81,),
   irrep=_add(_sic_core, {"A1": (3, 3), "B1": (1, 0), "B2": (1, 0)}), group="C2v")

# ---------------- decisions: (id, state A, state B, category, description) ----------------
# Delta = E(A) - E(B); the decision is sign(Delta).
DECISIONS = [
    ("D01", "CH2_T_bent", "CH2_S_bent", "spin-state", "CH2: is the triplet (3B1) below the singlet (1A1)?"),
    ("D02", "SiH2_T_bent", "SiH2_S_bent", "spin-state", "SiH2: is the triplet below the singlet?"),
    ("D03", "NH2+_T_bent", "NH2+_S_bent", "spin-state", "NH2+: is the triplet below the singlet?"),
    ("D04", "PH2+_T_bent", "PH2+_S_bent", "spin-state", "PH2+: is the triplet below the singlet?"),
    ("D05", "CH2_T_bent", "CH2_T_lin", "TS/minimum", "triplet CH2: is the bent minimum below the linear (D-inf-h) structure? (barrier to linearity)"),
    ("D06", "NH2+_T_bent", "NH2+_T_lin", "TS/minimum", "triplet NH2+: bent below linear? (barrier to linearity)"),
    ("D07", "BH2_D_bent", "BH2_D_lin", "TS/minimum", "BH2: bent 2A1 below linear 2Pi_u? (barrier to linearity)"),
    ("D08", "NH_X3Sm", "NH_a1D", "spin-state", "NH: 3Sigma- below 1Delta? (open-shell singlet)"),
    ("D09", "BH_X1Sp", "BH_a3P", "spin-state", "BH: 1Sigma+ below 3Pi?"),
    ("D10", "AlH_X1Sp", "AlH_a3P", "spin-state", "AlH: 1Sigma+ below 3Pi?"),
    ("D11", "C2_X1Sgp", "C2_a3Pu", "competing states", "C2: 1Sigma_g+ below 3Pi_u? (strongly multireference)"),
    ("D12", "C2_X1Sgp", "C2_b3Sgm", "competing states", "C2: 1Sigma_g+ below 3Sigma_g-?"),
    ("D13", "C2_a3Pu", "C2_b3Sgm", "competing states", "C2: 3Pi_u below 3Sigma_g-?"),
    ("D14", "B2_X3Sgm", "B2_5Sum", "spin-state", "B2: 3Sigma_g- below 5Sigma_u-?"),
    ("D15", "Si2_X3Sgm", "Si2_3Pu", "competing states", "Si2: 3Sigma_g- below 3Pi_u?"),
    ("D16", "BN_3P", "BN_1Sp", "spin-state", "BN: 3Pi below 1Sigma+? (near-degenerate)"),
    ("D17", "CN+_3P", "CN+_1Sp", "spin-state", "CN+: 3Pi below 1Sigma+?"),
    ("D18", "BeO_3P", "BeO_1Sp", "spin-state", "BeO: 3Pi below 1Sigma+?"),
    ("D19", "SiC_3P", "SiC_3Sm", "competing states", "SiC: 3Pi below 3Sigma-?"),
    ("D20", "CH2_T_at_S", "CH2_S_bent", "spin-state (vertical)",
     "CH2 at the singlet geometry: is the triplet below the singlet (vertical ordering)?"),
]
# CH2_T_at_S: triplet evaluated at the optimised singlet geometry (geometry copied, not optimised)
st("CH2_T_at_S", "bent", ("C", "H"), 0, 2, 1, (6, 6), 12, guess=None)  # geometry copied from CH2_S_bent
