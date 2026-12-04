"""Exercise the TOML backport branch without requiring a second interpreter."""
import os
from pathlib import Path
import subprocess
import sys


def test_config_imports_backport_when_stdlib_tomllib_is_unavailable():
    root = Path(__file__).resolve().parents[3]
    code = """
import sys, types
sys.modules['tomllib'] = None
backport = types.ModuleType('tomli')
sys.modules['tomli'] = backport
from learning_takeaways.orchestration.takeaway_orchestrator import config
assert config.tomllib is backport
"""
    env = dict(os.environ, PYTHONPATH=str(root / 'src'), PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([sys.executable, '-c', code], cwd=root, env=env,
                   capture_output=True, text=True, timeout=30, check=True)
