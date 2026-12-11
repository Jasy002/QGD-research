"""Finite-shot analysis, setups A and B (this module).  THE SETUPS ANSWER DIFFERENT QUESTIONS — NEVER POOL THEM.

A third setup, C (Stage-2 FS2: each of the 20 Stage-2 training draws deployed on one 1,000-shot realisation), is
read from the Stage-2 records by ``scripts/extract_stage2_supplementary.py`` and is not handled here.

Setup A  (Stage-1 audit, ``analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py``):
    QGD features of every training and edge molecule are replaced by one 1,000-shot multinomial realisation per time
    point; the Δ-model is TRAINED AND DEPLOYED on shot features (hyper-parameters fixed at the recorded exact-feature
    selection m = 0.25, λ = 0.01); 10 seeded realisations, seeds default_rng([20260929, i, 7000 + rep, 1000]).
    Reported: 242.9 ± 26.0 certificates.

Setup B  (Stage 2 FS1, ``analysis/STAGE2/scripts/s2_shots_fs1.py``):
    the recorded model TRAINED ON EXACT features is DEPLOYED on shot features of every edge molecule; 20 seeded
    realisations at 1,000 shots (and 10 at 10,000 shots), seeds default_rng([20261001, 3, shots, rep, i]).
    Only KRR training uses exact features; TRAIN-edge cross-fits, CAL edges and TEST edges all use the shot features
    of the same realisation.  Reported: 19.15 ± 7.8 certificates at 1,000 shots (383/20), 58 of 383 certificates
    wrong (15.1 %).

Shot sampling itself is the original ``qgd.sample_probs`` (multinomial counts → empirical distribution)."""
from __future__ import annotations

import numpy as np

from utilities import add_upstream_to_syspath, load_json, repo_path

add_upstream_to_syspath()
from qgd import sample_probs  # noqa: E402,F401

SETUP_A_FILE = "analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json"
SETUP_B_FILE = "analysis/STAGE2/results/s2_fs1_recorded_model_shots.json"


def setup_a():
    J = load_json(repo_path(SETUP_A_FILE))
    c = np.array([r["n_cert"] for r in J["repeats"]])
    w = np.array([r["n_wrong"] for r in J["repeats"]])
    return dict(setup="A: trained AND deployed on 1,000-shot features", source=SETUP_A_FILE, shots=J["shots"],
                n_realisations=int(len(c)), per_run_cert=c.tolist(), per_run_wrong=w.tolist(),
                mean=float(c.mean()), sd=float(c.std(ddof=1)), min=int(c.min()), max=int(c.max()),
                wrong_total=int(w.sum()), wrong_rate=float(w.sum() / c.sum()),
                t_ci95=[float(c.mean() - 2.262 * c.std(ddof=1) / np.sqrt(len(c))), float(c.mean() + 2.262 * c.std(ddof=1) / np.sqrt(len(c)))],
                n_below_B0=int((c < 287).sum()), historical_unseeded_single_draw=J["reproduce_stored"]["n_cert"])


def setup_b():
    J = load_json(repo_path(SETUP_B_FILE))
    out = dict(setup="B: trained on EXACT features, deployed on shot features", source=SETUP_B_FILE,
               noiseless_same_code_path=J["noiseless"]["n_cert"], by_shots={})
    for shots in (1000, 10000):
        runs = [r for r in J["runs"] if r["shots"] == shots]
        c = np.array([r["n_cert"] for r in runs]); w = np.array([r["n_wrong"] for r in runs])
        out["by_shots"][str(shots)] = dict(n_realisations=int(len(c)), per_run_cert=c.tolist(), per_run_wrong=w.tolist(),
                                           mean=float(c.mean()), sd=float(c.std(ddof=1)), min=int(c.min()), max=int(c.max()),
                                           wrong_total=int(w.sum()), wrong_rate=float(w.sum() / c.sum()),
                                           mean_graph_coverage=float(np.mean([r["graph_coverage"] for r in runs])))
    return out
