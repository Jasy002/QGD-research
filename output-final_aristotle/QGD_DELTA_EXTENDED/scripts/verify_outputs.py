import json
from pathlib import Path

results_dir = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED/results')
files = [
    'block07_phase3_validity.json',
    'block07_phase4_undercoverage.json',
    'block07_phase5_uncertainty.json',
    'block07_phase6_comparison.json',
]

print('Output file verification:')
all_valid = True
for fname in files:
    fpath = results_dir / fname
    exists = fpath.exists()
    if exists:
        try:
            with open(fpath, 'r') as f:
                data = json.load(f)
            size = fpath.stat().st_size
            print(f'  {fname}: EXISTS ({size} bytes), valid JSON')
            if fname == 'block07_phase3_validity.json':
                print(f'    phase: {data.get("phase")}')
                print(f'    formula_level_disjoint: {data.get("formula_level_disjoint")}')
            elif fname == 'block07_phase4_undercoverage.json':
                print(f'    phase: {data.get("phase")}')
                print(f'    nominal_level: {data.get("nominal_level")}')
                print(f'    models: {list(data.get("models", {}).keys())}')
            elif fname == 'block07_phase5_uncertainty.json':
                print(f'    phase: {data.get("phase")}')
                print(f'    models: {list(data.get("models", {}).keys())}')
            elif fname == 'block07_phase6_comparison.json':
                print(f'    phase: {data.get("phase")}')
                print(f'    reference: {data.get("reference")}')
                print(f'    family: {data.get("family")}')
                print(f'    comparisons: {list(data.get("comparisons", {}).keys())}')
        except json.JSONDecodeError as e:
            print(f'  {fname}: EXISTS but INVALID JSON - {e}')
            all_valid = False
    else:
        print(f'  {fname}: MISSING')
        all_valid = False

print(f'\nAll files valid: {all_valid}')