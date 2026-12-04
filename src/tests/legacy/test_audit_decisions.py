from learning_takeaways.migrations.historical_refresh.audit_decisions import audit


def test_audit_checks_retained_uncertain_terms_and_both_copies(tmp_path):
    exam = 'Full_Practice_Exam_1'
    base = tmp_path / 'Outputs' / exam
    question = base / 'Question_output' / 'Question_001_003' / 'Question_001' / 'Question_001_takeaways.md'
    question.parent.mkdir(parents=True)
    body = b'## CS Concepts\n- queue\n\n## Agentic Engineering Concepts\n- agent\n\n## Links\n- None\n'
    question.write_bytes(body)
    full = base / f'Full_complete_takeaways_{exam}.md'
    full.write_bytes(b'# Question 1\n' + body)
    record = {'exam': exam, 'number': 1,
              'original_concepts': {'cs': ['queue'], 'agentic': ['agent']},
              'decision': {'cs': [], 'agentic': ['agent'], 'remove': [], 'uncertain': ['queue']},
              'accepted': {'cs': ['queue'], 'agentic': ['agent']}}
    receipt = {'decisions': {f'{exam}:1': record}}
    result = audit(tmp_path, receipt)
    assert result['ambiguous_terms'] == 1
    assert result['errors'] == ['expected 191 decisions, found 1']
    full.write_bytes(b'# Question 1\n' + body.replace(b'- queue', b'- invented'))
    assert any('differs from accepted' in error for error in audit(tmp_path, receipt)['errors'])
    record['accepted']['cs'] = ['invented']
    assert any('does not match decision' in error for error in audit(tmp_path, receipt)['errors'])
