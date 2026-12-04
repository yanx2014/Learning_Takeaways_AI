"""The active project implementation and test Python live under src/."""
from pathlib import Path
import os


def test_python_files_are_in_src():
    root = Path(__file__).resolve().parents[3]
    unexpected = list(root.glob('*.py'))
    for name in ('Runtime', 'Source', 'tests'):
        tree = root / name
        if not tree.is_dir():
            continue
        for directory, subdirs, files in os.walk(tree):
            # The evaluation series is intentionally outside ordinary discovery.
            subdirs[:] = [item for item in subdirs if item not in {'model evaluation', '__pycache__', '.transaction'}]
            unexpected.extend(Path(directory) / file for file in files if file.endswith('.py'))
    assert not unexpected, f'Python outside src/: {unexpected}'
