#!/usr/bin/env python3
"""Critical-baseline check for Route X: direct fidelity estimation (DFE)
vs uniform Pauli shadows vs coherent swap test, for the GHZ fidelity task.

DFE (Flammia-Liu): given the target projector's Pauli decomposition
|GHZ><GHZ| = sum_P c_P P, sample P with probability |c_P|/sum|c|, measure
P on one copy (outcome s = +/-1), estimator X = (sum|c_P|) * sign(c_P) * s.
E[X] = F, and X^2 = (sum|c_P|)^2 deterministically, so
Var_DFE = (sum|c_P|)^2 - F^2 exactly (no simulation needed).
For the GHZ stabilizer projector: 2^n terms, |c_P| = 2^-n each, sum|c| = 1,
hence Var_DFE = 1 - F^2, identical to the coherent swap test. This bounds
the Route X claim: the measured 95x separation is against the *uniform*
shadow protocol, not against optimal measure-first estimation for this
known-target task. (True coherent-vs-any-measure-first separations, e.g.
Danaci et al. 2026, use unknown-state learning tasks where no such
decomposition is available a priori.)

Also fits the empirical shadow-variance scaling exponent from the probe
results (log2 var vs n, GHZ- and W unknowns).
"""
import json
import math
from pathlib import Path

import quantum_data_probe as Q

HERE = Path(__file__).resolve().parent
EPS, Z = Q.EPS, Q.Z


def main():
    probe = json.loads((HERE / "quantum_data_probe_results.json").read_text())
    rows = []
    for n in (4, 6, 8, 10, 12):
        coeffs = Q.pauli_decomp_ghz_projector(n)
        sum_abs_c = float(sum(abs(c) for _, c in coeffs))
        assert abs(sum_abs_c - 1.0) < 1e-9, (n, sum_abs_c)
        for unk in ("GHZ+", "GHZ-", "W"):
            pr = next(r for r in probe["rows"]
                      if r["n_qubits"] == n and r["unknown"] == unk)
            F = pr["F_exact"]
            var_dfe = sum_abs_c ** 2 - F * F
            n_dfe = Z * Z * var_dfe / EPS ** 2 if var_dfe > 0 else 1.0
            rows.append({
                "n_qubits": n, "unknown": unk, "F_exact": F,
                "sum_abs_c_GHZ_projector": sum_abs_c,
                "Var_DFE_single_shot": var_dfe, "N_DFE": n_dfe,
                "N_swap_coherent": pr["N_swap_coherent"],
                "N_pauli_shadow_uniform": pr["N_pauli_shadow"],
                "ratio_shadow_over_DFE": pr["N_pauli_shadow"] / max(n_dfe, 1e-12),
            })
            print(rows[-1])
    fits = {}
    for unk in ("GHZ-", "W"):
        pts = [(r["n_qubits"], math.log2(r["shadow_single_shot_var"]))
               for r in probe["rows"] if r["unknown"] == unk]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        slope = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x in xs)
        fits[unk] = {"log2_var_slope_per_qubit": slope,
                     "var_growth_factor_per_qubit": 2.0 ** slope}
        print(unk, fits[unk])
    out = HERE / "dfe_compare_results.json"
    out.write_text(json.dumps({"rows": rows, "scaling_fits": fits}, indent=1) + "\n",
                   encoding="utf-8", newline="\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
