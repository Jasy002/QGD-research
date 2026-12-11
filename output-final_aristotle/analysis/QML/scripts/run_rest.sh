#!/bin/bash
# remaining QML-stage pipeline after `qml_main.py --stage models` (run from analysis/QML)
set -e
export PYTHONDONTWRITEBYTECODE=1
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 scripts/compute_features.py --noise
python3 scripts/qml_main.py --stage noise
python3 scripts/qml_main.py --stage gridcheck
python3 scripts/qml_main.py --stage family
python3 scripts/qml_external.py
python3 scripts/qml_eval.py
