import pytest

from learning_takeaways.reporting.preview_apply import _validate_document


def test_real_schema_validation_rejects_incomplete_evidence():
    with pytest.raises(ValueError):
        _validate_document({'schema_version': '3.0.0', 'question_number': 1})
