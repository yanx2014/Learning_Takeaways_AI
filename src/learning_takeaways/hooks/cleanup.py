from __future__ import annotations

import json
import hashlib
import os
import stat
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


class CleanupError(RuntimeError):
    pass


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def _assert_lexical_within(path: Path, root: Path) -> None:
    absolute_path = Path(os.path.abspath(path))
    absolute_root = Path(os.path.abspath(root))
    try:
        absolute_path.relative_to(absolute_root)
    except ValueError as exc:
        raise CleanupError(f"Refusing cleanup outside {absolute_root}: {absolute_path}") from exc
    if absolute_path == absolute_root:
        raise CleanupError(f"Refusing cleanup of protected root: {absolute_root}")
    # Refuse links and Windows junctions in every existing component. A lexical
    # check alone cannot stop a directory link from redirecting deletion.
    components = list(reversed(absolute_root.parents)) + [absolute_root]
    current = absolute_root
    for component in absolute_path.relative_to(absolute_root).parts:
        current = current / component
        components.append(current)
    for current in components:
        try:
            attributes = getattr(current.lstat(), 'st_file_attributes', 0)
        except FileNotFoundError:
            attributes = 0
        if current.is_symlink() or attributes & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0):
            raise CleanupError(f"Refusing cleanup through link or junction: {current}")
    try:
        absolute_path.resolve().relative_to(absolute_root.resolve())
    except ValueError as exc:
        raise CleanupError(f"Refusing cleanup outside resolved root: {absolute_path}") from exc


def remove_generated_tree(target: Path, allowed_root: Path) -> list[str]:
    _assert_lexical_within(target, allowed_root)
    if not target.exists() and not target.is_symlink():
        return []
    removed: list[str] = []
    if target.is_symlink() or target.is_file():
        target.unlink()
        return [str(target)]
    for child in list(target.iterdir()):
        removed.extend(remove_generated_tree(child, allowed_root))
    target.rmdir()
    removed.append(str(target))
    return removed


def cleanup_registered_files(temporary_root: Path, records: dict[str, str]) -> list[str]:
    """Remove exact, hash-verified files supplied by a trusted ownership registry.

    Validation is completed for every entry before deletion. This does not claim
    protection from a hostile process replacing paths concurrently; callers
    must hold the workflow's exclusive ownership lock.
    """
    root = Path(os.path.abspath(temporary_root))
    entries = []
    for relative, expected in records.items():
        candidate = Path(relative)
        if candidate.is_absolute() or '..' in candidate.parts or not candidate.parts:
            raise CleanupError(f"Invalid registered path: {relative}")
        target = root / candidate
        _assert_lexical_within(target, root)
        if not target.is_file() or target.is_symlink():
            raise CleanupError(f"Registered artifact is not a regular file: {target}")
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != expected:
            raise CleanupError(f"Registered artifact hash changed: {target}")
        entries.append(target)
    removed = []
    for target in entries:
        _assert_lexical_within(target, root)
        target.unlink()
        removed.append(str(target))
    return removed


def allowed_question_names(number: int) -> set[str]:
    return {
        f"Question_{number:03d}_evidence.json",
        f"Question_{number:03d}_evidence.md",
        f"Question_{number:03d}_takeaways.md",
    }


def prune_question_output(question_dir: Path, number: int, outputs_root: Path) -> list[str]:
    _assert_lexical_within(question_dir, outputs_root)
    if not question_dir.exists():
        raise CleanupError(f"Question output directory does not exist: {question_dir}")
    allowed = allowed_question_names(number)
    missing = sorted(name for name in allowed if not (question_dir / name).is_file())
    if missing:
        raise CleanupError(f"Cannot clean Question {number}; missing final files: {missing}")
    remaining = {child.name for child in question_dir.iterdir()}
    if remaining != allowed:
        raise CleanupError(
            f"Question {number} contains unregistered files; cleanup stopped: {sorted(remaining - allowed)}"
        )
    return []


def cleanup_job_workspace(
    work_range: Path,
    lower: int,
    upper: int,
    temporary_root: Path,
) -> list[str]:
    _assert_lexical_within(work_range, temporary_root)
    # A question directory name does not prove that every nested file belongs to
    # this run. Preserve it until the workflow records individual artifact owners.
    candidates = [work_range / f"Question_{number:03d}" for number in range(lower, upper + 1)]
    candidates.append(work_range / f"Job_{lower:03d}_{upper:03d}.log")
    existing = [path for path in candidates if path.exists() or path.is_symlink()]
    if existing:
        raise CleanupError("Job cleanup requires a registered artifact ownership list")
    return []


def cleanup_legacy_quarantine(legacy_root: Path, quarantine_root: Path) -> list[str]:
    _assert_lexical_within(legacy_root, quarantine_root)
    return remove_generated_tree(legacy_root, quarantine_root)


def write_cleanup_receipt(
    receipt_path: Path,
    *,
    range_id: str,
    lower: int,
    upper: int,
    removed_paths: Iterable[str],
    deleted_thread_ids: Iterable[str],
    ephemeral_thread_ids: Iterable[str],
) -> dict[str, Any]:
    payload = {
        "schema_version": "1.0.0",
        "range_id": range_id,
        "job_lower": lower,
        "job_upper": upper,
        "status": "CLEANED",
        "removed_paths": sorted(set(removed_paths)),
        "deleted_thread_ids": sorted(set(deleted_thread_ids)),
        "ephemeral_thread_ids": sorted(set(ephemeral_thread_ids)),
        "completed_at": now(),
    }
    atomic_json(receipt_path, payload)
    return payload
