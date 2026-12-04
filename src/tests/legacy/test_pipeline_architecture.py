from __future__ import annotations

import json
from pathlib import Path

import pytest

from learning_takeaways.orchestration import codex_pipeline
from learning_takeaways.reporting.legacy_matrix import FIELDNAMES, MatrixError, build_rows, write_matrix


def evidence(question: int) -> dict:
    return {
        "question_number": question,
        "evidence": [
            {
                "verification_details": {
                    "text_match_verdict": "EXACT_MATCH",
                    "semantic_status": "EXECUTED",
                },
                "verification": {"verdict": "SUPPORTED"},
            }
        ],
        "independent_verification": {"execution_mode": "SEQUENTIAL_SAME_MODEL"},
        "overall_verification": {"score": 89, "verdict": "NEEDS_HUMAN_REVIEW"},
    }


def write_evidence(path: Path, question: int) -> Path:
    path.write_text(json.dumps(evidence(question)), encoding="utf-8")
    return path


def test_fifteen_question_batch_is_five_async_jobs() -> None:
    assert codex_pipeline.partition_async_jobs(11, 25) == [
        (11, 13),
        (14, 16),
        (17, 19),
        (20, 22),
        (23, 25),
    ]


def test_provider_failure_has_uncertain_delivery_without_retry() -> None:
    calls = []
    def failed():
        calls.append(1)
        raise TimeoutError('outcome unknown')
    with pytest.raises(codex_pipeline.StageUncertainDelivery, match='outcome'):
        codex_pipeline.provider_operation(failed, 'semantic turn outcome')
    assert calls == [1]


@pytest.mark.parametrize(('code', 'error_type'), [
    ('insufficient_quota', codex_pipeline.StageQuotaExceeded),
    (401, codex_pipeline.StageAuthenticationError),
    (429, codex_pipeline.StageUncertainDelivery),
])
def test_provider_failure_classification_requires_explicit_code(code, error_type) -> None:
    from learning_takeaways.adapters.codex.appserver import CodexRuntimeError
    def failed():
        raise CodexRuntimeError('provider error', provider_error={'code': code})
    with pytest.raises(error_type):
        codex_pipeline.provider_operation(failed, 'operation')


def test_missing_project_root_stops_before_writing(tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(codex_pipeline, 'SETTINGS_PATH', tmp_path / 'settings.json')
    monkeypatch.setattr('sys.argv', ['learning-takeaways', 'status'])
    assert codex_pipeline.main() == 1
    assert 'LEARNING_TAKEAWAYS_PROJECT' in capsys.readouterr().err
    assert not list(tmp_path.iterdir())


def test_unintegrated_production_run_stops_before_dispatch(tmp_path, monkeypatch, capsys) -> None:
    settings = tmp_path / 'settings.json'
    settings.write_text('{}', encoding='utf-8')
    monkeypatch.setattr(codex_pipeline, 'SETTINGS_PATH', settings)
    monkeypatch.setattr('sys.argv', ['learning-takeaways', 'run'])
    assert codex_pipeline.main() == 1
    assert 'paused' in capsys.readouterr().err
    assert sorted(p.name for p in tmp_path.iterdir()) == ['settings.json']


def test_prompts_name_job_range_and_current_question() -> None:
    prompt = codex_pipeline.stage_generation_prompt(18, {}, 'takeaway.situation', {}, None, {}, 17, 19)
    assert "Asynchronous job scope: Questions 17-19" in prompt
    assert "Generate exactly one stage for Question 18" in prompt


def test_question_output_allow_list_has_exactly_three_files(tmp_path: Path) -> None:
    names = [path.name for path in codex_pipeline.expected_question_files(tmp_path, 7)]
    assert names == [
        "Question_007_evidence.json",
        "Question_007_takeaways.md",
        "Question_007_evidence.md",
    ]


def test_matrix_is_ordered_and_rejects_duplicates(tmp_path: Path) -> None:
    q2 = write_evidence(tmp_path / "q2.json", 2)
    q1 = write_evidence(tmp_path / "q1.json", 1)
    output = tmp_path / "execution_matrix.csv"
    rows = write_matrix([q2, q1], output, expected_count=2)
    assert [row["Question"] for row in rows] == [1, 2]
    assert output.read_text(encoding="utf-8").splitlines()[0].split(",") == list(FIELDNAMES)
    duplicate = write_evidence(tmp_path / "duplicate.json", 1)
    with pytest.raises(MatrixError, match="Duplicate Question 1"):
        build_rows([q1, duplicate])
