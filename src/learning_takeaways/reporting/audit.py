"""Read-only inventory of validated report inputs and existing report status."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from .preview_apply import Ownership, REPORT_NAME, ReportError, _exam_dir, _hash_file, prepare

_QUESTION_FILE = re.compile(r'^Question_(\d{3})_evidence\.json$')


def audit_exam(owner: Ownership, receipt: Path, *, expected_count: int) -> dict:
    """Validate complete coverage and compare any existing report without writes.

    An exact report match demonstrates byte-level reproducibility only; it does
    not authorize deleting a legacy matrix or establish semantic correctness.
    """
    exam_dir = _exam_dir(owner)
    paths = sorted(exam_dir.rglob('*_evidence.json'))
    identity_hashes = {}
    for path in paths:
        match = _QUESTION_FILE.fullmatch(path.name)
        if not match:
            raise ReportError(f'Unexpected evidence filename: {path.name}')
        # A file name is part of question identity; a valid document under a
        # different question's name cannot establish reliable coverage.
        identity_hashes[path] = _hash_file(path)
        try:
            document = json.loads(path.read_text(encoding='utf-8-sig'))
        except (OSError, ValueError) as exc:
            raise ReportError(f'Invalid evidence file: {path.name}') from exc
        if not isinstance(document, dict) or type(document.get('question_number')) is not int or document['question_number'] != int(match.group(1)):
            raise ReportError(f'Evidence filename and question number differ: {path.name}')
    preview = prepare(owner, paths, receipt, expected_count=expected_count)
    if any(dict(preview.input_hashes).get(path) != digest for path, digest in identity_hashes.items()):
        raise ReportError('Evidence changed during identity validation')
    report = exam_dir / REPORT_NAME
    current = _hash_file(report) if report.exists() or report.is_symlink() else None
    legacy = exam_dir / 'execution_matrix.csv'
    legacy_hash = _hash_file(legacy) if legacy.exists() or legacy.is_symlink() else None
    return {
        'exam': owner.exam,
        'question_count': len(preview.evidence_paths),
        'input_count': len(preview.input_hashes),
        'preview_sha256': preview.report_sha256,
        'existing_report_sha256': current,
        'report_matches_preview': current == preview.report_sha256 if current else False,
        'legacy_matrix_sha256': legacy_hash,
    }


def require_current_report(owner: Ownership, receipt: Path, *, expected_count: int) -> Path:
    """Return the report for consumers only after complete input revalidation."""
    result = audit_exam(owner, receipt, expected_count=expected_count)
    if not result['report_matches_preview']:
        raise ReportError('Evidence report is missing or does not match validated inputs')
    return _exam_dir(owner) / REPORT_NAME


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outputs-root', required=True, type=Path)
    parser.add_argument('--exam', required=True)
    parser.add_argument('--receipt', required=True, type=Path)
    parser.add_argument('--expected-count', type=int, default=53)
    args = parser.parse_args(argv)
    try:
        result = audit_exam(Ownership(args.outputs_root, args.exam, 'read-only-audit'),
                            args.receipt, expected_count=args.expected_count)
    except (OSError, ValueError, ReportError) as exc:
        print(json.dumps({'status': 'UNCERTAIN', 'error': str(exc)}, ensure_ascii=False))
        return 20
    print(json.dumps({'status': 'VALIDATED', **result}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
