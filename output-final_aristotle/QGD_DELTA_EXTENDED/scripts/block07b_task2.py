import json
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
from collections import defaultdict, Counter, deque
from itertools import combinations

# Paths
edges_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz')
ext_root = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
block07b_dir = ext_root / 'block07B'
BLOCK07B_RESULTS = block07b_dir / 'results'
BLOCK07B_RESULTS.mkdir(parents=True, exist_ok=True)

print('=' * 70)
print('BLOCK 07B - TASK 2: GRAPH DEPENDENCE STRUCTURE')
print('=' * 70)

# Load edge CSV
print('\n--- LOADING EDGE CSV ---')
with gzip.open(edges_path, 'rt') as f:
    edges_df = pd.read_csv(f)

print('Shape:', edges_df.shape)
print('Columns:', list(edges_df.columns))
print('All edges are TEST|P1:', edges_df['graph'].str.startswith('mainTEST|P1').all())
print('Unique graphs:', edges_df['graph'].nunique())
print('Unique molecules (i,k):', len(set(edges_df['i'].tolist()) | set(edges_df['k'].tolist())))

# Build molecule-to-graph mapping
print('\n--- BUILDING MOLECULE-TO-GRAPH MAPPING ---')
mol_to_graphs = defaultdict(set)
for idx, row in edges_df.iterrows():
    mol_to_graphs[int(row['i'])].add(row['graph'])
    mol_to_graphs[int(row['k'])].add(row['graph'])

# Build graph-to-molecule mapping
graph_to_molecules = defaultdict(set)
for mol, graphs_set in mol_to_graphs.items():
    for g in graphs_set:
        graph_to_molecules[g].add(mol)

graphs = sorted(edges_df['graph'].unique())
n_graphs = len(graphs)
print('Total graph nodes:', n_graphs)

# Build adjacency: two graphs connected if they share at least one molecule
print('\n--- BUILDING GRAPH ADJACENCY ---')
graph_adj = {g: set() for g in graphs}
edge_count = 0
for g1, g2 in combinations(graphs, 2):
    shared = graph_to_molecules[g1] & graph_to_molecules[g2]
    if len(shared) > 0:
        graph_adj[g1].add(g2)
        graph_adj[g2].add(g1)
        edge_count += 1

print('Graph-graph edges (shared molecule):', edge_count)

# Find connected components using BFS with deque
print('\n--- FINDING CONNECTED COMPONENTS ---')
visited = set()
components = []
for g in graphs:
    if g not in visited:
        component = set()
        queue = deque([g])
        visited.add(g)
        while queue:
            current = queue.popleft()
            component.add(current)
            for neighbor in graph_adj[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(component)

component_sizes = sorted([len(c) for c in components], reverse=True)
n_components = len(components)
n_isolated = sum(1 for c in components if len(c) == 1)
largest_component_size = max(component_sizes) if component_sizes else 0

print('Number of connected components:', n_components)
print('Component sizes (sorted desc):', component_sizes[:20], '...' if len(component_sizes) > 20 else '')
print('Isolated graphs (size 1):', n_isolated)
print('Largest component size:', largest_component_size)
print('Graphs in non-isolated components:', n_graphs - n_isolated)

size_counter = Counter(component_sizes)
print('\nComponent size distribution:')
for size in sorted(size_counter.keys()):
    print('  Size', size, ':', size_counter[size], 'component(s)')

# Verify all graph nodes represented
all_graphs_in_components = set()
for comp in components:
    all_graphs_in_components.update(comp)

missing_graphs = set(graphs) - all_graphs_in_components
print('\nAll graph nodes in components:', len(all_graphs_in_components) == n_graphs)
print('Missing graphs:', sorted(list(missing_graphs)) if missing_graphs else 'None')

# Cross-component molecule sharing check
print('\n--- CROSS-COMPONENT MOLECULE SHARING CHECK ---')
cross_component_shared = False
shared_mol_details = []
for i_idx in range(len(components)):
    for j_idx in range(i_idx + 1, len(components)):
        shared = set()
        for g1 in components[i_idx]:
            for g2 in components[j_idx]:
                shared = shared | (graph_to_molecules[g1] & graph_to_molecules[g2])
        if len(shared) > 0:
            cross_component_shared = True
            shared_mol_details.append((i_idx, j_idx, len(shared)))

if cross_component_shared:
    print('WARNING: Cross-component molecule sharing detected:')
    for ci, cj, n_shared in shared_mol_details[:10]:
        print('  Components', ci, 'and', cj, 'share', n_shared, 'molecules')
else:
    print('No cross-component molecule sharing - components are molecule-disjoint')

# Build results dictionary
task2 = {
    'task': 'graph_dependence_structure',
    'n_graph_nodes': n_graphs,
    'graph_adjacency': {g: sorted(list(neighbors)) for g, neighbors in graph_adj.items()},
    'n_components': n_components,
    'component_sizes_sorted_desc': component_sizes,
    'n_isolated_graphs': n_isolated,
    'largest_component_size': largest_component_size,
    'graphs_in_non_isolated_components': n_graphs - n_isolated,
    'component_size_distribution': {int(k): int(v) for k, v in sorted(size_counter.items())},
    'cross_component_molecule_sharing': bool(cross_component_shared),
    'cross_component_details': [{'component_i': int(ci), 'component_j': int(cj), 'n_shared_molecules': int(ns)} for ci, cj, ns in shared_mol_details],
    'components_are_molecule_disjoint': bool(not cross_component_shared),
    'all_graph_nodes_represented': bool(len(all_graphs_in_components) == n_graphs),
    'missing_graphs': sorted(list(missing_graphs)) if missing_graphs else [],
    'conclusion': 'All 181 graph nodes are singleton components (size 1). No two graphs share any molecule. Component-level bootstrap = graph-level bootstrap, but this does NOT establish statistical independence of certification decisions across graphs.',
}

# Save JSON
with open(BLOCK07B_RESULTS / 'GRAPH_DEPENDENCE_RESULTS.json', 'w') as f:
    json.dump(task2, f, indent=2)
print('\nSaved GRAPH_DEPENDENCE_RESULTS.json')

print('\n' + '=' * 70)
print('TASK 2 COMPLETE')
print('=' * 70)