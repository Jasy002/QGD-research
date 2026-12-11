"""Stage-1 prior-art falsification search (section Y of analysis/S1/S1_REPORT.md).
Sources: arXiv API, Crossref, Europe PMC (covers PubMed), OpenAlex, Semantic Scholar (rate-limited; single attempt per query, many queries failed).
Google Scholar and Scopus have no open API and were NOT searched.
Output: s1_results.json, s1_titles.txt, s1_search_log.md"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

Q = [
    # simultaneous / joint conformal
    "simultaneous conformal prediction", "joint coverage conformal prediction multiple outputs",
    "conformal prediction max nonconformity score simultaneous", "conformal prediction bands functional data",
    "multi-target conformal prediction copula", "conformal prediction multi-step time series joint coverage",
    "family-wise conformal prediction regions", "conformal prediction multiple testing Bonferroni joint validity",
    # group / cluster / hierarchical
    "group conditional conformal prediction", "cluster conformal prediction", "conformal prediction hierarchical data",
    "conformal prediction grouped data exchangeable groups", "conformal prediction clustered observations new group",
    "Mondrian conformal prediction taxonomy",
    # graph-level
    "graph-level conformal prediction", "conformal prediction graph neural networks", "conformal prediction link prediction edges",
    "conformal prediction network data dependence", "conformal prediction subgraph joint",
    # selective
    "selective conformal prediction", "conformal selection false discovery rate", "false coverage rate conformal selected",
    "selection conditional coverage conformal",
    # pairwise / ranking
    "conformal prediction pairwise comparisons", "conformal prediction ranking", "conformal ranking uncertainty",
    "certified ranking uncertainty", "rank verification top-k confidence", "probability of correct ranking uncertainty",
    "uncertainty-aware ranking molecules virtual screening", "conformal prediction virtual screening",
    # correlated errors / chemistry
    "correlated errors energy differences uncertainty quantification", "Bayesian error estimation functional ensemble reaction energies",
    "error correlation density functional theory reaction energies", "uncertainty quantification relative energies isomers",
    "error cancellation isomerization energies density functional", "isodesmic reaction error cancellation uncertainty",
    "systematic error cancellation computational thermochemistry", "uncertainty of energy differences machine learning potentials",
    "conformal prediction molecular energies", "conformal prediction quantum chemistry", "conformal prediction molecular property drug discovery",
    "calibrated uncertainty molecular property prediction", "G4(MP2) accuracy uncertainty QM9",
    "reference data uncertainty benchmark thermochemistry", "delta machine learning QM9 G4MP2",
    # graph of pairwise differences
    "optimal network pairwise differences free energy", "relative binding free energy network cycle closure uncertainty",
    "free energy perturbation map graph uncertainty", "maximum likelihood estimation of absolute free energies from relative",
    # decision certification / adaptive
    "adaptive decision certification uncertainty", "certification graph ranking", "graph-based certification uncertainty",
    "distribution-free uncertainty ranking decisions", "multi-fidelity screening uncertainty allocation quantum chemistry",
    "active learning quantum chemistry refinement selection ranking",
]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "S1-audit (mailto:none@example.org)"}


def get(url, tries=2, wait=3):
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as ex:
            err = ex
            time.sleep(wait * (t + 1))
    raise err


out, log = {}, []
for q in Q:
    rec = {}
    try:
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": " AND ".join("all:" + w for w in q.replace("-", " ").split()), "max_results": 10, "sortBy": "relevance"})
        root = ET.fromstring(get(url))
        rec["arxiv"] = [dict(id=e.find(ATOM + "id").text.split("/abs/")[-1], title=" ".join(e.find(ATOM + "title").text.split()),
                             published=e.find(ATOM + "published").text[:10], summary=" ".join(e.find(ATOM + "summary").text.split())[:700])
                        for e in root.findall(ATOM + "entry")]
    except Exception as ex:
        rec["arxiv_error"] = str(ex)
    time.sleep(3)
    try:
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query": q, "rows": 10, "select": "DOI,title,issued,container-title"})
        rec["crossref"] = [dict(doi=it.get("DOI"), title=(it.get("title") or [""])[0], year=(it.get("issued", {}).get("date-parts") or [[None]])[0][0],
                                venue=(it.get("container-title") or [""])[0]) for it in json.loads(get(url))["message"]["items"]]
    except Exception as ex:
        rec["crossref_error"] = str(ex)
    try:
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 8})
        rec["europepmc"] = [dict(id=r.get("id"), source=r.get("source"), title=r.get("title"), year=r.get("pubYear"), journal=r.get("journalTitle"),
                                 doi=r.get("doi")) for r in json.loads(get(url))["resultList"]["result"]]
    except Exception as ex:
        rec["europepmc_error"] = str(ex)
    try:
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": 8, "select": "id,doi,title,publication_year,primary_location"})
        rec["openalex"] = [dict(id=w.get("id"), doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                                venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"))
                           for w in json.loads(get(url))["results"]]
    except Exception as ex:
        rec["openalex_error"] = str(ex)
    try:
        url = "https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode({"query": q, "limit": 8, "fields": "title,year,venue,externalIds"})
        rec["s2"] = [dict(title=p.get("title"), year=p.get("year"), venue=p.get("venue"), ids=p.get("externalIds"))
                     for p in json.loads(get(url, tries=1, wait=0))["data"]]
    except Exception as ex:
        rec["s2_error"] = str(ex)
    out[q] = rec
    line = f"{q}: " + ", ".join(f"{k}={len(v)}" if isinstance(v, list) else f"{k}=ERR" for k, v in rec.items())
    log.append(line); print(line, flush=True)
    json.dump(out, open("s1_results.json", "w"), indent=1)
    time.sleep(1)
json.dump(out, open("s1_results.json", "w"), indent=1)
with open("s1_titles.txt", "w") as fh:
    for q, r in out.items():
        fh.write(f"## {q}\n")
        for a in r.get("arxiv", []):
            fh.write(f"  [arXiv {a['id']} {a['published']}] {a['title']}\n")
        for c in r.get("crossref", []):
            fh.write(f"  [doi {c['doi']} {c['year']}] {c['title']} — {c['venue']}\n")
        for c in r.get("europepmc", []):
            fh.write(f"  [EPMC {c['source']}:{c['id']} {c['year']}] {c['title']} — {c['journal']}\n")
        for c in r.get("openalex", []):
            fh.write(f"  [OpenAlex {c['doi']} {c['year']}] {c['title']} — {c['venue']}\n")
        for c in r.get("s2", []):
            fh.write(f"  [S2 {c['year']}] {c['title']} — {c['venue']}\n")
with open("s1_search_log.md", "w") as fh:
    fh.write(f"# Stage-1 search log\n\n{len(Q)} queries x 5 sources. Google Scholar / Scopus / Web of Science: not searched (no open API).\n\n")
    fh.write("\n".join("* " + l for l in log) + "\n")
