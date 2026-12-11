"""Parse cached GMTKN55 HTML pages into a tidy CSV (one row per subset/functional/reaction/dispersion variant)."""
import re, os, glob, csv, sys
RAW = "data/raw_gmtkn55"
rowre = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S)
cellre = re.compile(r"<t([dh])[^>]*>(.*?)</t[dh]>", re.S)
def rows(h):
    for tr in rowre.findall(h):
        cs = cellre.findall(tr)
        yield [k for k, _ in cs], [re.sub(r"<[^>]*>", "", c).replace("&nbsp;", " ").strip() for _, c in cs]
out = csv.writer(open("data/gmtkn55_deviations.csv", "w", newline=""))
out.writerow(["subset", "functional", "variant", "rxn", "systems", "stoich", "ref", "dev"])
refout = csv.writer(open("data/gmtkn55_reference.csv", "w", newline=""))
refout.writerow(["subset", "rxn", "systems", "stoich", "ref", "ref_source"])
nbad = 0
for p in sorted(glob.glob(RAW + "/*ref.html")):
    s = os.path.basename(p)[:-8]
    h = open(p, encoding="latin-1").read()
    src = re.search(r"Taken from(.*?)<br", h, re.S)
    src = re.sub(r"<[^>]*>", "", src.group(1)).strip() if src else ""
    for kinds, c in rows(h):
        if not c or not c[0].isdigit(): continue
        mid = c[1:-1]; n = len(mid) // 2
        refout.writerow([s, int(c[0]), " ".join(mid[:n]), " ".join(mid[n:]), float(c[-1]), src])
for p in sorted(glob.glob(RAW + "/res_*.html")):
    h = open(p, encoding="latin-1").read()
    m = re.search(r"results/([^/]+)/([^/]+)/", p) 
    b = os.path.basename(p)[4:-5]
    s, f = b.split("_", 1)
    header = None
    for kinds, c in rows(h):
        if all(k == "h" for k in kinds):
            header = c; continue
        if not c or not c[0].isdigit() or header is None: continue
        iref = header.index("Ref.")
        variants = header[iref + 1:]
        nd = len(variants)
        body = c[1:len(c) - 1 - nd]; n = len(body) // 2
        ref = float(c[len(c) - 1 - nd])
        for v, val in zip(variants, c[len(c) - nd:]):
            try: val = float(val)
            except ValueError: nbad += 1; continue
            out.writerow([s, f, v, int(c[0]), " ".join(body[:n]), " ".join(body[n:]), ref, val])
print("unparsable cells", nbad)
