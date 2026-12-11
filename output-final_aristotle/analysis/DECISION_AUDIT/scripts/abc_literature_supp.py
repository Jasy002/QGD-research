"""A/B/C decision audit (supplementary kill searches): adversarial prior-art search for Option B and Option C candidates.

Literature search only (no experiments, no model runs). Sources: arXiv API (AND of all-field words,
relevance-sorted), OpenAlex (full-text search, reconstructed abstracts) and Crossref (bibliographic
query, used as fallback when OpenAlex is rate-limited). Google Scholar, Scopus, Web of Science and
patent databases have no open API and were NOT searched.
Output: ../results/abc_literature_supp.json  (every query, hit counts, every retrieved record).
Run from analysis/DECISION_AUDIT/scripts:  python3 abc_literature.py
"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, datetime, re

Q = {
 "BX_kill": ["decision kernels quantum error mitigation", "chemical accuracy relative energies error cancellation quantum computer",
     "number of shots chemical accuracy reaction energy quantum", "adaptive Bayesian quantum phase estimation", "ranking competing states quantum chemistry spin isomers",
     "quantum computing ranking candidate molecules measurement budget", "certified ground state energy quantum algorithm error bars",
     "Heisenberg limited energy differences quantum computer", "variance reduction energy differences quantum computer correlated measurement"],
 "CX_kill": ["hybrid quantum algorithm detect conical intersections", "Berry phase conical intersection quantum computer measurement",
     "singlet triplet inversion variational quantum eigensolver", "spin crossover quantum computer", "evaluating evidence exponential quantum advantage ground state quantum chemistry",
     "geometric phase detection molecular quantum simulation topological", "quantum advantage excited states molecules", "classical simulation strongly correlated molecules challenges quantum computing"],
}
ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "ABC-decision-audit (mailto:none@example.org)"}


def get(url, tries=4, wait=8):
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
for grp, qs in Q.items():
    for q in qs:
        rec, note = {"group": grp}, []
        try:
            sq = " AND ".join("all:" + w for w in q.replace("(", " ").replace(")", " ").split())
            x = get("http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
                dict(search_query=sq, start=0, max_results=15, sortBy="relevance")))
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
        time.sleep(3.5)
        try:
            x = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(dict(search=q, per_page=15)), tries=2))
            rec["openalex_total"] = x["meta"]["count"]
            rec["openalex"] = [dict(id=w["id"], doi=w.get("doi"), title=w.get("title"), year=w.get("publication_year"),
                                    venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                                    cited=w.get("cited_by_count"),
                                    abstract=oa_abstract(w.get("abstract_inverted_index"))) for w in x["results"]]
            note.append(f"openalex={len(rec['openalex'])}/{rec['openalex_total']}")
        except Exception as ex:
            note.append(f"openalex_error:{type(ex).__name__}")
            try:
                x = json.loads(get("https://api.crossref.org/works?" + urllib.parse.urlencode(
                    {"query.bibliographic": q, "rows": 15,
                     "select": "DOI,title,issued,container-title,abstract,is-referenced-by-count"})))
                items = x["message"]["items"]
                rec["crossref"] = [dict(doi=i.get("DOI"), title=" ".join(i.get("title") or []),
                                        year=((i.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                                        venue=" ".join(i.get("container-title") or []), cited=i.get("is-referenced-by-count"),
                                        abstract=re.sub("<[^>]+>", " ", i.get("abstract") or "")) for i in items]
                note.append(f"crossref={len(rec['crossref'])}")
            except Exception as ex2:
                note.append(f"crossref_error:{type(ex2).__name__}")
        time.sleep(1)
        out[q] = rec
        log.append(f"[{grp}] {q}: " + ", ".join(note))
        print(log[-1], flush=True)

json.dump(dict(date=datetime.datetime.utcnow().isoformat(), log=log, records=out),
          open("../results/abc_literature_supp.json", "w"), indent=1)
