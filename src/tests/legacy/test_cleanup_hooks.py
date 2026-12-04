from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from learning_takeaways.hooks.cleanup import (
    CleanupError,
    cleanup_job_workspace,
    cleanup_registered_files,
    prune_question_output,
    remove_generated_tree,
    write_cleanup_receipt,
)


def create_final_outputs(question_dir: Path, number: int) -> None:
    question_dir.mkdir(parents=True)
    for suffix in ("evidence.json", "evidence.md", "takeaways.md"):
        (question_dir / f"Question_{number:03d}_{suffix}").write_text("final", encoding="utf-8")


def test_prune_preserves_unregistered_files(tmp_path: Path) -> None:
    outputs = tmp_path / "Outputs"
    question = outputs / "Exam" / "Question_001"
    create_final_outputs(question, 1)
    (question / "draft.json").write_text("temporary", encoding="utf-8")
    reviews = question / "Field_reviews"
    reviews.mkdir()
    (reviews / "review.json").write_text("temporary", encoding="utf-8")
    with pytest.raises(CleanupError, match="unregistered files"):
        prune_question_output(question, 1, outputs)
    assert (question / "draft.json").exists()
    assert (reviews / "review.json").exists()


def test_cleanup_rejects_directory_symlink(tmp_path: Path) -> None:
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    protected = outside / "protected.txt"
    protected.write_text("keep", encoding="utf-8")
    link = root / "link"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("directory symlinks unavailable")
    with pytest.raises(CleanupError, match="link or junction"):
        remove_generated_tree(link / "protected.txt", root)
    assert protected.read_text(encoding="utf-8") == "keep"


def test_registered_cleanup_validates_every_hash_before_deleting(tmp_path: Path) -> None:
    import hashlib
    root = tmp_path / 'temporary'
    root.mkdir()
    owned = root / 'owned.txt'
    other = root / 'unknown.txt'
    owned.write_bytes(b'owned')
    other.write_bytes(b'unknown')
    digest = hashlib.sha256(b'owned').hexdigest()
    with pytest.raises(CleanupError, match='hash changed'):
        cleanup_registered_files(root, {'owned.txt': digest, 'unknown.txt': 'bad'})
    assert owned.exists() and other.exists()
    assert cleanup_registered_files(root, {'owned.txt': digest}) == [str(owned)]
    assert other.exists()
    with pytest.raises(CleanupError, match='Invalid registered path'):
        cleanup_registered_files(root, {'../outside': digest})


def test_prune_requires_all_final_files_before_deletion(tmp_path: Path) -> None:
    outputs = tmp_path / "Outputs"
    question = outputs / "Exam" / "Question_002"
    question.mkdir(parents=True)
    extra = question / "draft.json"
    extra.write_text("keep until valid", encoding="utf-8")
    with pytest.raises(CleanupError, match="missing final files"):
        prune_question_output(question, 2, outputs)
    assert extra.exists()


def test_cleanup_job_preserves_unregistered_workspace(tmp_path: Path) -> None:
    temporary = tmp_path / "Runtime" / "Temporary"
    work = temporary / "Async_jobs" / "range-1"
    for number in (4, 5, 6, 7):
        directory = work / f"Question_{number:03d}"
        directory.mkdir(parents=True)
        (directory / "draft.json").write_text("temporary", encoding="utf-8")
    (work / "Job_004_006.log").write_text("log", encoding="utf-8")
    with pytest.raises(CleanupError, match="ownership"):
        cleanup_job_workspace(work, 4, 6, temporary)
    assert (work / "Question_007").exists()
    assert (work / "Question_004" / "draft.json").exists()
    assert (work / "Job_004_006.log").exists()


def test_cleanup_refuses_path_outside_allowed_root(tmp_path: Path) -> None:
    allowed = tmp_path / "allowed"
    allowed.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("do not delete", encoding="utf-8")
    with pytest.raises(CleanupError, match="outside"):
        remove_generated_tree(outside, allowed)
    assert outside.exists()


def test_legacy_tree_cleanup_preserves_unknown_files(tmp_path: Path) -> None:
    root = tmp_path / 'quarantine'
    tree = root / 'legacy'
    tree.mkdir(parents=True)
    unknown = tree / 'unknown.txt'
    unknown.write_text('preserve', encoding='utf-8')
    with pytest.raises(CleanupError, match='registered artifact ownership'):
        remove_generated_tree(tree, root)
    assert unknown.read_text(encoding='utf-8') == 'preserve'


def test_legacy_bulk_cleanup_is_disabled() -> None:
    from learning_takeaways.orchestration import codex_pipeline

    with pytest.raises(codex_pipeline.PipelineError, match="bulk cleanup is disabled"):
        codex_pipeline.cleanup_completed_artifacts_and_threads()


def test_receipt_deduplicates_thread_ids(tmp_path: Path) -> None:
    path = tmp_path / "receipt.json"
    write_cleanup_receipt(
        path,
        range_id="range-1",
        lower=1,
        upper=3,
        removed_paths=["b", "a", "a"],
        deleted_thread_ids=["t2", "t1", "t1"],
        ephemeral_thread_ids=["e1", "e1"],
    )
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["removed_paths"] == ["a", "b"]
    assert payload["deleted_thread_ids"] == ["t1", "t2"]
    assert payload["ephemeral_thread_ids"] == ["e1"]
