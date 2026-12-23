# CQN census — headline results (see census_results.json for full record)

- Full-sample floors cov90 (pilot cross-check): CASCI_Q=5.3109, NEVPT2_C=1.7934, CCSD(T)=1.4475 kcal/mol
- Full-sample floors cov95: CASCI_Q=6.6462, NEVPT2_C=2.1556, CCSD(T)=2.7480
- **Primary (LOO cov95, NEVPT2): A*_lo=0, A*=0, A*_hi=0 of 20**
- phi_lo=0.000 CP95=(0.0, 0.1684334709830853), phi_hi=0.000 CP95=(0.0, 0.1684334709830853)
- LOO quantum-floor coverage: 0.950 CP95=(0.7512672372279723, 0.9987349105020502)
- Sensitivity cov90: A*_lo=0, A*=0, A*_hi=0
- Sensitivity CCSD(T) comparator: A*_lo=0, A*=0, A*_hi=0 (n=19)
- Nested resplits (200, cov90): mean eval coverage=0.933; frac reps phi_lo>0: 0.000; frac reps phi_hi>0: 0.000
- Family transfer (quantum, cov90; cov95 floors are infinite at n=9-11): hyd->dia=1.000 (floor 6.646), dia->hyd=0.636 (floor 4.944)
- Band inclusions A*_lo ⊆ A* ⊆ A*_hi verified per decision: True (primary and cov90).
- Mondrian exploratory (per-superfamily LOO cov0.90 floors): A*_lo=0, A*=0, A*_hi=0 of 20
- Quantum-model sensitivity (LOO cov95 counts lo/star/hi): CASSCF_C=0/0/0 (n=20); CASSCF_M=0/0/0 (n=20); NEVPT2_Q=0/0/0 (n=11)
- Calibration bootstrap cov95 quantum floor: median 6.65 [p2.5 4.95, p97.5 6.65]; LOO floor range [5.31, 6.65]
- Floor-scaling (x lambda on bhat) star counts: 0.25:0, 0.5:0, 0.75:0, 1.0:0, 1.5:0, 2.0:0
- Epsilon budget: census floor-limited (cov95) 7/20 vs pilot 6/20 (cov90); mean |eps diff| = 0.612 kcal/mol
- SSE17 secondary (exploratory, classical only, n=17): cov0.90 floors CCSD(T)=3.50, CASPT2=7.30, max|dev| CCSD(T)=3.50 kcal/mol; margins 3.0–74.5; no phi (no quantum errors)
