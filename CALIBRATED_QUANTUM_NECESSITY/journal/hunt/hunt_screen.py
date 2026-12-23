#!/usr/bin/env python3
"""Candidate hunt v1: screen literature decision classes against the
extended eligibility inequality  2*bQ < margin <= 2*bS  (+ cost gate).

Inputs are hard-coded values extracted 2026-12-21 from the papers in
../docs/LITERATURE_REVIEW.md (locators in the `source` field per row);
no value is guessed -- rows without a printed margin/bound are marked
INSUFFICIENT-DATA. bQ scenarios: stat-only (1 mHa/energy -> gap floor
1.26 kcal/mol) and stat+basis (2.5, 3.5). Stdlib only.
Output: hunt_candidates.csv next to this script.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
MH_KCAL = 0.6275  # 1 mHa in kcal/mol

# (id, problem, decision, margin, bS, bS_source, classical_cost, quantum_cost, source)
ROWS = [
    ("C1", "Cpd I doublet-quartet spin ordering (Goings 2022)",
     "sign(E_doublet - E_quartet)", 0.02, 0.3,
     "DMRG extrapolation errors at G space (Table V): doublet 0.1, quartet 0.2 kcal/mol (gap bound 0.3); CCSD(T) invalid for doublet (Sec. II.B)",
     "DMRG largest-yet G-space calc", "QPE resource est. in paper (surface code); gap floor at 1mHa/energy = 1.26 >> margin",
     "Goings2022 Sec. II.B + Fig.2 (full text)"),
    ("C2", "Cpd I sextet-quartet (Goings 2022)",
     "sign(E_sextet - E_quartet)", 42.7, 0.1,
     "CCSD(T)-DMRG agree within 0.1 kcal/mol (Sec. II.B)",
     "DMRG/CCSD(T) both certify", "QPE not needed",
     "Goings2022 Sec. II.B"),
    ("C3", "SSE17 A1 Fe(acac2trien) spin gap", "sign(dE_ref)", 3.0, 3.50,
     "CCSD(T) cov0.90 floor 3.50 (our recompute from SSE17 published deviations)",
     "CCSD(T) cheap; all methods unresolved (pilot analysis)",
     "Full-Hamiltonian QPE: stat-only floor 1.26; +basis 2.5-3.5; cost astronomical at TM-complex size",
     "SSE17 (Radoń 2024) Table 1/ESI S17 via pilot + census secondary"),
    ("C4", "SSE17 A7 Co(ipimpy)2 spin gap", "sign(dE_ref)", 3.0, 3.50,
     "CCSD(T) cov0.90 floor 3.50 (as C3)", "as C3", "as C3",
     "SSE17 (as C3)"),
    ("C5", "SSE17 A8 Ni(acac)(Cp*) spin gap", "sign(dE_ref)", 3.2, 3.50,
     "CCSD(T) cov0.90 floor 3.50", "as C3", "as C3", "SSE17 (as C3)"),
    ("C6", "SSE17 A9 MnCp2 spin gap", "sign(dE_ref)", 4.2, 3.50,
     "CCSD(T) cov0.90 floor 3.50", "as C3", "as C3", "SSE17 (as C3)"),
    ("C7", "SSE17 A2 Fe(HB(pz)3)2 spin gap", "sign(dE_ref)", 6.9, 3.50,
     "CCSD(T) cov0.90 floor 3.50 (2*bS=7.0, borderline)", "as C3", "as C3 (largest margin: survives bQ<=3.4)",
     "SSE17 (as C3)"),
    ("C8", "Ti-metallocene T3-T4 selectivity (Lin 2026)",
     "sign(E_T3 - E_T4) [accuracy decision, not sign]", 16.7, 1.0,
     "CCSD(T) vs SQD-TCC(T) discrepancy >1 kcal/mol (abstract/conclusion); DFT-D3 within 0.63 of TCC(T)30",
     "CCSD(T)/DFT-D3 cheap; SQD-TCC(T) 39 h/classical-core at 30 orb (Table A3-ish locators)",
     "SQD sampling (30 orb) + TCC(T) correction; sign certified by all methods",
     "Lin2026 Table A4 (SQD/TCC/TCC(T) dE by active space) + Sec. 4.3"),
    ("C9", "N2-fixation catalytic cycle Hamiltonians (Bellonzi 2024)",
     "per-step ordering (margins not printed in extracted text)", None, 0.63,
     "CCSD(T)-DMRG differences >1 mHa (0.63) for most Hamiltonians (Sec. 3.3)",
     "DMRG tens-hundreds CPU-h vs CC <=1.3 h (Sec. 3.3)",
     "DF-QPE 139,000 QPU-h (highest-utility problem, abstract); 1e12 Toffoli class at 52-70 orb (Sec. 3.3/4)",
     "Bellonzi2024 Sec. 2.3/3.3/4 (margins: INSUFFICIENT-DATA in v1)"),
    ("C10", "Ru catalytic cycle intermediates (von Burg 2021)",
     "relative-energy ordering (target 1 mHa = 0.63 kcal/mol)", None, 0.63,
     "DMRG-CI truncation errors ~ threshold (Fig. 4); CCSD(T) comparison in supplement",
     "DMRG-CI reference; DFT screening",
     "DF-QPE 1.2e10 Toffoli at 1 mHa, ~4000 qubits (Table I context)",
     "vonBurg2021 Sec. II/Fig.4/Table I (margins: INSUFFICIENT-DATA in v1)"),
    ("C11", "Fe4S4 CAS(54,36) frontier instance (Legeza 2026)",
     "spin-coupling/antiferro ordering (expectation, not energy margin)", None, None,
     "DMRG-SCF benchmark itself is SOTA reference", "Blackwell GPU DMRG (paper)",
     "QPE on CAS(54,36) not costed in paper",
     "Legeza2026 abstract/conclusion (INSUFFICIENT-DATA for screen)"),
]

BQ_SCENARIOS = {"stat_only_1mHa_per_energy": 1.26, "plus_basis_2.5": 2.5, "plus_basis_3.5": 3.5}


def verdict(margin, bS, bQ):
    if margin is None or bS is None:
        return "INSUFFICIENT-DATA"
    return "PASS-INEQUALITY" if (2 * bQ < margin <= 2 * bS) else "fail"


def main():
    out = []
    for cid, prob, dec, m, bS, bsrc, ccost, qcost, src in ROWS:
        row = {"id": cid, "problem": prob, "decision": dec,
               "margin_kcal": "" if m is None else m, "bS_kcal": "" if bS is None else bS,
               "bS_source": bsrc, "classical_cost": ccost, "quantum_cost": qcost, "source": src}
        for name, bQ in BQ_SCENARIOS.items():
            row[f"verdict_{name}"] = verdict(m, bS, bQ)
        out.append(row)
    fields = list(out[0].keys())
    path = HERE / "hunt_candidates.csv"
    # census.py in census CI does not touch journal/; plain utf-8/lf writes
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(out)
    for r in out:
        print(r["id"], {k: r[k] for k in r if k.startswith("verdict")})
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
