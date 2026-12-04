"""Check release archive paths and text for common accidental disclosures."""

from __future__ import annotations

import argparse
from pathlib import Path, PurePosixPath
import re
import tarfile
import zipfile

FORBIDDEN = {"outputs", "state", "logs", "historical", ".git", "model evaluation"}
SECRET = re.compile(
    rb"(?<![A-Za-z0-9])(?:sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,})|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|[A-Za-z]:[\\/]Users[\\/][^\\/\s]+",
    re.I,
)
TEXT = {".py", ".md", ".json", ".toml", ".yaml", ".yml", ".txt", ".cfg", ".ini"}


def _check(name: str, data: bytes) -> None:
    path = PurePosixPath(name)
    if (
        "\\" in name
        or ":" in name
        or path.is_absolute()
        or ".." in path.parts
        or FORBIDDEN.intersection(p.lower() for p in path.parts)
    ):
        raise ValueError(f"Unsafe archive path: {name}")
    if len(data) > 10_000_000:
        raise ValueError(f"Unexpectedly large archive member: {name}")
    if (
        path.suffix.lower() in TEXT or path.name in {"METADATA", "PKG-INFO"}
    ) and SECRET.search(data):
        raise ValueError(f"Possible sensitive content in archive member: {name}")


def inspect(path: Path) -> None:
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            for item in archive.infolist():
                if (
                    item.file_size > 10_000_000
                    or (item.external_attr >> 16) & 0o170000 == 0o120000
                ):
                    raise ValueError(f"Unsafe archive member: {item.filename}")
                if not item.is_dir():
                    _check(item.filename, archive.read(item))
    elif tarfile.is_tarfile(path):
        with tarfile.open(path) as archive:
            for item in archive.getmembers():
                if item.issym() or item.islnk() or item.size > 10_000_000:
                    raise ValueError(f"Unsafe archive member: {item.name}")
                if item.isfile():
                    stream = archive.extractfile(item)
                    if stream is None:
                        raise ValueError(f"Unreadable archive member: {item.name}")
                    _check(item.name, stream.read())
    else:
        raise ValueError(f"Unknown archive format: {path.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    args = parser.parse_args()
    wheels = list(args.dist.glob("*.whl"))
    sources = list(args.dist.glob("*.tar.gz"))
    skills = [
        args.dist / "skills" / (name + ".zip")
        for name in ("create-learning-takeaways", "review-takeaway-evidence")
    ]
    if (
        len(wheels) != 1
        or len(sources) != 1
        or not all(path.is_file() for path in skills)
    ):
        raise ValueError(
            "Expected exactly one wheel, one source archive, and both skill bundles"
        )
    for path in wheels + sources + skills:
        inspect(path)


if __name__ == "__main__":
    main()
