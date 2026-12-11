"""Download GMTKN55 per-reaction reference values and per-functional deviations
from the public GMTKN55 web pages (Goerigk et al., PCCP 2017, 10.1039/C7CP04913G).
Raw HTML is cached; parsed rows are written to data/gmtkn55_deviations.csv.
Deviation = (functional result - reference), kcal/mol, as published on the site."""
import re, os, sys, time, csv, concurrent.futures as cf, urllib.request
BASE = "http://www.thch.uni-bonn.de/tc.old/downloads/GMTKN/GMTKN55/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
RAW = os.path.join(OUT, "raw_gmtkn55"); os.makedirs(RAW, exist_ok=True)
def get(url, fn):
    p = os.path.join(RAW, fn)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return open(p, encoding="latin-1").read()
    for t in range(5):
        try:
            d = urllib.request.urlopen(url, timeout=60).read().decode("latin-1")
            open(p, "w", encoding="latin-1").write(d); return d
        except Exception as e:
            time.sleep(2 + 3 * t)
    raise RuntimeError(url)
main = urllib.request.urlopen("https://www.chemie.uni-bonn.de/grimme/de/software/gmtkn/gmtkn55", timeout=60).read().decode("utf-8", "ignore")
subsets = sorted(set(re.findall(r'GMTKN55/([A-Za-z0-9\-]+)\.html', main)) - {"WTMAD-1-D3","WTMAD-1-zero","WTMAD-2-D3","WTMAD-2-zero"})
print(len(subsets), "subsets")
jobs = []
refrows = []
for s in subsets:
    h = get(BASE + s + ".html", s + ".html")
    funcs = re.findall(r'href="results/%s/([^/]+)/result.html"' % re.escape(s), h)
    for f in funcs: jobs.append((s, f))
    r = get(BASE + s + "ref.html", s + "ref.html")
print(len(jobs), "result pages")
def fetch(job):
    s, f = job
    return s, f, get(BASE + "results/%s/%s/result.html" % (s, f), "res_%s_%s.html" % (s, f))
rowre = re.compile(r"<tr>(.*?)</tr>", re.S)
cellre = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S)
def cells(tr):
    return [re.sub(r"<[^>]*>", "", c).strip() for c in cellre.findall(tr)]
with open(os.path.join(OUT, "gmtkn55_deviations.csv"), "w", newline="") as fo:
    w = csv.writer(fo)
    w.writerow(["subset", "functional", "rxn", "systems", "stoich", "ref", "dev_nodisp", "dev_D30", "dev_D3BJ"])
    with cf.ThreadPoolExecutor(4) as ex:
        for s, f, h in ex.map(fetch, jobs):
            for tr in rowre.findall(h):
                c = cells(tr)
                if len(c) < 5 or not c[0].isdigit():
                    continue
                w.writerow([s, f] + c[:7])
print("done")
