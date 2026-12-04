import csv
import io

import pytest

from learning_takeaways.reporting.field_evidence import FIELDS, build_exam_rows, build_rows, classification_provenance, csv_text


def document():
    return {
        'question_number': 1, 'schema_version': '3.0.0',
        'independent_verification': {'field_results': [
            {'field_path': field, 'score': 73, 'verdict': 'NEEDS_HUMAN_REVIEW', 'issues': []}
            for field in FIELDS
        ]},
        'evidence': [{
            'field_path': FIELDS[2], 'claim_id': 'claim-1', 'claim_text': '=formula',
            'quotation': 'first line\nsecond line', 'quotation_source': 'question',
            'verification_details': {'text_match_verdict': 'EXACT_MATCH', 'semantic_status': 'EXECUTED', 'relevance_score': 82},
            'verification': {'score': 91, 'verdict': 'SUPPORTED'},
        }],
    }


def test_rows_keep_recorded_scores_and_escape_csv():
    source = document()
    rows = build_rows('exam', 'evidence.json', source, provenance='historical')
    assert len(rows) == 5
    claim = next(row for row in rows if row['claim_id'])
    assert (claim['claim_score'], claim['field_score']) == (91, 73)
    parsed = list(csv.DictReader(io.StringIO(csv_text(rows))))
    saved = next(row for row in parsed if row['claim_id'])
    assert saved['claim_text'] == "'=formula"
    assert saved['quotation'] == 'first line\nsecond line'
    assert source['evidence'][0]['claim_text'] == '=formula'


def test_rejects_missing_or_duplicate_evidence():
    value = document()
    with pytest.raises(ValueError, match='provenance'):
        build_rows('exam', 'a', value, provenance='')
    value['evidence'].append(value['evidence'][0])
    with pytest.raises(ValueError, match='duplicate'):
        build_rows('exam', 'a', value, provenance='recorded')
    value['evidence'].pop()
    value['independent_verification']['field_results'].pop()
    with pytest.raises(ValueError, match='incomplete'):
        build_rows('exam', 'a', value, provenance='recorded')


def test_legacy_link_reviews_are_not_included_in_report():
    value = document()
    value['schema_version'] = '2.0.0'
    value['independent_verification']['field_results'].append({'field_path': 'takeaway.links'})
    value['evidence'].append({'field_path': 'takeaway.links', 'claim_id': 'link-1'})
    rows = build_rows('exam', 'a', value, provenance='historical')
    assert all(row['field_path'] != 'takeaway.links' for row in rows)
    assert value['evidence'][-1]['claim_id'] == 'link-1'


def test_provenance_requires_applied_receipt_and_matching_identity():
    receipt = {'phase': 'applied', 'decisions': {'exam:1': {'exam': 'exam', 'number': 1}}}
    assert classification_provenance('exam', 1, document(), receipt) == 'migration_decision_recorded; scores_historical'
    receipt['decisions']['exam:1']['decision'] = {'uncertain': ['term']}
    assert classification_provenance('exam', 1, document(), receipt).endswith('uncertain_terms_retained')
    receipt['decisions']['exam:1']['number'] = 2
    with pytest.raises(ValueError, match='identity'):
        classification_provenance('exam', 1, document(), receipt)
    with pytest.raises(ValueError, match='receipt'):
        classification_provenance('exam', 1, document(), {})


def test_exam_coverage_checked_before_rows_returned(tmp_path):
    import json
    receipt = {'phase': 'applied', 'decisions': {}}
    first = tmp_path / 'q1.json'
    first.write_text(json.dumps(document()), encoding='utf-8')
    second_data = document()
    second_data['question_number'] = 2
    second = tmp_path / 'q2.json'
    second.write_text(json.dumps(second_data), encoding='utf-8')
    rows = build_exam_rows('exam', [second, first], receipt, expected_count=2)
    assert [row['question_number'] for row in rows] == [1] * 5 + [2] * 5
    with pytest.raises(ValueError, match='duplicate'):
        build_exam_rows('exam', [first, first], receipt, expected_count=2)
    with pytest.raises(ValueError, match='coverage'):
        build_exam_rows('exam', [first], receipt, expected_count=2)
