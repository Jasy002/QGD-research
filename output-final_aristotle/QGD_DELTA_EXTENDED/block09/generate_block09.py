
import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# PATHS
# --------------------------------------------------

ROOT = Path(
    r"C:\AristotleProjects\drug000_full\output-final_aristotle"
    r"\QGD_DELTA_EXTENDED"
)

OUT = ROOT / "block09"
TABLES = OUT / "tables"
FIGURES = OUT / "figures"

TABLES.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

FILES = {
    "coverage": ROOT / "results" / "block07_phase2_coverage.json",
    "statistics": ROOT / "results" / "block07_phase6_comparison.json",
    "phase1": ROOT / "block08" / "results" / "block08_phase1_formula_counts.json",
    "phase2": ROOT / "block08" / "results" / "block08_phase2_paired_comparison.json",
}

for name, path in FILES.items():
    if not path.exists():
        raise FileNotFoundError(f"Missing source file: {path}")

def load_json(path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

coverage = load_json(FILES["coverage"])
statistics = load_json(FILES["statistics"])
phase1 = load_json(FILES["phase1"])
phase2 = load_json(FILES["phase2"])


# --------------------------------------------------
# TABLE 1: CERTIFICATE PERFORMANCE
# --------------------------------------------------

model_order = ["Q1", "B0", "B5MF", "B5WL", "B4", "B3"]

certificate_rows = []

for model in model_order:
    item = coverage["models"][model]
    cert = item["certificates"]
    graph = item["graph_level"]

    certificate_rows.append({
        "Model": model,
        "Certificates": cert["n_cert"],
        "Incorrect_certificates": cert["n_wrong"],
        "Graph_coverage": graph["coverage"],
        "Graphs_covered": graph["n_graphs_covered"],
        "Total_graphs": graph["n_graphs_total"],
    })

certificate_df = pd.DataFrame(certificate_rows)
certificate_df.to_csv(
    TABLES / "Table1_Certificate_Performance.csv", index=False
)


# --------------------------------------------------
# TABLE 2: GRAPH COVERAGE AND UNCERTAINTY
# --------------------------------------------------

coverage_rows = []

for model in model_order:
    graph = coverage["models"][model]["graph_level"]

    cp = graph["clopper_pearson_ci_95"]
    boot = graph["bootstrap_ci_95"]

    coverage_rows.append({
        "Model": model,
        "Coverage": graph["coverage"],
        "CP_95_lower": cp["lower"],
        "CP_95_upper": cp["upper"],
        "Bootstrap_95_lower": boot["lower"],
        "Bootstrap_95_upper": boot["upper"],
        "Bootstrap_replicates": boot["n_boot"],
    })

coverage_df = pd.DataFrame(coverage_rows)
coverage_df.to_csv(
    TABLES / "Table2_Graph_Coverage_Uncertainty.csv", index=False
)


# --------------------------------------------------
# TABLE 3: PAIRED GRAPH-LEVEL BOOTSTRAP
# --------------------------------------------------

bootstrap_rows = []

for model in ["B0", "B5MF", "B5WL", "B4", "B3"]:
    item = phase2[model]

    bootstrap_rows.append({
        "Comparison": f"Q1 vs {model}",
        "Mean_paired_difference": item["mean_paired_difference"],
        "CI_95_lower": item["ci_95_lower"],
        "CI_95_upper": item["ci_95_upper"],
        "CI_excludes_zero": item["ci_excludes_zero"],
        "Graphs_Q1_better": item["graphs_q1_better"],
        "Graphs_Q1_worse": item["graphs_q1_worse"],
        "Graphs_equal": item["graphs_equal"],
        "Bootstrap_replicates": item["n_bootstrap"],
    })

bootstrap_df = pd.DataFrame(bootstrap_rows)
bootstrap_df.to_csv(
    TABLES / "Table3_Paired_Graph_Bootstrap.csv", index=False
)


# --------------------------------------------------
# TABLE 4: EXACT SIGN-FLIP TEST WITH HOLM ADJUSTMENT
# --------------------------------------------------

test_rows = []

for model in model_order[1:]:
    item = statistics["comparisons"][model]

    test_rows.append({
        "Comparison": f"Q1 vs {model}",
        "Certificate_difference": item["observed_diff"],
        "Exact_p": item["p_exact"],
        "Holm_adjusted_p": item["p_holm_exact"],
        "Significant_after_Holm": item["significant_after_holm"],
    })

test_df = pd.DataFrame(test_rows)
test_df.to_csv(
    TABLES / "Table4_Holm_Adjusted_Tests.csv", index=False
)


# --------------------------------------------------
# FIGURE 1: CERTIFICATE COUNTS
# --------------------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    certificate_df["Model"],
    certificate_df["Certificates"]
)

plt.ylabel("Number of certificates")
plt.xlabel("Model")
plt.title("Certificate Count Across Models")
plt.tight_layout()

plt.savefig(
    FIGURES / "Figure1_Certificate_Counts.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()


# --------------------------------------------------
# FIGURE 2: GRAPH COVERAGE WITH BOOTSTRAP INTERVALS
# --------------------------------------------------

plt.figure(figsize=(10, 5))

x = list(range(len(coverage_df)))
values = coverage_df["Coverage"].to_numpy()
lower = coverage_df["Bootstrap_95_lower"].to_numpy()
upper = coverage_df["Bootstrap_95_upper"].to_numpy()

errors = [
    values - lower,
    upper - values
]

plt.errorbar(
    x,
    values,
    yerr=errors,
    fmt="o",
    capsize=5
)

plt.axhline(
    0.95,
    linestyle="--",
    label="Nominal 95% coverage"
)

plt.xticks(x, coverage_df["Model"])
plt.ylabel("Graph-level coverage")
plt.xlabel("Model")
plt.title("Graph-Level Coverage with 95% Bootstrap Intervals")
plt.ylim(0.80, 1.01)
plt.legend()
plt.tight_layout()

plt.savefig(
    FIGURES / "Figure2_Graph_Coverage.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()


# --------------------------------------------------
# FIGURE 3: PAIRED GRAPH-LEVEL BOOTSTRAP
# --------------------------------------------------

plt.figure(figsize=(10, 5))

x = list(range(len(bootstrap_df)))
means = bootstrap_df["Mean_paired_difference"].to_numpy()
lower = bootstrap_df["CI_95_lower"].to_numpy()
upper = bootstrap_df["CI_95_upper"].to_numpy()

errors = [
    means - lower,
    upper - means
]

plt.errorbar(
    x,
    means,
    yerr=errors,
    fmt="o",
    capsize=5
)

plt.axhline(0, linestyle="--")
plt.xticks(x, bootstrap_df["Comparison"], rotation=20)
plt.ylabel("Paired graph-level coverage difference")
plt.xlabel("Comparison")
plt.title("Paired Graph-Level Bootstrap Comparisons")
plt.tight_layout()

plt.savefig(
    FIGURES / "Figure3_Paired_Bootstrap.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()


# --------------------------------------------------
# STEP 2 EVIDENCE REPORT
# --------------------------------------------------

report = f"""# BLOCK 09 — STEP 2
## Publication Tables and Figures

### Source evidence

All numerical outputs were extracted from the following existing files:

- {FILES["coverage"].name}
- {FILES["statistics"].name}
- {FILES["phase1"].name}
- {FILES["phase2"].name}

### Certificate comparison

- Edges: {phase1["n_edges"]}
- Formula graphs: {phase1["n_graphs"]}
- Q1 certificates: {phase1["total_certificates"]["Q1"]}
- B0 certificates: {phase1["total_certificates"]["B0"]}
- Difference: {phase1["total_difference"]}

### Graph-level bootstrap for certificate-count difference

- Bootstrap replicates: {phase1["bootstrap"]["n_replicates"]}
- Seed: {phase1["bootstrap"]["seed"]}
- Mean paired certificate-count difference per graph: {phase1["bootstrap"]["mean"]:.6f}
- 95% CI: [{phase1["bootstrap"]["ci_lower"]:.6f},
  {phase1["bootstrap"]["ci_upper"]:.6f}]

### Statistical interpretation

The paired graph-level bootstrap interval for the certificate-count
difference excludes zero under its graph-resampling assumptions.

The coverage comparison shows that Q1 and B5MF do not have a
statistically distinguishable paired graph-level coverage difference
under the reported bootstrap intervals.

Q1 has 65 more certificates than B0 in the frozen evaluation.
This is not evidence of quantum computational advantage.

B4 has graph-level coverage below the nominal 95% level, with both
reported confidence intervals having upper bounds below 95%.

### Limitations

- Bootstrap inference assumes graph-level exchangeability.
- Cross-graph dependence may remain through shared features and
  common modelling procedures.
- The bootstrap interval is not a p-value.
- No formal conformal coverage guarantee is claimed.
- No quantum hardware advantage or quantum computational advantage
  is established.
- These tables and figures visualize existing results; they do not
  constitute independent retraining or new experiments.

### Generated files

Tables:
- Table1_Certificate_Performance.csv
- Table2_Graph_Coverage_Uncertainty.csv
- Table3_Paired_Graph_Bootstrap.csv
- Table4_Holm_Adjusted_Tests.csv

Figures:
- Figure1_Certificate_Counts.png
- Figure2_Graph_Coverage.png
- Figure3_Paired_Bootstrap.png

All figures are saved at 300 DPI.
"""

(OUT / "BLOCK09_STEP2_EVIDENCE_REPORT.md").write_text(
    report, encoding="utf-8"
)

print("\nBLOCK 09 STEP 2 GENERATION COMPLETE")
print("Tables:", TABLES)
print("Figures:", FIGURES)
print("Report:", OUT / "BLOCK09_STEP2_EVIDENCE_REPORT.md")
print("\nGenerated files:")

for folder in [TABLES, FIGURES]:
    for path in sorted(folder.iterdir()):
        print(f"{path.name} | {path.stat().st_size:,} bytes")

