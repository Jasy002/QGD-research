"""Write data/checksums.txt (sha256) and data/data_manifest.csv for every data / cache file the package reads.

usage (from QGD_Delta_Reproducibility/):  python scripts/make_data_manifest.py [--verify]
  --verify   recompute hashes and compare with data/checksums.txt (exit code 1 on any mismatch or missing file)
"""
import argparse
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
REPO = os.path.dirname(PKG)

# (path relative to repo root, role, produced_by, distributable)
FILES = [
    ("analysis/E0/data/qm9_molecules.csv", "per-molecule QM9 table: SMILES, formula, electronic G4(MP2) reference AE, "
     "approximate-level errors (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP)", "analysis/E0/scripts/prep_qm9.py from "
     "MultiXC-QM9 (figshare 20936530) + QM9-G4(MP2) (figshare 7951892)", "derived from public CC-BY data; see data/README.md"),
    ("analysis/S2/data/qm9_xtb_tblite.csv", "independent GFN2-xTB recomputation (tblite) used only for the 0.0016 kcal/mol "
     "level-identity check", "analysis/S2 classical stage", "yes"),
    ("analysis/QML/data/features_ideal.npz", "exact (statevector) QGD and mean-field features, 144-d per molecule",
     "analysis/QML/scripts/compute_features.py", "yes (regenerable)"),
    ("analysis/QML/data/features_noise.npz", "finite-shot / noise feature cache (historical setup-A arm)",
     "analysis/QML/scripts/compute_features.py", "yes (regenerable except salted-hash seed)"),
    ("analysis/QML/data/preds_meta.json", "selected hyper-parameters and metadata of every stored Δ-model",
     "analysis/QML/scripts/qml_main.py", "yes"),
]
for m in ["B3", "B4", "B5MF", "B5WL", "CTRL_randfeat", "CTRL_shuffled", "Q1", "Q1_shots1000"]:
    FILES.append((f"analysis/QML/data/preds_{m}.npz", f"stored per-molecule Δ-predictions of model {m} (all four levels)",
                  "analysis/QML/scripts/qml_main.py", "yes (regenerable)"))
FILES += [
    ("analysis/QML/results/qml_results.json", "recorded frozen evaluation (reference for all main-result checks)",
     "analysis/QML/scripts/qml_eval.py", "yes"),
    ("analysis/QML/results/qml_external.json", "recorded external X1/X2 evaluation", "analysis/QML/scripts", "yes"),
    ("analysis/S1/results/s1_qm9_final.json", "recorded frozen certifier output", "analysis/S1/scripts/s1_qm9.py", "yes"),
    ("analysis/STAGE1_AUDIT/results/a2_independent_certification.json", "independent decision-layer re-implementation",
     "analysis/STAGE1_AUDIT/scripts/a2_independent_certification.py", "yes"),
    ("analysis/STAGE1_AUDIT/results/a3_statistics.json", "high-resolution tests (1e6 sign flips, 1e5 bootstrap)",
     "analysis/STAGE1_AUDIT/scripts/a3_statistics.py", "yes"),
    ("analysis/STAGE1_AUDIT/results/a3b_resplit.json", "200 CAL/TEST re-splits", "analysis/STAGE1_AUDIT/scripts/a3b_resplit.py", "yes"),
    ("analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json", "finite-shot setup A (10 seeded runs)",
     "analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py", "yes"),
    ("analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json", "7 training-subsample redraws",
     "analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py", "yes"),
    ("analysis/STAGE2/results/s2_summary.json", "20-draw Stage-2 summary", "analysis/STAGE2/scripts", "yes"),
    ("analysis/STAGE2/results/s2_fs1_recorded_model_shots.json", "finite-shot setup B", "analysis/STAGE2/scripts", "yes"),
    ("analysis/STAGE2/cache/features_s2.npz", "Stage-2 feature cache (Q, MF, U0, ND24, C11)", "analysis/STAGE2/scripts",
     "yes (regenerable)"),
    ("analysis/STAGE2/cache/exactP_edge.npy", "Stage-2 exact outcome distributions for edge molecules (setup B input)",
     "analysis/STAGE2/scripts", "yes (regenerable)"),
    ("analysis/STAGE2/cache/exactP_edge_idx.npy", "index of the above", "analysis/STAGE2/scripts", "yes (regenerable)"),
]


def sha256(path, block=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(block), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    ck = os.path.join(PKG, "data", "checksums.txt")
    if a.verify:
        bad = 0
        for line in open(ck):
            if not line.strip() or line.startswith("#"):
                continue
            digest, rel = line.split(None, 1)
            rel = rel.strip()
            p = os.path.join(REPO, rel)
            if not os.path.exists(p):
                print("MISSING ", rel); bad += 1; continue
            ok = sha256(p) == digest
            bad += (not ok)
            print("OK      " if ok else "MISMATCH", rel)
        sys.exit(1 if bad else 0)
    rows = []
    with open(ck, "w") as f:
        f.write("# sha256  path-relative-to-repository-root   (verify: python scripts/make_data_manifest.py --verify)\n")
        for rel, role, prod, dist in FILES:
            p = os.path.join(REPO, rel)
            if not os.path.exists(p):
                print("missing", rel)
                continue
            d = sha256(p)
            f.write(f"{d}  {rel}\n")
            rows.append(dict(path=rel, bytes=os.path.getsize(p), sha256=d, role=role, produced_by=prod,
                             distributable=dist))
    with open(os.path.join(PKG, "data", "data_manifest.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} entries")


if __name__ == "__main__":
    main()
