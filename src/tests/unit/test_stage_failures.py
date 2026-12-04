import json

import pytest

from learning_takeaways.generation import stage_execution as stages


@pytest.fixture
def engine(tmp_path, monkeypatch):
    monkeypatch.setattr(stages, 'stage_schema', lambda *_: {})
    monkeypatch.setattr(stages.jsonschema, 'validate', lambda *_: None)
    monkeypatch.setattr(stages, 'validate_stage', lambda *_: ([], []))
    source = {'question_number': 1, 'question': 'q', 'correct_answers': ['a'], 'explanation': 'e'}
    return stages.StageExecution(tmp_path / 'stage.json', source, {'runtime': 'test'}, max_attempts=3)


@pytest.mark.parametrize('error_type', [stages.StageQuotaExceeded, stages.StageAuthenticationError, stages.StageUncertainDelivery])
@pytest.mark.parametrize('phase', ['generation', 'review'])
def test_provider_failure_never_retries(engine, error_type, phase):
    calls = []
    def generate(*args):
        calls.append('generate')
        if phase == 'generation':
            raise error_type('provider unavailable')
        return {'evidence': []}
    def review(*args):
        calls.append('review')
        raise error_type('provider unavailable')
    with pytest.raises(error_type):
        engine.run(generate, review, {})
    assert calls == (['generate'] if phase == 'generation' else ['generate', 'review'])
    state = json.loads(engine.path.read_text(encoding='utf-8'))
    assert state['last_error_kind'] == error_type.__name__
    assert state['status'] == ('BLOCKED' if phase == 'generation' else 'REVIEW_PENDING')
    assert state['retry_log'] == []
    if error_type is stages.StageUncertainDelivery:
        reloaded = stages.StageExecution(engine.path, engine.source, {'runtime': 'test'}, max_attempts=3)
        with pytest.raises(stages.StageUncertainDelivery, match='resolve'):
            reloaded.run(generate, review, {})
        assert calls == (['generate'] if phase == 'generation' else ['generate', 'review'])
        with pytest.raises(stages.StageBlocked, match='confirmed'):
            reloaded.resolve_uncertain_delivery(confirmed_not_delivered=False)
        reloaded.resolve_uncertain_delivery(confirmed_not_delivered=True)
        assert 'uncertain_delivery' not in json.loads(engine.path.read_text(encoding='utf-8'))


def test_malformed_response_still_has_bounded_retries(engine, monkeypatch):
    calls = []
    def malformed(*args):
        calls.append('generate')
        return {}
    def reject(*args):
        raise ValueError('invalid generated response')
    monkeypatch.setattr(stages, 'validate_stage', reject)
    with pytest.raises(stages.StageBlocked, match='exhausted'):
        engine.run(malformed, lambda *_: None, {})
    assert calls == ['generate'] * 3
    assert len(engine.state['retry_log']) == 3
