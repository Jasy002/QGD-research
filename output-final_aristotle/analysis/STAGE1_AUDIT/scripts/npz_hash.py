"""Streaming SHA-256 of every array member of .npz files (no full load; used to compare reruns bitwise).
usage: python3 npz_hash.py file1.npz [file2.npz ...]  -> JSON {file: {member: sha256}}"""
import sys, zipfile, hashlib, json
out = {}
for f in sys.argv[1:]:
    z = zipfile.ZipFile(f)
    out[f] = {}
    for n in z.namelist():
        h = hashlib.sha256()
        with z.open(n) as fh:
            for chunk in iter(lambda: fh.read(1 << 22), b""):
                h.update(chunk)
        out[f][n] = h.hexdigest()
print(json.dumps(out, indent=1))
