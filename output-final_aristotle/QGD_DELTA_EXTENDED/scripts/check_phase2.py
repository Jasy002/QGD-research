import json
from pathlib import Path

path = Path('C:/Users/Jasmine/AppData/Local/Temp/opencode/check_phase2.py')
print(f'Script exists: {path.exists()}')

# Check phase2 json
p2 = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED/results/block07_phase2_coverage.json')
print(f'Phase2 JSON exists: {p2.exists()}')
if p2.exists():
    with open(p2, 'r') as f:
        data = json.load(f)
    print(f'Top-level keys: {list(data.keys())}')
    print(f'Models: {list(data.get("models", {}).keys())}')
    if 'models' in data and 'Q1' in data['models']:
        q1 = data['models']['Q1']
        print(f'Q1 keys: {list(q1.keys())}')
        print(f'Edge-level keys: {list(q1.get("edge_level", {}).keys())}')
        print(f'Graph-level keys: {list(q1.get("graph_level", {}).keys())}')
        print(f'Summarize comparison keys: {list(q1.get("summarize_comparison", {}).keys())}')
        print(f'Undercoverage keys: {list(q1.get("undercoverage_assessment", {}).keys())}')
        print(f'\nQ1 edge_level: {q1.get("edge_level")}')
        print(f'Q1 graph_level: {q1.get("graph_level")}')