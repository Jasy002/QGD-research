"""Crossref title check for the standard references cited in E1_REPORT.md section AA."""
import json, urllib.parse, urllib.request, time
T = ["Distribution-Free Predictive Inference for Regression",
     "False Discovery Rate-Adjusted Multiple Confidence Intervals for Selected Parameters",
     "Selection by Prediction with Conformal p-values",
     "Conformal prediction beyond exchangeability",
     "Normalized nonconformity measures for regression Conformal Prediction",
     "Introducing Conformal Prediction in Predictive Modeling. A Transparent and Flexible Alternative to Applicability Domain Determination",
     "Molecular orbital theory of the electronic structure of organic compounds. V. Molecular theory of bond separation",
     "Conformal Prediction Under Covariate Shift"]
out = []
for t in T:
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": t, "rows": 2, "select": "DOI,title,issued,container-title,author"})
    req = urllib.request.Request(url, headers={"User-Agent": "E1-audit (mailto:none@example.org)"})
    items = json.loads(urllib.request.urlopen(req, timeout=30).read())["message"]["items"]
    for it in items[:1]:
        au = ", ".join(a.get("family", "") for a in it.get("author", [])[:4])
        out.append(dict(query=t, doi=it["DOI"], title=it["title"][0], year=it["issued"]["date-parts"][0][0], venue=(it.get("container-title") or [""])[0], authors=au))
        print(t[:50], "->", it["DOI"], it["title"][0][:80], it["issued"]["date-parts"][0][0], (it.get("container-title") or [""])[0][:40], au)
    time.sleep(1)
json.dump(out, open("e1_verify.json", "w"), indent=1)
