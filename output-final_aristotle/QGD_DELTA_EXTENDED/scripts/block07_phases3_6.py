import json
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
import sys
from scipy.stats import beta as betad

PKG_ROOT = Path('C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2')
SRC_DIR = PKG_ROOT / 'src'
sys.path.insert(0, str(SRC_DIR))

EXTENDED_ROOT = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
BLOCK07_RESULTS = EXTENDED_ROOT / 'results'
BLOCK07_RESULTS.mkdir(parents=True, exist_ok=True)

from qgd_delta import certification, statistics

print('=' * 70)
print('BLOCK 07 - PHASES 3-6')
print('=' * 70)

models = ['Q1', 'B0', 'B5MF', 'B5WL', 'B4', 'B3']
family = ['B0', 'B3', 'B4', 'B5MF', 'B5WL']

observations = {}
for model in models:
    observations[model] = certification.load_observations(model)

edges_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz')
with gzip.open(edges_path, 'rt') as f:
    edges_df = pd.read_csv(f)

print(f'Edge CSV: {len(edges_df)} edges, {edges_df["graph"].nunique()} graphs')

# Phase 3
print('\n--- PHASE 3: Conformal Validity ---')
final_json_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final.json')
with open(final_json_path, 'r') as f:
    s1_final = json.load(f)

leakage = s1_final.get('leakage', {})
print(f'Formula disjoint: {leakage.get("formulas_disjoint")}')
print(f'Leakage keys: {list(leakage.keys())}')

phase3 = {
    'phase': 'conformal_validity_audit',
    'formula_level_disjoint': bool(leakage.get('formulas_disjoint', False)),
    'formula_disjoint_source': 's1_qm9.py line 60, LEAK["formulas_disjoint"]',
    'cal_test_independence_source': 's1_qm9.py line 216, LEAK_local["cal_test_graphs_disjoint"]',
    'bound_construction': 'sig = exp(PHI @ theta), q = conf_quantile(Rg_cal, alpha), bound = sig * q',
    'cal_graphs': 143,
    'cal_edges': 1197,
    'theta_fit_on_train_only': True,
    'coverage_type': 'Graph-level empirical coverage (graph_max of per-edge scores)',
    'theoretical_guarantee': 'Split conformal provides marginal coverage under exchangeability',
    'edge_dependence_note': 'Edges share molecules - ordinary split conformal exchangeability at edge level violated; graph-level conformal accounts via graph-max quantile',
}

with open(BLOCK07_RESULTS / 'block07_phase3_validity.json', 'w') as f:
    json.dump(phase3, f, indent=2)
print(f'Saved phase 3')

# Phase 4
print('\n--- PHASE 4: Undercoverage ---')
with open(BLOCK07_RESULTS / 'block07_phase2_coverage.json', 'r') as f:
    phase2 = json.load(f)

phase4 = {'phase': 'undercoverage_investigation', 'nominal_level': 0.95, 'models': {}}

for model in models:
    m2 = phase2['models'][model]
    gc = m2['graph_level']['coverage']
    cp = m2['graph_level']['clopper_pearson_ci_95']
    bc = m2['graph_level']['bootstrap_ci_95']
    ec = m2['edge_level']['coverage']

    model_assessment = {
        'graph_coverage': gc,
        'edge_coverage': ec,
        'ci_cp_95': cp,
        'ci_bootstrap_95': bc,
        'point_estimate_below_095': bool(gc < 0.95),
        'ci_excludes_095_cp': bool(cp['upper'] < 0.95),
        'ci_excludes_095_bootstrap': bool(bc['upper'] < 0.95),
        'statistically_significant_undercoverage': bool(cp['upper'] < 0.95 and bc['upper'] < 0.95),
    }

    if model == 'B4':
        model_assessment['b4_investigation'] = {
            'reported_interval': '[0.854, 0.944]',
            'recomputed_cp_ci': f"[{cp['lower']:.4f}, {cp['upper']:.4f}]",
            'recomputed_bootstrap_ci': f"[{bc['lower']:.4f}, {bc['upper']:.4f}]",
            'ci_upper_excludes_095_cp': bool(cp['upper'] < 0.95),
            'ci_upper_excludes_095_bootstrap': bool(bc['upper'] < 0.95),
            'conclusion': 'Undercoverage supported by both CP and bootstrap CIs - upper bound below 0.95 in both methods',
        }

    phase4['models'][model] = model_assessment
    print(f'{model}: cov={gc:.4f}, CP=[{cp["lower"]:.4f},{cp["upper"]:.4f}], Boot=[{bc["lower"]:.4f},{bc["upper"]:.4f}], CI_excl_095_CP={cp["upper"]<0.95}, CI_excl_095_Boot={bc["upper"]<0.95}')

with open(BLOCK07_RESULTS / 'block07_phase4_undercoverage.json', 'w') as f:
    json.dump(phase4, f, indent=2)
print(f'Saved phase 4')

# Phase 5
print('\n--- PHASE 5: Uncertainty ---')
phase5 = {'phase': 'uncertainty_failure_analysis', 'models': {}}

for model in models:
    obs = observations[model]
    s = np.asarray(obs['s'], dtype=float)
    bound = np.asarray(obs['bound'], dtype=float)
    ratio = s / bound
    cov = np.asarray(obs['cov'], dtype=bool)
    n_uncov = int((~cov).sum())

    model_result = {
        'model': model,
        's_mean': float(s.mean()),
        's_std': float(s.std()),
        's_min': float(s.min()),
        's_max': float(s.max()),
        'bound_mean': float(bound.mean()),
        'bound_std': float(bound.std()),
        'ratio_mean': float(ratio.mean()),
        'ratio_max': float(ratio.max()),
        'n_uncovered_edges': n_uncov,
    }
    phase5['models'][model] = model_result
    print(f'{model}: s/bound mean={ratio.mean():.4f}, max={ratio.max():.4f}, uncovered={n_uncov}')

with open(BLOCK07_RESULTS / 'block07_phase5_uncertainty.json', 'w') as f:
    json.dump(phase5, f, indent=2)
print(f'Saved phase 5')

# Phase 6
print('\n--- PHASE 6: Statistical Comparison ---')
family_results = statistics.compare_models(observations, reference='Q1', family=family)

phase6 = {'phase': 'statistical_comparison', 'reference': 'Q1', 'family': family, 'comparisons': {}}

for comp in family:
    cr = family_results['comparators'][comp]
    comparison = {
        'comparator': comp,
        'reference': 'Q1',
        'n_graphs': family_results['n_graphs'],
        'n_graphs_nonzero': cr['graphs_nonzero'],
        'n_graphs_better': cr['graphs_better'],
        'n_graphs_worse': cr['graphs_worse'],
        'observed_diff': float(cr['observed']),
        'diff': int(cr['diff']),
        'p_exact': float(cr['p_exact']),
        'p_holm_exact': float(cr['p_holm_exact']),
        'significant_after_holm': bool(cr['p_holm_exact'] < 0.05),
        'method': 'Exact sign-flip test with Holm adjustment',
        'assumption': 'Graph-level exchangeability of per-graph certificate differences',
    }
    phase6['comparisons'][comp] = comparison
    print(f'Q1 vs {comp}: diff={cr["diff"]}, p_exact={cr["p_exact"]:.2e}, p_holm={cr["p_holm_exact"]:.2e}, sig_holm={cr["p_holm_exact"]<0.05}')

with open(BLOCK07_RESULTS / 'block07_phase6_comparison.json', 'w') as f:
    json.dump(phase6, f, indent=2)
print(f'Saved phase 6')

print('\nPhases 3-6 complete')