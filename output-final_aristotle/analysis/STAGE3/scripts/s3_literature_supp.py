"""Stage-3 supplementary search.

(1) Re-runs on arXiv every main-search query whose arXiv call failed (rate limiting), and
(2) runs additional adversarial queries written after screening the main search (candidate-specific
    novelty-disproof searches).
Crossref (titles + abstracts where deposited) replaces OpenAlex, whose free daily budget was exhausted
during the main run. Output: ../results/s3_literature_supp.json
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime, re

main = json.load(open("../results/s3_literature.json"))
retry = [q for q, r in main["records"].items() if "arxiv" not in r]
EXTRA = [
 # C1/C2: decision-aware finite-shot measurement for QML inference
 "active feature acquisition conformal prediction", "test-time feature acquisition cost-sensitive", "active feature acquisition uncertainty",
 "conformal prediction costly features budget", "shot allocation quantum kernel adaptive", "quantum kernel estimation shot noise robustness",
 "shot noise robust quantum machine learning training", "measurement-efficient quantum machine learning inference", "adaptive shots quantum neural network inference",
 "quantum reservoir computing finite measurements", "quantum extreme learning machine measurement noise", "classical shadows quantum reservoir computing",
 "quantum conformal prediction shot", "conformal prediction quantum measurement outcomes",
 # C3: decision-aware stopping of quantum energy estimation
 "adaptive stopping variational quantum eigensolver measurements", "Bayesian phase estimation adaptive stopping", "quantum computing energy ranking stopping rule",
 "sequential probability ratio test quantum", "ranking and selection simulation budget allocation", "optimal computing budget allocation ranking",
 "quantum algorithm relative energies chemical accuracy measurement cost", "measurement cost energy difference variational quantum eigensolver",
 # C4: multireference / reference-reliability triage
 "machine learning multireference diagnostics transition metal", "T1 diagnostic machine learning prediction", "reference method reliability diagnostic benchmark",
 "quantum computing strongly correlated drug molecules resource estimate",
 # C5-C8 misc
 "quantum kernel regression molecular energies benchmark classical", "quantum machine learning molecular property benchmark classical baselines",
 "quantum machine learning benchmark hype classical outperform", "better than classical quantum machine learning benchmarks", "quantum advantage machine learning data",
 "mean-field approximation quantum reservoir", "entanglement ablation quantum machine learning", "quantum graph kernel Ising dynamics molecular property",
 "conformal prediction ranking pairwise certification", "error cancellation isomers semiempirical", "quantum circuit Born machine molecular",
 "quantum embedding delta learning", "quantum computing multi-fidelity active learning chemistry", "hybrid quantum classical screening selective escalation",
]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "S3-audit (mailto:none@example.org)"}


def get(url, tries=4, wait=10):
    err = None
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except Exception as ex:
            err = ex
            time.sleep(wait * (t + 1))
    raise err


out, log = {}, []
for kind, qs in (("retry", retry), ("extra", EXTRA)):
    for q in qs:
        rec, note = {"kind": kind}, []
        try:
            sq = " AND ".join("all:" + w for w in q.replace("(", " ").replace(")", " ").split())
            x = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
                dict(search_query=sq, start=0, max_results=20, sortBy="relevance")), tries=2, wait=20)
            root = ET.fromstring(x)
            tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
            rec["arxiv_total"] = int(tot.text) if tot is not None else None
            rec["arxiv"] = [dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                                 year=e.find(ATOM + "published").text[:4],
                                 abstract=" ".join(e.find(ATOM + "summary").text.split()))
                            for e in root.findall(ATOM + "entry")]
            note.append(f"arxiv={len(rec['arxiv'])}/{rec['arxiv_total']}")
        except Exception as ex:
            note.append(f"arxiv_error:{type(ex).__name__}")
        time.sleep(15)
        try:
            x = json.loads(get("https://api.crossref.org/works?" + urllib.parse.urlencode(
                dict(query=q, rows=12, select="DOI,title,issued,container-title,abstract"))))
            rec["crossref"] = [dict(doi=i["DOI"], title=(i.get("title") or [""])[0],
                                    venue=(i.get("container-title") or [""])[0],
                                    year=(i.get("issued", {}).get("date-parts") or [[None]])[0][0],
                                    abstract=re.sub("<[^>]+>", " ", i.get("abstract", "")))
                               for i in x["message"]["items"]]
            note.append(f"crossref={len(rec['crossref'])}")
        except Exception as ex:
            note.append(f"crossref_error:{type(ex).__name__}")
        out[q] = rec
        log.append(f"[{kind}] {q}: " + ", ".join(note))
        print(log[-1], flush=True)

json.dump(dict(date=datetime.datetime.utcnow().isoformat(), log=log, records=out),
          open("../results/s3_literature_supp.json", "w"), indent=1)
