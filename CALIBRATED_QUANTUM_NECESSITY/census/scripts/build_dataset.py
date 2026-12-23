#!/usr/bin/env python3
"""Build the frozen CQN census datasets from PILOT_QPE_FLOOR outputs.

Inputs (read-only, in-repo):
  output-final_aristotle/analysis/PILOT_QPE_FLOOR/results/pilot_numbers.json
  .../results/sse17_published.csv, .../results/trackC_published.csv

Outputs:
  census/data/census_trackA.csv          (primary population, n=20)
  census/data/census_sse17_secondary.csv (n=17, no quantum errors)
  census/data/census_trackC_secondary.csv(n=3,  no quantum errors)
  census/data/census_all_decisions.csv   (combined view, primary flag)
  census/data/SHA256SUMS.txt

Family map copied from the pilot's report_numbers.py FAM dict.
Stdlib only. Deterministic (sorted ids, fixed float formatting via repr).
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PILOT = ROOT / "output-final_aristotle/analysis/PILOT_QPE_FLOOR/results"
OUT = ROOT / "CALIBRATED_QUANTUM_NECESSITY/census/data"

FAM = {
    "XH2": ["D01", "D02", "D03", "D04", "D05", "D06", "D07", "D20"],
    "XH": ["D08", "D09", "D10"],
    "A2": ["D11", "D12", "D13", "D14", "D15"],
    "AB": ["D16", "D17", "D18", "D19"],
}
FAMILY_OF = {d: fam for fam, ids in FAM.items() for d in ids}
SUPERFAMILY_OF = {
    d: ("hydride" if fam in ("XH2", "XH") else "diatomic")
    for d, fam in FAMILY_OF.items()
}


def fmt(x):
    return "" if x is None else repr(float(x))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pilot = json.loads((PILOT / "pilot_numbers.json").read_text())
    rows_a = []
    for r in sorted(pilot["per_decision"], key=lambda r: r["id"]):
        d = r["delta"]
        truth = float(r["truth"])
        gq = d.get("CASSCF_Q")
        gs = d.get("NEVPT2_C")
        rows_a.append({
            "id": r["id"],
            "source": "TrackA_FCI",
            "category": r["category"],
            "family": FAMILY_OF[r["id"]],
            "superfamily": SUPERFAMILY_OF[r["id"]],
            "description": r["desc"],
            "truth_gap_kcal": fmt(truth),
            "quantum_casci_kq_gap_kcal": fmt(gq),
            "sota_nevpt2_gap_kcal": fmt(gs),
            "sota_ccsdt_gap_kcal": fmt(d.get("CCSD(T)")),
            "quantum_abs_error_kcal": fmt(abs(gq - truth) if gq is not None else None),
            "sota_nevpt2_abs_error_kcal": fmt(abs(gs - truth) if gs is not None else None),
            "sota_ccsdt_abs_error_kcal": fmt(
                abs(d["CCSD(T)"] - truth) if d.get("CCSD(T)") is not None else None),
            "quantum_casscf_c_gap_kcal": fmt(d.get("CASSCF_C")),
            "quantum_casscf_m_gap_kcal": fmt(d.get("CASSCF_M")),
            "quantum_nevpt2_q_gap_kcal": fmt(d.get("NEVPT2_Q")),
            "quantum_casscf_c_abs_error_kcal": fmt(abs(d["CASSCF_C"] - truth) if d.get("CASSCF_C") is not None else None),
            "quantum_casscf_m_abs_error_kcal": fmt(abs(d["CASSCF_M"] - truth) if d.get("CASSCF_M") is not None else None),
            "quantum_nevpt2_q_abs_error_kcal": fmt(abs(d["NEVPT2_Q"] - truth) if d.get("NEVPT2_Q") is not None else None),
            "primary_population": "1",
            "quantum_error_available": "1",
        })

    def read_commented_csv(path):
        lines = [ln for ln in path.read_text().splitlines() if not ln.startswith("#")]
        return list(csv.DictReader(lines))

    rows_b = []
    for r in read_commented_csv(PILOT / "sse17_published.csv"):
        ref = float(r["dE_ref"])
        dev = r.get("CCSD(T)", "")
        rows_b.append({
            "id": r["id"], "source": "SSE17_published",
            "category": r["type"], "family": "SSE17_TM_complex",
            "superfamily": "transition_metal",
            "description": r["complex"],
            "truth_gap_kcal": fmt(ref),
            "quantum_casci_kq_gap_kcal": "",
            "sota_nevpt2_gap_kcal": "",
            "sota_ccsdt_gap_kcal": fmt(ref + float(dev)) if dev else "",
            "quantum_abs_error_kcal": "",
            "sota_nevpt2_abs_error_kcal": "",
            "sota_ccsdt_abs_error_kcal": fmt(abs(float(dev))) if dev else "",
            "quantum_casscf_c_gap_kcal": "", "quantum_casscf_m_gap_kcal": "",
            "quantum_nevpt2_q_gap_kcal": "", "quantum_casscf_c_abs_error_kcal": "",
            "quantum_casscf_m_abs_error_kcal": "", "quantum_nevpt2_q_abs_error_kcal": "",
            "primary_population": "0", "quantum_error_available": "0",
        })

    rows_c = []
    for r in read_commented_csv(PILOT / "trackC_published.csv"):
        rows_c.append({
            "id": r["id"], "source": "TrackC_published",
            "category": "case_study", "family": "case_study",
            "superfamily": "case_study",
            "description": f"{r['system']}: {r['decision']}",
            "truth_gap_kcal": fmt(r["published_gap"]) if r["unit"].startswith("kcal") else "",
            "quantum_casci_kq_gap_kcal": "",
            "sota_nevpt2_gap_kcal": "",
            "sota_ccsdt_gap_kcal": "",
            "quantum_abs_error_kcal": "",
            "sota_nevpt2_abs_error_kcal": "",
            "sota_ccsdt_abs_error_kcal": "",
            "quantum_casscf_c_gap_kcal": "", "quantum_casscf_m_gap_kcal": "",
            "quantum_nevpt2_q_gap_kcal": "", "quantum_casscf_c_abs_error_kcal": "",
            "quantum_casscf_m_abs_error_kcal": "", "quantum_nevpt2_q_abs_error_kcal": "",
            "primary_population": "0", "quantum_error_available": "0",
        })

    fields = list(rows_a[0].keys())
    written = []
    for name, rows in [("census_trackA.csv", rows_a),
                       ("census_sse17_secondary.csv", rows_b),
                       ("census_trackC_secondary.csv", rows_c),
                       ("census_all_decisions.csv", rows_a + rows_b + rows_c)]:
        path = OUT / name
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        written.append(path)

    lines = []
    for path in written:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{digest}  {path.name}")
    (OUT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"TrackA={len(rows_a)} SSE17={len(rows_b)} TrackC={len(rows_c)}")
    for ln in lines:
        print(ln)


if __name__ == "__main__":
    main()
