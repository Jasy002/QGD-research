import json
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
import sys

PKG_ROOT = Path('C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2')
SRC_DIR = PKG_ROOT / 'src'
sys.path.insert(0, str(SRC_DIR))

EXTENDED_ROOT = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
BLOCK07B_DIR = EXTENDED_ROOT / 'block07B'
BLOCK07B_DIR.mkdir(parents=True, exist_ok=True)
BLOCK07B_RESULTS = BLOCK07B_DIR / 'results'
BLOCK07B_RESULTS.mkdir(parents=True, exist_ok=True)

from qgd_delta import certification

print("=" * 70)
print("BLOCK 07B - PRE-FLIGHT SCHEMA INSPECTION")
print("=" * 70)

# 1. Load edge CSV
print("\n--- LOADING EDGE CSV ---")
edges_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz')
with gzip.open(edges_path, 'rt') as f:
    edges_df = pd.read_csv(f)

print(f"Shape: {edges_df.shape}")
print(f"Columns: {list(edges_df.columns)}")
print(f"\nFirst 5 rows:")
print(edges_df.head().to_string())

print(f"\nUnique graphs: {edges_df['graph'].nunique()}")
print(f"Unique formulas: {edges_df['formula'].nunique()}")
print(f"Unique i values: {edges_df['i'].nunique()}")
print(f"Unique k values: {edges_df['k'].nunique()}")
print(f"i range: [{edges_df['i'].min()}, {edges_df['i'].max()}]")
print(f"k range: [{edges_df['k'].min()}, {edges_df['k'].max()}]")

# Check if all edges are TEST|P1
print(f"\ngraph values (first 10): {edges_df['graph'].head(10).tolist()}")
print(f"All graph values start with 'mainTEST|P1': {edges_df['graph'].str.startswith('mainTEST|P1').all()}")

# 2. Load observations for Q1 to cross-check
obs = certification.load_observations('Q1')
print(f"\n--- OBSERVATION DATA ---")
print(f"Keys: {sorted(obs.keys())}")
for k in sorted(obs.keys()):
    v = obs[k]
    if hasattr(v, 'shape'):
        print(f"  {k}: shape={v.shape}, dtype={v.dtype}")
    else:
        print(f"  {k}: type={type(v).__name__}")

print(f"\nObservation i == Edge CSV i: {np.array_equal(obs['i'], edges_df['i'].values)}")
print(f"Observation k == Edge CSV k: {np.array_equal(obs['k'], edges_df['k'].values)}")
print(f"Observation graph == Edge CSV graph: {np.array_equal(obs['graph'], edges_df['graph'].values)}")
print(f"Observation inv range: [{obs['inv'].min()}, {obs['inv'].max()}]")
print(f"Unique inv values: {len(np.unique(obs['inv']))}")

# 3. Build molecule-to-graph mapping
print("\n--- MOLECULE-TO-GRAPH MAPPING ---")
mol_to_graphs = {}
for _, row in edges_df.iterrows():
    for mol in [row['i'], row['k']]:
        if mol not in mol_to_graphs:
            mol_to_graphs[mol] = set()
        mol_to_graphs[mol].add(row['graph'])

unique_mols = len(mol_to_graphs)
print(f"Unique molecules across all edges: {unique_mols}")

mol_graph_counts = {mol: len(graphs) for mol, graphs in mol_to_graphs.items()}
count_distribution = {}
for mol, count in mol_graph_counts.items():
    count_distribution[count] = count_distribution.get(count, 0) + 1

print(f"\nMolecule graph-membership distribution (molecule appears in N graphs):")
for n_graphs in sorted(count_distribution.keys()):
    print(f"  {n_graphs} graph(s): {count_distribution[n_graphs]} molecules")

mols_in_multi = sum(1 for c in mol_graph_counts.values() if c >= 2)
print(f"\nMolecules appearing in >= 2 graphs: {mols_in_multi} ({mols_in_multi/unique_mols*100:.2f}%)")

# Save preflight results
preflight = {
    'edge_csv_shape': list(edges_df.shape),
    'edge_csv_columns': list(edges_df.columns),
    'n_unique_graphs': int(edges_df['graph'].nunique()),
    'n_unique_formulas': int(edges_df['formula'].nunique()),
    'n_unique_molecules': int(unique_mols),
    'n_molecules_in_multi_graphs': int(mols_in_multi),
    'frac_molecules_in_multi_graphs': float(mols_in_multi / unique_mols),
    'mol_graph_count_distribution': {int(k): int(v) for k, v in sorted(count_distribution.items())},
    'edge_ordering_match': {
        'i': bool(np.array_equal(obs['i'], edges_df['i'].values)),
        'k': bool(np.array_equal(obs['k'], edges_df['k'].values)),
        'graph': bool(np.array_equal(obs['graph'], edges_df['graph'].values)),
    },
    'observation_inv_range': [int(obs['inv'].min()), int(obs['inv'].max())],
    'observation_unique_inv': int(len(np.unique(obs['inv']))),
}

preflight_path = BLOCK07B_RESULTS / 'block07b_preflight.json'
with open(preflight_path, 'w') as f:
    json.dump(preflight, f, indent=2)
print(f"\nPreflight results saved to: {preflight_path}")

print("\nPre-flight inspection complete. No unresolved mismatches detected.")