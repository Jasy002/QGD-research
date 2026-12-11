"""Compute and cache all molecular representations used in the QML stage (no target values are touched here).
usage (from analysis/QML): python3 scripts/compute_features.py [--noise]
outputs: data/features_ideal.npz  (QGD ideal, mean-field, WL, Morgan bits, B3 descriptors, index arrays)
         data/features_noise.npz  (--noise: finite-shot and noisy-analog QGD features on sub + edge molecules)"""
import os, sys, time, json
import numpy as np
from multiprocessing import Pool
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qml_common import setup, DATA, QSEED  # noqa: E402
import qgd  # noqa: E402

C = setup()
ns = C["ns"]; d = ns["d"]
CAN = d.can.values
os.makedirs(DATA, exist_ok=True)


def f_qgd(i):
    return qgd.qgd_features(CAN[i]).astype(np.float32)


def f_mf(i):
    return qgd.mf_features(CAN[i]).astype(np.float32)


def f_noise(args):
    i, mode = args
    rng = np.random.default_rng([QSEED, int(i), hash(mode) % 100000])
    if mode.startswith("shots"):
        return qgd.qgd_features(CAN[i], shots=int(mode[5:]), rng=rng).astype(np.float32)
    if mode == "analog":  # 1000 shots + 2% readout flips + 5% quasi-static parameter noise (5 realisations)
        return qgd.qgd_features(CAN[i], shots=1000, readout=0.02, param_noise=0.05, n_real=5, rng=rng).astype(np.float32)
    raise ValueError(mode)


def wl_labels(i, h=3):
    """Weisfeiler-Lehman subtree labels (h iterations) of the same labelled, bond-order-weighted heavy-atom graph"""
    els, nh, edges = qgd.mol_graph(CAN[i])
    n = len(els)
    nb = [[] for _ in range(n)]
    for u, v, w in edges:
        nb[u].append((v, w)); nb[v].append((u, w))
    lab = [f"{e}{int(k)}" for e, k in zip(els, nh)]
    allab = list(lab)
    for _ in range(h):
        lab = [lab[u] + "(" + ",".join(sorted(f"{w}:{lab[v]}" for v, w in nb[u])) + ")" for u in range(n)]
        allab += lab
    return allab


def f_b3(i):
    from rdkit import Chem
    from rdkit.Chem import Descriptors, rdFingerprintGenerator
    m = Chem.MolFromSmiles(CAN[i])
    desc = np.array(list(Descriptors.CalcMolDescriptors(m).values()), float)
    g = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=1024)
    cnt = np.array(g.GetCountFingerprintAsNumPy(m), float)
    return np.r_[desc, cnt].astype(np.float32)


if __name__ == "__main__":
    U = C["universe"]
    if "--noise" in sys.argv:
        idx = np.unique(np.r_[C["sub"], C["tr_edge_mol"], C["ca_edge_mol"], C["te_edge_mol"]])
        out = dict(idx=idx)
        with Pool(8) as p:
            for mode in ("shots100", "shots1000", "shots10000", "analog"):
                t = time.time()
                out[mode] = np.array(p.map(f_noise, [(i, mode) for i in idx], chunksize=64))
                out["sec_" + mode] = time.time() - t
                print(mode, out["sec_" + mode], flush=True)
        np.savez_compressed(os.path.join(DATA, "features_noise.npz"), **out)
        sys.exit(0)
    T = {}
    with Pool(8) as p:
        t = time.time(); QG = np.array(p.map(f_qgd, U, chunksize=64)); T["qgd_s"] = time.time() - t; print("qgd", T, flush=True)
        t = time.time(); MF = np.array(p.map(f_mf, U, chunksize=64)); T["mf_s"] = time.time() - t; print("mf", T, flush=True)
        t = time.time(); WLL = p.map(wl_labels, U, chunksize=64); T["wl_s"] = time.time() - t
        b3idx = np.unique(np.r_[C["train_idx"], U])
        t = time.time(); B3 = np.array(p.map(f_b3, b3idx, chunksize=64)); T["b3_s"] = time.time() - t; print("b3", T, flush=True)
    pos = {m: j for j, m in enumerate(U)}
    vocab = {}
    for i in C["sub"]:
        for l in WLL[pos[i]]:
            vocab.setdefault(l, len(vocab))
    WL = np.zeros((len(U), len(vocab)), np.float32)
    for j, labs in enumerate(WLL):
        for l in labs:
            if l in vocab:
                WL[j, vocab[l]] += 1
    MB = np.array([np.array(list(ns["FP"][i]), np.uint8) for i in U])
    nq = np.array([len(qgd.mol_graph(CAN[i])[0]) for i in U])
    np.savez_compressed(os.path.join(DATA, "features_ideal.npz"), U=U, QGD=QG, MF=MF, WL=WL, MB=MB, B3=B3, b3idx=b3idx, nq=nq)
    json.dump(dict(T, n_universe=int(len(U)), n_wl_vocab=len(vocab), n_b3=int(len(b3idx)), b3_dim=int(B3.shape[1])),
              open(os.path.join(DATA, "features_timing.json"), "w"), indent=1)
    print("done", T)
