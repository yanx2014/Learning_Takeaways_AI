"""The active ledger must not give different rules the same identifier."""
from collections import Counter
from pathlib import Path
import re


def test_rule_identifiers_are_unique():
    root = Path(__file__).resolve().parents[3]
    text = (root / 'Inputs' / 'RULES.md').read_text(encoding='utf-8')
    identifiers = re.findall(r'^\|\s*((?:USR|OLD)-\d+)\s*\|', text, re.MULTILINE)
    duplicates = [identifier for identifier, count in Counter(identifiers).items() if count > 1]
    assert identifiers
    assert duplicates == []
