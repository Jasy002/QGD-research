"""Second-round kill searches aimed at the last near-surviving candidate (V*: classical-convergence boundary of
nonadiabatic branching observables in vibronic models, with quantum Hamiltonian simulation as the solver).
arXiv (shorter AND queries) + OpenAlex. Output ../results/fbd_kill2.json"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime
A = "{http://www.w3.org/2005/Atom}"; UA = {"User-Agent": "fbd-audit (mailto:none@example.org)"}
QS = ["exponential quantum advantage quantum dynamics chemistry evidence", "entanglement growth vibronic dynamics tensor network",
      "bond dimension vibronic dynamics convergence", "tree tensor network nonadiabatic dynamics many modes",
      "classical simulability vibronic dynamics", "quantum advantage nonadiabatic dynamics resource estimate classical comparison",
      "ML-MCTDH convergence anharmonic conical intersection", "quantum computer photochemistry quantum yield resource",
      "vibronic Hamiltonian fault tolerant resource", "quantum dynamics hardness molecular vibrations entanglement",
      "trapped ion vibronic quantum simulation beyond classical", "branching ratio conical intersection exact quantum dynamics benchmark"]
def get(u):
    for t in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e: err = e; time.sleep(6*(t+1))
    raise err
out = {"date_utc": datetime.datetime.utcnow().isoformat(), "queries": []}
for q in QS:
    rec = {"query": q}
    words = [w for w in q.split() if len(w) > 3][:4]
    u = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": " AND ".join("all:"+w for w in words), "max_results": 20, "sortBy": "relevance"})
    try:
        r = ET.fromstring(get(u)); rec["arxiv_query"] = words
        rec["arxiv"] = [{"id": e.find(A+"id").text.split("/abs/")[-1], "title": " ".join(e.find(A+"title").text.split()), "year": e.find(A+"published").text[:4],
                         "abstract": " ".join(e.find(A+"summary").text.split())[:1200]} for e in r.findall(A+"entry")]
    except Exception as e: rec["arxiv"] = []; rec["arxiv_err"] = str(e)
    time.sleep(3.5)
    try:
        d = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": 15})))
        rec["openalex_total"] = d["meta"]["count"]
        rec["openalex"] = [{"id": w.get("doi") or w["id"], "title": w["title"], "year": w["publication_year"], "cited_by": w["cited_by_count"]} for w in d["results"]]
    except Exception as e: rec["openalex"] = []; rec["oa_err"] = str(e)
    out["queries"].append(rec); print(q, len(rec["arxiv"]), len(rec["openalex"]), flush=True)
json.dump(out, open("../results/fbd_kill2.json", "w"), indent=1)
