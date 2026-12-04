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


@pytest.mark.parametrize('phase', ['generation', 'review'])
def test_interrupted_dispatch_blocks_replay(engine, phase):
    calls = []
    def generate(*args):
        calls.append('generate')
        if phase == 'generation':
            raise KeyboardInterrupt()
        return {'evidence': []}
    def review(*args):
        calls.append('review')
        raise KeyboardInterrupt()
    with pytest.raises(KeyboardInterrupt):
        engine.run(generate, review, {})
    saved = json.loads(engine.path.read_text(encoding='utf-8'))
    assert saved['uncertain_delivery']['phase'] == phase
    reloaded = stages.StageExecution(engine.path, engine.source, {'runtime': 'test'})
    with pytest.raises(stages.StageUncertainDelivery):
        reloaded.run(generate, review, {})
    assert calls == (['generate'] if phase == 'generation' else ['generate', 'review'])


def test_unexpected_provider_exception_is_not_retried(engine):
    calls = []
    def generate(*args):
        calls.append(1)
        raise OSError('connection lost')
    with pytest.raises(stages.StageUncertainDelivery):
        engine.run(generate, lambda *_: None, {})
    assert calls == [1]
    assert json.loads(engine.path.read_text(encoding='utf-8'))['uncertain_delivery']


def test_failed_response_persistence_does_not_repeat_call(engine, monkeypatch):
    calls = []
    original_save = engine.save
    def failing_save():
        if any(entry.get('status') == 'GENERATED' for entry in engine.state['fields'].values()):
            raise OSError('disk unavailable')
        original_save()
    monkeypatch.setattr(engine, 'save', failing_save)
    def generate(*args):
        calls.append(1)
        return {'evidence': []}
    with pytest.raises(OSError, match='disk unavailable'):
        engine.run(generate, lambda *_: None, {})
    with pytest.raises(stages.StageUncertainDelivery):
        engine.run(generate, lambda *_: None, {})
    reloaded = stages.StageExecution(engine.path, engine.source, {'runtime': 'test'})
    with pytest.raises(stages.StageUncertainDelivery):
        reloaded.run(generate, lambda *_: None, {})
    assert calls == [1]


def test_owned_checkpoint_resume_and_unowned_rejection(tmp_path):
    from learning_takeaways.hooks.artifact_registry import ArtifactRegistry
    from learning_takeaways.hooks.cleanup import CleanupError
    source = {'question_number': 1, 'question': 'q', 'correct_answers': ['a'], 'explanation': 'e'}
    registry = ArtifactRegistry(tmp_path, 'run-1')
    path = tmp_path / 'stage.json'
    first = stages.StageExecution(path, source, {'runtime': 'test'}, artifact_registry=registry)
    first.state['status'] = 'BLOCKED'
    first.save()
    resumed = stages.StageExecution(path, source, {'runtime': 'test'}, artifact_registry=registry)
    assert resumed.state['status'] == 'BLOCKED'
    path.write_text('{}', encoding='utf-8')
    with pytest.raises(CleanupError, match='hash changed'):
        stages.StageExecution(path, source, {'runtime': 'test'}, artifact_registry=registry)
    unknown = tmp_path / 'unknown.json'
    unknown.write_text('{}', encoding='utf-8')
    with pytest.raises(CleanupError, match='not confirmed'):
        stages.StageExecution(unknown, source, {'runtime': 'test'}, artifact_registry=registry)


def test_owned_checkpoint_rejects_stale_writer(tmp_path):
    from learning_takeaways.hooks.artifact_registry import ArtifactRegistry
    from learning_takeaways.hooks.cleanup import CleanupError
    source = {'question_number': 1, 'question': 'q', 'correct_answers': ['a'], 'explanation': 'e'}
    registry = ArtifactRegistry(tmp_path, 'run-1')
    path = tmp_path / 'stage.json'
    first = stages.StageExecution(path, source, {'runtime': 'test'}, artifact_registry=registry)
    second = stages.StageExecution(path, source, {'runtime': 'test'}, artifact_registry=registry)
    first.state['status'] = 'BLOCKED'
    first.save()
    with pytest.raises(CleanupError, match='version changed'):
        second.save()
    assert json.loads(path.read_text(encoding='utf-8'))['status'] == 'BLOCKED'
