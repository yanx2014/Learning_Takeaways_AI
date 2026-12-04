"""Preview and guarded commit of one exam's evidence report.

The caller supplies a trusted ownership grant. Writers cooperating with this
module use an exclusive lock; other processes must not write the same output.
This module does not remove legacy matrices or modify source evidence.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import tempfile
from jsonschema.exceptions import ValidationError

from .field_evidence import build_exam_rows, csv_text
from learning_takeaways.generation.finalize_takeaway import validate_final_document
from learning_takeaways.generation import finalize_takeaway

REPORT_NAME = "takeaway_field_evidence.csv"
_DIGEST = re.compile(r"^[0-9a-f]{64}$")


class ReportError(RuntimeError):
    """The report cannot be safely prepared or committed."""


@dataclass(frozen=True)
class Ownership:
    """Trusted parent grant identifying one exam and its output directory."""

    outputs_root: Path
    exam: str
    run_id: str


@dataclass(frozen=True)
class Preview:
    owner: Ownership
    expected_count: int
    evidence_paths: tuple[Path, ...]
    receipt_path: Path
    input_hashes: tuple[tuple[Path, str], ...]
    report_bytes: bytes
    report_sha256: str


def _absolute(path: Path) -> Path:
    return Path(os.path.abspath(path))


def _reject_links(path: Path) -> None:
    """Refuse links or reparse points in any existing path component."""
    path = _absolute(path)
    for component in (*reversed(path.parents), path):
        try:
            details = component.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(details.st_mode) or getattr(details, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0):
            raise ReportError(f"Linked path is not permitted: {component}")


def _exam_dir(owner: Ownership) -> Path:
    if not owner.run_id or not owner.run_id.strip():
        raise ReportError("A run owner is required")
    if not owner.exam or owner.exam in {'.', '..'} or any(c in owner.exam for c in ('/', '\\', ':')):
        raise ReportError("Exam must be a single path component")
    root = _absolute(Path(owner.outputs_root))
    exam_dir = root / owner.exam
    _reject_links(exam_dir)
    if not root.is_dir() or not exam_dir.is_dir():
        raise ReportError("The authorized exam directory must already exist")
    if exam_dir.resolve().parent != root.resolve():
        raise ReportError("Exam directory escapes the authorized root")
    return exam_dir


def _hash_file(path: Path) -> str:
    _reject_links(path)
    if not path.is_file():
        raise ReportError(f"Required regular file is missing: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _validate_document(document):
    schema = Path(finalize_takeaway.__file__).with_name('takeaway_output_schema.json')
    validate_final_document(document, schema)


def prepare(owner: Ownership, evidence_paths, receipt_path: Path, *, expected_count: int) -> Preview:
    """Create a deterministic, read-only snapshot for an authorized exam."""
    exam_dir = _exam_dir(owner)
    evidence = tuple(_absolute(Path(path)) for path in evidence_paths)
    receipt_path = _absolute(Path(receipt_path))
    if len(set(evidence)) != len(evidence):
        raise ReportError("Duplicate evidence file")
    for path in evidence:
        try:
            path.relative_to(exam_dir)
        except ValueError as exc:
            raise ReportError(f"Evidence outside authorized exam: {path}") from exc
        if not path.name.endswith('_evidence.json'):
            raise ReportError(f"Unexpected evidence filename: {path}")
    inputs = evidence + (receipt_path,)
    before = tuple((path, _hash_file(path)) for path in inputs)
    try:
        receipt = json.loads(receipt_path.read_text(encoding='utf-8-sig'))
        for path in evidence:
            _validate_document(json.loads(path.read_text(encoding='utf-8-sig')))
        rows = build_exam_rows(owner.exam, evidence, receipt, expected_count=expected_count)
        # Portable output paths avoid publishing the user's local home directory.
        root = _absolute(Path(owner.outputs_root))
        for row in rows:
            row['evidence_json_path'] = Path(row['evidence_json_path']).relative_to(root).as_posix()
    except (OSError, ValueError, TypeError, ValidationError) as exc:
        raise ReportError(f"Cannot build validated preview: {exc}") from exc
    if before != tuple((path, _hash_file(path)) for path in inputs):
        raise ReportError("Input changed while building the preview")
    content = csv_text(rows).encode('utf-8')
    return Preview(owner, expected_count, evidence, receipt_path, before, content, hashlib.sha256(content).hexdigest())


def apply(preview: Preview, *, owner: Ownership, expected_prior_sha256: str | None) -> str:
    """Commit a reviewed preview atomically; None requires an absent destination.

    A matching owner grant and prior digest are mandatory. The lock coordinates
    writers using this module; it cannot protect against external writers that
    ignore the lock or against hostile concurrent path replacement.
    """
    if owner != preview.owner:
        raise ReportError("Preview ownership does not match the caller")
    if expected_prior_sha256 is not None and not _DIGEST.fullmatch(expected_prior_sha256):
        raise ReportError("Expected prior SHA-256 must be lowercase hex or None")
    if hashlib.sha256(preview.report_bytes).hexdigest() != preview.report_sha256:
        raise ReportError("Preview bytes do not match preview digest")
    exam_dir = _exam_dir(owner)
    destination = exam_dir / REPORT_NAME
    lock = exam_dir / ('.' + REPORT_NAME + '.lock')
    _reject_links(destination)
    _reject_links(lock)
    lock_fd = None
    temporary = None
    try:
        try:
            lock_fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as exc:
            raise ReportError("Report is locked; investigate its owner before recovery") from exc
        os.write(lock_fd, owner.run_id.encode('utf-8'))
        os.fsync(lock_fd)
        if tuple((p, _hash_file(p)) for p, _ in preview.input_hashes) != preview.input_hashes:
            raise ReportError("Evidence or migration receipt changed since preview")
        fresh = prepare(owner, preview.evidence_paths, preview.receipt_path, expected_count=preview.expected_count)
        if fresh != preview:
            raise ReportError("Preview no longer matches validated inputs")
        current = _hash_file(destination) if destination.exists() else None
        if current != expected_prior_sha256:
            raise ReportError("Destination differs from expected prior hash")
        if current == preview.report_sha256:
            return current
        fd, name = tempfile.mkstemp(prefix='.' + REPORT_NAME + '.', suffix='.tmp', dir=exam_dir)
        temporary = Path(name)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(preview.report_bytes)
            stream.flush()
            os.fsync(stream.fileno())
        if tuple((p, _hash_file(p)) for p, _ in preview.input_hashes) != preview.input_hashes:
            raise ReportError("Evidence or migration receipt changed during commit")
        _reject_links(destination)
        if (_hash_file(destination) if destination.exists() else None) != expected_prior_sha256:
            raise ReportError("Destination changed during commit")
        os.replace(temporary, destination)
        temporary = None
        if _hash_file(destination) != preview.report_sha256:
            raise ReportError("Report readback failed; manual review required")
        return preview.report_sha256
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        if lock_fd is not None:
            os.close(lock_fd)
            lock.unlink(missing_ok=True)
