"""Classical baselines and the shared kernel-ridge machinery (re-exports; no re-implementation).

* KRR with formula-grouped 5-fold CV tuning, identical for Q1, B5-MF, B5-WL, B4: ``analysis/QML/scripts/krr.py``.
* Single-target runner used by the Stage-1 audit (refits from cached features): ``analysis/STAGE1_AUDIT/scripts/krr_runner.py``.
* WL labels, B3 descriptors: ``analysis/QML/scripts/compute_features.py`` (``wl_labels``, ``f_b3``).
* B3 gradient boosting: ``analysis/QML/scripts/qml_main.py::run_b3`` (HistGradientBoostingRegressor(max_iter=600,
  learning_rate=0.1, max_leaf_nodes=63, early_stopping=True, validation_fraction=0.1, random_state=20260929)),
  trained on ALL 34,610 TRAIN molecules (≈4.3× the 8,000-molecule kernel budget)."""
from utilities import add_upstream_to_syspath

add_upstream_to_syspath()
from krr import Rep, fit_predict, tune, GAMMA_MULT, LAMBDAS, TANI_POW  # noqa: E402,F401
from krr_runner import run_single  # noqa: E402,F401

B3_HYPERPARAMETERS = dict(max_iter=600, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
                          validation_fraction=0.1, random_state=20260929)
B3_N_TRAIN = 34610
KERNEL_N_TRAIN = 8000
