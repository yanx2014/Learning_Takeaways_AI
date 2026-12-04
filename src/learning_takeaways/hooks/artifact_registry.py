"""Durable reservations for temporary artifacts owned by a single run.

This registry assumes a trusted workspace and cooperating writers. It does not
defend against a hostile process replacing directory components concurrently.
Uncertain reservations are preserved for inspection, never deleted implicitly.
"""
from __future__ import annotations

from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import uuid

from .cleanup import CleanupError, _assert_lexical_within, atomic_json


class ArtifactRegistry:
    def __init__(self, root: Path, run_id: str):
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', run_id):
            raise CleanupError('Invalid run identifier')
        self.root = Path(os.path.abspath(root))
        if not self.root.is_dir():
            raise CleanupError('Artifact root must already exist')
        self.run_id = run_id
        self.manifest = self.root / ('.artifacts-' + run_id + '.json')
        self.lock = self.root / ('.artifacts-' + run_id + '.lock')
        _assert_lexical_within(self.manifest, self.root)
        _assert_lexical_within(self.lock, self.root)

    @contextmanager
    def _locked(self):
        _assert_lexical_within(self.lock, self.root)
        try:
            fd = os.open(self.lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as exc:
            raise CleanupError('Registry locked; inspect owner before recovery') from exc
        try:
            yield
        finally:
            os.close(fd)
            self.lock.unlink()

    def _load(self):
        _assert_lexical_within(self.manifest, self.root)
        if not self.manifest.exists():
            return {'version': 1, 'run_id': self.run_id, 'artifacts': {}}
        try:
            state = json.loads(self.manifest.read_text(encoding='utf-8'))
            if (state['version'] != 1 or state['run_id'] != self.run_id
                    or not isinstance(state['artifacts'], dict)):
                raise ValueError('incompatible registry')
            return state
        except (ValueError, KeyError, TypeError) as exc:
            raise CleanupError('Invalid artifact registry') from exc

    def create(self, relative: str, content: bytes) -> str:
        """Reserve then exclusively create a file; never adopt an existing file."""
        path = Path(relative)
        if (not relative or path.is_absolute() or '..' in path.parts
                or path.as_posix() != relative or ':' in relative or '\\' in relative
                or any(part.startswith('.artifacts-') for part in path.parts)
                or not isinstance(content, bytes)):
            raise CleanupError('Invalid artifact reservation')
        target = self.root / path
        _assert_lexical_within(target, self.root)
        if not target.parent.is_dir():
            raise CleanupError('Artifact parent must already exist')
        digest = hashlib.sha256(content).hexdigest()
        with self._locked():
            state = self._load()
            if relative in state['artifacts'] or target.exists() or target.is_symlink():
                raise CleanupError('Artifact already exists or is reserved')
            state['artifacts'][relative] = {'status': 'RESERVED', 'sha256': digest}
            atomic_json(self.manifest, state)
            _assert_lexical_within(target, self.root)
            fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            state['artifacts'][relative]['status'] = 'CREATED'
            atomic_json(self.manifest, state)
        return digest

    def remove(self, relative: str) -> None:
        """Remove a single owned, unchanged file with a durable intent marker.

        An interrupted removal is deliberately not replayed automatically.
        """
        path = Path(relative)
        if (not relative or path.is_absolute() or '..' in path.parts
                or path.as_posix() != relative or ':' in relative or '\\' in relative):
            raise CleanupError('Invalid artifact path')
        target = self.root / path
        with self._locked():
            state = self._load()
            record = state['artifacts'].get(relative)
            if not isinstance(record, dict) or record.get('status') != 'CREATED':
                raise CleanupError('Artifact is not confirmed as created by this run')
            _assert_lexical_within(target, self.root)
            if not target.is_file() or target.is_symlink():
                raise CleanupError('Registered artifact is missing or unsafe')
            if hashlib.sha256(target.read_bytes()).hexdigest() != record.get('sha256'):
                raise CleanupError('Registered artifact hash changed')
            record['status'] = 'DELETING'
            atomic_json(self.manifest, state)
            _assert_lexical_within(target, self.root)
            target.unlink()
            record['status'] = 'REMOVED'
            atomic_json(self.manifest, state)

    def replace(self, relative: str, content: bytes) -> str:
        """Atomically replace a confirmed owned file, retaining interrupted intent."""
        path = Path(relative)
        if (not relative or path.is_absolute() or '..' in path.parts
                or path.as_posix() != relative or ':' in relative or '\\' in relative
                or not isinstance(content, bytes)):
            raise CleanupError('Invalid artifact path or content')
        target = self.root / path
        new_digest = hashlib.sha256(content).hexdigest()
        with self._locked():
            state = self._load()
            record = state['artifacts'].get(relative)
            if not isinstance(record, dict) or record.get('status') != 'CREATED':
                raise CleanupError('Artifact is not confirmed as created by this run')
            _assert_lexical_within(target, self.root)
            if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != record.get('sha256'):
                raise CleanupError('Registered artifact is missing or changed')
            temporary = target.parent / ('.artifact-update-' + uuid.uuid4().hex)
            _assert_lexical_within(temporary, self.root)
            record.update(status='UPDATING', pending_sha256=new_digest,
                          temporary=temporary.relative_to(self.root).as_posix())
            atomic_json(self.manifest, state)
            fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            _assert_lexical_within(target, self.root)
            if hashlib.sha256(target.read_bytes()).hexdigest() != record['sha256']:
                raise CleanupError('Registered artifact changed during update')
            os.replace(temporary, target)
            record.clear()
            record.update(status='CREATED', sha256=new_digest)
            atomic_json(self.manifest, state)
        return new_digest
