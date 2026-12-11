"""Stage-2 mechanism-level prior-art search (section Y of analysis/S2/S2_REPORT.md).
Sources: arXiv API (titles + abstracts), OpenAlex (titles + reconstructed abstracts), Crossref (titles).
Google Scholar, Scopus, Web of Science and patent databases have no open API and were NOT searched.
Output: s2_results.json, s2_search_log.md
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

Q = [
    # conformal mechanisms
    "simultaneous conformal prediction maximum nonconformity score", "conformal prediction bands max statistic functional",
    "conformal prediction for new groups hierarchical", "clustered conformal prediction", "group conformal prediction exchangeable clusters",
    "conformal prediction repeated measurements subjects", "graph-level conformal prediction", "conformal prediction graph edges joint coverage",
    "selective conformal prediction", "conformal selection false discovery rate", "false coverage rate selected conformal intervals",
    "pairwise conformal prediction", "conformal prediction pairwise differences", "conformal prediction treatment effect difference two",
    "conformal ranking", "rank uncertainty conformal", "uncertainty-aware ranking certification",
    "ranking certification confidence top-k selection", "simultaneous confidence intervals for ranks",
    "family-wise error rate conformal", "multivariate conformal prediction joint", "Bonferroni versus max-type simultaneous prediction",
    # molecular / chemistry
    "differential error prediction molecular energies", "relative energy uncertainty quantum chemistry error correlation",
    "uncertainty of energy differences correlated errors density functional", "Bayesian error estimation functional ensemble energy differences",
    "error cancellation isomer energies uncertainty", "systematic error correlation computational chemistry reaction energies",
    "molecular energy difference prediction machine learning isomers", "isomerization energy machine learning uncertainty",
    "conformal prediction molecular energy", "conformal prediction quantum chemistry delta learning",
    "uncertainty-aware molecular selection virtual screening conformal", "calibrated uncertainty energy ranking conformers",
    "conformer ranking uncertainty DFT reference", "G4(MP2) uncertainty isomerization benchmark",
    # decision / graph certification
    "adaptive scientific decision certification uncertainty", "graph-based certification pairwise bounds ordering",
    "certified ordering from pairwise difference bounds", "relative free energy network uncertainty pairwise edges",
    "multi-fidelity screening decision uncertainty allocation", "active learning refinement ranking molecules expensive evaluation stopping",
    "conformal prediction decision making downstream", "conformal risk control ranking",
]
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "S2-audit (mailto:none@example.org)"}


def get(url, tries=3, wait=4):
    err = None
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as ex:
            err = ex
            time.sleep(wait * (t + 1))
    raise err


def oa_abstract(inv):
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


out, log = {}, []
for q in Q:
    rec, note = {}, []
    try:
        x = get("http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            dict(search_query="all:" + q, start=0, max_results=15, sortBy="relevance")))
        root = ET.fromstring(x)
        rec["arxiv"] = [dict(id=e.find(ATOM + "id").text, title=" ".join(e.find(ATOM + "title").text.split()),
                             year=e.find(ATOM + "published").text[:4], abstract=" ".join(e.find(ATOM + "summary").text.split()))
                        for e in root.findall(ATOM + "entry")]
        note.append(f"arxiv={len(rec['arxiv'])}")
    except Exception:
        note.append("arxiv_error")
    time.sleep(3)
    try:
        x = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(dict(search=q, per_page=15))))
        rec["openalex"] = [dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                                abstract=oa_abstract(w.get("abstract_inverted_index"))) for w in x["results"]]
        note.append(f"openalex={len(rec['openalex'])}")
    except Exception:
        note.append("openalex_error")
    time.sleep(1)
    try:
        x = json.loads(get("https://api.crossref.org/works?" + urllib.parse.urlencode(dict(query=q, rows=10, select="DOI,title,issued"))))
        rec["crossref"] = [dict(doi=i["DOI"], title=(i.get("title") or [""])[0], year=(i.get("issued", {}).get("date-parts") or [[None]])[0][0])
                           for i in x["message"]["items"]]
        note.append(f"crossref={len(rec['crossref'])}")
    except Exception:
        note.append("crossref_error")
    out[q] = rec
    log.append(f"* {q}: " + ", ".join(note))
    print(log[-1], flush=True)
json.dump(out, open("s2_results.json", "w"), indent=1)
open("s2_search_log.md", "w").write("# Stage-2 prior-art search log\n\n" + "\n".join(log) + "\n")
