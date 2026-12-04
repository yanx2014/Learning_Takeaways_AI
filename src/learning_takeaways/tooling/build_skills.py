"""Build reproducible source bundles without reading project execution data."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

SKILLS = ("create-learning-takeaways", "review-takeaway-evidence")
DOCUMENTS = ("portability.md", "terminal-controls.md")
EXCLUDED = {"__pycache__", ".git", ".pytest_cache", ".orchestrator_runs", "historical"}
REQUIRED_MODULES = (
    "extraction/question_links.py",
    "generation/semantic_contract.py",
    "generation/stage_execution.py",
    "generation/finalize_takeaway.py",
    "generation/merge_verifier_result.py",
)


def _read_file(path: Path, project: Path) -> bytes:
    """Reject linked ancestors as well as a linked leaf before packaging."""
    relative = path.relative_to(project)
    current = project
    for component in relative.parts:
        current = current / component
        if current.is_symlink() or getattr(current, "is_junction", lambda: False)():
            raise ValueError(f"Linked release resource is forbidden: {current}")
    if not path.resolve().is_relative_to(project.resolve()):
        raise ValueError(f"Release resource escapes project: {path}")
    return path.read_bytes()


def resources(project: Path, skill: str) -> dict[str, bytes]:
    """Select public code/contracts explicitly; never traverse exam or state roots."""
    project = project.absolute()
    if skill not in SKILLS:
        raise ValueError(f"Unknown skill: {skill}")
    selected: dict[str, bytes] = {}
    skill_root = project / "skills" / skill
    for path in sorted(skill_root.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".yaml", ".yml"}:
            selected[path.relative_to(skill_root).as_posix()] = _read_file(path, project)
    if "SKILL.md" not in selected:
        raise ValueError(f"Missing SKILL.md for {skill}")
    # Installed instructions use package-local references, independent of checkout paths.
    selected["SKILL.md"] = selected["SKILL.md"].replace(b"../../docs/", b"references/")
    for name in DOCUMENTS:
        selected[f"references/{name}"] = _read_file(project / "docs" / name, project)
    package = project / "src" / "learning_takeaways"
    missing = [name for name in REQUIRED_MODULES if not (package / name).is_file()]
    if missing:
        raise ValueError("Incomplete shared runtime; missing modules: " + ", ".join(missing))
    code = [p for p in sorted(package.rglob("*.py")) if not EXCLUDED.intersection(p.parts)]
    if not code:
        raise ValueError("Missing shared Python package")
    for path in code:
        selected["runtime/" + path.relative_to(project).as_posix()] = _read_file(path, project)
    # Prefer migrated package resources. Legacy paths are a migration fallback,
    # never a second copy of the active contract in the same release.
    migrated = package / "generation"
    schema_roots = ([migrated] if (migrated / "takeaway_output_schema.json").is_file()
                    else [project / "schemas", project / "Runtime" / "Skill"])
    schemas = []
    for root in schema_roots:
        schemas.extend(p for p in sorted(root.rglob("*.json"))
                       if "schema" in p.name and not EXCLUDED.intersection(p.parts))
    if not any(p.name == "takeaway_output_schema.json" for p in schemas):
        raise ValueError("Missing current takeaway output schema")
    for path in schemas:
        selected["runtime/" + path.relative_to(project).as_posix()] = _read_file(path, project)
    metadata = project / "pyproject.toml"
    if not metadata.is_file():
        raise ValueError("Missing dependency metadata: pyproject.toml")
    selected["runtime/pyproject.toml"] = _read_file(metadata, project)
    manifest = {name: hashlib.sha256(data).hexdigest() for name, data in sorted(selected.items())}
    selected["release-manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    return selected


def build(project: Path, output: Path) -> list[Path]:
    """Write stable archive bytes: sorted names, fixed timestamps and permissions."""
    payloads = {skill: resources(project, skill) for skill in SKILLS}
    output.mkdir(parents=True, exist_ok=True)
    archives = []
    for skill, payload in payloads.items():
        destination = output / f"{skill}.zip"
        with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
            for name, data in sorted(payload.items()):
                entry = ZipInfo(f"{skill}/{name}", date_time=(1980, 1, 1, 0, 0, 0))
                entry.compress_type = ZIP_DEFLATED
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
        archives.append(destination)
    return archives


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        for path in build(args.project, args.output):
            print(path)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Packaging failed: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
