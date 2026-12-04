"""Keep default pytest collection within the maintained fixture test tree."""
import os
from pathlib import Path
import subprocess
import sys


def test_default_discovery_stays_in_src_tests():
    root = Path(__file__).resolve().parents[3]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    result = subprocess.run(
        [sys.executable, '-m', 'pytest', '--collect-only', '-q', '-p', 'no:cacheprovider'],
        cwd=root, env=env, capture_output=True, text=True, timeout=60, check=True,
    )
    nodes = [line.replace('\\', '/') for line in result.stdout.splitlines() if '::' in line]
    assert nodes
    assert all(node.startswith('src/tests/') for node in nodes)
