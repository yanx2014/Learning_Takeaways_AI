import csv
import hashlib
import json
from dataclasses import replace

import pytest

from learning_takeaways.reporting.field_evidence import FIELDS
from learning_takeaways.reporting.preview_apply import Ownership, ReportError, apply, prepare
from learning_takeaways.reporting import preview_apply


@pytest.fixture(autouse=True)
def synthetic_documents(monkeypatch):
    # These small fixtures exercise transaction behavior, not schema coverage.
    monkeypatch.setattr(preview_apply, '_validate_document', lambda document: None)


def test_schema_error_blocks_preview(tmp_path, monkeypatch):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    def reject(document):
        raise ValueError('schema invalid')
    monkeypatch.setattr(preview_apply, '_validate_document', reject)
    with pytest.raises(ReportError, match='schema invalid'):
        prepare(owner, paths, receipt, expected_count=2)
    assert not (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').exists()


def setup_exam(tmp_path):
    root = tmp_path / 'Outputs'
    exam = root / 'Exam'
    exam.mkdir(parents=True)
    paths = []
    for number in (1, 2):
        value = {
            'question_number': number, 'schema_version': '3.0.0',
            'independent_verification': {'field_results': [
                {'field_path': field, 'score': 73, 'verdict': 'SUPPORTED', 'issues': []}
                for field in FIELDS
            ]},
            'evidence': [{
                'field_path': FIELDS[2], 'claim_id': f'claim-{number}',
                'claim_text': '=formula', 'quotation': 'one\ntwo',
                'verification': {'score': 80, 'verdict': 'SUPPORTED'},
                'verification_details': {'semantic_status': 'EXECUTED'},
            }],
        }
        path = exam / f'Question_{number:03d}_evidence.json'
        path.write_text(json.dumps(value), encoding='utf-8')
        paths.append(path)
    receipt = tmp_path / 'receipt.json'
    receipt.write_text(json.dumps({'phase': 'applied', 'decisions': {
        'Exam:1': {'exam': 'Exam', 'number': 1, 'decision': {'uncertain': ['term']}}
    }}), encoding='utf-8')
    legacy = exam / 'execution_matrix.csv'
    legacy.write_text('legacy', encoding='utf-8')
    return Ownership(root, 'Exam', 'test-owner'), paths, receipt, legacy


def test_preview_apply_and_safe_rerun(tmp_path):
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    snapshot = [p.read_bytes() for p in paths] + [receipt.read_bytes()]
    preview = prepare(owner, reversed(paths), receipt, expected_count=2)
    output = owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv'
    assert not output.exists()
    digest = apply(preview, owner=owner, expected_prior_sha256=None)
    assert digest == hashlib.sha256(output.read_bytes()).hexdigest()
    with output.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 10
    assert any('uncertain_terms_retained' in row['classification_provenance'] for row in rows)
    assert any(row['claim_text'] == "'=formula" and row['quotation'] == 'one\ntwo' for row in rows)
    assert apply(preview, owner=owner, expected_prior_sha256=digest) == digest
    assert legacy.read_text() == 'legacy'
    assert [p.read_bytes() for p in paths] + [receipt.read_bytes()] == snapshot


def test_duplicate_coverage_and_provenance_fail_before_write(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    with pytest.raises(ReportError, match='Duplicate'):
        prepare(owner, [paths[0], paths[0]], receipt, expected_count=2)
    with pytest.raises(ReportError, match='coverage'):
        prepare(owner, paths[:1], receipt, expected_count=2)
    copied = paths[1].with_name('copy_evidence.json')
    copied.write_bytes(paths[0].read_bytes())
    with pytest.raises(ReportError, match='duplicate question'):
        prepare(owner, [paths[0], copied], receipt, expected_count=2)
    receipt.write_text(json.dumps({'phase': 'applied', 'decisions': {'Exam:1': {'exam': 'wrong', 'number': 1}}}))
    with pytest.raises(ReportError, match='identity'):
        prepare(owner, paths, receipt, expected_count=2)
    assert not (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').exists()


def test_stale_input_wrong_owner_prior_hash_and_lock_block(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    preview = prepare(owner, paths, receipt, expected_count=2)
    with pytest.raises(ReportError, match='ownership'):
        apply(preview, owner=replace(owner, run_id='other'), expected_prior_sha256=None)
    with pytest.raises(ReportError, match='prior hash'):
        apply(preview, owner=owner, expected_prior_sha256='0' * 64)
    lock = owner.outputs_root / owner.exam / '.takeaway_field_evidence.csv.lock'
    lock.write_text('someone else')
    with pytest.raises(ReportError, match='locked'):
        apply(preview, owner=owner, expected_prior_sha256=None)
    assert lock.read_text() == 'someone else'
    lock.unlink()
    paths[0].write_text(paths[0].read_text() + ' ')
    with pytest.raises(ReportError, match='changed since preview'):
        apply(preview, owner=owner, expected_prior_sha256=None)
    assert not lock.exists()


def test_failed_atomic_replace_preserves_previous_report(tmp_path, monkeypatch):
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    preview = prepare(owner, paths, receipt, expected_count=2)
    output = owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv'
    output.write_bytes(b'old report')
    before = hashlib.sha256(output.read_bytes()).hexdigest()
    def fail_replace(*args):
        raise OSError('simulated interruption')
    monkeypatch.setattr('learning_takeaways.reporting.preview_apply.os.replace', fail_replace)
    with pytest.raises(OSError, match='interruption'):
        apply(preview, owner=owner, expected_prior_sha256=before)
    assert output.read_bytes() == b'old report'
    assert legacy.read_text() == 'legacy'
    assert not list(output.parent.glob('.takeaway_field_evidence.csv.*'))


def test_outside_evidence_and_untrusted_exam_are_rejected(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    with pytest.raises(ReportError, match='outside'):
        prepare(owner, [tmp_path / 'x_evidence.json'], receipt, expected_count=1)
    with pytest.raises(ReportError, match='single path'):
        prepare(replace(owner, exam='../other'), paths, receipt, expected_count=2)


def test_input_change_during_commit_is_rejected(tmp_path, monkeypatch):
    import os
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    preview = prepare(owner, paths, receipt, expected_count=2)
    original = os.fsync
    count = 0
    def mutate_on_staged_flush(fd):
        nonlocal count
        count += 1
        original(fd)
        if count == 2:
            paths[0].write_text(paths[0].read_text() + ' ')
    monkeypatch.setattr('learning_takeaways.reporting.preview_apply.os.fsync', mutate_on_staged_flush)
    with pytest.raises(ReportError, match='changed during commit'):
        apply(preview, owner=owner, expected_prior_sha256=None)
    assert not (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').exists()
    assert legacy.read_text() == 'legacy'


def test_linked_evidence_path_is_rejected(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    link = paths[0].with_name('linked_evidence.json')
    try:
        link.symlink_to(paths[0])
    except OSError:
        pytest.skip('symlink creation unavailable')
    with pytest.raises(ReportError, match='Linked path'):
        prepare(owner, [link, paths[1]], receipt, expected_count=2)
