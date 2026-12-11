"""Title lookups on arXiv for the closest works selected for full-text inspection. Output ../results/fbd_lookup.json"""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
A = "{http://www.w3.org/2005/Atom}"
T = ["Quantum algorithm for vibronic dynamics singlet fission",
     "Seeking a quantum advantage with trapped-ion quantum simulations of condensed-phase chemical dynamics",
     "Direct observation of geometric phase in dynamics around a conical intersection",
     "Quantum simulation of conical intersections using trapped ions",
     "Nonadiabatic molecular quantum dynamics with quantum computers",
     "Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry",
     "Quantum computation of molecular geometry via many-body nuclear spin echoes",
     "Quantum approximate Bayesian computation for NMR model inference",
     "Focus beyond quadratic speedups for error-corrected quantum advantage",
     "Simulating X-ray absorption spectroscopy of battery materials on a quantum computer",
     "Drug design on quantum computers",
     "Prediction challenge cyclobutanone",
     "Digital quantum simulation of NMR experiments",
     "Fault-tolerant resource estimation vibronic coupling Hamiltonians",
     "Quantum simulation of open quantum system dynamics chemistry",
     "Constructive interference at the edge of quantum ergodic dynamics"]
out = {}
for t in T:
    q = " AND ".join("ti:" + w for w in t.replace("-", " ").split() if len(w) > 3)
    u = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 5})
    try:
        r = ET.fromstring(urllib.request.urlopen(u, timeout=40).read())
        out[t] = [(e.find(A+"id").text.split("/abs/")[-1], " ".join(e.find(A+"title").text.split()), e.find(A+"published").text[:10]) for e in r.findall(A+"entry")]
    except Exception as ex:
        out[t] = str(ex)
    print(t, "->", out[t], flush=True); time.sleep(4)
json.dump(out, open("../results/fbd_lookup.json", "w"), indent=1)
