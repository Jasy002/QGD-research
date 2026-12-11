#!/bin/bash
# Q1-017 adaptation of analysis/STAGE1_AUDIT/scripts/run_pipeline_clean_clone.sh
# ONLY change: after cloning, cd into output-final_aristotle/analysis/QML
# (the repository root is drug000_full; the QML stage lives one level down).
# Everything else is identical to the original script.
set -e
RUN=$1
export PYTHONDONTWRITEBYTECODE=1
rm -rf $RUN && git clone -q "${2:-$(git rev-parse --show-toplevel)}" $RUN
cd $RUN/output-final_aristotle/analysis/QML
rm -f data/preds_meta.json   # regenerate from scratch (tracked copy would otherwise be appended to)
T0=$(date +%s)
step(){ local s=$(date +%s); echo "== $* (start $(date -Is))"; "$@"; echo "== done $* in $(( $(date +%s)-s )) s"; }
step python3 scripts/verify_frozen.py
step python3 scripts/compute_features.py
step python3 scripts/qml_main.py --stage models
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 step python3 scripts/compute_features.py --noise
step python3 scripts/qml_main.py --stage noise
step python3 scripts/qml_main.py --stage gridcheck
step python3 scripts/qml_main.py --stage family
step python3 scripts/qml_external.py
step python3 scripts/qml_eval.py
step python3 scripts/qml_secondary.py
step python3 scripts/qml_kernel_audit.py
python3 scripts/check_ledger.py || echo "LEDGER CHECK FAILED"
echo "TOTAL $(( $(date +%s)-T0 )) s"
