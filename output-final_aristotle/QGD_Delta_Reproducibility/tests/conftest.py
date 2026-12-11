"""Shared fixtures. Tests marked ``slow`` rebuild the frozen split from the raw QM9 table (~1-2 min once per session)."""
import os
import sys

import pytest

sys.dont_write_bytecode = True
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
sys.path.insert(0, SRC)


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: rebuilds the frozen split / certification graphs from the raw data")


@pytest.fixture(scope="session")
def frozen():
    import numpy as np
    from data_loading import LEVELS, feature_cache, setup
    C = setup()
    ns = C["ns"]
    d, por = ns["d"], ns["por"]
    BC = {lv: ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0] for lv in LEVELS}
    return dict(C=C, BC=BC, U=feature_cache()["U"], N=len(d), np=np)
