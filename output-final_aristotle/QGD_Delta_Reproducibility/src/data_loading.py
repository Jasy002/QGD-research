"""Data loading: the frozen QM9 table, the frozen formula split / certification graphs, the feature cache and the
stored per-molecule Δ-predictions.  Thin wrappers around the original code (``analysis/QML/scripts/qml_common.py``,
``frozen_b0.py``; ``analysis/STAGE1_AUDIT/scripts/audit_common.py``)."""
from __future__ import annotations

import os

import numpy as np

from utilities import add_upstream_to_syspath, repo_path

add_upstream_to_syspath()

LEVELS = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
MODELS_MAIN = ["B0", "Q1", "B5MF", "B5WL", "B4", "B3"]
_SETUP = None


def setup():
    """Frozen split, frozen certification graphs (edge table) and the frozen 8,000-molecule Δ-training subsample.
    Executes lines 1-457 of the frozen ``analysis/S1/scripts/s1_qm9.py`` verbatim (via ``frozen_b0.load``)."""
    global _SETUP
    if _SETUP is None:
        from qml_common import setup as _s
        _SETUP = _s()
    return _SETUP


def feature_cache():
    return np.load(os.path.join(repo_path("qml_data"), "features_ideal.npz"))


def stored_prediction(name: str, U: np.ndarray, N: int) -> np.ndarray:
    """(N, 4) matrix of stored per-molecule Δ-predictions (NaN outside the featurised universe U)."""
    g = np.full((N, len(LEVELS)), np.nan)
    g[U] = np.load(os.path.join(repo_path("qml_data"), f"preds_{name}.npz"))["g"]
    return g
