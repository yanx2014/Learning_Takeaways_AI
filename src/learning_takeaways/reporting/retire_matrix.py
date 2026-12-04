"""Retire a single verified legacy matrix using a durable, recoverable journal.

This protocol assumes a trusted workspace and cooperating writers. A stale lock
or unexpected file state requires review; no file is adopted merely by name.
"""
from __future__ import annotations

from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re

from learning_takeaways.hooks.cleanup import atomic_json
from .audit import require_current_report
from .preview_apply import Ownership, ReportError, _exam_dir, _hash_file, _reject_links

_HEX = re.compile(r'^[0-9a-f]{64}$')
_TX = re.compile(r'^[a-f0-9]{32}$')


@contextmanager
def _lock(path: Path):
    _reject_links(path)
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise ReportError('Retirement is locked; inspect its owner before recovery') from exc
    try:
        yield
    finally:
        os.close(fd)
        path.unlink()


def retire(owner: Ownership, receipt_dir: Path, migration_receipt: Path, *,
           expected_count: int, expected_report_sha256: str,
           expected_matrix_sha256: str, transaction_id: str) -> dict:
    """Retire exactly one matrix, or resume a matching interrupted transaction.

    Callers must review both hashes. A completed receipt remains durable outside
    the exam outputs. Hard-link support on the same filesystem is required.
    """
    if not (_HEX.fullmatch(expected_report_sha256) and _HEX.fullmatch(expected_matrix_sha256)
            and _TX.fullmatch(transaction_id)):
        raise ReportError('Invalid reviewed hash or transaction identifier')
    exam_dir = _exam_dir(owner)
    receipt_dir = Path(os.path.abspath(receipt_dir))
    _reject_links(receipt_dir)
    if not receipt_dir.is_dir():
        raise ReportError('Receipt directory must already exist')
    receipt = receipt_dir / (transaction_id + '.json')
    # All transactions for one exam share a lock, even with different IDs.
    lock_key = hashlib.sha256(str(exam_dir).encode('utf-8')).hexdigest()
    lock = receipt_dir / (lock_key + '.lock')
    matrix = exam_dir / 'execution_matrix.csv'
    backup = exam_dir / ('.execution_matrix.' + transaction_id + '.backup')
    _reject_links(receipt)
    _reject_links(backup)
    identity = {'version': 1, 'transaction_id': transaction_id, 'exam': owner.exam,
                'outputs_root': str(Path(os.path.abspath(owner.outputs_root))),
                'migration_receipt': str(Path(os.path.abspath(migration_receipt))),
                'expected_count': expected_count, 'report_sha256': expected_report_sha256,
                'matrix_sha256': expected_matrix_sha256}
    with _lock(lock):
        report = require_current_report(owner, migration_receipt, expected_count=expected_count)
        if _hash_file(report) != expected_report_sha256:
            raise ReportError('Report differs from reviewed hash')
        if receipt.exists():
            try:
                state = json.loads(receipt.read_text(encoding='utf-8'))
            except (OSError, ValueError) as exc:
                raise ReportError('Invalid retirement receipt') from exc
            if not isinstance(state, dict) or any(state.get(k) != v for k, v in identity.items()):
                raise ReportError('Retirement receipt identity mismatch')
        else:
            if backup.exists() or backup.is_symlink():
                raise ReportError('Unexpected backup already exists')
            if _hash_file(matrix) != expected_matrix_sha256:
                raise ReportError('Legacy matrix differs from reviewed hash')
            state = {**identity, 'status': 'PREPARED'}
            try:
                fd = os.open(receipt, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            except FileExistsError as exc:
                raise ReportError('Retirement receipt already exists') from exc
            with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as stream:
                json.dump(state, stream, sort_keys=True)
                stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
        status = state.get('status')
        if status == 'PREPARED':
            if _hash_file(matrix) != expected_matrix_sha256:
                raise ReportError('Legacy matrix changed before backup')
            if not backup.exists():
                # link() creates the backup exclusively and cannot overwrite a file.
                os.link(matrix, backup)
            if _hash_file(backup) != expected_matrix_sha256 or not os.path.samefile(matrix, backup):
                raise ReportError('Backup is not the expected matrix link')
            state['status'] = 'BACKED_UP'
            atomic_json(receipt, state)
            status = 'BACKED_UP'
        if status == 'BACKED_UP':
            if _hash_file(backup) != expected_matrix_sha256:
                raise ReportError('Backup changed before retirement')
            if matrix.exists():
                if _hash_file(matrix) != expected_matrix_sha256 or not os.path.samefile(matrix, backup):
                    raise ReportError('Legacy matrix changed before retirement')
                if _hash_file(require_current_report(owner, migration_receipt, expected_count=expected_count)) != expected_report_sha256:
                    raise ReportError('Report changed before retirement')
                matrix.unlink()
            state['status'] = 'RETIRED'
            atomic_json(receipt, state)
            status = 'RETIRED'
        if status == 'RETIRED':
            if matrix.exists() or matrix.is_symlink() or _hash_file(backup) != expected_matrix_sha256:
                raise ReportError('Unexpected files after retirement')
            state['status'] = 'COMPLETED'
            atomic_json(receipt, state)
            status = 'COMPLETED'
        if status == 'COMPLETED':
            if matrix.exists() or matrix.is_symlink():
                raise ReportError('Legacy matrix unexpectedly reappeared')
            if backup.exists() or backup.is_symlink():
                if _hash_file(backup) != expected_matrix_sha256:
                    raise ReportError('Backup changed before cleanup')
                if _hash_file(require_current_report(owner, migration_receipt, expected_count=expected_count)) != expected_report_sha256:
                    raise ReportError('Report changed before backup cleanup')
                backup.unlink()
            state['status'] = 'CLEANED'
            atomic_json(receipt, state)
            status = 'CLEANED'
        if status != 'CLEANED':
            raise ReportError('Unknown retirement state; manual review required')
        if matrix.exists() or matrix.is_symlink() or backup.exists() or backup.is_symlink():
            raise ReportError('Retired matrix or backup unexpectedly exists')
        return state
