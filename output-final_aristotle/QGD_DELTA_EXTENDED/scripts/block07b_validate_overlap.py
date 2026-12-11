import json
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
from collections import defaultdict, Counter

edges_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz')
ext_root = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
block07b_dir = ext_root / 'block07B'

print("=" * 70)
print("BLOCK 07B - MOLECULE OVERLAP VALIDATION")
print("=" * 70)

# Load edge CSV
print("\n--- LOADING EDGE CSV ---")
with gzip.open(edges_path, 'rt') as f:
    edges_df = pd.read_csv(f)
print(f"Shape: {edges_df.shape}")

# Recompute molecule-to-graph mapping
mol_to_graphs = defaultdict(set)
mol_edge_indices = defaultdict(list)
for idx, row in edges_df.iterrows():
    i, k = int(row['i']), int(row['k'])
    g = row['graph']
    mol_to_graphs[i].add(g)
    mol_to_graphs[k].add(g)
    mol_edge_indices[i].append(idx)
    mol_edge_indices[k].append(idx)

unique_molecules = len(mol_to_graphs)
total_endpoint_occurrences = sum(len(v) for v in mol_edge_indices.values())
total_edge_endpoints = 2 * len(edges_df)
print(f"Unique molecules: {unique_molecules}")
print(f"Total endpoint occurrences: {total_endpoint_occurrences}")
print(f"Total edge endpoints: {total_edge_endpoints}")
print(f"Match: {total_endpoint_occurrences == total_edge_endpoints}")

# Distribution
mol_graph_counts = {mol: len(graphs) for mol, graphs in mol_to_graphs.items()}
count_distribution = Counter(mol_graph_counts.values())
print(f"\nMolecule graph-membership distribution:")
for n_graphs in sorted(count_distribution.keys()):
    print(f"  {n_graphs} graph(s): {count_distribution[n_graphs]} molecules")

# Multi-graph molecules
mols_in_multi = {mol: graphs for mol, graphs in mol_to_graphs.items() if len(graphs) >= 2}
print(f"\nMolecules in >= 2 graphs: {len(mols_in_multi)}")

# Graph count
unique_graphs = edges_df['graph'].nunique()
print(f"\nUnique graphs: {unique_graphs}")
all_graphs_in_mappings = set()
for graphs in mol_to_graphs.values():
    all_graphs_in_mappings.update(graphs)
print(f"Graphs referenced in mappings: {len(all_graphs_in_mappings)}")

# Comparison with report
print(f"\n--- COMPARISON WITH REPORT ---")
print(f"  Unique molecules: report=2749, recomputed={unique_molecules}, match={unique_molecules==2749}")
print(f"  Molecules >=2 graphs: report=0, recomputed={len(mols_in_multi)}, match={len(mols_in_multi)==0}")
print(f"  Unique graphs: report=181, recomputed={unique_graphs}, match={unique_graphs==181}")
print(f"  Max graphs/molecule: report=1, recomputed={max(mol_graph_counts.values())}, match={max(mol_graph_counts.values())==1}")
print(f"  Molecules in 1 graph: report=2749, recomputed={count_distribution.get(1,0)}, match={count_distribution.get(1,0)==2749}")

# Save validation
validation = {
    'task': 'molecule_overlap_validation',
    'n_edges': int(len(edges_df)),
    'n_unique_molecules': int(unique_molecules),
    'total_endpoint_occurrences': int(total_endpoint_occurrences),
    'total_edge_endpoints': int(total_edge_endpoints),
    'endpoint_count_match': bool(total_endpoint_occurrences == total_edge_endpoints),
    'n_unique_graphs': int(unique_graphs),
    'graph_count_match': bool(len(all_graphs_in_mappings) == unique_graphs),
    'molecules_in_multi_graphs': int(len(mols_in_multi)),
    'max_graphs_per_molecule': int(max(mol_graph_counts.values())),
    'molecule_graph_count_distribution': {int(k): int(v) for k, v in sorted(count_distribution.items())},
    'all_match': bool(
        unique_molecules == 2749 and len(mols_in_multi) == 0 and unique_graphs == 181 and
        max(mol_graph_counts.values()) == 1 and count_distribution.get(1, 0) == 2749
    ),
}

validation_path = block07b_dir / 'OVERLAP_VALIDATION.json'
validation_path.parent.mkdir(parents=True, exist_ok=True)
with open(validation_path, 'w') as f:
    json.dump(validation, f, indent=2)
print(f"\nSaved validation: {validation_path}")
print(f"All match: {validation['all_match']}")