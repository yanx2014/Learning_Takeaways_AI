"""Read-only inventory for the approved historical takeaway refresh."""
import json
import hashlib
import re
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import unquote
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
# Preserve direct-script use from the checkout during migration.
if __package__ in (None, ''):
    sys.path.insert(0, str(ROOT / 'src'))
def inventory():
    manifest = json.loads((ROOT / 'State/manifest.json').read_text(encoding='utf-8'))
    rows = []
    for source in manifest['sources']:
        if source.get('status') != 'VALID':
            continue
        exam = source['normalized_exam_name']
        files = sorted((ROOT / 'Outputs' / exam).glob('Question_output/*/Question_*/Question_*_takeaways.md'))
        numbers = [int(p.parent.name.rsplit('_', 1)[1]) for p in files]
        if len(set(numbers)) != len(numbers):
            raise ValueError(f'Duplicate takeaway question in {exam}')
        rows.append({'exam': exam, 'completed': len(numbers), 'missing': sorted(set(range(1, source['question_count'] + 1)) - set(numbers))})
    return rows

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def atomic_write(path, data):
    path = Path(path)
    temporary = path.with_name(path.name + '.historical-refresh-stage')
    if temporary.exists():
        raise FileExistsError(f'Recovery required before writing {temporary}')
    try:
        with temporary.open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()

def apply_transaction(changes, transaction_dir):
    """Apply precomputed bytes with disk-backed rollback, including interruption recovery."""
    transaction_dir = Path(transaction_dir)
    transaction_dir.mkdir(parents=True, exist_ok=False)
    journal = {'phase': 'preparing', 'files': []}
    try:
        for index, (path, expected, replacement) in enumerate(changes):
            path = Path(path).resolve()
            if path.with_name(path.name + '.historical-refresh-stage').exists():
                raise FileExistsError(f'Unexpected pre-existing staging file for {path}')
            before = path.read_bytes()
            if sha256(before) != expected:
                raise ValueError(f'File changed since preview: {path}')
            backup = transaction_dir / f'{index}.backup'
            with backup.open('xb') as stream:
                stream.write(before)
                stream.flush()
                os.fsync(stream.fileno())
            journal['files'].append({'path': str(path), 'backup': backup.name,
                                     'before': expected, 'after': sha256(replacement)})
        journal['phase'] = 'prepared'
        atomic_write(transaction_dir / 'journal.json', json.dumps(journal, indent=2).encode())
        for row, (_, _, replacement) in zip(journal['files'], changes):
            atomic_write(row['path'], replacement)
        journal['phase'] = 'committed'
        atomic_write(transaction_dir / 'journal.json', json.dumps(journal, indent=2).encode())
    except Exception:
        if (transaction_dir / 'journal.json').exists():
            recover_transaction(transaction_dir)
        raise
    return journal

def recover_transaction(transaction_dir):
    transaction_dir = Path(transaction_dir)
    journal = json.loads((transaction_dir / 'journal.json').read_text(encoding='utf-8'))
    for row in journal['files']:
        path = Path(row['path'])
        staged = path.with_name(path.name + '.historical-refresh-stage')
        if staged.exists():
            if not staged.is_file() or staged.is_symlink():
                raise ValueError(f'Unsafe interrupted staging file: {staged}')
            staged.unlink()
    journal_stage = transaction_dir / 'journal.json.historical-refresh-stage'
    if journal_stage.exists():
        if not journal_stage.is_file() or journal_stage.is_symlink():
            raise ValueError(f'Unsafe interrupted journal stage: {journal_stage}')
        journal_stage.unlink()
    if journal['phase'] == 'committed':
        return journal
    for row in journal['files']:
        path = Path(row['path'])
        current = sha256(path.read_bytes())
        if current not in {row['before'], row['after']}:
            raise ValueError(f'Unexpected file modification; refusing rollback: {path}')
        backup = (transaction_dir / row['backup']).read_bytes()
        if sha256(backup) != row['before']:
            raise ValueError(f'Corrupt backup: {path}')
        if current != row['before']:
            atomic_write(path, backup)
    journal['phase'] = 'rolled_back'
    atomic_write(transaction_dir / 'journal.json', json.dumps(journal, indent=2).encode())
    return journal

def inventory_details():
    """Inventory only; never change outputs during discovery or unit tests."""
    manifest = json.loads((ROOT / 'State/manifest.json').read_text(encoding='utf-8'))
    rows = []
    for source in manifest['sources']:
        if source.get('status') != 'VALID':
            continue
        exam = source['normalized_exam_name']
        source_path = Path(source['copied_path'])
        if not source_path.exists():
            decoded = source_path.with_name(unquote(source_path.name))
            if decoded.exists():
                source_path = decoded
        source_hash = hashlib.sha256(source_path.read_bytes()).hexdigest()
        if source_hash != source['sha256']:
            raise ValueError(f'Source hash changed: {source_path}')
        exam_dir = ROOT / 'Outputs' / exam
        full = exam_dir / f'Full_complete_takeaways_{exam}.md'
        if full.is_symlink() or not full.resolve().is_relative_to((ROOT / 'Outputs').resolve()):
            raise ValueError(f'Unsafe full-exam path: {full}')
        full_bytes = full.read_bytes() if full.exists() else None
        boundaries = [] if full_bytes is None else list(re.finditer(rb'^# Question ([1-9][0-9]*)\r?$', full_bytes, re.M))
        numbers = [int(x.group(1)) for x in boundaries]
        if len(set(numbers)) != len(numbers):
            raise ValueError(f'Duplicate full-exam question boundary: {full}')
        for path in sorted(exam_dir.glob('Question_output/*/Question_*/Question_*_takeaways.md')):
            if path.is_symlink() or not path.resolve().is_relative_to((ROOT / 'Outputs').resolve()):
                raise ValueError(f'Unsafe question path: {path}')
            number = int(path.parent.name.rsplit('_', 1)[1])
            if full_bytes is not None and numbers.count(number) != 1:
                raise ValueError(f'Missing full-exam question {number}: {full}')
            data = path.read_bytes()
            rows.append({'exam': exam, 'number': number, 'source': str(source_path),
                         'question_file': str(path), 'question_sha256': hashlib.sha256(data).hexdigest(),
                         'full_file': str(full) if full_bytes is not None else None,
                         'full_sha256': hashlib.sha256(full_bytes).hexdigest() if full_bytes is not None else None})
    if len({(x['exam'], x['number']) for x in rows}) != len(rows):
        raise ValueError('Duplicate question takeaway files')
    return rows

def preview(*, check_links=False):
    from learning_takeaways.migrations.historical_refresh.markdown_patch import concepts, question_slice
    from learning_takeaways.migrations.historical_refresh.link_completion import compare, existing_urls
    rows = inventory_details()
    cache = {}
    differences = []
    link_copy_differences = []
    link_findings = []
    for row in rows:
        raw = Path(row['question_file']).read_bytes()
        row['original_concepts'] = concepts(raw)
        if check_links:
            result = compare(raw, Path(row['source']), row['number'])
            if result['missing'] or result['duplicates'] or result['unexpected']:
                link_findings.append({'exam': row['exam'], 'number': row['number'],
                                      'missing': len(result['missing']),
                                      'duplicates': result['duplicates'], 'unexpected': result['unexpected']})
        if row['full_file']:
            path = row['full_file']
            if path not in cache:
                cache[path] = Path(path).read_bytes()
            full = cache[path]
            lo, hi = question_slice(full, row['number'])
            if concepts(full[lo:hi]) != row['original_concepts']:
                differences.append({'exam': row['exam'], 'number': row['number']})
            if existing_urls(full[lo:hi]) != existing_urls(raw):
                link_copy_differences.append({'exam': row['exam'], 'number': row['number']})
    return {'questions': len(rows), 'full_exam_occurrences': sum(bool(x['full_file']) for x in rows),
            'concept_differences': differences, 'links_checked': check_links, 'link_copy_differences': link_copy_differences,
            'link_findings': link_findings, 'rows': rows}

def collect_decisions():
    """Record reviewed decisions without changing any takeaway files."""
    from learning_takeaways.migrations.historical_refresh.concept_review import classify
    from learning_takeaways.migrations.historical_refresh.link_completion import compare
    sys.path.insert(0, str(ROOT / 'Source'))
    from learning_takeaways.adapters.codex.appserver import CodexAppServer
    state = preview()
    if state['concept_differences']:
        raise ValueError(f'Individual/full concept mismatch: {state["concept_differences"]}')
    receipt = ROOT / 'State/migrations/historical_takeaway_refresh.json'
    receipt.parent.mkdir(parents=True, exist_ok=True)
    if receipt.exists():
        payload = json.loads(receipt.read_text(encoding='utf-8'))
        if payload.get('version') != 1 or payload.get('phase') != 'collecting':
            raise ValueError('Existing receipt is incompatible or no longer collecting')
    else:
        payload = {'version': 1, 'phase': 'collecting', 'model': 'gpt-6.1-terra',
                   'effort': 'low', 'decisions': {}}
    guard = threading.Lock()
    def job(group):
        with CodexAppServer(cwd=ROOT, model='gpt-6.1-terra', effort='low') as runtime:
            label = f"{group[0]['number']}-{group[-1]['number']}"
            for row in group:
                key = f"{row['exam']}:{row['number']}"
                with guard:
                    previous = payload['decisions'].get(key)
                if previous:
                    if previous['question_sha256'] != row['question_sha256'] or previous['full_sha256'] != row['full_sha256']:
                        raise ValueError(f'File changed since classification: {key}')
                    continue
                accepted, decision = classify(runtime, row['original_concepts'], row['exam'], row['number'], label)
                link_result = compare(Path(row['question_file']).read_bytes(), Path(row['source']), row['number'])
                record = {**row, 'accepted': accepted, 'decision': decision,
                          'links': link_result['links'], 'link_metadata': link_result['metadata'],
                          'duplicates': link_result['duplicates'], 'unexpected': link_result['unexpected']}
                with guard:
                    payload['decisions'][key] = record
                    atomic_write(receipt, (json.dumps(payload, ensure_ascii=False, indent=2)+'\n').encode('utf-8'))
                    print(f"Reviewed {key} ({len(payload['decisions'])}/{len(state['rows'])})", flush=True)
    for exam in dict.fromkeys(row['exam'] for row in state['rows']):
        exam_rows = [row for row in state['rows'] if row['exam'] == exam]
        for start in range(0, len(exam_rows), 15):
            batch = exam_rows[start:start+15]
            groups = [batch[i:i+3] for i in range(0, len(batch), 3)]
            with ThreadPoolExecutor(max_workers=5) as executor:
                futures = [executor.submit(job, group) for group in groups]
                for future in as_completed(futures):
                    future.result()
    return len(payload['decisions'])

def build_changes(payload, rows):
    """Build and validate all intended Markdown replacements before any write."""
    from learning_takeaways.migrations.historical_refresh.concept_review import validate
    from learning_takeaways.migrations.historical_refresh.link_completion import compare, existing_urls
    from learning_takeaways.migrations.historical_refresh.markdown_patch import concepts, sections, question_slice, replace_concepts, add_missing_links
    expected_keys = {f"{r['exam']}:{r['number']}" for r in rows}
    if set(payload['decisions']) != expected_keys:
        raise ValueError('Receipt does not contain exactly one decision per existing question')
    def protected(raw):
        cursor = 0
        pieces = []
        for lo, hi in sorted(sections(raw).values()):
            pieces.append(raw[cursor:lo]); cursor = hi
        pieces.append(raw[cursor:])
        return pieces
    changes = []
    full_original = {}
    full_edited = {}
    for row in rows:
        key = f"{row['exam']}:{row['number']}"
        record = payload['decisions'][key]
        for name in ('question_sha256', 'full_sha256', 'source', 'question_file', 'full_file'):
            if row[name] != record[name]:
                raise ValueError(f'Inventory changed after review: {key}: {name}')
        question = Path(row['question_file'])
        old = question.read_bytes()
        if sha256(old) != row['question_sha256']:
            raise ValueError(f'Question changed during preparation: {key}')
        original = concepts(old)
        accepted = validate(original, record['decision'])
        if accepted != record['accepted']:
            raise ValueError(f'Classification receipt is inconsistent: {key}')
        source_result = compare(old, Path(row['source']), row['number'])
        if source_result['links'] != record['links'] or source_result['metadata'] != record['link_metadata']:
            raise ValueError(f'Source links or provenance changed since review: {key}')
        def patch_block(raw):
            if concepts(raw) != original:
                raise ValueError(f'Original concept lists diverge: {key}')
            result = replace_concepts(raw, accepted)
            result, _ = add_missing_links(result, record['links'])
            if concepts(result) != accepted or protected(result) != protected(raw):
                raise ValueError(f'Patch validation failed: {key}')
            if not {x['url'] for x in record['links']}.issubset(set(existing_urls(result))):
                raise ValueError(f'Source link missing after patch: {key}')
            again = replace_concepts(result, accepted)
            again, _ = add_missing_links(again, record['links'])
            if result != again:
                raise ValueError(f'Patch is not idempotent: {key}')
            return result
        new = patch_block(old)
        if old != new:
            changes.append((question, sha256(old), new))
        if row['full_file']:
            full_path = Path(row['full_file'])
            if full_path not in full_original:
                full_original[full_path] = full_path.read_bytes()
                if sha256(full_original[full_path]) != row['full_sha256']:
                    raise ValueError(f'Full exam changed during preparation: {key}')
                full_edited[full_path] = full_original[full_path]
            full = full_edited[full_path]
            lo, hi = question_slice(full, row['number'])
            full_edited[full_path] = full[:lo] + patch_block(full[lo:hi]) + full[hi:]
    for path, old in full_original.items():
        if old != full_edited[path]:
            changes.append((path, sha256(old), full_edited[path]))
    return changes

def clean_transaction(transaction_dir):
    transaction_dir = Path(transaction_dir)
    if not transaction_dir.exists():
        return
    allowed = re.compile(r'^(?:[0-9]+\.backup|journal\.json(?:\.historical-refresh-stage)?)$')
    for path in transaction_dir.iterdir():
        if not path.is_file() or not allowed.fullmatch(path.name):
            raise ValueError(f'Unexpected staging entry: {path}')
        path.unlink()
    transaction_dir.rmdir()

def apply_refresh():
    receipt = ROOT / 'State/migrations/historical_takeaway_refresh.json'
    staging = ROOT / 'tests/historical_takeaway_refresh/.transaction'
    if staging.exists():
        journal = staging / 'journal.json'
        if not journal.exists():
            # No target writes begin before the prepared journal exists.
            clean_transaction(staging)
        else:
            recover_transaction(staging)
            clean_transaction(staging)
    receipt_bytes = receipt.read_bytes()
    payload = json.loads(receipt_bytes)
    if payload.get('phase') == 'applied':
        print('Refresh already applied; nothing to change.')
        return
    if payload.get('phase') != 'collecting':
        raise ValueError('Receipt is not ready to apply')
    rows = inventory_details()
    changes = build_changes(payload, rows)
    manifest_path = ROOT / 'State/manifest.json'
    manifest_before = manifest_path.read_bytes()
    manifest = json.loads(manifest_before)
    by_path = {path.resolve(): data for path, _, data in changes}
    prior_path = ROOT / 'State/migrations/link_verification_lines.json'
    prior = json.loads(prior_path.read_text(encoding='utf-8')).get('files', {}) if prior_path.exists() else {}
    for item in manifest['ranges']:
        base = ROOT / 'Outputs' / item['exam'] / 'Question_output' / item['name']
        for rel, entry in item.get('artifacts', {}).items():
            path = (base / Path(rel)).resolve()
            if path not in by_path:
                continue
            old = path.read_bytes()
            old_hash = sha256(old)
            prior_record = prior.get(path.relative_to(ROOT).as_posix(), {})
            allowed = {old_hash}
            if prior_record.get('after_sha256') == old_hash:
                allowed.add(prior_record.get('before_sha256'))
            if entry['sha256'] not in allowed:
                raise ValueError(f'Manifest artifact hash is not reconcilable: {path}')
            new = by_path[path]
            entry.update(sha256=sha256(new), bytes=len(new), estimated_tokens=(len(new)+3)//4)
    manifest_after = (json.dumps(manifest, ensure_ascii=False, indent=2)+'\n').encode('utf-8')
    transitions = [{'path': str(path.relative_to(ROOT)), 'before_sha256': old_hash,
                    'after_sha256': sha256(data), 'after_bytes': len(data)}
                   for path, old_hash, data in changes]
    payload['phase'] = 'applied'
    payload['transitions'] = transitions
    payload['manifest_transition'] = {'before_sha256': sha256(manifest_before),
                                      'after_sha256': sha256(manifest_after)}
    receipt_after = (json.dumps(payload, ensure_ascii=False, indent=2)+'\n').encode('utf-8')
    changes.extend([(manifest_path, sha256(manifest_before), manifest_after),
                    (receipt, sha256(receipt_bytes), receipt_after)])
    apply_transaction(changes, staging)
    for path, _, data in changes:
        if path.read_bytes() != data:
            raise ValueError(f'Post-commit verification failed: {path}')
    clean_transaction(staging)
    print(f'Applied and verified {len(transitions)} takeaway file changes.')
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--preview', action='store_true', help='Inspect source, question, and full-exam hashes and concepts without writing.')
    parser.add_argument('--check-links', action='store_true', help='Include indexed source link comparison in preview.')
    parser.add_argument('--collect', action='store_true', help='Collect reviewed concept decisions in the durable receipt; do not edit takeaways.')
    parser.add_argument('--apply', action='store_true', help='Apply a complete reviewed receipt after all safety checks.')
    args = parser.parse_args()
    if args.apply:
        apply_refresh()
        raise SystemExit(0)
    if args.collect:
        print(f'Collected {collect_decisions()} reviewed decisions')
        raise SystemExit(0)
    result = preview(check_links=args.check_links) if args.preview else inventory()
    if args.preview:
        result.pop('rows')
    print(json.dumps(result, indent=2))
