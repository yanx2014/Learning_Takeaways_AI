import csv
import hashlib
import json
from dataclasses import replace

import pytest

from learning_takeaways.reporting.field_evidence import FIELDS
from learning_takeaways.reporting.preview_apply import Ownership, ReportError, apply, prepare
from learning_takeaways.reporting import preview_apply
from learning_takeaways.reporting.audit import audit_exam, main as audit_main, require_current_report
from learning_takeaways.reporting.migration import migrate_exam, main as migrate_main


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


def test_jsonschema_error_is_reported_as_uncertain(tmp_path, monkeypatch, capsys):
    from jsonschema.exceptions import ValidationError
    owner, _, receipt, _ = setup_exam(tmp_path)
    def reject(document):
        raise ValidationError('invalid document')
    monkeypatch.setattr(preview_apply, '_validate_document', reject)
    args = ['--outputs-root', str(owner.outputs_root), '--exam', owner.exam,
            '--receipt', str(receipt), '--expected-count', '2']
    assert audit_main(args) == 20
    assert json.loads(capsys.readouterr().out)['status'] == 'UNCERTAIN'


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
    assert all(row['evidence_json_path'].startswith('Exam/') for row in rows)
    assert all(str(tmp_path) not in row['evidence_json_path'] for row in rows)
    assert apply(preview, owner=owner, expected_prior_sha256=digest) == digest
    assert legacy.read_text() == 'legacy'
    assert [p.read_bytes() for p in paths] + [receipt.read_bytes()] == snapshot


def test_standalone_aggregate_uses_reviewed_field_report(tmp_path, capsys):
    from learning_takeaways.orchestration.takeaway_orchestrator.cli import build_parser
    owner, _, receipt, legacy = setup_exam(tmp_path)
    args = ['aggregate', '--outputs-root', str(owner.outputs_root), '--exam', owner.exam,
            '--receipt', str(receipt), '--run-id', owner.run_id, '--expected-count', '2']
    parser = build_parser()
    preview = parser.parse_args(args)
    assert preview.func(preview) == 0
    result = json.loads(capsys.readouterr().out)
    assert result['status'] == 'PREVIEW'
    assert not (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').exists()
    commit = parser.parse_args(args + ['--apply', '--reviewed-preview-sha256',
                                       result['preview_sha256'], '--expected-prior', 'absent'])
    assert commit.func(commit) == 0
    assert json.loads(capsys.readouterr().out)['status'] == 'APPLIED'
    assert (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').is_file()
    assert legacy.read_text() == 'legacy'


def test_pipeline_complete_report_and_stale_guard(tmp_path, monkeypatch):
    from learning_takeaways.orchestration import codex_pipeline
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    expected_receipt = tmp_path / 'State' / 'migrations' / 'historical_takeaway_refresh.json'
    expected_receipt.parent.mkdir(parents=True)
    expected_receipt.write_bytes(receipt.read_bytes())
    monkeypatch.setattr(codex_pipeline, 'ROOT', tmp_path)
    monkeypatch.setattr(codex_pipeline, 'OUTPUTS', owner.outputs_root)
    output = owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv'
    codex_pipeline.refresh_exam_report(owner.exam)
    assert not output.exists()
    codex_pipeline.refresh_exam_report(owner.exam, expected_count=2)
    original = output.read_bytes()
    assert legacy.read_text() == 'legacy'
    document = json.loads(paths[0].read_text(encoding='utf-8'))
    document['evidence'][0]['claim_text'] = 'updated claim'
    paths[0].write_text(json.dumps(document), encoding='utf-8')
    with pytest.raises(codex_pipeline.PipelineError, match='stale'):
        codex_pipeline.refresh_exam_report(owner.exam, expected_count=2)
    assert output.read_bytes() == original


@pytest.mark.parametrize('failed_status', ['BACKED_UP', 'RETIRED', 'COMPLETED', 'CLEANED'])
def test_retire_matrix_and_resume_after_interrupted_receipt(tmp_path, monkeypatch, failed_status):
    from learning_takeaways.reporting import retire_matrix
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    preview = prepare(owner, paths, receipt, expected_count=2)
    digest = apply(preview, owner=owner, expected_prior_sha256=None)
    matrix_digest = hashlib.sha256(legacy.read_bytes()).hexdigest()
    journal_dir = tmp_path / 'journal'
    journal_dir.mkdir()
    original = retire_matrix.atomic_json
    def interrupt(path, state):
        if state.get('status') == failed_status:
            raise OSError('simulated receipt interruption')
        original(path, state)
    monkeypatch.setattr(retire_matrix, 'atomic_json', interrupt)
    kwargs = dict(expected_count=2, expected_report_sha256=digest,
                  expected_matrix_sha256=matrix_digest, transaction_id='a' * 32)
    with pytest.raises(OSError, match='interruption'):
        retire_matrix.retire(owner, journal_dir, receipt, **kwargs)
    if failed_status != 'BACKED_UP':
        assert not legacy.exists()
    if failed_status != 'CLEANED':
        assert list(legacy.parent.glob('.execution_matrix.*.backup'))
    monkeypatch.setattr(retire_matrix, 'atomic_json', original)
    result = retire_matrix.retire(owner, journal_dir, receipt, **kwargs)
    assert result['status'] == 'CLEANED'
    assert not legacy.exists()
    assert not list(legacy.parent.glob('.execution_matrix.*.backup'))
    assert (legacy.parent / 'takeaway_field_evidence.csv').exists()


def test_retire_refuses_changed_matrix_and_stale_report(tmp_path):
    from learning_takeaways.reporting.retire_matrix import retire
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    preview = prepare(owner, paths, receipt, expected_count=2)
    digest = apply(preview, owner=owner, expected_prior_sha256=None)
    matrix_digest = hashlib.sha256(legacy.read_bytes()).hexdigest()
    journal_dir = tmp_path / 'journal'
    journal_dir.mkdir()
    kwargs = dict(expected_count=2, expected_report_sha256=digest,
                  expected_matrix_sha256=matrix_digest, transaction_id='b' * 32)
    legacy.write_text('changed', encoding='utf-8')
    with pytest.raises(ReportError, match='differs'):
        retire(owner, journal_dir, receipt, **kwargs)
    assert legacy.read_text(encoding='utf-8') == 'changed'
    legacy.write_text('legacy', encoding='utf-8')
    paths[0].write_text('{}', encoding='utf-8')
    with pytest.raises(ReportError):
        retire(owner, journal_dir, receipt, **kwargs)
    assert legacy.exists()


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


def test_read_only_audit_detects_report_state_and_preserves_legacy(tmp_path):
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    first = audit_exam(owner, receipt, expected_count=2)
    assert first['question_count'] == 2
    assert first['legacy_matrix_sha256'] == hashlib.sha256(b'legacy').hexdigest()
    assert not first['report_matches_preview']
    assert not (owner.outputs_root / owner.exam / 'takeaway_field_evidence.csv').exists()
    preview = prepare(owner, paths, receipt, expected_count=2)
    apply(preview, owner=owner, expected_prior_sha256=None)
    second = audit_exam(owner, receipt, expected_count=2)
    assert second['report_matches_preview']
    assert legacy.read_text() == 'legacy'


def test_read_only_audit_rejects_unexpected_evidence_name(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    (paths[0].parent / 'unexpected_evidence.json').write_text('{}')
    with pytest.raises(ReportError, match='Unexpected evidence filename'):
        audit_exam(owner, receipt, expected_count=2)


def test_read_only_audit_rejects_mismatched_filename_identity(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    document = json.loads(paths[0].read_text(encoding='utf-8'))
    document['question_number'] = 2
    paths[0].write_text(json.dumps(document), encoding='utf-8')
    with pytest.raises(ReportError, match='filename and question number'):
        audit_exam(owner, receipt, expected_count=2)


def test_audit_cli_reports_valid_and_uncertain(tmp_path, capsys):
    owner, _, receipt, _ = setup_exam(tmp_path)
    args = ['--outputs-root', str(owner.outputs_root), '--exam', owner.exam,
            '--receipt', str(receipt), '--expected-count', '2']
    assert audit_main(args) == 0
    assert json.loads(capsys.readouterr().out)['status'] == 'VALIDATED'
    assert audit_main(args[:-1] + ['3']) == 20
    assert json.loads(capsys.readouterr().out)['status'] == 'UNCERTAIN'


def test_consumer_rejects_missing_stale_and_modified_reports(tmp_path):
    owner, paths, receipt, _ = setup_exam(tmp_path)
    with pytest.raises(ReportError, match='missing or does not match'):
        require_current_report(owner, receipt, expected_count=2)
    preview = prepare(owner, paths, receipt, expected_count=2)
    apply(preview, owner=owner, expected_prior_sha256=None)
    output = require_current_report(owner, receipt, expected_count=2)
    output.write_text('corrupt', encoding='utf-8')
    with pytest.raises(ReportError, match='missing or does not match'):
        require_current_report(owner, receipt, expected_count=2)
    apply(preview, owner=owner, expected_prior_sha256=hashlib.sha256(b'corrupt').hexdigest())
    paths[0].write_text(paths[0].read_text() + ' ')
    # Formatting-only edits preserve the derived report after revalidation.
    assert require_current_report(owner, receipt, expected_count=2) == output
    document = json.loads(paths[0].read_text())
    document['evidence'][0]['claim_text'] = 'updated claim'
    paths[0].write_text(json.dumps(document))
    with pytest.raises(ReportError, match='missing or does not match'):
        require_current_report(owner, receipt, expected_count=2)


def test_migration_requires_reviewed_hash_and_preserves_legacy(tmp_path, capsys):
    owner, paths, receipt, legacy = setup_exam(tmp_path)
    args = ['--outputs-root', str(owner.outputs_root), '--exam', owner.exam,
            '--receipt', str(receipt), '--expected-count', '2', '--run-id', owner.run_id]
    assert migrate_main(args) == 0
    preview = json.loads(capsys.readouterr().out)
    before = [path.read_bytes() for path in paths] + [legacy.read_bytes()]
    assert migrate_main(args + ['--apply']) == 20
    capsys.readouterr()
    with pytest.raises(ReportError, match='differs'):
        migrate_exam(owner, receipt, expected_count=2, reviewed_preview_sha256='0' * 64,
                     expected_prior_sha256=None)
    assert migrate_main(args + ['--apply', '--reviewed-preview-sha256', preview['preview_sha256'],
                                '--expected-prior', 'absent']) == 0
    assert json.loads(capsys.readouterr().out)['status'] == 'APPLIED'
    assert [path.read_bytes() for path in paths] + [legacy.read_bytes()] == before
