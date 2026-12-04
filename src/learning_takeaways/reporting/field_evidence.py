"""Build spreadsheet-safe field evidence rows without changing source records."""
from __future__ import annotations

import csv
import json
from io import StringIO
from pathlib import Path

FIELDS = (
    'takeaway.agentic_engineering_concepts', 'takeaway.cs_concepts',
    'takeaway.situation', 'takeaway.solution', 'takeaway.recommendations',
)
COLUMNS = (
    'exam', 'question_number', 'field_path', 'claim_id', 'claim_text',
    'quotation', 'quotation_source', 'text_match_verdict', 'semantic_status',
    'relevance_score', 'claim_score', 'claim_verdict', 'field_score',
    'field_verdict', 'field_issues', 'contract_version', 'evidence_json_path',
    'classification_provenance',
)


def classification_provenance(exam, number, document, receipt):
    """Describe recorded migration provenance without claiming a fresh review."""
    decisions = receipt.get('decisions') if isinstance(receipt, dict) else None
    if not isinstance(decisions, dict) or receipt.get('phase') != 'applied':
        raise ValueError('applied migration receipt required')
    decision = decisions.get(f'{exam}:{number}')
    if decision is not None:
        if decision.get('exam') != exam or decision.get('number') != number:
            raise ValueError('migration receipt identity mismatch')
        uncertainty = decision.get('decision', {}).get('uncertain', [])
        if not isinstance(uncertainty, list):
            raise ValueError('invalid migration uncertainty record')
        suffix = '; uncertain_terms_retained' if uncertainty else ''
        return 'migration_decision_recorded; scores_historical' + suffix
    if document.get('schema_version') == '2.0.0':
        return 'historical_contract; migration_decision_not_recorded'
    return 'recorded_evidence; no_migration_decision'


def build_rows(exam, evidence_path, document, *, provenance):
    """Return one row per claim, or a status row when a field has no claims.

    Provenance is supplied by the caller after checking migration receipts;
    missing provenance is rejected rather than inferred from a historical score.
    """
    if not exam or not evidence_path or not provenance:
        raise ValueError('exam, evidence path, and verified provenance are required')
    number = document.get('question_number')
    if not isinstance(number, int) or isinstance(number, bool) or number < 1:
        raise ValueError('invalid question number')
    records = document.get('evidence')
    results = document.get('independent_verification', {}).get('field_results')
    if not isinstance(records, list) or not isinstance(results, list):
        raise ValueError('missing evidence or field results')
    indexed = {}
    for result in results:
        field = result.get('field_path')
        # Contract 2 recorded semantic link reviews. Links are unscored in the
        # new report; preserve those historical records in the evidence JSON.
        if field == 'takeaway.links' and document.get('schema_version') == '2.0.0':
            continue
        if field not in FIELDS or field in indexed:
            raise ValueError('invalid or duplicate field result')
        indexed[field] = result
    if set(indexed) != set(FIELDS):
        raise ValueError('incomplete field results')
    claims = {field: [] for field in FIELDS}
    seen = set()
    for record in records:
        field, claim_id = record.get('field_path'), record.get('claim_id')
        if field == 'takeaway.links' and document.get('schema_version') == '2.0.0':
            continue
        if field not in claims or not claim_id or claim_id in seen:
            raise ValueError('invalid field or duplicate claim')
        seen.add(claim_id)
        claims[field].append(record)
    rows = []
    for field in FIELDS:
        result = indexed[field]
        for claim in claims[field] or [{}]:
            detail, verification = claim.get('verification_details', {}), claim.get('verification', {})
            rows.append(dict(zip(COLUMNS, (
                exam, number, field, claim.get('claim_id', ''), claim.get('claim_text', ''),
                claim.get('quotation', ''), claim.get('quotation_source', ''),
                detail.get('text_match_verdict', ''), detail.get('semantic_status', '') if claim else
                ('NOT_ASSESSED' if result.get('assessment_status') == 'NOT_ASSESSED' else 'NO_CLAIMS'),
                detail.get('relevance_score'), verification.get('score'), verification.get('verdict', ''),
                result.get('score'), result.get('verdict', ''),
                json.dumps(result.get('issues', []), ensure_ascii=False), document.get('schema_version', ''),
                str(evidence_path), provenance,
            ))))
    return rows


def csv_text(rows):
    """Escape formula-like text for spreadsheets and quote multiline fields."""
    output = StringIO(newline='')
    writer = csv.DictWriter(output, fieldnames=COLUMNS, lineterminator='\n', extrasaction='raise')
    writer.writeheader()
    for row in rows:
        safe = {}
        for key, value in row.items():
            if isinstance(value, str) and (value.startswith(('\t', '\r', '\n')) or value.lstrip(' \t\r\n').startswith(('=', '+', '-', '@'))):
                value = "'" + value
            safe[key] = value
        writer.writerow(safe)
    return output.getvalue()


def build_exam_rows(exam, paths, receipt, *, expected_count):
    """Read and validate a complete exam before any report is written."""
    if not isinstance(expected_count, int) or isinstance(expected_count, bool) or expected_count < 1:
        raise ValueError('expected_count must be positive')
    questions = {}
    for path in paths:
        path = Path(path)
        try:
            document = json.loads(path.read_text(encoding='utf-8-sig'))
            number = document['question_number']
            if not isinstance(number, int) or isinstance(number, bool) or number < 1:
                raise ValueError('invalid question number')
            if number in questions:
                raise ValueError(f'duplicate question {number}')
            provenance = classification_provenance(exam, number, document, receipt)
            questions[number] = build_rows(exam, str(path), document, provenance=provenance)
        except (OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
            raise ValueError(f'invalid evidence file {path}: {exc}') from exc
    if set(questions) != set(range(1, expected_count + 1)):
        raise ValueError('incomplete or unexpected question coverage')
    return [row for number in sorted(questions) for row in questions[number]]
