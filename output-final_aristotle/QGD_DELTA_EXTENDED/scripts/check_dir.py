from pathlib import Path

scripts_dir = Path('C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED/scripts')
print(f'Scripts dir exists: {scripts_dir.exists()}')
if scripts_dir.exists():
    for item in scripts_dir.iterdir():
        print(f'  {item.name}')