#!/usr/bin/env python3
"""Build CQN_DEPOSIT.zip: everything under CALIBRATED_QUANTUM_NECESSITY/
(except the deposit zip itself) for Zenodo upload. Deterministic file
order (sorted paths). Run: python3 make_zenodo_zip.py
Then: mint a DOI on zenodo.org with the zip + CITATION.cff metadata,
and record the DOI in MANUSCRIPT.md declarations + CITATION.cff.
"""
import hashlib
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "CQN_DEPOSIT.zip"


def main():
    files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p != OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, arcname=str(f.relative_to(ROOT.parent)))
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print(f"wrote {OUT} files={len(files)} size={OUT.stat().st_size} sha256={digest}")


if __name__ == "__main__":
    main()
