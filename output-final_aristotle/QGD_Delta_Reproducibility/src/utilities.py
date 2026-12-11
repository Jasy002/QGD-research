"""Shared utilities for the QGD-Δ reproducibility package.

The package is a *driver* around the original, validated research code in the enclosing repository
(``analysis/``).  It never edits that code and never writes into ``analysis/``; every output goes to
``QGD_Delta_Reproducibility/results``, ``tables`` or ``figures``.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import sys

import yaml

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

PKG = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CONFIG = yaml.safe_load(open(os.path.join(PKG, "config", "main_config.yaml")))
SEEDS = yaml.safe_load(open(os.path.join(PKG, "config", "seeds.yaml")))
REPO = os.path.normpath(os.path.join(PKG, CONFIG["repo_root"]))
RESULTS = os.path.join(PKG, "results")
TABLES = os.path.join(PKG, "tables")
FIGURES = os.path.join(PKG, "figures")


def repo_path(key_or_rel: str) -> str:
    """Absolute path of a configured repository path (key of ``paths``) or of a repo-relative path."""
    rel = CONFIG["paths"].get(key_or_rel, key_or_rel)
    return os.path.join(REPO, rel)


def add_upstream_to_syspath() -> None:
    """Make the original modules importable (qgd, krr, qml_common, frozen_b0, audit_common, krr_runner, s2_*)."""
    for key in ("qml_scripts", "stage1_scripts"):
        p = repo_path(key)
        if p not in sys.path:
            sys.path.insert(0, p)


def sha256_file(path: str, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def environment() -> dict:
    import numpy, scipy, pandas, sklearn
    env = dict(python=platform.python_version(), numpy=numpy.__version__, scipy=scipy.__version__,
               pandas=pandas.__version__, sklearn=sklearn.__version__, platform=platform.platform())
    try:
        from rdkit import rdBase
        env["rdkit"] = rdBase.rdkitVersion
    except Exception:  # pragma: no cover
        env["rdkit"] = None
    return env


def dump_json(obj, *parts) -> str:
    path = os.path.join(RESULTS, *parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, default=_default)
    return path


def load_json(path: str):
    with open(path) as f:
        return json.load(f)


def _default(o):
    import numpy as np
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return str(o)


def check(name: str, observed, expected, tol: float = 0.0) -> dict:
    """Record a reproduction check (exact for integers, |obs-exp| <= tol for floats)."""
    if isinstance(expected, (list, tuple)):
        ok = len(observed) == len(expected) and all(abs(float(a) - float(b)) <= tol for a, b in zip(observed, expected))
    else:
        ok = abs(float(observed) - float(expected)) <= tol
    return dict(check=name, observed=observed, expected=expected, tol=tol, match=bool(ok))
