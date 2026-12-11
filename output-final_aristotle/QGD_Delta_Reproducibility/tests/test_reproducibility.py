"""Generated outputs agree with the frozen scientific record; data checksums; finite-shot setups kept separate."""
import json
import os
import subprocess
import sys

import pytest

PKG = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))


def J(*p):
    return json.load(open(os.path.join(PKG, "results", *p)))


def test_main_results_all_checks_pass():
    M = J("main_results", "main_results.json")
    assert M["all_checks_pass"] and M["n_checks"] >= 200
    assert all(c["match"] for c in M["checks"])
    r = M["correlation_Q1_MF"]
    assert round(r["molecule_pearson"], 2) == 0.85 and r["n_molecules"] == 2749
    assert round(r["pair_pearson"], 2) == 0.73 and r["n_pairs"] == 1534


def test_stage2_record():
    S = J("stage2", "stage2_summary.json")
    assert S["all_checks_pass"] and all(c["match"] for c in S["checks"])
    assert S["n_files"] >= 20


def test_finite_shot_setups_separate():
    A = J("finite_shot", "finite_shot_setupA.json")
    B = J("finite_shot", "finite_shot_setupB.json")
    assert A["all_checks_pass"] and B["all_checks_pass"]
    assert A["n_realisations"] == 10 and round(A["mean"], 1) == 242.9 and round(A["sd"], 1) == 26.0
    assert "DO_NOT_POOL_WITH" in A and "DO_NOT_POOL_WITH" in B
    assert A["source"] != B["source"]


def test_controls_record():
    C = J("controls", "controls.json")
    assert C["all_checks_pass"] and all(c["match"] for c in C["checks"])


def test_tables_generated_from_results():
    t2 = open(os.path.join(PKG, "tables", "table2_main_certification.md")).read()
    assert "| 287 |" in t2.replace("  ", " ") or " 287 " in t2
    assert "4.39e-06" in t2 and "0.0005" in t2


def test_data_checksums():
    r = subprocess.run([sys.executable, os.path.join(PKG, "scripts", "make_data_manifest.py"), "--verify"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:]


def test_no_forbidden_wording_in_tables():
    """None of the three forbidden phrases appears in any generated table."""
    for f in os.listdir(os.path.join(PKG, "tables")):
        for line in open(os.path.join(PKG, "tables", f)).read().lower().splitlines():
            assert "quantum advantage" not in line, (f, line)
            assert "molecular-pair representation" not in line
            assert "pre-registered" not in line and "preregistered" not in line
