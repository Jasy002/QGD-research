"""EXTENSION literature audit (EXTENSION_LITERATURE_AUDIT.md).

usage (from analysis/EXTENSION): python3 scripts/ext_literature.py
Outputs:
  literature/key_papers.json   -- targeted verification of the key prior works: for every entry the index that was
                                  queried, the returned title / year / id and the ABSTRACT text (when the index
                                  returned one). Titles are matched by token overlap; mismatches are flagged.
  literature/topic_search.json -- every record returned by the topic queries (Part III list) on arXiv and OpenAlex.
  literature/topic_summary.csv -- hits per query and source.
Network indexes change over time; the files record what was returned on the run date. Only abstracts (never full
texts) are downloaded by this script; the audit states this limitation explicitly.
"""
import json, os, re, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
import pandas as pd

OUT = "literature"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "extension-audit/1.0 (mailto:audit@example.org)"}

# (key, title used for the query, preferred index)
KEY = [
    ("vovk2005", "Algorithmic Learning in a Random World", "openalex"),
    ("papadopoulos2002", "Inductive Confidence Machines for Regression", "openalex"),
    ("lei2018", "Distribution-Free Predictive Inference For Regression", "arxiv"),
    ("tibshirani2019", "Conformal Prediction Under Covariate Shift", "arxiv"),
    ("barber2023", "Conformal prediction beyond exchangeability", "arxiv"),
    ("cauchois2020", "Robust Validation: Confident Predictions Even When Distributions Shift", "arxiv"),
    ("aolaritei2025", "Conformal Prediction under Levy-Prokhorov Distribution Shifts", "arxiv"),
    ("podkopaev2021", "Distribution-free uncertainty quantification for classification under label shift", "arxiv"),
    ("gibbs2021", "Adaptive Conformal Inference Under Distribution Shift", "arxiv"),
    ("vovk2012", "Conditional validity of inductive conformal predictors", "arxiv"),
    ("lei2014", "Distribution-free prediction bands for non-parametric regression", "openalex"),
    ("barber2021limits", "The limits of distribution-free conditional predictive inference", "arxiv"),
    ("gibbs2023", "Conformal Prediction With Conditional Guarantees", "arxiv"),
    ("jung2023", "Batch Multivalid Conformal Prediction", "arxiv"),
    ("romano2020", "With Malice Towards None: Assessing Uncertainty via Equalized Coverage", "arxiv"),
    ("angelopoulos2022crc", "Conformal Risk Control", "arxiv"),
    ("bates2021rcps", "Distribution-Free, Risk-Controlling Prediction Sets", "arxiv"),
    ("angelopoulos2021ltt", "Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control", "arxiv"),
    ("geifman2017", "Selective Classification for Deep Neural Networks", "arxiv"),
    ("elyaniv2010", "On the Foundations of Noise-free Selective Classification", "openalex"),
    ("madras2018", "Predict Responsibly: Improving Fairness and Accuracy by Learning to Defer", "arxiv"),
    ("mozannar2020", "Consistent Estimators for Learning to Defer to an Expert", "arxiv"),
    ("jin2023", "Selection by Prediction with Conformal p-values", "arxiv"),
    ("bates2023outliers", "Testing for Outliers with Conformal p-values", "arxiv"),
    ("messoudi2021", "Copula-based conformal prediction for multi-target regression", "arxiv"),
    ("stankeviciute2021", "Conformal Time-series Forecasting", "openalex"),
    ("dunn2022", "Distribution-Free Prediction Sets for Two-Layer Hierarchical Models", "arxiv"),
    ("lee2023hier", "Distribution-free inference with hierarchical data", "arxiv"),
    ("huang2023graph", "Uncertainty Quantification over Graph with Conformalized Graph Neural Networks", "arxiv"),
    ("marandon2024", "Conformal link prediction for false discovery rate control", "arxiv"),
    ("lekeufack2023", "Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions", "arxiv"),
    ("kiyani2025", "Decision Theoretic Foundations for Conformal Prediction", "arxiv"),
    ("genovese2006", "False discovery control with p-value weighting", "openalex"),
    ("holm1979", "A Simple Sequentially Rejective Multiple Test Procedure", "openalex"),
    ("cortes2019", "Concepts and applications of conformal prediction in computational drug discovery", "arxiv"),
    ("hirschfeld2020", "Uncertainty Quantification Using Neural Networks for Molecular Property Prediction", "arxiv"),
    ("busk2022", "Calibrated Uncertainty for Molecular Property Prediction using Ensembles of Message Passing Neural Networks", "arxiv"),
    ("pernot2022", "The long road to calibrated prediction uncertainty in computational chemistry", "arxiv"),
    ("pernot2018", "Probabilistic performance estimators for computational chemistry methods: the empirical cumulative distribution function of absolute errors", "openalex"),
    ("proppe2017", "Reliable Estimation of Prediction Uncertainty for Physicochemical Property Models", "arxiv"),
    ("simm2016", "Systematic Error Estimation for Chemical Reaction Energies", "arxiv"),
    ("ramakrishnan2015", "Big Data meets Quantum Chemistry Approximations: The Delta-Machine Learning Approach", "arxiv"),
    ("zaspel2019", "Boosting quantum machine learning models with multi-level combination technique: Pople diagrams revisited", "arxiv"),
    ("hu2022mlip", "Robust and scalable uncertainty estimation with conformal prediction for machine-learned interatomic potentials", "arxiv"),
    ("janet2019", "A quantitative uncertainty metric controls error in neural network-driven chemical discovery", "openalex"),
    ("graff2021", "Accelerating high-throughput virtual screening through molecular pool-based active learning", "arxiv"),
    ("bannwarth2019", "GFN2-xTB An Accurate and Broadly Parametrized Self-Consistent Tight-Binding Quantum Chemical Method", "openalex"),
    ("goerigk2017", "A look at the density functional theory zoo with the advanced GMTKN55 database", "openalex"),
    ("ramakrishnan_qm9", "Quantum chemistry structures and properties of 134 kilo molecules", "openalex"),
]

TOPICS = ["conformal prediction", "split conformal prediction", "group-conditional conformal prediction",
          "conditional conformal prediction", "covariate shift conformal prediction", "weighted conformal prediction",
          "distributionally robust conformal prediction", "conformal risk control", "selective prediction abstention",
          "selective classification", "learning to defer", "cost-sensitive prediction abstain",
          "molecular uncertainty quantification", "molecular energy prediction uncertainty",
          "molecular ranking uncertainty", "isomer ranking energy", "quantum chemistry error estimation",
          "multi-fidelity molecular modelling", "reference method uncertainty quantum chemistry benchmark",
          "graph-structured uncertainty conformal", "simultaneous prediction intervals conformal",
          "multiple comparisons simultaneous confidence", "familywise error graph structured hypotheses",
          "molecular screening computational budget",
          # final-formulation queries (Part XX)
          "conformal prediction pairwise differences ordering certification",
          "hierarchical conformal prediction groups max score", "conformal prediction isomer energy",
          "conformal prediction semiempirical quantum chemistry"]


def get(u, tries=3):
    err = None
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e:  # noqa
            err = e; time.sleep(3 * (t + 1))
    raise err


NS = {"a": "http://www.w3.org/2005/Atom"}


def arxiv(q, n=5, title=False):
    if title:
        toks = [t for t in re.findall(r"[A-Za-z]+", q) if len(t) > 3][:8]
        qq = " AND ".join(f"ti:{t}" for t in toks)
    else:
        toks = [t for t in re.findall(r"[A-Za-z]+", q) if len(t) > 2]
        qq = " AND ".join(f"abs:{t}" for t in toks)
    u = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": qq, "max_results": n})
    root = ET.fromstring(get(u))
    out = []
    for e in root.findall("a:entry", NS):
        out.append(dict(source="arxiv", title=" ".join(e.find("a:title", NS).text.split()),
                        year=e.find("a:published", NS).text[:4], id=e.find("a:id", NS).text,
                        abstract=" ".join(e.find("a:summary", NS).text.split())))
    time.sleep(3.2)
    return out


def inv_abstract(ii):
    if not ii:
        return None
    pos = [(p, w) for w, ps in ii.items() for p in ps]
    return " ".join(w for _, w in sorted(pos))


def openalex(q, n=5, title=False):
    params = {"per-page": n}
    if title:
        params["filter"] = "title.search:" + re.sub(r"[,:|]", " ", q)
    else:
        params["search"] = q
    u = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    js = json.loads(get(u))
    out = []
    for w in js.get("results", []):
        out.append(dict(source="openalex", title=w.get("title"), year=w.get("publication_year"), id=w.get("doi") or w.get("id"),
                        abstract=inv_abstract(w.get("abstract_inverted_index")), cited_by=w.get("cited_by_count")))
    time.sleep(0.5)
    return out


def tok(s):
    return set(t.lower() for t in re.findall(r"[A-Za-z]+", s or "") if len(t) > 3)


def match(q, t):
    a, b = tok(q), tok(t)
    return len(a & b) / max(1, len(a))


key_out = []
for k, title, pref in KEY:
    best = None
    for src in ([pref] + [s for s in ("arxiv", "openalex") if s != pref]):
        try:
            res = arxiv(title, 5, title=True) if src == "arxiv" else openalex(title, 5, title=True)
        except Exception:  # noqa
            res = []
        for r in res:
            r["match"] = match(title, r["title"])
        res = sorted(res, key=lambda r: -r["match"])
        if res and res[0]["match"] >= 0.75:
            best = res[0]
            break
        if res and (best is None or res[0]["match"] > best["match"]):
            best = res[0]
    key_out.append(dict(key=k, query=title, status="verified" if best and best["match"] >= 0.75 else "NOT VERIFIED",
                        **({} if best is None else best)))
    print(k, key_out[-1]["status"], (best or {}).get("title"), (best or {}).get("year"), flush=True)
json.dump(key_out, open(f"{OUT}/key_papers.json", "w"), indent=1)

recs, summ = [], []
for q in TOPICS:
    for src in ("arxiv", "openalex"):
        try:
            res = arxiv(q, 10) if src == "arxiv" else openalex(q, 10)
            ok = True
        except Exception:  # noqa
            res, ok = [], False
        for r in res:
            r["query"] = q
            r.pop("abstract", None)
        recs += res
        summ.append(dict(query=q, source=src, ok=ok, hits=len(res)))
    print("topic", q, flush=True)
json.dump(recs, open(f"{OUT}/topic_search.json", "w"), indent=1)
pd.DataFrame(summ).to_csv(f"{OUT}/topic_summary.csv", index=False)
print("records", len(recs), "unique titles", len(set(r["title"] for r in recs)))
