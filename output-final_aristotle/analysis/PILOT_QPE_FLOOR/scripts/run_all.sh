#!/bin/bash
# cheap states: 4 parallel x 2 threads; expensive diatomics: 2 parallel x 4 threads
cd "$(dirname "$0")"
cheap="SiH2_S_bent SiH2_T_bent CH2_T_bent NH2+_S_bent NH2+_T_bent PH2+_S_bent PH2+_T_bent CH2_T_lin NH2+_T_lin BH2_D_bent BH2_D_lin NH_X3Sm NH_a1D BH_X1Sp BH_a3P AlH_X1Sp AlH_a3P CH2_T_at_S"
heavy="B2_X3Sgm B2_5Sum C2_X1Sgp C2_a3Pu C2_b3Sgm Si2_X3Sgm Si2_3Pu BN_3P BN_1Sp CN+_3P CN+_1Sp BeO_3P BeO_1Sp SiC_3P SiC_3Sm"
echo $cheap | tr ' ' '\n' | xargs -P 4 -I{} sh -c 'OMP_NUM_THREADS=2 python3 compute_state.py "{}" > ../results/logs/"{}".log 2>&1'
echo $heavy | tr ' ' '\n' | xargs -P 2 -I{} sh -c 'OMP_NUM_THREADS=4 python3 compute_state.py "{}" > ../results/logs/"{}".log 2>&1'
echo ALLDONE > ../results/logs/ALLDONE
