"""Expansion states and decisions (XH2 cohort, batch 1).

Frozen candidate list: CALIBRATED_QUANTUM_NECESSITY/expansion/EXPANSION_ADDENDUM.md
(Table A order - additions are append-only, never re-selected after outcomes).
The pilot definitions are imported from the pinned file (git blob 196e99d) and
never edited; this module only appends new states and decisions.
"""
import importlib.util
from pathlib import Path

_PILOT = (Path(__file__).resolve().parents[3]
          / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/scripts/states.py")
_spec = importlib.util.spec_from_file_location("pilot_states", _PILOT)
_pilot = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pilot)

BASIS = _pilot.BASIS
S = dict(_pilot.S)
DECISIONS = list(_pilot.DECISIONS)

KQ = 12  # quantum active space for the XH2 cohort (as in the pilot)


def st(name, kind, atoms, charge, spin, ncore, cas_c, guess):
    S[name] = dict(name=name, kind=kind, atoms=atoms, charge=charge, spin=spin, ncore=ncore,
                   cas_c=cas_c, kq=KQ, irrep=None, single_ref=True, wfnsym=None,
                   guess=guess, group=None)


# Table A, batch 1 - frozen order: (tag, atoms, charge, ncore, cas_c, spin_lo, spin_hi, R, angle)
MOLECULES = [
    ("BH2+", ("B", "H"), 1, 1, (4, 6), 0, 2, 1.18, 126.0),
    ("BeH2", ("Be", "H"), 0, 1, (4, 6), 0, 2, 1.33, 150.0),
    ("MgH2", ("Mg", "H"), 0, 5, (4, 6), 0, 2, 1.75, 150.0),
    ("CH2+", ("C", "H"), 1, 1, (5, 6), 1, 3, 1.08, 108.0),
    ("AlH2", ("Al", "H"), 0, 5, (5, 6), 1, 3, 1.55, 118.0),
    ("SiH2+", ("Si", "H"), 1, 5, (5, 6), 1, 3, 1.48, 96.0),
    ("BH2-", ("B", "H"), -1, 1, (6, 6), 0, 2, 1.20, 130.0),
]

_next_id = len(DECISIONS) + 1
for tag, atoms, ch, nc, cas_c, s_lo, s_hi, r, ang in MOLECULES:
    lo = "S" if s_lo == 0 else "D"
    hi = "T" if s_hi == 2 else "Q"
    a, b, c = f"{tag}_{lo}_bent", f"{tag}_{hi}_bent", f"{tag}_{hi}_lin"
    st(a, "bent", atoms, ch, s_lo, nc, cas_c, guess=(r, ang))
    st(b, "bent", atoms, ch, s_hi, nc, cas_c, guess=(r, ang + 25.0))
    st(c, "linear", atoms, ch, s_hi, nc, cas_c, guess=(r,))
    low = "singlet" if s_lo == 0 else "doublet"
    high = "triplet" if s_hi == 2 else "quartet"
    DECISIONS += [
        (f"D{_next_id:02d}", b, a, "spin-state",
         f"{tag}: is the {high} below the {low} (bent)?"),
        (f"D{_next_id + 1:02d}", b, c, "TS/minimum",
         f"{tag} {high}: is the bent minimum below the linear structure? (barrier to linearity)"),
        (f"D{_next_id + 2:02d}", c, a, "spin-state (linear)",
         f"{tag} at the linear geometry: is the {high} below the {low}?"),
    ]
    _next_id += 3

EXPANSION_IDS = [d[0] for d in DECISIONS if d[0] not in {x[0] for x in _pilot.DECISIONS}]
EXPANSION_STATES = [n for n in S if n not in _pilot.S]
