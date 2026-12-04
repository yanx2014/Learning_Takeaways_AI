"""Preview or explicitly create one field-evidence report; preserve legacy data."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from .audit import audit_exam
from .preview_apply import Ownership, ReportError, _exam_dir, apply, prepare


def migrate_exam(owner: Ownership, receipt: Path, *, expected_count: int,
                 reviewed_preview_sha256: str, expected_prior_sha256: str | None) -> str:
    """Apply an independently reviewed preview; source and matrix are untouched."""
    if not re.fullmatch(r'[0-9a-f]{64}', reviewed_preview_sha256):
        raise ReportError('A reviewed preview SHA-256 is required')
    audit = audit_exam(owner, receipt, expected_count=expected_count)
    if audit['preview_sha256'] != reviewed_preview_sha256:
        raise ReportError('Reviewed preview differs from current validated inputs')
    if audit['existing_report_sha256'] != expected_prior_sha256:
        raise ReportError('Existing report differs from reviewed prior hash')
    exam_dir = _exam_dir(owner)
    paths = sorted(exam_dir.rglob('*_evidence.json'))
    preview = prepare(owner, paths, receipt, expected_count=expected_count)
    if preview.report_sha256 != reviewed_preview_sha256:
        raise ReportError('Preview changed before apply')
    return apply(preview, owner=owner, expected_prior_sha256=expected_prior_sha256)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outputs-root', required=True, type=Path)
    parser.add_argument('--exam', required=True)
    parser.add_argument('--receipt', required=True, type=Path)
    parser.add_argument('--expected-count', type=int, default=53)
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--apply', action='store_true', help='Write report after reviewed hash checks')
    parser.add_argument('--reviewed-preview-sha256')
    parser.add_argument('--expected-prior', help='Prior report hash, or absent when no report exists')
    args = parser.parse_args(argv)
    owner = Ownership(args.outputs_root, args.exam, args.run_id)
    try:
        if args.apply:
            if not args.reviewed_preview_sha256 or not args.expected_prior:
                raise ReportError('Apply requires --reviewed-preview-sha256 and --expected-prior')
            prior = None if args.expected_prior == 'absent' else args.expected_prior
            digest = migrate_exam(owner, args.receipt, expected_count=args.expected_count,
                                  reviewed_preview_sha256=args.reviewed_preview_sha256,
                                  expected_prior_sha256=prior)
            result = {'status': 'APPLIED', 'report_sha256': digest}
        else:
            if args.reviewed_preview_sha256 or args.expected_prior:
                raise ReportError('Review hashes are only valid with --apply')
            result = {'status': 'PREVIEW', **audit_exam(owner, args.receipt, expected_count=args.expected_count)}
    except (OSError, ValueError, ReportError) as exc:
        print(json.dumps({'status': 'UNCERTAIN', 'error': str(exc)}, ensure_ascii=False))
        return 20
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
