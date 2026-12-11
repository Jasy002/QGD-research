"""Systematic arXiv search for the Stage-3 P0 novelty audit.
Runs every query in QUERIES against the public arXiv API and writes
arxiv_results.json (all hits) and arxiv_search_log.md (query -> hits).
Re-run: python3 arxiv_search.py   (network access required)."""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

QUERIES = {
 # top-k / fixed-confidence identification
 "topk_identification": 'abs:"top-k" AND abs:"arm identification"',
 "topm_identification": 'abs:"top-m" AND abs:identification AND abs:bandit',
 "subset_selection_pac": 'abs:"subset selection" AND abs:"fixed confidence"',
 "lucb": 'abs:LUCB',
 "successive_elimination_topk": 'abs:"successive elimination" AND abs:"top"',
 "fixed_confidence_bai": 'abs:"fixed confidence" AND abs:"best arm identification"',
 "thresholding_bandit": 'abs:"thresholding bandit"',
 "combinatorial_pure_exploration": 'abs:"combinatorial pure exploration"',
 "bai_abstention": 'abs:"best arm" AND abs:abstention',
 "bai_misspecified_biased": 'abs:"best arm identification" AND (abs:misspecified OR abs:biased)',
 "bai_corruption": 'abs:"best arm identification" AND abs:corrupt*',
 # multi-fidelity
 "mf_bai": 'abs:"multi-fidelity" AND abs:"best arm"',
 "mf_bandit": 'abs:"multi-fidelity" AND abs:bandit',
 "mf_pure_exploration": 'abs:"multi-fidelity" AND abs:"pure exploration"',
 "multifidelity_bandit_nohyphen": 'abs:multifidelity AND abs:bandit',
 "mf_topk": 'abs:"multi-fidelity" AND (abs:"top-k" OR abs:ranking OR abs:screening) AND abs:bandit',
 "mf_biased_lowfidelity": 'abs:"multi-fidelity" AND abs:bias AND abs:"identification"',
 "mf_certified": 'abs:"multi-fidelity" AND abs:certified',
 "biased_arms_identification": 'abs:"biased" AND abs:"arm identification"',
 "systematic_bias_bandit": 'abs:"systematic bias" AND abs:bandit',
 # adaptive resource allocation
 "adaptive_precision_allocation": 'abs:"adaptive" AND abs:"precision allocation"',
 "decision_aware_sampling": 'abs:"decision-aware" AND abs:sampling',
 "ranking_selection_multifidelity": 'abs:"ranking and selection" AND abs:fidelity',
 "ranking_selection_bias": 'abs:"ranking and selection" AND abs:bias',
 "ocba_topm": 'abs:"optimal computing budget allocation" AND abs:"top"',
 # quantum
 "adaptive_shot_allocation": 'abs:"shot allocation" AND abs:quantum',
 "adaptive_measurement_vqe": 'abs:adaptive AND abs:measurement AND abs:"variational quantum eigensolver" AND abs:shots',
 "quantum_bandit_bai": 'abs:quantum AND abs:"best-arm"',
 "quantum_best_arm_nohyphen": 'abs:quantum AND abs:"best arm identification"',
 "quantum_measurement_budget_chem": 'abs:"measurement budget" AND abs:"quantum chemistry"',
 "quantum_decision_error_mitigation": 'abs:"error mitigation" AND (abs:decision OR abs:ranking OR abs:"top-k")',
 "quantum_expectation_finite_shots_ranking": 'abs:quantum AND abs:"finite shots" AND (abs:ranking OR abs:selection)',
 "quantum_multifidelity": 'abs:quantum AND abs:"multi-fidelity"',
 "quantum_resource_estimation_screening": 'abs:quantum AND abs:screening AND abs:"resource"',
 # application
 "quantum_drug_screening": 'abs:quantum AND abs:"drug discovery" AND abs:screening',
 "molecular_ranking_uncertainty": 'abs:molecular AND abs:ranking AND abs:uncertainty AND abs:adaptive',
 "virtual_screening_bandit": 'abs:"virtual screening" AND abs:bandit',
 "multifidelity_molecular_screening": 'abs:"multi-fidelity" AND abs:molecul* AND abs:screening',
 "topk_noisy_quantum": 'abs:"top-k" AND abs:quantum AND abs:noisy',
}

NS = {"a": "http://www.w3.org/2005/Atom"}

def run(q, maxr=40):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "max_results": maxr, "sortBy": "relevance"})
    with urllib.request.urlopen(url, timeout=60) as r:
        root = ET.fromstring(r.read())
    out = []
    for e in root.findall("a:entry", NS):
        out.append({
            "id": e.find("a:id", NS).text.split("/abs/")[-1],
            "title": " ".join(e.find("a:title", NS).text.split()),
            "published": e.find("a:published", NS).text[:10],
            "authors": [a.find("a:name", NS).text for a in e.findall("a:author", NS)],
            "summary": " ".join(e.find("a:summary", NS).text.split()),
        })
    total = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults").text
    return int(total), out

if __name__ == "__main__":
    allres, log = {}, ["# arXiv search log (Stage-3 P0)\n", "| key | query | total hits | retrieved |", "|---|---|---|---|"]
    for key, q in QUERIES.items():
        for attempt in range(3):
            try:
                total, hits = run(q); break
            except Exception as ex:
                time.sleep(10); total, hits = -1, []
        for h in hits:
            allres.setdefault(h["id"], dict(h, queries=[]))["queries"].append(key)
        log.append(f"| {key} | `{q}` | {total} | {len(hits)} |")
        time.sleep(3.5)
    json.dump(allres, open("arxiv_results.json", "w"), indent=1)
    open("arxiv_search_log.md", "w").write("\n".join(log) + f"\n\nUnique papers retrieved: {len(allres)}\n")
    print(len(allres))
