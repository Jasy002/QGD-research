"""Prior-art search log for the pilot (arXiv API + OpenAlex). Appends every query and
returned record to ../results/lit_search.jsonl so that the search is auditable."""
import urllib.request, urllib.parse, re, sys, time, json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "lit_search.jsonl")
def get(url):
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pilot-audit (mailto:none@example.com)"}), timeout=60).read().decode()
        except Exception as e:
            time.sleep(5 * (k + 1))
    return ""
def arxiv(q, n=10):
    d = get("http://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q) + f"&max_results={n}&sortBy=relevance")
    recs = []
    for e in d.split("<entry>")[1:]:
        i = re.search(r"<id>http://arxiv.org/abs/([^<]+)</id>", e).group(1)
        t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        recs.append({"id": i, "title": t})
    return recs
def openalex(q, n=10):
    d = get("https://api.openalex.org/works?search=" + urllib.parse.quote(q) + f"&per-page={n}")
    try:
        js = json.loads(d)
    except Exception:
        return []
    return [{"id": w.get("doi") or w.get("id"), "title": w.get("title"), "year": w.get("publication_year"),
             "oa": (w.get("open_access") or {}).get("oa_url")} for w in js.get("results", [])]
if __name__ == "__main__":
    src = sys.argv[1]
    for q in sys.argv[2:]:
        recs = arxiv(q) if src == "arxiv" else openalex(q)
        with open(OUT, "a") as f:
            f.write(json.dumps({"date": time.strftime("%Y-%m-%d"), "source": src, "query": q, "records": recs}) + "\n")
        print("###", src, q)
        for r in recs:
            print("   ", r.get("id"), "|", r.get("title"), "|", r.get("year", ""), "|", r.get("oa", ""))
        time.sleep(3)
