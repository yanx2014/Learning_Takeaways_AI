"""Exercise the actual packaged core away from the source checkout.

This establishes local imports and schema availability only; it does not
establish provider skill discovery or native subagent support.
"""
import os
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import jsonschema
import pytest

from learning_takeaways.tooling.build_skills import build


@pytest.mark.parametrize('skill_index', [0, 1])
def test_extracted_bundle_imports_and_loads_schema(tmp_path, skill_index):
    project = Path(__file__).resolve().parents[3]
    archive_path = build(project, tmp_path / 'archives')[skill_index]
    unpacked = tmp_path / 'unpacked directory'
    with ZipFile(archive_path) as archive:
        archive.extractall(unpacked)
    skill_dir = unpacked / archive_path.stem
    code = r'''
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
sys.path.append(sys.argv[2])
from jsonschema import Draft202012Validator
from learning_takeaways.generation import semantic_contract, stage_execution, finalize_takeaway
from learning_takeaways.extraction import question_links
schema = Path(finalize_takeaway.__file__).with_name('takeaway_output_schema.json')
Draft202012Validator.check_schema(json.loads(schema.read_text(encoding='utf-8')))
assert len(semantic_contract.STAGE_ORDER) == 5
assert callable(stage_execution.StageExecution)
assert callable(question_links.extract_file)
assert Path(finalize_takeaway.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve())
'''
    runtime_src = skill_dir / 'runtime' / 'src'
    dependency_root = Path(jsonschema.__file__).resolve().parent.parent
    result = subprocess.run([sys.executable, '-I', '-c', code, str(runtime_src), str(dependency_root)],
                            cwd=tmp_path, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'},
                            text=True, capture_output=True, timeout=30)
    assert result.returncode == 0, result.stderr
    # Both links are rewritten to files included alongside the installed skill.
    entrypoint = (skill_dir / 'SKILL.md').read_text(encoding='utf-8')
    assert '(references/portability.md)' in entrypoint
    assert '(references/terminal-controls.md)' in entrypoint
    assert (skill_dir / 'references' / 'portability.md').is_file()
    assert (skill_dir / 'references' / 'terminal-controls.md').is_file()
