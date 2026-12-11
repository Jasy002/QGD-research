# Block 03 - Dataset Integrity, Schema Validation and Data-Leakage Prevention
# Project root: C:\AristotleProjects\drug000_full\output-final_aristotle\
# Reproducibility package: C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\
#
# All code is read-only. No source files are modified.

import json
import os
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

# Paths
PROJECT_ROOT = Path(r"C:\AristotleProjects\drug000_full\output-final_aristotle")
REPRO_PKG = Path(r"C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2")

DATA_FILES = {
    "qm9_molecules_csv": PROJECT_ROOT / "analysis" / "E0" / "data" / "qm9_molecules.csv",
    "qm9_xtb_tblite_csv": PROJECT_ROOT / "analysis" / "S2" / "data" / "qm9_xtb_tblite.csv",
    "obs_B0": REPRO_PKG / "data" / "observations" / "a2_cert_B0.npz",
    "obs_Q1": REPRO_PKG / "data" / "observations" / "a2_cert_Q1.npz",
    "obs_B5MF": REPRO_PKG / "data" / "observations" / "a2_cert_B5MF.npz",
    "obs_B5WL": REPRO_PKG / "data" / "observations" / "a2_cert_B5WL.npz",
    "obs_B4": REPRO_PKG / "data" / "observations" / "a2_cert_B4.npz",
    "obs_B3": REPRO_PKG / "data" / "observations" / "a2_cert_B3.npz",
    "obs_CTRL_shuffled": REPRO_PKG / "data" / "observations" / "a2_cert_CTRL_shuffled.npz",
    "obs_CTRL_randfeat": REPRO_PKG / "data" / "observations" / "a2_cert_CTRL_randfeat.npz",
    "obs_Q1_shots1000": REPRO_PKG / "data" / "observations" / "a2_cert_Q1_shots1000.npz",
    "obs_Q1_shots10000": REPRO_PKG / "data" / "observations" / "a2_cert_Q1_shots10000.npz",
    "test_p1_edges_csv": REPRO_PKG / "data" / "metadata" / "a1_test_p1_edges.csv",
    "features_ideal_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "features_ideal.npz",
    "preds_Q1_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_Q1.npz",
    "preds_B3_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_B3.npz",
    "preds_B4_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_B4.npz",
    "preds_B5MF_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_B5MF.npz",
    "preds_B5WL_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_B5WL.npz",
    "preds_Q1_shots1000_npz": PROJECT_ROOT / "analysis" / "QML" / "data" / "preds_Q1_shots1000.npz",
}

EXPECTED_SCHEMAS = {
    "qm9_molecules_csv": [
        "index", "smiles", "chemformula", "can", "nC", "nH", "nN", "nO", "nF",
        "rings", "arom", "rotb", "hbd", "hba", "fsp3", "b1", "b2", "b3", "ba",
        "heavy", "scaffold", "family", "ref_AE", "ref_AE_unscaledZPE",
        "b_GFN2-xTB", "bU_GFN2-xTB", "b_PBE/SZ", "bU_PBE/SZ",
        "b_PBE/DZP", "bU_PBE/DZP",
        "b_B3LYP/TZP", "bU_B3LYP/TZP",
        "b_MP2/6-31G(d)", "b_CCSD(T)/6-31G(d)",
        "b_B3LYP/6-31G(2df,p)[G16]",
        "group_key", "split",
    ],
    "test_p1_edges_csv": ["lo", "hi", "formula"],
    "obs_npz": ["cert", "wrong", "cov", "graph", "inv", "dhat", "dref", "bound", "s", "i", "k"],
    "features_ideal_npz": ["U", "QGD", "MF", "WL", "MB", "B3", "b3idx", "nq"],
    "preds_npz": ["g"],
}

DATA_AVAILABILITY = {"available_files": {}, "missing_files": []}
for name, path in DATA_FILES.items():
    exists = path.exists()
    DATA_AVAILABILITY["available_files"][name] = {
        "path": str(path),
        "exists": exists,
        "size_bytes": path.stat().st_size if exists else None,
    }
    if not exists:
        DATA_AVAILABILITY["missing_files"].append(name)

schema_results = []
for name, path in DATA_FILES.items():
    if not path.exists():
        continue
    if name == "qm9_molecules_csv":
        df = pd.read_csv(path)
        actual_cols = list(df.columns)
        expected = EXPECTED_SCHEMAS["qm9_molecules_csv"]
        missing_cols = [c for c in expected if c not in actual_cols]
        extra_cols = [c for c in actual_cols if c not in expected]
        schema_results.append({
            "file": "qm9_molecules.csv",
            "schema": "qm9_molecules_csv",
            "rows": int(len(df)),
            "columns": len(actual_cols),
            "expected_columns": len(expected),
            "missing_columns": missing_cols,
            "extra_columns": extra_cols,
            "schema_match": len(missing_cols) == 0 and len(extra_cols) == 0,
        })
    elif name == "test_p1_edges_csv":
        df = pd.read_csv(path)
        actual_cols = list(df.columns)
        expected = EXPECTED_SCHEMAS["test_p1_edges_csv"]
        missing_cols = [c for c in expected if c not in actual_cols]
        extra_cols = [c for c in actual_cols if c not in expected]
        schema_results.append({
            "file": "a1_test_p1_edges.csv",
            "schema": "test_p1_edges_csv",
            "rows": int(len(df)),
            "columns": len(actual_cols),
            "expected_columns": len(expected),
            "missing_columns": missing_cols,
            "extra_columns": extra_cols,
            "schema_match": len(missing_cols) == 0 and len(extra_cols) == 0,
        })
    elif name.startswith("obs_"):
        obs = np.load(path, allow_pickle=True)
        actual_keys = list(obs.keys())
        expected = EXPECTED_SCHEMAS["obs_npz"]
        missing_keys = [k for k in expected if k not in actual_keys]
        extra_keys = [k for k in actual_keys if k not in expected]
        schema_results.append({
            "file": os.path.basename(str(path)),
            "schema": "obs_npz",
            "rows": int(len(obs["i"])),
            "expected_columns": len(expected),
            "missing_keys": missing_keys,
            "extra_keys": extra_keys,
            "schema_match": len(missing_keys) == 0 and len(extra_keys) == 0,
        })
    elif name == "features_ideal_npz":
        obs = np.load(path, allow_pickle=True)
        actual_keys = list(obs.keys())
        expected = EXPECTED_SCHEMAS["features_ideal_npz"]
        missing_keys = [k for k in expected if k not in actual_keys]
        extra_keys = [k for k in actual_keys if k not in expected]
        schema_results.append({
            "file": "features_ideal.npz",
            "schema": "features_ideal_npz",
            "rows": int(obs["U"].shape[0]),
            "expected_columns": len(expected),
            "missing_keys": missing_keys,
            "extra_keys": extra_keys,
            "schema_match": len(missing_keys) == 0 and len(extra_keys) == 0,
        })
    elif name.startswith("preds_"):
        obs = np.load(path, allow_pickle=True)
        actual_keys = list(obs.keys())
        expected = EXPECTED_SCHEMAS["preds_npz"]
        missing_keys = [k for k in expected if k not in actual_keys]
        extra_keys = [k for k in actual_keys if k not in expected]
        schema_results.append({
            "file": os.path.basename(str(path)),
            "schema": "preds_npz",
            "rows": int(obs["g"].shape[0]),
            "expected_columns": len(expected),
            "missing_keys": missing_keys,
            "extra_keys": extra_keys,
            "schema_match": len(missing_keys) == 0 and len(extra_keys) == 0,
        })

integrity_results = []
if DATA_FILES["qm9_molecules_csv"].exists():
    df = pd.read_csv(DATA_FILES["qm9_molecules_csv"])
    null_counts = df.isnull().sum()
    null_cols = {c: int(n) for c, n in null_counts.items() if n > 0}
    dup_index = int(df["index"].duplicated().sum()) if "index" in df.columns else None
    integrity_results.append({
        "file": "qm9_molecules.csv",
        "rows": int(len(df)),
        "columns": len(df.columns),
        "null_columns": null_cols,
        "total_null_cells": int(null_counts.sum()),
        "duplicate_index": dup_index,
    })

if DATA_FILES["test_p1_edges_csv"].exists():
    df = pd.read_csv(DATA_FILES["test_p1_edges_csv"])
    null_counts = df.isnull().sum()
    null_cols = {c: int(n) for c, n in null_counts.items() if n > 0}
    dup_edges = int(df.duplicated(subset=["lo", "hi"]).sum())
    self_loops = int((df["lo"] == df["hi"]).sum())
    integrity_results.append({
        "file": "a1_test_p1_edges.csv",
        "rows": int(len(df)),
        "null_columns": null_cols,
        "total_null_cells": int(null_counts.sum()),
        "duplicate_edges": dup_edges,
        "self_loops": self_loops,
    })

for name in ["obs_B0", "obs_Q1", "obs_B5MF", "obs_B5WL", "obs_B4", "obs_B3",
             "obs_CTRL_shuffled", "obs_CTRL_randfeat", "obs_Q1_shots1000", "obs_Q1_shots10000"]:
    if name not in DATA_FILES or not DATA_FILES[name].exists():
        continue
    obs = np.load(DATA_FILES[name], allow_pickle=True)
    n = len(obs["i"])
    null_counts = {}
    for k in ["cert", "wrong", "cov", "dhat", "dref", "bound", "s", "i", "k"]:
        if k in obs:
            arr = obs[k]
            null_counts[k] = int(np.isnan(arr).sum()) if arr.dtype.kind == "f" else 0
    integrity_results.append({
        "file": os.path.basename(str(DATA_FILES[name])),
        "rows": int(n),
        "null_counts": null_counts,
        "total_null_cells": sum(null_counts.values()),
    })

if DATA_FILES["features_ideal_npz"].exists():
    fc = np.load(DATA_FILES["features_ideal_npz"], allow_pickle=True)
    null_counts = {}
    for k in ["QGD", "MF", "WL", "MB", "B3"]:
        if k in fc:
            arr = fc[k]
            null_counts[k] = int(np.isnan(arr).sum()) if arr.dtype.kind == "f" else 0
    integrity_results.append({
        "file": "features_ideal.npz",
        "rows": int(fc["U"].shape[0]),
        "null_counts": null_counts,
        "total_null_cells": sum(null_counts.values()),
    })

for name in ["preds_Q1_npz", "preds_B3_npz", "preds_B4_npz", "preds_B5MF_npz",
             "preds_B5WL_npz", "preds_Q1_shots1000_npz"]:
    if name not in DATA_FILES or not DATA_FILES[name].exists():
        continue
    obs = np.load(DATA_FILES[name], allow_pickle=True)
    arr = obs["g"]
    null_counts = int(np.isnan(arr).sum())
    integrity_results.append({
        "file": os.path.basename(str(DATA_FILES[name])),
        "rows": int(arr.shape[0]),
        "columns": int(arr.shape[1]) if arr.ndim == 2 else 1,
        "null_counts": {"g": null_counts},
        "total_null_cells": null_counts,
    })

# Step 4: Train/validation/test split verification
split_results = {}
if DATA_FILES["qm9_molecules_csv"].exists():
    df = pd.read_csv(DATA_FILES["qm9_molecules_csv"], usecols=["index", "split", "chemformula"])
    split_counts = df["split"].value_counts().to_dict()
    split_results["qm9_molecules_csv"] = {
        "rows": int(len(df)),
        "split_counts": split_counts,
        "null_split": int(df["split"].isna().sum()),
    }

    df_full = pd.read_csv(qm9_path, usecols=["index", "chemformula", "split"])
    formula_by_split = df_full.groupby("split")["chemformula"].apply(set).to_dict()
    splits_list = list(formula_by_split.keys())
    formula_overlaps = {}
    for i, s1 in enumerate(splits_list):
        for s2 in splits_list[i + 1:]:
            overlap = formula_by_split[s1] & formula_by_split[s2]
            if overlap:
                formula_overlaps[f"{s1}_vs_{s2}"] = len(overlap)

    split_results["formula_disjointness"] = {
        "splits": splits_list,
        "formula_counts_per_split": {s: len(formula_by_split[s]) for s in splits_list},
        "formula_overlaps": formula_overlaps,
        "all_disjoint": len(formula_overlaps) == 0,
    }

# Step 5: Leakage checks
leakage_results = {}
if DATA_FILES["qm9_molecules_csv"].exists():
    df = pd.read_csv(DATA_FILES["qm9_molecules_csv"], usecols=["index", "split"])
    split_mols = {}
    for s in df["split"].unique():
        split_mols[s] = set(df[df["split"] == s]["index"].tolist())

    mol_overlaps = {}
    splits_list = list(split_mols.keys())
    for i, s1 in enumerate(splits_list):
        for s2 in splits_list[i + 1:]:
            overlap = split_mols[s1] & split_mols[s2]
            if overlap:
                mol_overlaps[f"{s1}_vs_{s2}"] = len(overlap)

    leakage_results["molecule_overlap"] = {
        "splits": splits_list,
        "molecule_counts_per_split": {s: len(split_mols[s]) for s in splits_list},
        "molecule_overlaps": mol_overlaps,
        "all_disjoint": len(mol_overlaps) == 0,
    }

if DATA_FILES["test_p1_edges_csv"].exists() and DATA_FILES["qm9_molecules_csv"].exists():
    te_df = pd.read_csv(DATA_FILES["test_p1_edges_csv"])
    qm9_df = pd.read_csv(qm9_path, usecols=["index", "split"])
    test_mols = set(te_df["lo"].tolist()) | set(te_df["hi"].tolist())
    train_mols = set(qm9_df[qm9_df["split"] == "TRAIN"]["index"].tolist()) if "TRAIN" in qm9_df["split"].values else set()
    cal_mols = set(qm9_df[qm9_df["split"] == "CAL"]["index"].tolist()) if "CAL" in qm9_df["split"].values else set()
    test_mols_qm9 = set(qm9_df[qm9_df["split"] == "TEST"]["index"].tolist()) if "TEST" in qm9_df["split"].values else set()

    train_overlap = test_mols & train_mols
    cal_overlap = test_mols & cal_mols

    leakage_results["test_molecule_overlap"] = {
        "test_molecules": len(test_mols),
        "train_molecules": len(train_mols),
        "cal_molecules": len(cal_mols),
        "test_molecules_in_qm9_test": len(test_mols & test_mols_qm9),
        "test_mol_in_train": len(train_overlap),
        "test_mol_in_cal": len(cal_overlap),
        "train_leakage": len(train_overlap) > 0,
        "cal_leakage": len(cal_overlap) > 0,
    }

# Step 6: Checkability summary
checkability = {
    "checks_possible": [
        "schema validation of bundled .npz observation files",
        "schema validation of qm9_molecules.csv",
        "schema validation of a1_test_p1_edges.csv",
        "missing value check on bundled CSV/npz files",
        "duplicate index/edge check",
        "formula-level split disjointness (from qm9_molecules.csv split column)",
        "molecule-level overlap between train/cal/test splits",
        "test edge molecule overlap with train/cal molecules",
    ],
    "checks_not_possible": [
        "raw QM9/MultiXC-QM9 CSV regeneration (not bundled)",
        "feature cache regeneration (features_ideal.npz is bundled but source code not)",
        "full Stage-2 pipeline rerun (needs features_s2.npz not bundled)",
        "conformal bound derivation from scratch (bound values are stored, not derived)",
        "full end-to-end manuscript regeneration",
    ],
    "reason": "Raw upstream datasets and feature/prediction caches required for full reproduction are not bundled in the reproducibility package.",
}

report = {
    "block": "QGD_DELTA_EXTENDED_block03_dataset_integrity",
    "project_root": str(PROJECT_ROOT),
    "repro_package_root": str(REPRO_PKG),
    "data_availability": DATA_AVAILABILITY,
    "schema_results": schema_results,
    "integrity_results": integrity_results,
    "split_results": split_results,
    "leakage_results": leakage_results,
    "checkability": checkability,
}

out_dir = PROJECT_ROOT / "QGD_DELTA_EXTENDED" / "results"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "block03_dataset_integrity_report.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2, default=str)

print("Report saved to:", out_path)
print("Integrity results:", len(integrity_results), "files checked")
print(f"Schema checks passed: {sum(1 for r in schema_results if r['schema_match'])}/{len(schema_results)}")
print(f"Split disjointness: {split_results.get('formula_disjointness', {}).get('all_disjoint', 'N/A')}")