"""Fail closed when a release tag differs from the installed package version."""

from __future__ import annotations

from importlib.metadata import version
import os
import re


def validate_tag(tag: str, package_version: str) -> None:
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Release tag must be vMAJOR.MINOR.PATCH")
    if tag != "v" + package_version:
        raise ValueError("Release tag must match the installed package version")


def main() -> None:
    validate_tag(os.environ.get("RELEASE_TAG", ""), version("learning-takeaways"))


if __name__ == "__main__":
    main()
