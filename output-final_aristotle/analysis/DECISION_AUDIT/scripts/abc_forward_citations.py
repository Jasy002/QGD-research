"""A/B/C decision audit: forward-citation check (OpenAlex `cites:` filter) for the closest prior works.

Literature search only. For each seed work (located by title search), retrieves up to 200 citing works and
keeps those whose title matches decision/stopping/ranking/certification keywords, to look for later work that
may already solve the Option-B / Option-C problems. Output: ../results/abc_forward_citations.json
Run from analysis/DECISION_AUDIT/scripts:  python3 abc_forward_citations.py
"""
import json, time, urllib.parse, urllib.request, datetime

SEEDS = {
    "B_robust_phase_estimation_energy_differences": "Evaluating Energy Differences on a Quantum Computer with Robust Phase Estimation",
    "B_bayesian_phase_difference_estimation": "Bayesian phase difference estimation: a general quantum algorithm for the direct calculation of energy gaps",
    "B_measurements_roadblock": "Measurements as a roadblock to near-term practical quantum advantage in chemistry: Resource analysis",
    "B_adaptive_estimation_observables": "Adaptive estimation of quantum observables",
    "C_detect_conical_intersections": "A hybrid quantum algorithm to detect conical intersections",
    "C_spin_state_benchmark_experimental": "Performance of quantum chemistry methods for a benchmark set of spin-state energetics derived from experimental data",
    "C_inverted_gap_failure_dft": "Origin of the Failure of Density Functional Theories in Predicting Inverted Singlet-Triplet Gaps",
}
KEY = ["decision", "stop", "rank", "order", "certif", "adaptive", "sequential", "budget", "allocation", "confidence",
       "screen", "selection", "bandit", "uncertainty", "error bar", "guarantee"]
UA = {"User-Agent": "ABC-decision-audit (mailto:none@example.org)"}


def get(url, tries=4, wait=10):
    err = None
    for t in range(tries):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read())
        except Exception as ex:
            err = ex
            time.sleep(wait * (t + 1))
    raise err


out = {}
for key, title in SEEDS.items():
    rec = {"seed_title": title}
    try:
        x = get("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": title, "per_page": 3}))
        w = x["results"][0]
        rec.update(seed_id=w["id"], seed_found_title=w.get("title"), seed_year=w.get("publication_year"),
                   seed_cited=w.get("cited_by_count"))
        time.sleep(2)
        wid = w["id"].split("/")[-1]
        cites = []
        for page in (1, 2):
            y = get("https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": f"cites:{wid}", "per_page": 100, "page": page}))
            cites += [dict(id=c["id"], title=c.get("title"), year=c.get("publication_year"), doi=c.get("doi"))
                      for c in y["results"]]
            time.sleep(2)
            if len(y["results"]) < 100:
                break
        rec["n_citing_retrieved"] = len(cites)
        rec["keyword_hits"] = [c for c in cites if c["title"] and any(k in c["title"].lower() for k in KEY)]
    except Exception as ex:
        rec["error"] = f"{type(ex).__name__}: {ex}"
    out[key] = rec
    print(key, rec.get("seed_found_title"), rec.get("n_citing_retrieved"), len(rec.get("keyword_hits", [])), rec.get("error", ""), flush=True)
    time.sleep(3)

json.dump(dict(date=datetime.datetime.utcnow().isoformat(), records=out),
          open("../results/abc_forward_citations.json", "w"), indent=1)
