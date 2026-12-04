import io
import tarfile
import zipfile

import pytest

from learning_takeaways.tooling.release_artifacts import inspect


def test_safe_archive_is_accepted(tmp_path):
    path = tmp_path / "package.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("package/module.py", 'print("hello")')
    inspect(path)


@pytest.mark.parametrize(
    "name", ["../outside.py", "/absolute.py", "package/Outputs/data.json"]
)
def test_unsafe_archive_paths_are_rejected(tmp_path, name):
    path = tmp_path / "package.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(name, "contents")
    with pytest.raises(ValueError, match="Unsafe"):
        inspect(path)


def test_secret_like_text_is_rejected_without_printing_it(tmp_path):
    path = tmp_path / "package.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("module.py", 'key = "sk-' + "a" * 24 + '"')
    with pytest.raises(ValueError, match="sensitive content"):
        inspect(path)


def test_symlink_in_source_archive_is_rejected(tmp_path):
    path = tmp_path / "package.tar.gz"
    with tarfile.open(path, "w:gz") as archive:
        item = tarfile.TarInfo("package/link")
        item.type = tarfile.SYMTYPE
        item.linkname = "../outside"
        archive.addfile(item, io.BytesIO())
    with pytest.raises(ValueError, match="Unsafe"):
        inspect(path)
