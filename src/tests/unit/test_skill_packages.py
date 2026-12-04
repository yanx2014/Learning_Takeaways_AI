"""Release tests use synthetic resources and never read model evaluations."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from learning_takeaways.tooling.build_skills import REQUIRED_MODULES, SKILLS, build, resources


@pytest.fixture
def project(tmp_path):
    for skill in SKILLS:
        path = tmp_path / "skills" / skill / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("---\nname: " + skill + "\ndescription: Test\n---\n[Guide](../../docs/portability.md)")
    for name in ("portability.md", "terminal-controls.md"):
        path = tmp_path / "docs" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text("# Tested resource\n")
    package = tmp_path / "src" / "learning_takeaways"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text('"""Fixture package."""\n')
    for name in REQUIRED_MODULES:
        path = package / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('# Synthetic module for archive selection tests only.\n')
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "fixture"\nversion = "0.0.0"\n')
    schemas = tmp_path / "schemas"
    schemas.mkdir()
    (schemas / "takeaway_output_schema.json").write_text('{}\n')
    for name in ("Inputs", "Outputs", "State", "Logs", "tests/model evaluation"):
        path = tmp_path / name
        path.mkdir(parents=True)
        (path / "private.json").write_text('{"secret":"must not ship"}')
    return tmp_path


def test_archives_are_reproducible_complete_and_manifested(project, tmp_path):
    first = build(project, tmp_path / "first")
    second = build(project, tmp_path / "second")
    for left, right in zip(first, second):
        assert left.read_bytes() == right.read_bytes()
        with ZipFile(left) as archive:
            names = archive.namelist()
            assert names == sorted(names)
            assert not any("private.json" in name for name in names)
            prefix = left.stem + "/"
            manifest = json.loads(archive.read(prefix + "release-manifest.json"))
            assert "SKILL.md" in manifest
            assert "runtime/src/learning_takeaways/__init__.py" in manifest
            assert "runtime/pyproject.toml" in manifest
            for name, digest in manifest.items():
                assert hashlib.sha256(archive.read(prefix + name)).hexdigest() == digest
            assert b"../../docs/" not in archive.read(prefix + "SKILL.md")


def test_missing_schema_blocks_before_output_creation(project, tmp_path):
    (project / "schemas" / "takeaway_output_schema.json").unlink()
    destination = tmp_path / "release"
    with pytest.raises(ValueError, match="schema"):
        build(project, destination)
    assert not destination.exists()


def test_linked_release_source_is_rejected(project, tmp_path):
    linked = project / "src" / "learning_takeaways" / "linked.py"
    outside = tmp_path / "outside.py"
    outside.write_text("secret = True\n")
    try:
        linked.symlink_to(outside)
    except OSError:
        pytest.skip("Host does not permit symbolic link creation")
    with pytest.raises(ValueError, match="Linked"):
        resources(project, SKILLS[0])


def test_unknown_skill_is_rejected(project):
    with pytest.raises(ValueError, match="Unknown skill"):
        resources(project, "unregistered")


def test_incomplete_runtime_cannot_be_released(project, tmp_path):
    (project / "src" / "learning_takeaways" / REQUIRED_MODULES[1]).unlink()
    destination = tmp_path / "incomplete"
    with pytest.raises(ValueError, match="Incomplete shared runtime"):
        build(project, destination)
    assert not destination.exists()


def test_migrated_schema_resources_supersede_legacy_copies(project):
    generation = project / "src" / "learning_takeaways" / "generation"
    (generation / "takeaway_output_schema.json").write_text('{"version":"current"}')
    payload = resources(project, SKILLS[0])
    current = "runtime/src/learning_takeaways/generation/takeaway_output_schema.json"
    assert current in payload
    assert "runtime/schemas/takeaway_output_schema.json" not in payload
