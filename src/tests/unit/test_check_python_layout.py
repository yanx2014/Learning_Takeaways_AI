from learning_takeaways.tooling.check_python_layout import unexpected_paths


def test_python_layout_flags_other_roots_and_allows_course_examples():
    assert unexpected_paths(['src/a.py', 'CCDV_F_Coourse/examples/a.py']) == []
    assert unexpected_paths(['scripts/helper.py', 'src/a.py', 'test.py']) == ['scripts/helper.py', 'test.py']
