"""Protect transitional schema snapshots from silent divergence."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
LEGACY = ROOT / 'Runtime' / 'Skill'
PACKAGED = ROOT / 'src' / 'learning_takeaways' / 'generation'


@pytest.mark.parametrize('relative', [
    'takeaway_output_schema.json',
    'execution_matrix.schema.json',
    'schemas/takeaway_output_v1.3.0.schema.json',
    'schemas/takeaway_output_v1.4.0_unversioned.schema.json',
    'schemas/takeaway_output_v2.0.0.schema.json',
])
def test_packaged_snapshots_match_transitional_legacy_schema(relative):
    assert (PACKAGED / relative).read_bytes() == (LEGACY / relative).read_bytes()
