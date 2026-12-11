import json, urllib.request, urllib.parse, time, sys, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "lit_citers.jsonl")
def get(u):
    for k in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"pilot-audit"}), timeout=60).read())
        except Exception: time.sleep(5)
    return {}
for doi in sys.argv[1:]:
    w = get("https://api.openalex.org/works/doi:" + doi)
    wid = w.get("id", "").split("/")[-1]
    recs = []; cursor = "*"
    while cursor and wid:
        d = get(f"https://api.openalex.org/works?filter=cites:{wid}&per-page=200&cursor={cursor}&select=id,doi,title,publication_year")
        recs += d.get("results", []); cursor = d.get("meta", {}).get("next_cursor")
        if not d.get("results"): break
    with open(OUT, "a") as f:
        f.write(json.dumps({"date": time.strftime("%Y-%m-%d"), "cited_doi": doi, "title": w.get("title"), "n": len(recs), "records": recs}) + "\n")
    print(doi, w.get("title"), len(recs))
    kws = ["decision", "rank", "order", "uncertain", "error bar", "floor", "systematic", "spin-state", "spin state", "adaptive", "classical-quantum", "advantage", "benchmark"]
    for r in recs:
        t = (r.get("title") or "").lower()
        if any(k in t for k in kws): print("   ", r.get("publication_year"), r.get("doi"), "|", r.get("title"))
