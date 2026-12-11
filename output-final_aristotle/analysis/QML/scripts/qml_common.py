"""Shared definitions for the QML stage (QML_PROTOCOL.md). Loads the frozen S1 namespace and fixes molecule sets."""
import os, sys, hashlib
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import frozen_b0  # noqa: E402

QROOT = os.path.normpath(os.path.join(HERE, ".."))
DATA = os.path.join(QROOT, "data")
RES = os.path.join(QROOT, "results")
QSEED = 20260929          # QML-stage seed (the frozen split keeps its own seed 20260928)
NSUB = 8000               # matched kernel training subsample (TRAIN molecules only)
NFOLD = 5
LEVELS = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
PRIMARY_LEVEL = "GFN2-xTB"


def hbit(s, mod):
    return int(hashlib.sha256(s.encode()).hexdigest()[:8], 16) % mod


def setup():
    ns = frozen_b0.load()
    E, por, form = ns["EDGES"], ns["por"], ns["form"]
    P1 = E.type.values == "P1"
    m_tr = P1 & (E["pop"].values == "mainTRAIN")
    m_ca = P1 & (E["pop"].values == "mainCAL")
    m_te = P1 & (E["pop"].values == "mainTEST")
    train_idx = np.where(por == "TRAIN")[0]
    rng = np.random.default_rng(QSEED)
    sub = np.sort(rng.choice(train_idx, NSUB, replace=False))
    tr_edge_mol = np.unique(np.r_[E.i.values[m_tr], E.k.values[m_tr]])
    te_edge_mol = np.unique(np.r_[E.i.values[m_te], E.k.values[m_te]])
    ca_edge_mol = np.unique(np.r_[E.i.values[m_ca], E.k.values[m_ca]])
    cal_mol = np.where(por == "CAL")[0]
    universe = np.unique(np.r_[sub, tr_edge_mol, cal_mol, te_edge_mol])
    # formula-grouped folds over TRAIN formulas (for CV tuning and cross-fitting)
    fold = np.array([hbit(f"{QSEED}|fold|{f}", NFOLD) for f in form])
    return dict(ns=ns, E=E, m_tr=m_tr, m_ca=m_ca, m_te=m_te, sub=sub, tr_edge_mol=tr_edge_mol,
                te_edge_mol=te_edge_mol, ca_edge_mol=ca_edge_mol, cal_mol=cal_mol, universe=universe,
                train_idx=train_idx, fold=fold)


WL_MIN_DF = 5  # computational deviation (QML_PROTOCOL.md section 9): WL labels kept if present in >= 5 subsample molecules


def wl_keep(WL, sub_rows):
    return (WL[sub_rows] > 0).sum(0) >= WL_MIN_DF
