import json

import pytest

from learning_takeaways.hooks.artifact_registry import ArtifactRegistry
from learning_takeaways.hooks.cleanup import CleanupError


def test_exclusive_create_records_owner_and_hash(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    digest = registry.create('draft.json', b'contents')
    state = json.loads(registry.manifest.read_text(encoding='utf-8'))
    assert state['artifacts']['draft.json'] == {'status': 'CREATED', 'sha256': digest}
    with pytest.raises(CleanupError, match='already'):
        registry.create('draft.json', b'changed')
    assert (tmp_path / 'draft.json').read_bytes() == b'contents'


def test_existing_unknown_file_is_never_adopted(tmp_path):
    (tmp_path / 'unknown').write_bytes(b'keep')
    registry = ArtifactRegistry(tmp_path, 'run-1')
    with pytest.raises(CleanupError, match='already'):
        registry.create('unknown', b'overwrite')
    assert (tmp_path / 'unknown').read_bytes() == b'keep'


@pytest.mark.parametrize('name', ['../outside', '/absolute', '.artifacts-other.json', 'a/../b', 'x:y'])
def test_invalid_artifact_paths_are_rejected(tmp_path, name):
    with pytest.raises(CleanupError):
        ArtifactRegistry(tmp_path, 'run-1').create(name, b'x')


def test_interrupted_creation_leaves_reservation(tmp_path, monkeypatch):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    import learning_takeaways.hooks.artifact_registry as module
    original = module.os.open
    def fail_target(path, *args):
        if path == tmp_path / 'draft':
            raise OSError('simulated interruption')
        return original(path, *args)
    monkeypatch.setattr(module.os, 'open', fail_target)
    with pytest.raises(OSError):
        registry.create('draft', b'x')
    state = json.loads(registry.manifest.read_text(encoding='utf-8'))
    assert state['artifacts']['draft']['status'] == 'RESERVED'
    with pytest.raises(CleanupError, match='reserved'):
        registry.create('draft', b'x')


def test_removal_preserves_unknown_and_modified_files(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('owned', b'original')
    (tmp_path / 'unknown').write_bytes(b'keep')
    (tmp_path / 'owned').write_bytes(b'modified')
    with pytest.raises(CleanupError, match='hash changed'):
        registry.remove('owned')
    assert (tmp_path / 'unknown').read_bytes() == b'keep'
    (tmp_path / 'owned').write_bytes(b'original')
    registry.remove('owned')
    assert not (tmp_path / 'owned').exists()
    assert (tmp_path / 'unknown').read_bytes() == b'keep'
    assert json.loads(registry.manifest.read_text(encoding='utf-8'))['artifacts']['owned']['status'] == 'REMOVED'


def test_remove_all_prevalidates_and_preserves_unknown_files(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('one', b'one')
    registry.create('two', b'two')
    (tmp_path / 'unknown').write_bytes(b'keep')
    (tmp_path / 'two').write_bytes(b'changed')
    with pytest.raises(CleanupError, match='hash changed'):
        registry.remove_all()
    assert (tmp_path / 'one').read_bytes() == b'one'
    (tmp_path / 'two').write_bytes(b'two')
    assert registry.remove_all() == ['one', 'two']
    assert registry.remove_all() == []
    assert (tmp_path / 'unknown').read_bytes() == b'keep'


def test_remove_all_interruption_retains_uncertain_marker(tmp_path, monkeypatch):
    import learning_takeaways.hooks.artifact_registry as module
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('one', b'one')
    original = module.atomic_json
    def interrupt(path, state):
        if state['artifacts']['one']['status'] == 'REMOVED':
            raise OSError('simulated interruption')
        return original(path, state)
    monkeypatch.setattr(module, 'atomic_json', interrupt)
    with pytest.raises(OSError, match='interruption'):
        registry.remove_all()
    state = json.loads(registry.manifest.read_text(encoding='utf-8'))
    assert state['artifacts']['one']['status'] == 'DELETING'
    with pytest.raises(CleanupError, match='reconciliation'):
        registry.remove_all()


def test_interrupted_removal_blocks_replay(tmp_path, monkeypatch):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('owned', b'original')
    original = type(tmp_path).unlink
    def interrupt(path, *args, **kwargs):
        if path == tmp_path / 'owned':
            raise OSError('interrupted')
        return original(path, *args, **kwargs)
    monkeypatch.setattr(type(tmp_path), 'unlink', interrupt)
    with pytest.raises(OSError, match='interrupted'):
        registry.remove('owned')
    assert json.loads(registry.manifest.read_text(encoding='utf-8'))['artifacts']['owned']['status'] == 'DELETING'
    with pytest.raises(CleanupError, match='not confirmed'):
        registry.remove('owned')
    assert (tmp_path / 'owned').exists()


def test_stale_lock_requires_review(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.lock.write_text('unknown owner', encoding='utf-8')
    with pytest.raises(CleanupError, match='locked'):
        registry.create('owned', b'x')
    assert not (tmp_path / 'owned').exists()


def test_linked_directory_is_rejected(tmp_path):
    root = tmp_path / 'root'
    root.mkdir()
    outside = tmp_path / 'outside'
    outside.mkdir()
    try:
        (root / 'link').symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip('directory symlinks unavailable')
    with pytest.raises(CleanupError, match='link or junction'):
        ArtifactRegistry(root, 'run-1').create('link/draft', b'x')
    assert not (outside / 'draft').exists()


def test_replace_owned_file_and_reject_external_changes(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('checkpoint', b'first')
    digest = registry.replace('checkpoint', b'second')
    assert (tmp_path / 'checkpoint').read_bytes() == b'second'
    assert json.loads(registry.manifest.read_text(encoding='utf-8'))['artifacts']['checkpoint']['sha256'] == digest
    (tmp_path / 'checkpoint').write_bytes(b'external')
    with pytest.raises(CleanupError, match='changed'):
        registry.replace('checkpoint', b'third')
    assert (tmp_path / 'checkpoint').read_bytes() == b'external'


def test_read_requires_owned_unchanged_file(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    (tmp_path / 'unknown').write_bytes(b'unknown')
    with pytest.raises(CleanupError, match='not confirmed'):
        registry.read('unknown')
    registry.create('owned', b'original')
    assert registry.read('owned') == b'original'
    (tmp_path / 'owned').write_bytes(b'changed')
    with pytest.raises(CleanupError, match='hash changed'):
        registry.read('owned')


def test_write_creates_and_updates_only_owned_files(tmp_path):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.write('owned', b'first')
    registry.write('owned', b'second')
    assert registry.read('owned') == b'second'
    (tmp_path / 'unknown').write_bytes(b'preserve')
    with pytest.raises(CleanupError, match='not confirmed'):
        registry.write('unknown', b'replacement')
    assert (tmp_path / 'unknown').read_bytes() == b'preserve'


def test_interrupted_replace_requires_review(tmp_path, monkeypatch):
    registry = ArtifactRegistry(tmp_path, 'run-1')
    registry.create('checkpoint', b'first')
    import learning_takeaways.hooks.artifact_registry as module
    original = module.os.replace
    def interrupt(source, destination):
        if destination == tmp_path / 'checkpoint':
            raise OSError('interrupted replacement')
        return original(source, destination)
    monkeypatch.setattr(module.os, 'replace', interrupt)
    with pytest.raises(OSError, match='interrupted'):
        registry.replace('checkpoint', b'second')
    record = json.loads(registry.manifest.read_text(encoding='utf-8'))['artifacts']['checkpoint']
    assert record['status'] == 'UPDATING'
    assert (tmp_path / record['temporary']).read_bytes() == b'second'
    with pytest.raises(CleanupError, match='not confirmed'):
        registry.replace('checkpoint', b'third')
