"""Loads the FROZEN Stage-1 pipeline (analysis/S1/scripts/s1_qm9.py) without modifying it.
Lines 1-457 of the frozen script (data loading, frozen formula split, frozen graph rule, frozen B0 `evaluate`)
are executed verbatim in final mode; the frozen main loop (lines >= 458) is NOT executed.
The namespace returned exposes: d, por, form, EDGES, FEATURES, BOND, correct, evaluate, masks, cert_wrong, conf_quantile, ...
"""
import os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
S1DIR = os.path.normpath(os.path.join(HERE, "..", "..", "S1"))
S1SRC = os.path.join(S1DIR, "scripts", "s1_qm9.py")
FROZEN_S1_SHA256 = None  # filled at load time and logged


def load():
    src = open(S1SRC).read()
    lines = src.splitlines(keepends=True)
    cut = next(i for i, l in enumerate(lines) if l.startswith("RESULT = dict("))
    code = "".join(lines[:cut])
    ns = {"__file__": S1SRC, "__name__": "frozen_s1"}
    old_argv, old_cwd = sys.argv, os.getcwd()
    sys.argv = ["s1_qm9.py", "--final"]
    os.chdir(S1DIR)
    try:
        exec(compile(code, S1SRC, "exec"), ns)
    finally:
        sys.argv = old_argv
        os.chdir(old_cwd)
    ns["S1_SHA256"] = hashlib.sha256(src.encode()).hexdigest()
    ns["S1_LINES_EXECUTED"] = cut
    return ns
