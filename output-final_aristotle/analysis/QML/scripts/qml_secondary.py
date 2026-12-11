"""Secondary / exploratory paired comparisons at the primary level (GFN2-xTB), from results/qml_edges_primary.csv.gz.
Not part of the pre-registered primary family; reported with unadjusted p-values and labelled exploratory.
usage (from analysis/QML): python3 scripts/qml_secondary.py -> results/qml_secondary_tests.json"""
import os, json
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
T = pd.read_csv(os.path.join(RES, "qml_edges_primary.csv.gz"))
PAIRS = [("Q1_T2", "B5MF_T2"), ("Q1_T4", "B5MF_T4"), ("Q1_n500", "B5MF_n500"), ("Q1_n2000", "B5MF_n2000"),
         ("Q1_gridx", "B5MF_gridx"), ("Q1_T4", "B3"), ("Q1_T4", "B5WL"), ("Q1_T4", "B4"), ("Q1_n500", "B4_n500"),
         ("Q1_shots10000", "B0"), ("Q1_shots1000", "B0"), ("Q1_analog", "B0"), ("Q1_analog", "B5MF"), ("CTRL_shuffled", "B0"),
         ("CTRL_randfeat", "B0"), ("B5MF", "B0"), ("B5WL", "B4"), ("B3", "B5WL")]


def test(a, b, nperm=10000, seed=20260929):
    A = T[T.model == a].reset_index(drop=True); B = T[T.model == b].reset_index(drop=True)
    assert (A.i.values == B.i.values).all() and (A.k.values == B.k.values).all()
    g, inv = np.unique(A.graph.values, return_inverse=True)
    da = np.bincount(inv, weights=A.cert.astype(float) - B.cert.astype(float), minlength=len(g))
    rng = np.random.default_rng(seed)
    perm = (rng.choice([-1, 1], size=(nperm, len(g))) * da).sum(1)
    bs = da[rng.integers(0, len(g), size=(nperm, len(g)))].sum(1)
    return dict(cert_a=int(A.cert.sum()), cert_b=int(B.cert.sum()), wrong_a=int(A.wrong.sum()), wrong_b=int(B.wrong.sum()),
                diff=float(da.sum()), ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                p_perm_unadjusted=float((np.sum(np.abs(perm) >= abs(da.sum())) + 1) / (nperm + 1)))


OUT = {f"{a} vs {b}": test(a, b) for a, b in PAIRS}
json.dump(OUT, open(os.path.join(RES, "qml_secondary_tests.json"), "w"), indent=1)
for k, v in OUT.items():
    print(f"{k:28s} {v['cert_a']:4d} vs {v['cert_b']:4d}  diff {v['diff']:+.0f} CI {v['ci95']}  p={v['p_perm_unadjusted']:.4f}")
