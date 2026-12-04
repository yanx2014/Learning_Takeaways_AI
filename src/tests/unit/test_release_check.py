import pytest

from learning_takeaways.tooling.release_check import validate_tag


def test_release_tag_matches_version():
    validate_tag("v0.1.0", "0.1.0")


@pytest.mark.parametrize(
    "tag", ["", "0.1.0", "v0.1.1", "v0.1.0-rc1", "v0.1.0;echo bad"]
)
def test_invalid_or_mismatched_release_tag_is_rejected(tag):
    with pytest.raises(ValueError):
        validate_tag(tag, "0.1.0")
