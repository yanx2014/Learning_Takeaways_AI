"""Read-only validation of recorded classifications against current Markdown."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from learning_takeaways.migrations.historical_refresh.concept_review import validate
from learning_takeaways.migrations.historical_refresh.markdown_patch import concepts, question_slice


def audit(root: Path, receipt: dict) -> dict:
    root = root.resolve()
    errors = []
    decisions = receipt.get('decisions', {})
    ambiguous = 0
    for key, record in decisions.items():
        try:
            exam, number = record['exam'], int(record['number'])
            if key != f'{exam}:{number}' or exam not in {f'Full_Practice_Exam_{i}' for i in range(1, 7)} or not 1 <= number <= 53:
                raise ValueError('invalid question identity')
            expected = validate(record['original_concepts'], record['decision'])
            if expected != record['accepted']:
                raise ValueError('accepted classification does not match decision')
            ambiguous += len(record['decision']['uncertain'])
            exam_dir = root / 'Outputs' / exam
            paths = list((exam_dir / 'Question_output').glob(f'*/Question_{number:03d}/Question_{number:03d}_takeaways.md'))
            if len(paths) != 1:
                raise ValueError('question takeaway missing or duplicated')
            full = exam_dir / f'Full_complete_takeaways_{exam}.md'
            for path in (paths[0], full):
                if not path.resolve().is_relative_to((root / 'Outputs').resolve()):
                    raise ValueError('output path escapes project')
            question = paths[0].read_bytes()
            full_bytes = full.read_bytes()
            lo, hi = question_slice(full_bytes, number)
            if concepts(question) != expected or concepts(full_bytes[lo:hi]) != expected:
                raise ValueError('current takeaway differs from accepted classification')
        except (KeyError, TypeError, ValueError, OSError) as exc:
            errors.append(f'{key}: {exc}')
    if len(decisions) != 191:
        errors.append(f'expected 191 decisions, found {len(decisions)}')
    return {'checked': len(decisions), 'ambiguous_terms': ambiguous, 'errors': errors}


def main() -> int:
    try:
        root = Path(sys.argv[1])
        receipt = json.loads((root / 'State/migrations/historical_takeaway_refresh.json').read_text(encoding='utf-8'))
        result = audit(root, receipt)
        print(json.dumps(result, ensure_ascii=False))
        return int(bool(result['errors']))
    except (OSError, ValueError, IndexError) as exc:
        print(json.dumps({'error': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
