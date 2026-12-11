"""Final pre-submission literature audit (analysis/MANUSCRIPT/LITERATURE_POSITIONING.md).

usage (from analysis/MANUSCRIPT): python3 scripts/ms_literature.py

Outputs
  literature/bib_verified.json   -- every reference cited in MANUSCRIPT.md, resolved against Crossref (DOI) or arXiv
                                    (id); stores the returned title, first author, year and container. A reference is
                                    cited in the manuscript only if its status here is "verified".
  literature/topic_records.json  -- every record returned by the topic queries (OpenAlex + arXiv), with abstract
                                    text when the index returned one.
  literature/topic_summary.csv   -- hits per query and source.
  literature/threat_screen.csv   -- records whose title/abstract matches the threat keyword filter (for reading).
Only metadata and abstracts are downloaded (never full texts). Indexes change over time; files record the run date.
"""
import json, os, re, time, csv, urllib.request, urllib.parse, xml.etree.ElementTree as ET

OUT = "literature"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "ms-audit/1.0 (mailto:audit@example.org)"}


def get(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa
            time.sleep(3 * (k + 1))
    return None


# ---------------------------------------------------------------- bibliography (DOI or arXiv id)
BIB = [
    ("vovk2005", "doi", "10.1007/b106715"),
    ("papadopoulos2002", "doi", "10.1007/3-540-36755-1_29"),
    ("lei2018", "doi", "10.1080/01621459.2017.1307116"),
    ("tibshirani2019", "arxiv", "1904.06019"),
    ("barber2023", "doi", "10.1214/23-AOS2276"),
    ("cauchois2020", "arxiv", "2008.04267"),
    ("vovk2012", "arxiv", "1209.2673"),
    ("barber2021limits", "doi", "10.1093/imaiai/iaaa017"),
    ("gibbs2025", "doi", "10.1093/jrsssb/qkaf008"),
    ("romano2020", "doi", "10.1162/99608f92.03f00592"),
    ("dunn2023", "doi", "10.1080/01621459.2022.2060112"),
    ("lee2023hier", "arxiv", "2306.06342"),
    ("diquigiovanni2022", "doi", "10.1016/j.jmva.2021.104879"),
    ("angelopoulos2023", "doi", "10.1561/2200000101"),
    ("jin2023", "arxiv", "2210.01408"),
    ("bates2023outliers", "doi", "10.1214/22-aos2244"),
    ("angelopoulos2022crc", "arxiv", "2208.02814"),
    ("geifman2017", "arxiv", "1705.08500"),
    ("clopper1934", "doi", "10.1093/biomet/26.4.404"),
    ("cortes2019", "arxiv", "1908.03569"),
    ("hirschfeld2020", "doi", "10.1021/acs.jcim.0c00502"),
    ("pernot2022", "doi", "10.1063/5.0084302"),
    ("pernot2018", "doi", "10.1063/1.5016248"),
    ("proppe2017", "doi", "10.1021/acs.jctc.7b00235"),
    ("simm2016", "doi", "10.1021/acs.jctc.6b00318"),
    ("ramakrishnan2015", "doi", "10.1021/acs.jctc.5b00099"),
    ("zaspel2019", "doi", "10.1021/acs.jctc.8b00832"),
    ("hu2022mlip", "doi", "10.1088/2632-2153/aca7b1"),
    ("janet2019", "doi", "10.1039/c9sc02298h"),
    ("graff2021", "doi", "10.1039/d0sc06805e"),
    ("bannwarth2019", "doi", "10.1021/acs.jctc.8b01176"),
    ("goerigk2017", "doi", "10.1039/c7cp04913g"),
    ("ramakrishnan2014", "doi", "10.1038/sdata.2014.22"),
    ("curtiss2007g4mp2", "doi", "10.1063/1.2770701"),
    ("kim2019qm9g4mp2", "doi", "10.1038/s41597-019-0121-7"),
    ("narayanan2019chemsci", "doi", "10.1039/c9sc02834j"),
    ("qm9g4mp2fig", "doi", "10.6084/m9.figshare.7951892"),
    ("nandi2023", "doi", "10.1038/s41597-023-02690-2"),
    ("dandu2020", "doi", "10.1021/acs.jpca.0c01777"),
    ("karton2012c8h8", "doi", "10.1080/00268976.2012.698316"),
    ("karton2012w1f12", "doi", "10.1063/1.3697678"),
    ("paf64", "doi", "10.6084/m9.figshare.28147052"),
    ("x2figshare", "doi", "10.6084/m9.figshare.22976018"),
    ("maxrank2023", "arxiv", "2311.10900"),
    ("fullrank2025", "arxiv", "2501.11384"),
    ("ccc2026", "arxiv", "2606.15217"),
    ("laghuvarapu2023", "arxiv", "2310.12033"),
    ("minority2026", "arxiv", "2607.06605"),
    ("mlipcal2025", "arxiv", "2510.00721"),
    ("g4mp2bench2020", "arxiv", "2007.06436"),
    ("mathlib2020", "doi", "10.1145/3372885.3373824"),
    ("moura2021lean4", "doi", "10.1007/978-3-030-79876-5_37"),
]


def crossref(doi):
    t = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    if not t:
        # DataCite fallback (figshare DOIs)
        t2 = get("https://api.datacite.org/dois/" + urllib.parse.quote(doi))
        if not t2:
            return None
        a = json.loads(t2)["data"]["attributes"]
        return {"title": (a.get("titles") or [{}])[0].get("title"),
                "first_author": ((a.get("creators") or [{}])[0]).get("name"),
                "year": a.get("publicationYear"), "container": a.get("publisher"), "index": "datacite"}
    m = json.loads(t)["message"]
    au = m.get("author") or [{}]
    yr = None
    for k in ("published-print", "published-online", "issued", "created"):
        if m.get(k) and m[k].get("date-parts") and m[k]["date-parts"][0][0]:
            yr = m[k]["date-parts"][0][0]
            break
    return {"title": (m.get("title") or [None])[0],
            "first_author": (au[0].get("family") or au[0].get("name")),
            "n_authors": len(m.get("author") or []),
            "year": yr, "container": (m.get("container-title") or [None])[0],
            "volume": m.get("volume"), "page": m.get("page") or m.get("article-number"), "index": "crossref"}


def arxiv_id(aid):
    t = get("http://export.arxiv.org/api/query?id_list=" + aid)
    if not t:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom"}
    e = ET.fromstring(t).find("a:entry", ns)
    if e is None or e.find("a:title", ns) is None:
        return None
    return {"title": " ".join(e.find("a:title", ns).text.split()),
            "first_author": e.find("a:author/a:name", ns).text,
            "year": int(e.find("a:published", ns).text[:4]), "container": "arXiv:" + aid, "index": "arxiv"}


def run_bib():
    out = []
    for key, kind, ident in BIB:
        r = crossref(ident) if kind == "doi" else arxiv_id(ident)
        out.append({"key": key, "kind": kind, "id": ident,
                    "status": "verified" if r and r.get("title") else "NOT_VERIFIED", **(r or {})})
        time.sleep(0.4)
    json.dump(out, open(f"{OUT}/bib_verified.json", "w"), indent=1, ensure_ascii=False)
    return out


# ---------------------------------------------------------------- topic search (Phase 2 list + threat queries)
TOPICS = [
    "conformal prediction molecular property",
    "conformal prediction quantum chemistry energy",
    "uncertainty quantification molecular energy differences",
    "isomer energy ranking benchmark error cancellation",
    "isomerization energies benchmark G4(MP2)",
    "selective prediction abstention regression guarantee",
    "certified ranking uncertainty pairwise order",
    "conformal prediction ranking pairwise comparisons",
    "graph-level conformal prediction simultaneous coverage",
    "structured conformal prediction joint coverage multiple outputs",
    "group-conditional Mondrian conformal prediction",
    "uncertainty-aware virtual screening decision",
    "multi-fidelity quantum chemistry active learning cost",
    "delta machine learning uncertainty high-level correction G4MP2",
    "G4(MP2) error estimation uncertainty",
    "DFT error correction semiempirical to high level uncertainty",
    "molecular ranking under uncertainty conformer energy",
    "conformal prediction distribution shift chemistry",
    "chemical space calibration uncertainty applicability domain",
    "conformal prediction conformer ranking",
    "uncertainty quantification relative energies DFT reaction",
    "calibrated error bars isomer stability ordering",
    "conformal prediction GFN2-xTB",
    "resource allocation expensive quantum chemistry calculations uncertainty",
]


def oa_abstract(inv):
    if not inv:
        return None
    pos = []
    for w, ps in inv.items():
        for p in ps:
            pos.append((p, w))
    return " ".join(w for _, w in sorted(pos))


def openalex(q, n=15):
    t = get("https://api.openalex.org/works?per-page=%d&search=%s" % (n, urllib.parse.quote(q)))
    if not t:
        return []
    res = []
    for w in json.loads(t).get("results", []):
        loc = (w.get("primary_location") or {}).get("source") or {}
        res.append({"source": "openalex", "query": q, "title": w.get("title"), "year": w.get("publication_year"),
                    "doi": w.get("doi"), "venue": loc.get("display_name"), "cited_by": w.get("cited_by_count"),
                    "abstract": oa_abstract(w.get("abstract_inverted_index"))})
    return res


def arxiv(q, n=15):
    t = get("http://export.arxiv.org/api/query?max_results=%d&search_query=%s" % (n, urllib.parse.quote("all:" + q)))
    if not t:
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    res = []
    for e in ET.fromstring(t).findall("a:entry", ns):
        res.append({"source": "arxiv", "query": q, "title": " ".join(e.find("a:title", ns).text.split()),
                    "year": int(e.find("a:published", ns).text[:4]), "doi": e.find("a:id", ns).text,
                    "venue": "arXiv", "cited_by": None, "abstract": " ".join(e.find("a:summary", ns).text.split())})
    return res


THREAT = re.compile(r"(conformal|calibrat|certif|guarantee|coverage).*(isomer|energ|quantum chem|DFT|G4|conformer|"
                    r"thermochem|molec)|(isomer|energ|conformer|molec).*(conformal|certif|coverage guarantee)",
                    re.I | re.S)


def run_topics():
    recs, summ = [], []
    for q in TOPICS:
        a = openalex(q)
        time.sleep(1.0)
        b = arxiv(q)
        time.sleep(3.1)
        recs += a + b
        summ.append({"query": q, "openalex": len(a), "arxiv": len(b)})
    json.dump(recs, open(f"{OUT}/topic_records.json", "w"), indent=1, ensure_ascii=False)
    with open(f"{OUT}/topic_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["query", "openalex", "arxiv"])
        w.writeheader(); w.writerows(summ)
    seen, rows = set(), []
    for r in recs:
        key = re.sub(r"\W+", "", (r["title"] or "").lower())
        if key in seen:
            continue
        seen.add(key)
        text = (r["title"] or "") + " " + (r["abstract"] or "")
        if THREAT.search(text):
            rows.append({k: r[k] for k in ("source", "query", "year", "title", "doi", "venue")})
    with open(f"{OUT}/threat_screen.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "query", "year", "title", "doi", "venue"])
        w.writeheader(); w.writerows(rows)
    return recs, rows, len(seen)


# ---------------------------------------------------------------- targeted threat queries (boolean, abstract level)
THREAT_ARXIV = [
    'abs:conformal AND abs:isomer',
    'abs:conformal AND abs:"relative energies"',
    'abs:conformal AND abs:"density functional"',
    'abs:conformal AND abs:"quantum chemistry"',
    'abs:conformal AND abs:thermochemistry',
    'abs:conformal AND abs:conformer',
    'abs:conformal AND abs:ranking AND abs:pairwise',
    'abs:"simultaneous" AND abs:conformal AND abs:graph',
    'abs:uncertainty AND abs:isomer AND abs:ranking',
    'abs:"error cancellation" AND abs:isomer',
    'abs:"multi-fidelity" AND abs:"quantum chemistry" AND abs:uncertainty',
    'abs:"G4(MP2)" AND abs:uncertainty',
    'abs:"conformal prediction" AND abs:molecular AND abs:energy',
    'abs:"conformal prediction" AND abs:"interatomic potential"',
    'abs:"conformal prediction" AND abs:DFT',
    'abs:"conformal prediction" AND abs:chemistry',
    'abs:"conformal prediction" AND abs:ranking',
    'abs:"conformal prediction" AND abs:"multi-fidelity"',
]
THREAT_OA = [
    "conformal prediction isomer energies", "conformal prediction relative energies molecules",
    "conformal prediction density functional theory errors", "conformal prediction thermochemistry",
    "conformal prediction conformer energies", "uncertainty isomer energy ordering",
    "certified pairwise ranking conformal", "calibrated uncertainty energy differences error cancellation",
]


def run_threat():
    ns = {"a": "http://www.w3.org/2005/Atom"}
    recs = []
    for q in THREAT_ARXIV:
        t = get("http://export.arxiv.org/api/query?max_results=30&search_query=" + urllib.parse.quote(q))
        time.sleep(3.1)
        if not t:
            continue
        for e in ET.fromstring(t).findall("a:entry", ns):
            recs.append({"source": "arxiv", "query": q, "title": " ".join(e.find("a:title", ns).text.split()),
                         "year": int(e.find("a:published", ns).text[:4]), "doi": e.find("a:id", ns).text,
                         "abstract": " ".join(e.find("a:summary", ns).text.split())})
    for q in THREAT_OA:
        recs += openalex(q, 25)
        time.sleep(1.0)
    json.dump(recs, open(f"{OUT}/threat_records.json", "w"), indent=1, ensure_ascii=False)
    return recs


if __name__ == "__main__":
    import sys
    bib = run_bib()
    if "--bib-only" in sys.argv:
        raise SystemExit
    thr = run_threat()
    print("threat records:", len(thr))
    if "--threat-only" in sys.argv:
        raise SystemExit
    print("bib verified:", sum(b["status"] == "verified" for b in bib), "/", len(bib))
    for b in bib:
        if b["status"] != "verified":
            print("  NOT VERIFIED:", b["key"], b["id"])
    recs, rows, nuniq = run_topics()
    print("topic records:", len(recs), "unique titles:", nuniq, "threat-screen rows:", len(rows))
    open(f"{OUT}/run_log.txt", "w").write(time.strftime("%Y-%m-%d") + f" bib={len(bib)} records={len(recs)} "
                                          f"unique={nuniq} threat={len(rows)}\n")
