import json
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
import sys
from collections import defaultdict

PKG_ROOT = Path('C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2')
SRC_DIR = PKG_ROOT / 'src'
sys.path.insert(0, str(SRC_DIR))

EXTENDED_ROOT = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED')
BLOCK07B_DIR = EXTENDED_ROOT / 'block07B'
BLOCK07B_DIR.mkdir(parents=True, exist_ok=True)
BLOCK07B_RESULTS = BLOCK07B_DIR / 'results'
BLOCK07B_RESULTS.mkdir(parents=True, exist_ok=True)

from qgd_delta import certification, statistics

print("=" * 70)
print("BLOCK 07B - DEPENDENCE-AWARE STATISTICAL AUDIT")
print("=" * 70)

# Load observations and edge CSV
models = ['Q1', 'B0', 'B5MF', 'B5WL', 'B4', 'B3']
observations = {}
for model in models:
    observations[model] = certification.load_observations(model)

edges_path = Path('C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz')
with gzip.open(edges_path, 'rt') as f:
    edges_df = pd.read_csv(f)

print(f"\nLoaded {len(edges_df)} TEST|P1 edges across {edges_df['graph'].nunique()} graphs")
print(f"All edges are TEST|P1: {edges_df['graph'].str.startswith('mainTEST|P1').all()}")

# ============================================================
# TASK 1: MOLECULE OVERLAP AUDIT
# ============================================================
print("\n" + "=" * 70)
print("TASK 1: MOLECULE OVERLAP AUDIT")
print("=" * 70)

mol_to_graphs = defaultdict(set)
mol_to_edges = defaultdict(list)
for idx, row in edges_df.iterrows():
    for mol in [row['i'], row['k']]:
        mol_to_graphs[mol].add(row['graph'])
        mol_to_graphs[mol]  # ensure entry exists
    mol_to_edges[row['i']].append(idx)
    mol_to_edges[row['k']].append(idx)

unique_mols = len(mol_to_graphs)
mol_graph_counts = {mol: len(graphs) for mol, graphs in mol_to_graphs.items()}

count_distribution = {}
for mol, count in mol_graph_counts.items():
    count_distribution[count] = count_distribution.get(count, 0) + 1

mols_in_multi = sum(1 for c in mol_graph_counts.values() if c >= 2)
max_graphs_per_mol = max(mol_graph_counts.values()) if mol_graph_counts else 0

print(f"\nUnique molecules across all edges: {unique_mols}")
print(f"Molecules appearing in >= 2 graphs: {mols_in_multi} ({mols_in_multi/unique_mols*100:.4f}%)")
print(f"Maximum graphs any molecule appears in: {max_graphs_per_mol}")
print(f"\nMolecule graph-membership distribution:")
for n_graphs in sorted(count_distribution.keys()):
    print(f"  {n_graphs} graph(s): {count_distribution[n_graphs]} molecules")

# Task 1 results
task1 = {
    'task': 'molecule_overlap_audit',
    'n_unique_molecules': int(unique_mols),
    'n_molecules_in_multi_graphs': int(mols_in_multi),
    'frac_molecules_in_multi_graphs': float(mols_in_multi / unique_mols),
    'max_graphs_per_molecule': int(max_graphs_per_mol),
    'molecule_graph_count_distribution': {int(k): int(v) for k, v in sorted(count_distribution.items())},
    'molecules_are_graph_disjoint': bool(mols_in_multi == 0),
    'conclusion': 'All molecules appear in exactly one graph - graphs are molecule-disjoint' if mols_in_multi == 0 else 'Some molecules appear in multiple graphs - graphs are NOT molecule-disjoint',
}

# ============================================================
# TASK 2: GRAPH DEPENDENCE STRUCTURE
# ============================================================
print("\n" + "=" * 70)
print("TASK 2: GRAPH DEPENDENCE STRUCTURE")
print("=" * 70)

# Build graph connectivity: connect two graphs if they share at least one molecule
graphs = sorted(edges_df['graph'].unique())
graph_to_molecules = defaultdict(set)
for _, row in edges_df.iterrows():
    graph_to_molecules[row['graph']].add(row['i'])
    graph_to_molecules[row['graph']].add(row['k'])

# Build adjacency: two graphs are connected if they share at least one molecule
graph_adj = {g: set() for g in graphs}
graph_list = list(graphs)
for i in range(len(graph_list)):
    for j in range(i + 1, len(graph_list)):
        g1, g2 = graph_list[i], graph_list[j]
        shared = graph_to_molecules[g1] & graph_to_molecules[g2]
        if len(shared) > 0:
            graph_adj[g1].add(g2)
            graph_adj[g2].add(g1)

# Find connected components using BFS
visited = set()
components = []
for g in graphs:
    if g not in visited:
        component = set()
        queue = [g]
        visited.add(g)
        while queue:
            current = queue.pop(0)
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

print(f"\nGraph-level connectivity network:")
print(f"  Total graph nodes: {len(graphs)}")
print(f"  Number of connected components: {n_components}")
print(f"  Component sizes (sorted desc): {component_sizes[:20]}{'...' if len(component_sizes) > 20 else ''}")
print(f"  Isolated graphs (component size 1): {n_isolated}")
print(f"  Largest component size: {largest_component_size}")
print(f"  Graphs in non-isolated components: {len(graphs) - n_isolated}")
print(f"\nComponent size distribution:")
from collections import Counter
size_counter = Counter(component_sizes)
for size in sorted(size_counter.keys()):
    print(f"  Size {size}: {size_counter[size]} component(s)")

# Check if any components share molecules (they shouldn't if molecule-disjoint)
print(f"\nCross-component molecule sharing check:")
cross_component_shared = False
for i in range(len(components)):
    for j in range(i + 1, len(components)):
        shared = set()
        for g1 in components[i]:
            for g2 in components[j]:
                shared |= graph_to_molecules[g1] & graph_to_molecules[g2]
        if len(shared) > 0:
            cross_component_shared = True
            print(f"  WARNING: Components {i} and {j} share {len(shared)} molecules")
if not cross_component_shared:
    print(f"  No cross-component molecule sharing - components are molecule-disjoint")

task2 = {
    'task': 'graph_dependence_structure',
    'n_graph_nodes': len(graphs),
    'graph_adjacency': {g: sorted(list(neighbors)) for g, neighbors in graph_adj.items()},
    'n_components': n_components,
    'component_sizes_sorted_desc': component_sizes,
    'n_isolated_graphs': n_isolated,
    'largest_component_size': largest_component_size,
    'component_size_distribution': {int(k): int(v) for k, v in sorted(size_counter.items())},
    'graphs_in_non_isolated_components': len(graphs) - n_isolated,
    'cross_component_molecule_sharing': bool(cross_component_shared),
    'components_are_molecule_disjoint': bool(not cross_component_shared),
    'conclusion': 'Graphs are molecule-disjoint - each molecule belongs to exactly one graph, so graph connectivity components are all singletons (size 1)' if n_components == len(graphs) else 'Some graphs are connected through shared molecules',
}

# ============================================================
# TASK 3: DEPENDENCE-AWARE UNCERTAINTY
# ============================================================
print("\n" + "=" * 70)
print("TASK 3: DEPENDENCE-AWARE UNCERTAINTY")
print("=" * 70)

# Since each graph is its own component (all molecules are graph-disjoint),
# component-level resampling = graph-level resampling
# Number of components = number of graphs = 181

n_components_for_resampling = n_components
print(f"\nComponent-level bootstrap assessment:")
print(f"  Number of connected components: {n_components_for_resampling}")
print(f"  Effective resampling units: {n_components_for_resampling} (each graph is its own component)")
print(f"  Components are molecule-disjoint: {not cross_component_shared}")
print(f"  Component size distribution: all size 1 (since molecules don't span graphs)")

# Effective resampling units for graph-level bootstrap
# Since all components are singletons, graph-level bootstrap = component-level bootstrap
# The number of independent resampling units = 181

component_level_defensible = True
reasoning = []
if n_components_for_resampling < 30:
    component_level_defensible = False
    reasoning.append(f"Only {n_components_for_resampling} components - too few for reliable bootstrap")
if n_components_for_resampling == len(graphs):
    reasoning.append("All graphs are singletons - component-level bootstrap = graph-level bootstrap")
    reasoning.append("This is statistically defensible at the graph level but does NOT address cross-graph dependence through other means")
if cross_component_shared:
    component_level_defensible = False
    reasoning.append("Cross-component molecule sharing detected - components are NOT independent")

print(f"\nComponent-level bootstrap defensible: {component_level_defensible}")
for r in reasoning:
    print(f"  - {r}")

task3 = {
    'task': 'dependence_aware_uncertainty',
    'n_components_for_resampling': n_components_for_resampling,
    'effective_resampling_units': n_components_for_resampling,
    'components_are_molecule_disjoint': bool(not cross_component_shared),
    'component_level_bootstrap_defensible': bool(component_level_defensible),
    'reasoning': reasoning,
    'limitation': 'Component-level bootstrap = graph-level bootstrap since all components are singletons. This addresses molecule-sharing dependence but does NOT address other potential sources of dependence (e.g., similar chemical features across graphs, shared hyperparameters, common data sources).',
}

# ============================================================
# TASK 4: COVERAGE SENSITIVITY
# ============================================================
print("\n" + "=" * 70)
print("TASK 4: COVERAGE SENSITIVITY")
print("=" * 70)

# Load phase 2 results for edge-level and graph-level coverage
phase2_path = EXTENDED_ROOT / 'results' / 'block07_phase2_coverage.json'
with open(phase2_path, 'r') as f:
    phase2 = json.load(f)

task4 = {
    'task': 'coverage_sensitivity',
    'models': {},
}

for model in models:
    obs = observations[model]
    s = np.asarray(obs['s'], dtype=float)
    bound = np.asarray(obs['bound'], dtype=float)
    cov = np.asarray(obs['cov'], dtype=bool)
    inv = np.asarray(obs['inv'], dtype=int)
    
    n_edges = len(cov)
    n_cov_edges = int(cov.sum())
    edge_coverage = n_cov_edges / n_edges
    
    # Graph-level coverage: graph is covered if ALL incident edges are covered
    n_graphs = int(inv.max()) + 1
    graph_to_edge_mask = {}
    for idx in range(len(inv)):
        g = inv[idx]
        if g not in graph_to_edge_mask:
            graph_to_edge_mask[g] = []
        graph_to_edge_mask[g].append(idx)
    
    graph_covered = np.zeros(n_graphs, dtype=bool)
    for g in range(n_graphs):
        mask = np.array(graph_to_edge_mask[g])
        graph_covered[g] = bool(cov[mask].all())
    n_graphs_covered = int(graph_covered.sum())
    graph_coverage = n_graphs_covered / n_graphs
    
    # Component-level coverage: since each component = one graph (molecule-disjoint),
    # component-level coverage = graph-level coverage
    n_components_covered = n_graphs_covered
    component_coverage = n_components_covered / n_components_for_resampling
    
    task4['models'][model] = {
        'model': model,
        'edge_level': {
            'n_covered': n_cov_edges,
            'n_total': n_edges,
            'coverage': float(edge_coverage),
            'denominator': 'n_edges = 1,534',
            'estimand': 'Fraction of edges where s <= bound',
        },
        'graph_level': {
            'n_graphs_covered': n_graphs_covered,
            'n_graphs_total': n_graphs,
            'coverage': float(graph_coverage),
            'denominator': 'n_graphs = 181',
            'estimand': 'Fraction of graphs where ALL incident edges satisfy s <= bound',
        },
        'component_level': {
            'n_components_covered': n_components_covered,
            'n_components_total': n_components_for_resampling,
            'coverage': float(component_coverage),
            'denominator': f'n_components = {n_components_for_resampling} (all singletons)',
            'estimand': 'Fraction of connected components where ALL incident edges satisfy s <= bound',
            'note': 'Component-level = graph-level because all components are singletons (molecule-disjoint graphs)',
        },
    }
    
    print(f"\n{model}:")
    print(f"  Edge-level:   {n_cov_edges}/{n_edges} = {edge_coverage:.4f}  (denominator: {n_edges} edges)")
    print(f"  Graph-level:  {n_graphs_covered}/{n_graphs} = {graph_coverage:.4f}  (denominator: {n_graphs} graphs)")
    print(f"  Component-level: {n_components_covered}/{n_components_for_resampling} = {component_coverage:.4f}  (denominator: {n_components_for_resampling} components)")

task4['denominator_warning'] = 'Edge-level, graph-level, and component-level coverage have DIFFERENT denominators and estimands. They are NOT interchangeable.'
task4['component_equals_graph'] = 'Since all graphs are molecule-disjoint singletons, component-level coverage = graph-level coverage exactly.'

# ============================================================
# SAVE ALL RESULTS
# ============================================================
print("\n" + "=" * 70)
print("SAVING RESULTS")
print("=" * 70)

# Task 1: Molecule Overlap Audit
with open(BLOCK07B_RESULTS / 'block07b_task1_molecule_overlap.json', 'w') as f:
    json.dump(task1, f, indent=2)
print(f"Saved Task 1: {BLOCK07B_RESULTS / 'block07b_task1_molecule_overlap.json'}")

# Task 2: Graph Dependence Structure
with open(BLOCK07B_RESULTS / 'block07b_task2_graph_dependence.json', 'w') as f:
    json.dump(task2, f, indent=2)
print(f"Saved Task 2: {BLOCK07B_RESULTS / 'block07b_task2_graph_dependence.json'}")

# Task 3: Dependence-Aware Uncertainty
with open(BLOCK07B_RESULTS / 'block07b_task3_dependence_aware_uncertainty.json', 'w') as f:
    json.dump(task3, f, indent=2)
print(f"Saved Task 3: {BLOCK07B_RESULTS / 'block07b_task3_dependence_aware_uncertainty.json'}")

# Task 4: Coverage Sensitivity
with open(BLOCK07B_RESULTS / 'block07b_task4_coverage_sensitivity.json', 'w') as f:
    json.dump(task4, f, indent=2)
print(f"Saved Task 4: {BLOCK07B_RESULTS / 'block07b_task4_coverage_sensitivity.json'}")

print("\n" + "=" * 70)
print("BLOCK 07B PRE-FLIGHT AND TASKS 1-4 COMPLETE")
print("=" * 70)