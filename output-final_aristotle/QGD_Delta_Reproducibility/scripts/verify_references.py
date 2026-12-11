"""Reference verification for the manuscript (correction item 9).

For every reference cited in the manuscript this script
  1. resolves the identifier (Crossref for DOIs, arXiv API for arXiv ids) and records the registry title / year /
     first author, and checks that the title matches the expected title (metadata verification);
  2. where an open full text is available (arXiv PDF), downloads it, extracts the text and searches for phrases that
     support the specific claim the manuscript attributes to the reference (full-text claim check).
References without an openly retrievable full text are reported as "metadata verified; claim NOT full-text verified".
Nothing is inferred: a reference is marked FULL-TEXT VERIFIED only if every claim phrase is found in the full text.

usage (from QGD_Delta_Reproducibility/):  python scripts/verify_references.py
output: results/references/reference_verification.json, results/references/reference_verification.md
Requires network access (Crossref, export.arxiv.org, arxiv.org) and pdfminer.six.
"""
import io
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "results", "references")
UA = {"User-Agent": "Mozilla/5.0 (QGD-Delta-reference-check/1.0)"}

# key, doi, arxiv, expected title fragment, claim attributed in the manuscript, phrases (regex, case-insensitive)
REFS = [
    ("ramakrishnan2015", "10.1021/acs.jctc.5b00099", "1503.04987", "Big Data Meets Quantum Chemistry Approximations",
     "Δ-learning: a model learns the difference between a low-level and a high-level quantum-chemical property.",
     [r"baseline", r"(difference|correct)"]),
    ("ramakrishnan2014", "10.1038/sdata.2014.22", None, "Quantum chemistry structures and properties of 134 kilo molecules",
     "QM9: ~134k small organic molecules with up to nine heavy atoms (C, N, O, F).", [r"134", r"nine heavy atoms"]),
    ("narayanan2019chemsci", "10.1039/c9sc02834j", None, "Accurate quantum chemical energies for 133",
     "G4(MP2) energies for the QM9 molecules.", []),
    ("curtiss2007g4mp2", "10.1063/1.2770701", None, "Gaussian-4 theory using reduced order perturbation theory",
     "Definition of the G4(MP2) composite method.", []),
    ("nandi2023", "10.1038/s41597-023-02690-2", None, "MultiXC-QM9",
     "MultiXC-QM9: QM9 energies at many approximate levels including GFN2-xTB and DFT functional/basis combinations.", [r"GFN2", r"B3LYP", r"PBE", r"TZP"]),
    ("bannwarth2019", "10.1021/acs.jctc.8b01176", None, "GFN2-xTB",
     "Definition of the GFN2-xTB tight-binding method.", []),
    ("vovk2005", "10.1007/b106715", None, "Algorithmic Learning in a Random World",
     "Conformal prediction (monograph).", []),
    ("papadopoulos2002", "10.1007/3-540-36755-1_29", None, "Inductive Confidence Machines for Regression",
     "Inductive (split) conformal prediction for regression.", []),
    ("lei2018", "10.1080/01621459.2017.1307116", "1604.04173", "Distribution-Free Predictive Inference for Regression",
     "Split conformal prediction gives finite-sample marginal coverage at least 1-α under exchangeability.",
     [r"split conformal", r"exchangeab|i\.i\.d|iid"]),
    ("angelopoulos2023", "10.1561/2200000101", "2107.07511", "Conformal Prediction: A Gentle Introduction",
     "Tutorial reference for split conformal; quantile at rank ceil((n+1)(1-α)).", [r"\(n\s*\+\s*1\)\s*\(1\s*[−-]\s*α\)|n\+1", r"exchangeab"]),
    ("dunn2023", "10.1080/01621459.2022.2060112", None, "Distribution-Free Prediction Sets for Two-Layer Hierarchical Models",
     "Conformal prediction with grouped / hierarchical data (exchangeability at the group level).", []),
    ("clopper1934", "10.1093/biomet/26.4.404", None, "THE USE OF CONFIDENCE OR FIDUCIAL LIMITS",
     "Exact (Clopper-Pearson) binomial confidence interval.", []),
    ("holm1979", None, None, "A simple sequentially rejective multiple test procedure",
     "Holm step-down adjustment for multiple comparisons.", []),
    ("henry2021qek", "10.1103/PhysRevA.104.032416", "2107.03247", "Quantum evolution kernel",
     "Graph-dependent Hamiltonian time evolution with measured observables used to build a graph kernel.",
     [r"time evolution|evolution", r"kernel", r"graph"]),
    ("albrecht2023", "10.1103/PhysRevA.107.042615", "2211.16337", "Quantum feature maps for graph machine learning on a neutral atom quantum processor",
     "Graph-encoded Hamiltonian dynamics run on a neutral-atom processor as a graph feature map.", [r"neutral[- ]atom", r"graph"]),
    ("kautish2026", "10.1063/5.0336022", None, "Quantum kernel-based delta",
     "Quantum-kernel Δ-learning has been used to correct a semiempirical method (PM7 reaction barrier heights).", []),
    ("rydbergattr2025", None, "2509.09421", "Attributed-graphs kernel implementation using local detuning",
     "Quantum evolution kernel with node attributes as local detunings and observables from multiple times.",
     [r"detuning", r"kernel", r"time"]),
    ("qrc2024", None, "2412.06758", "Robust quantum reservoir computing for molecular property prediction",
     "Fixed quantum (reservoir) dynamics used as a molecular representation with a classical readout.",
     [r"reservoir", r"molecul"]),
    ("schuld2019", "10.1103/PhysRevLett.122.040504", "1803.07128", "Quantum Machine Learning in Feature Hilbert Spaces",
     "Quantum states as feature maps for kernel methods.", [r"feature map", r"kernel"]),
    ("havlicek2019", "10.1038/s41586-019-0980-2", "1804.11326", "Supervised learning with quantum-enhanced feature spaces",
     "Quantum-enhanced feature spaces / quantum kernel estimation.", [r"feature", r"kernel"]),
    ("huang2021power", "10.1038/s41467-021-22539-9", "2011.01938", "Power of data in quantum machine learning",
     "Classical models trained on data can match quantum models; projected quantum kernels; advantage requires specific conditions.",
     [r"projected quantum kernel", r"classical"]),
    ("thanasilp2024", None, "2208.11060", "Exponential concentration",
     "Quantum kernel values can concentrate exponentially, limiting trainability with finite shots.", [r"concentrat", r"shot"]),
    ("bowles2024", None, "2403.07059", "Better than classical",
     "Large-scale QML benchmarks: tuned classical baselines are generally not outperformed.", [r"benchmark", r"classical"]),
    ("shervashidze2011", None, None, "Weisfeiler-Lehman Graph Kernels",
     "Weisfeiler-Lehman subtree graph kernel.", [r"Weisfeiler-Lehman Graph Kernels", r"subtree"]),
    ("rogers2010", "10.1021/ci100050t", None, "Extended-Connectivity Fingerprints",
     "Extended-connectivity (Morgan) fingerprints.", []),
    ("pedregosa2011", None, "1201.0490", "Scikit-learn: Machine Learning in Python",
     "scikit-learn library.", [r"scikit-learn"]),
    ("hirschfeld2020", "10.1021/acs.jcim.0c00502", "2005.10036", "Uncertainty Quantification Using Neural Networks for",
     "Uncertainty quantification for molecular property prediction.", [r"uncertainty"]),
    ("pernot2022", "10.1063/5.0084302", "2201.01511", "The long road to calibrated prediction uncertainty in computational chemistry",
     "Calibration of prediction uncertainty in computational chemistry.", [r"calibrat"]),
    ("karton2012c8h8", "10.1080/00268976.2012.698316", None, "Explicitly correlated benchmark calculations on C",
     "W1-F12 reference energies for C8H8 isomers (external set X2).", []),
    ("karton2012w1f12", "10.1063/1.3697678", None, "Explicitly correlated W",
     "W1-F12 composite method.", []),
]


# Open publisher full texts for references without an arXiv version.
FULLTEXT_URL = {"shervashidze2011": "https://www.jmlr.org/papers/volume12/shervashidze11a/shervashidze11a.pdf",
                "ramakrishnan2014": "https://www.nature.com/articles/sdata201422",
                "nandi2023": "https://www.nature.com/articles/s41597-023-02690-2"}
# For references without a DOI the bibliographic data are taken from the header of the retrieved full text, and only if
# the header line below is literally present there (a Crossref title search can return a different paper).
FULLTEXT_HEADER = {
    "shervashidze2011": (r"Journal of Machine Learning Research 12 \(2011\) 2539-2561",
                         dict(title="Weisfeiler-Lehman Graph Kernels", year=2011, first_author="Shervashidze",
                              authors=["Shervashidze N.", "Schweitzer P.", "van Leeuwen E.", "Mehlhorn K.", "Borgwardt K."],
                              container="Journal of Machine Learning Research", volume="12", page="2539-2561")),
    "pedregosa2011": (r"Journal of Machine Learning Research 12 \(2011\) 2825-2830",
                      dict(container="Journal of Machine Learning Research", volume="12", page="2825-2830", year=2011)),
}
NOTES = {"holm1979": "Holm (1979), Scand. J. Statist. 6, 65-70 has no DOI and is not indexed by Crossref; bibliographic "
                     "details could not be registry-verified here and must be checked by the authors."}


def get(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def crossref(doi):
    j = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    au = (j.get("author") or [{}])[0]
    yr = (j.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return dict(title=(j.get("title") or [""])[0], year=yr, first_author=au.get("family") or au.get("name"),
                container=(j.get("container-title") or [""])[0],
                authors=[(a.get("family") or a.get("name") or "") + ((" " + a["given"][0] + ".") if a.get("given") else "")
                         for a in (j.get("author") or [])],
                volume=j.get("volume"), page=j.get("page") or j.get("article-number"), publisher=j.get("publisher"))


def crossref_search(title):
    q = urllib.parse.quote(title)
    j = json.loads(get(f"https://api.crossref.org/works?query.bibliographic={q}&rows=3"))["message"]["items"]
    for it in j:
        t = (it.get("title") or [""])[0]
        if norm(title) in norm(t):
            au = (it.get("author") or [{}])[0]
            yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
            return dict(title=t, year=yr, first_author=au.get("family"), doi=it.get("DOI"),
                        container=(it.get("container-title") or [""])[0])
    return None


def arxiv_meta(aid):
    x = get("http://export.arxiv.org/api/query?id_list=" + aid)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    e = ET.fromstring(x).find("a:entry", ns)
    names = [a.text for a in e.findall("a:author/a:name", ns)]
    return dict(title=re.sub(r"\s+", " ", e.find("a:title", ns).text).strip(),
                year=int(e.find("a:published", ns).text[:4]),
                first_author=names[0] if names else None, authors=names)


def arxiv_fulltext(aid):
    return url_fulltext(f"https://arxiv.org/pdf/{aid}")


def url_fulltext(url):
    from pdfminer.high_level import extract_text
    raw = get(url, timeout=90)
    if raw[:4] == b"%PDF":
        return extract_text(io.BytesIO(raw))
    return re.sub(r"<[^>]+>", " ", raw.decode("utf-8", "ignore"))  # open-access publisher HTML


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for key, doi, aid, exp, claim, phrases in REFS:
        r = dict(key=key, doi=doi, arxiv=aid, expected_title=exp, claim=claim, metadata=None, metadata_ok=False,
                 fulltext_checked=False, phrases={}, status=None, notes="")
        try:
            if doi:
                r["metadata"] = crossref(doi)
            elif aid:
                r["metadata"] = arxiv_meta(aid)
            else:
                r["metadata"] = crossref_search(exp)
            # strict: registry title must START with the expected title fragment
            r["metadata_ok"] = bool(r["metadata"]) and norm(r["metadata"]["title"]).startswith(norm(exp)[:30])
        except Exception as ex:  # network / registry failure is recorded, never papered over
            r["notes"] += f"metadata lookup failed: {ex!r}. "
        r["notes"] += NOTES.get(key, "")
        if (aid or key in FULLTEXT_URL) and phrases:
            try:
                txt = url_fulltext(FULLTEXT_URL[key]) if key in FULLTEXT_URL else arxiv_fulltext(aid)
                r["fulltext_source"] = FULLTEXT_URL.get(key, f"https://arxiv.org/pdf/{aid}")
                r["fulltext_checked"] = True
                r["fulltext_chars"] = len(txt)
                r["phrases"] = {p: bool(re.search(p, txt, re.I)) for p in phrases}
                if key in FULLTEXT_HEADER:
                    rx, bib = FULLTEXT_HEADER[key]
                    found = bool(re.search(rx, txt[:3000]))
                    r["fulltext_header_found"] = found
                    if found:
                        r["metadata"] = {**(r["metadata"] or {}), **bib} if aid else dict(bib)
                        r["metadata"]["source"] = "full-text header" if not aid else "arXiv registry + full-text header"
                        r["metadata_ok"] = True
                    elif not doi and not aid:
                        r["metadata_ok"] = False
            except Exception as ex:
                r["notes"] += f"full-text retrieval failed: {ex!r}. "
            time.sleep(3)
        if r["fulltext_checked"] and all(r["phrases"].values()) and key in FULLTEXT_URL and r["metadata_ok"]:
            r["status"] = "FULL-TEXT VERIFIED (open publisher full text; claim phrases found)"
        elif r["fulltext_checked"] and all(r["phrases"].values()) and r["metadata_ok"]:
            r["status"] = "FULL-TEXT VERIFIED (arXiv version; claim phrases found)"
        elif r["metadata_ok"]:
            r["status"] = "METADATA VERIFIED; claim NOT full-text verified"
        else:
            r["status"] = "NOT VERIFIED"
        rows.append(r)
        print(f"{key:20s} {r['status']}")
    json.dump(rows, open(os.path.join(OUT, "reference_verification.json"), "w"), indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, "reference_verification.md"), "w") as f:
        f.write("# Reference verification (generated by scripts/verify_references.py)\n\n"
                "Full-text checks use the openly available arXiv version, which may differ from the journal version. "
                "'Claim phrases found' is a keyword check of the extracted PDF text that supports, but does not by "
                "itself prove, the attributed claim; the manuscript attributes only generic, well-known claims.\n\n"
                "| Key | Identifier | Registry title (year, first author) | Claim in manuscript | Status |\n|---|---|---|---|---|\n")
        for r in rows:
            m = r["metadata"] or {}
            ident = f"doi:{r['doi']}" if r["doi"] else (f"arXiv:{r['arxiv']}" if r["arxiv"] else (m.get("doi") or "—"))
            f.write(f"| {r['key']} | {ident} | {m.get('title','?')} ({m.get('year','?')}, {m.get('first_author','?')}) | "
                    f"{r['claim']} | {r['status']} {r['notes']}|\n")


if __name__ == "__main__":
    main()
