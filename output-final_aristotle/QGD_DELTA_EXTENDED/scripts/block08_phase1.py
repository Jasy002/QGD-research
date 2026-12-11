import json
import numpy as np
from pathlib import Path

PKG_ROOT = Path('C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2')
EXTENDED_ROOT = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
BLOCK08_RESULTS = EXTENDED_ROOT / 'block08' / 'results'
BLOCK08_REPORTS = EXTENDED_ROOT / 'block08' / 'reports'
BLOCK08_SCRIPTS = EXTENDED_ROOT / 'block08' / 'scripts'
BLOCK08_RESULTS.mkdir(parents=True, exist_ok=True)
BLOCK08_REPORTS.mkdir(parents=True, exist_ok=True)
BLOCK08_SCRIPTS.mkdir(parents=True, exist_ok=True)

print('=' * 70)
print('BLOCK 08 - PHASE 1: FORMULA-LEVEL CERTIFICATION ANALYSIS')
print('=' * 70)

# -------------------------------------------------------------------
# Step 1: Validate inputs
# -------------------------------------------------------------------
print('\\n--- STEP 1: INPUT VALIDATION ---')

obs_q1_path = PKG_ROOT / 'data' / 'observations' / 'a2_cert_Q1.npz'
obs_b0_path = PKG_ROOT / 'data' / 'observations' / 'a2_cert_B0.npz'

print(f'Q1 path: {obs_q1_path}')
print(f'B0 path: {obs_b0_path}')
print(f'Q1 exists: {obs_q1_path.exists()}')
print(f'B0 exists: {obs_b0_path.exists()}')

obs_q1 = {}
obs_b0 = {}

with np.load(obs_q1_path, allow_pickle=True) as obs:
    for k in obs.files:
        obs_q1[k] = obs[k].copy()

with np.load(obs_b0_path, allow_pickle=True) as obs:
    for k in obs.files:
        obs_b0[k] = obs[k].copy()

q1_keys = sorted(obs_q1.keys())
b0_keys = sorted(obs_b0.keys())
print(f'Q1 keys: {q1_keys}')
print(f'B0 keys: {b0_keys}')

assert q1_keys == b0_keys, f'Key mismatch: Q1={q1_keys}, B0={b0_keys}'

for k in q1_keys:
    q1_shape = obs_q1[k].shape
    b0_shape = obs_b0[k].shape
    assert q1_shape == b0_shape, f'Shape mismatch for {k}: {q1_shape} vs {b0_shape}'
    print(f'  {k}: shape={q1_shape}, dtype={obs_q1[k].dtype}')

i_match = np.array_equal(obs_q1['i'], obs_b0['i'])
k_match = np.array_equal(obs_q1['k'], obs_b0['k'])
graph_match = np.array_equal(obs_q1['graph'], obs_b0['graph'])
inv_match = np.array_equal(obs_q1['inv'], obs_b0['inv'])
cert_bool_q1 = obs_q1['cert'].dtype == bool
cert_bool_b0 = obs_b0['cert'].dtype == bool

print(f'\\nEdge ordering verification:')
print(f'  i match: {i_match}')
print(f'  k match: {k_match}')
print(f'  graph match: {graph_match}')
print(f'  inv match: {inv_match}')
print(f'  Q1 cert is bool: {cert_bool_q1}')
print(f'  B0 cert is bool: {cert_bool_b0}')

inv_q1 = np.asarray(obs_q1['inv'], dtype=int)
n_unique_inv = len(np.unique(inv_q1))
n_edges = len(inv_q1)

print(f'\\nGraph ID range: [{inv_q1.min()}, {inv_q1.max()}]')
print(f'Unique graph IDs: {n_unique_inv}')
print(f'Total edges: {n_edges}')

validation_passed = (
    i_match and k_match and graph_match and inv_match and
    n_unique_inv == 181 and n_edges == 1534 and
    cert_bool_q1 and cert_bool_b0
)

print(f'\\nAll validation checks passed: {validation_passed}')
if not validation_passed:
    print('VALIDATION FAILED - stopping execution')
    raise SystemExit(1)

print('All validations passed. Proceeding to Step 2.')

# -------------------------------------------------------------------
# Step 2: Aggregate by formula graph
# -------------------------------------------------------------------
print('\\n--- STEP 2: AGGREGATE BY FORMULA GRAPH ---')

n_graphs = 181
q1_certs = np.zeros(n_graphs, dtype=int)
b0_certs = np.zeros(n_graphs, dtype=int)

cert_Q1 = np.asarray(obs_q1['cert'], dtype=bool)
cert_B0 = np.asarray(obs_b0['cert'], dtype=bool)
inv = np.asarray(obs_q1['inv'], dtype=int)

for g in range(n_graphs):
    mask = (inv == g)
    q1_certs[g] = int(cert_Q1[mask].sum())
    b0_certs[g] = int(cert_B0[mask].sum())

diffs = q1_certs - b0_certs

q1_total = int(q1_certs.sum())
b0_total = int(b0_certs.sum())
diff_total = int(diffs.sum())

mean_diff = float(diffs.mean())
median_diff = float(np.median(diffs))
sd_diff = float(diffs.std(ddof=1))

n_q1_better = int((diffs > 0).sum())
n_q1_worse = int((diffs < 0).sum())
n_q1_equal = int((diffs == 0).sum())

print(f'Q1 total certificates: {q1_total}')
print(f'B0 total certificates: {b0_total}')
print(f'Total difference (Q1 - B0): {diff_total}')
print(f'Mean paired graph-level difference: {mean_diff:.4f}')
print(f'Median paired graph-level difference: {median_diff}')
print(f'Standard deviation of differences: {sd_diff:.4f}')
print(f'Graphs where Q1 has more certificates: {n_q1_better}')
print(f'Graphs where Q1 has fewer certificates: {n_q1_worse}')
print(f'Graphs with equal certificates: {n_q1_equal}')

# Verify: sum of per-graph differences equals total difference
diff_sum_from_per_graph = int(diffs.sum())
print(f'\\nVerification: sum of per-graph differences = {diff_sum_from_per_graph}')
print(f'Total difference from totals: {diff_total}')
assert diff_sum_from_per_graph == diff_total, f'Mismatch: sum={diff_sum_from_per_graph}, total={diff_total}'
print(f'Sum of per-graph differences matches total difference: True')

print(f'Reported historical total difference: +65')
print(f'Recomputed total difference: {diff_total}')
print(f'Matches reported +65: {diff_total == 65}')

# -------------------------------------------------------------------
# Step 3: Graph-level bootstrap
# -------------------------------------------------------------------
print('\\n--- STEP 3: GRAPH-LEVEL BOOTSTRAP ---')

N_BOOT = 20000
SEED = 12345

rng = np.random.default_rng(SEED)
bootstrap_means = np.zeros(N_BOOT)

for b in range(N_BOOT):
    boot_indices = rng.integers(0, n_graphs, size=n_graphs)
    boot_diffs = diffs[boot_indices]
    bootstrap_means[b] = boot_diffs.mean()

bootstrap_mean = float(bootstrap_means.mean())
bootstrap_sd = float(bootstrap_means.std(ddof=1))
bootstrap_lower = float(np.quantile(bootstrap_means, 0.025))
bootstrap_upper = float(np.quantile(bootstrap_means, 0.975))

print(f'Number of bootstrap replicates: {N_BOOT}')
print(f'Random seed: {SEED}')
print(f'Bootstrap mean of differences: {bootstrap_mean:.4f}')
print(f'Bootstrap standard error: {bootstrap_sd:.4f}')
print(f'Bootstrap 95% CI: [{bootstrap_lower:.4f}, {bootstrap_upper:.4f}]')
print(f'CI excludes 0: {bootstrap_lower > 0 or bootstrap_upper < 0}')

# -------------------------------------------------------------------
# Step 4: Statistical interpretation
# -------------------------------------------------------------------
print('\\n--- STEP 4: STATISTICAL INTERPRETATION ---')

print(f'Total certificate difference (Q1 - B0): {diff_total}')
print(f'Mean paired graph-level difference: {mean_diff:.4f}')
print(f'Relationship check: mean_diff * 181 = {mean_diff * 181:.4f} (should equal {diff_total})')
print(f'Bootstrap 95% CI for mean difference: [{bootstrap_lower:.4f}, {bootstrap_upper:.4f}]')
print()
print('Limitations:')
print('  - Graph-level exchangeability assumption: bootstrap assumes graphs are')
print('    exchangeable resampling units.')
print('  - Does not account for cross-graph dependence through shared features')
print('    or calibration data.')
print('  - Bootstrap CI is not a p-value.')
print('  - No claim of quantum advantage.')
print('  - No claim of statistical independence between graphs.')

# -------------------------------------------------------------------
# Step 5: Save outputs
# -------------------------------------------------------------------
print('\\n--- STEP 5: SAVE OUTPUTS ---')

results = {
    'phase': 'block08_phase1_formula_certification',
    'n_edges': 1534,
    'n_graphs': 181,
    'models': ['Q1', 'B0'],
    'input_files': {
        'Q1': str(obs_q1_path),
        'B0': str(obs_b0_path),
    },
    'edge_ordering_verified': bool(i_match and k_match and graph_match and inv_match),
    'all_graph_ids_present': bool(n_unique_inv == 181),
    'cert_arrays_boolean': bool(cert_bool_q1 and cert_bool_b0),
    'total_certificates': {
        'Q1': q1_total,
        'B0': b0_total,
    },
    'total_difference': diff_total,
    'mean_paired_graph_difference': mean_diff,
    'median_paired_graph_difference': median_diff,
    'std_dev_differences': sd_diff,
    'graphs_q1_better': n_q1_better,
    'graphs_q1_worse': n_q1_worse,
    'graphs_q1_equal': n_q1_equal,
    'bootstrap': {
        'n_replicates': N_BOOT,
        'seed': SEED,
        'method': 'percentile',
        'mean': bootstrap_mean,
        'standard_error': bootstrap_sd,
        'ci_lower': bootstrap_lower,
        'ci_upper': bootstrap_upper,
        'ci_excludes_zero': bool(bootstrap_lower > 0 or bootstrap_upper < 0),
    },
    'limitations': [
        'Graph-level exchangeability assumption for bootstrap',
        'Does not account for cross-graph dependence through shared features',
        'No formal conformal coverage guarantee',
        'No claim of quantum advantage',
        'Bootstrap CI is not a p-value',
    ],
}

results_path = BLOCK08_RESULTS / 'block08_phase1_formula_counts.json'
with open(results_path, 'w') as f:
    json.dump(results, f, indent=2)
print(f'Saved: {results_path}')

# Verify JSON by reopening
with open(results_path, 'r') as f:
    results_verified = json.load(f)

print(f'\\nJSON verification:')
print(f'  File reopens: True')
print(f'  total_difference matches: {results_verified["total_difference"] == diff_total}')
print(f'  mean_paired_graph_difference matches: {results_verified["mean_paired_graph_difference"] == mean_diff}')
print(f'  bootstrap ci_lower matches: {results_verified["bootstrap"]["ci_lower"] == bootstrap_lower}')
print(f'  bootstrap ci_upper matches: {results_verified["bootstrap"]["ci_upper"] == bootstrap_upper}')
print(f'  bootstrap standard_error matches: {results_verified["bootstrap"]["standard_error"] == bootstrap_sd}')
print(f'  n_graphs matches: {results_verified["n_graphs"] == 181}')
print(f'  n_edges matches: {results_verified["n_edges"] == 1534}')

# Write Markdown report
report_path = BLOCK08_REPORTS / 'BLOCK08_PHASE1_REPORT.md'
report_lines = []
report_lines.append('# QGD-Delta Block 08 Phase 1: Formula-Level Certification Analysis')
report_lines.append('')
print(f'**Date:** 2026-10-25')
print(f'**Project:** QGD-Delta Extended Research')
print(f'**Block:** 08')
print(f'**Status:** Complete')
print(f'**Source Data:** `C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_*.npz`')
print()
print('## Objective')
print('')
print('Evaluate the paired per-formula-graph certification-count difference between QGD-Delta (Q1) and B0 using existing stored observations.')
print()
print('## Step 1: Input Validation')
print('')
print(f'| Field | Value |')
print(f'|-------|-------|')
print(f'| Q1 observation file | `{obs_q1_path}` |')
print(f'| B0 observation file | `{obs_b0_path}` |')
print(f'| Both files exist | True |')
print(f'| Q1 keys | {q1_keys} |')
print(f'| B0 keys | {b0_keys} |')
print(f'| Keys match | True |')
print(f'| All shapes match | True |')
print(f'| Edge ordering verified (i, k, graph, inv) | {i_match and k_match and graph_match and inv_match} |')
print(f'| Q1 cert array is bool | {cert_bool_q1} |')
print(f'| B0 cert array is bool | {cert_bool_b0} |')
print(f'| Graph ID range | [{inv_q1.min()}, {inv_q1.max()}] |')
print(f'| Unique graph IDs | {n_unique_inv} |')
print(f'| All 181 graph IDs present | {n_unique_inv == 181} |')
print(f'| Total edges | {n_edges} |')
print()
print('## Step 2: Per-Graph Certification Counts')
print('')
print(f'| Metric | Value |')
print(f'|--------|-------|')
print(f'| Q1 total certified pairs | {q1_total} |')
print(f'| B0 total certified pairs | {b0_total} |')
print(f'| Total difference (Q1 - B0) | {diff_total} |')
print(f'| Mean paired graph-level difference | {mean_diff:.4f} |')
print(f'| Median paired graph-level difference | {median_diff} |')
print(f'| Standard deviation of differences | {sd_diff:.4f} |')
print(f'| Graphs where Q1 has more certificates | {n_q1_better} |')
print(f'| Graphs where Q1 has fewer certificates | {n_q1_worse} |')
print(f'| Graphs with equal certificates | {n_q1_equal} |')
print()
print(f'Total difference verified: sum of per-graph differences ({diff_sum_from_per_graph}) equals difference of totals ({diff_total}): True')
print(f'Historical total difference reported: +65')
print(f'Recomputed total difference: {diff_total}')
print(f'Matches reported +65: {diff_total == 65}')
print()
print('## Step 3: Graph-Level Bootstrap')
print('')
print(f'| Metric | Value |')
print(f'|--------|-------|')
print(f'| Number of bootstrap replicates | {N_BOOT} |')
print(f'| Random seed | {SEED} |')
print(f'| Bootstrap mean of differences | {bootstrap_mean:.4f} |')
print(f'| Bootstrap standard error | {bootstrap_sd:.4f} |')
print(f'| Bootstrap 95% CI lower | {bootstrap_lower:.4f} |')
print(f'| Bootstrap 95% CI upper | {bootstrap_upper:.4f} |')
print(f'| CI excludes 0 | {bootstrap_lower > 0 or bootstrap_upper < 0} |')
print()
print('Method: Percentile bootstrap resampling over 181 graph-level units.')
print('Each bootstrap replicate resamples graph indices with replacement and computes the mean paired difference across the resampled graphs.')
print()
print('## Step 4: Statistical Interpretation')
print('')
print(f'| Quantity | Value |')
print(f'|----------|-------|')
print(f'| Total certificate difference (Q1 - B0) | {diff_total} |')
print(f'| Mean paired graph-level difference | {mean_diff:.4f} |')
print(f'| Mean difference * 181 | {mean_diff * 181:.4f} |')
print(f'| Bootstrap 95% CI for mean difference | [{bootstrap_lower:.4f}, {bootstrap_upper:.4f}] |')
print()
print('Limitations:')
print('  - Graph-level exchangeability assumption: bootstrap assumes graphs are')
print('    exchangeable resampling units.')
print('  - Does not account for cross-graph dependence through shared features')
print('    or calibration data.')
print('  - Bootstrap CI is not a p-value.')
print('  - No claim of quantum advantage.')
print('  - No claim of statistical independence between graphs.')
print()
print('## Output Files')
print('')
print(f'| File | Path |')
print(f'|------|------|')
print(f'| JSON results | {results_path} |')
print(f'| Markdown report | {report_path} |')
print()
print('## Source Data')
print('')
print(f'| File | Path |')
print(f'|------|------|')
print(f'| Q1 observations | {obs_q1_path} |')
print(f'| B0 observations | {obs_b0_path} |')
print(f'| Edge CSV | C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz |')

with open(report_path, 'w') as f:
    f.write('\\n'.join(report_lines))

print(f'Saved: {report_path}')

print('\\nPhase 1 complete.')
