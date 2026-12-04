"""Preview/apply removal of ONLY link field verification lines from main takeaways.

Bytes outside the removed line spans are retained, including all line endings.
The receipt permits old manifest hashes to be reconciled without rewriting history.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[3]
RECEIPT = ROOT / 'State' / 'migrations' / 'link_verification_lines.json'
HEADING = re.compile(rb'^(#{1,6})[ \t]+([^\r\n]+?)[ \t]*\r?$',re.M)
VERIFICATION = re.compile(rb'^Verification: \*\*(?:SUPPORTED|UNSUPPORTED|NEEDS_HUMAN_REVIEW|QUOTE_NOT_FOUND|NOT_EXECUTED|PASS|FAIL)\*\* \([0-9]+(?:\.[0-9]+)?/100\)[ \t]*(?:\r\n|\n|\r|$)',re.M)


def transform(raw):
    headings = list(HEADING.finditer(raw))
    spans = []
    for i, heading in enumerate(headings):
        if heading[2].strip() != b'Links':
            continue
        end = next((h.start() for h in headings[i+1:] if len(h[1]) <= len(heading[1])),len(raw))
        spans.extend((m.start(),m.end()) for m in VERIFICATION.finditer(raw,heading.end(),end))
    result = raw
    for start,end in reversed(spans):
        result = result[:start] + result[end:]
    return result,spans


def atomic_bytes(path, raw):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(prefix='.'+path.name,suffix='.tmp',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as stream:
            stream.write(raw);stream.flush();os.fsync(stream.fileno())
        os.replace(name,path)
    finally:
        if os.path.exists(name): os.unlink(name)


def migrate(root=ROOT, apply=False):
    root=Path(root).resolve()
    output=(root/'Outputs').resolve()
    if not output.is_relative_to(root): raise ValueError('Output directory escapes project')
    changes=[]
    receipt=root/'State'/'migrations'/'link_verification_lines.json'
    prior=json.loads(receipt.read_text(encoding='utf-8')) if receipt.exists() else {'schema_version':'1.0.0','files':{}}
    for path in sorted(output.rglob('*.md')):
        if not (path.name.endswith('_takeaways.md') or path.name.startswith('Full_complete_takeaways_')):
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(output):
            raise ValueError(f'Unsafe output path: {path}')
        before=path.read_bytes()
        after,spans=transform(before)
        if not spans: continue
        rel=path.relative_to(root).as_posix()
        item={'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':hashlib.sha256(after).hexdigest(),
              'before_bytes':len(before),'after_bytes':len(after),'removed_spans':spans,
              'removed_lines':[before[a:b].decode('utf-8') for a,b in spans]}
        changes.append({'path':rel,**item})
        if apply:
            # Journal first: a partial run can be retried without losing old hashes.
            prior['files'][rel]=item
            atomic_bytes(receipt,(json.dumps(prior,indent=2,ensure_ascii=False)+'\n').encode('utf-8'))
            if path.read_bytes()!=before: raise ValueError(f'Concurrent modification: {path}')
            atomic_bytes(path,after)
    return {'mode':'apply' if apply else 'preview','files_changed':len(changes),
            'lines_removed':sum(len(x['removed_spans']) for x in changes),'changes':changes}


def reconciled_hashes(root, entries, project_root=ROOT):
    """Map only recorded byte-exact migrations back to old manifest expectations."""
    receipt=Path(project_root)/'State'/'migrations'/'link_verification_lines.json'
    if not receipt.exists(): return entries
    records=json.loads(receipt.read_text(encoding='utf-8'))['files']
    result={k:dict(v) for k,v in entries.items()}
    for relative,entry in result.items():
        path=Path(root)/relative
        record=records.get(path.resolve().relative_to(Path(project_root).resolve()).as_posix())
        if record and entry.get('sha256')==record['after_sha256']:
            entry.update(sha256=record['before_sha256'],bytes=record['before_bytes'],
                         estimated_tokens=(record['before_bytes']+3)//4)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--details',action='store_true')
    args=parser.parse_args()
    result=migrate(apply=args.apply)
    if not args.details: result.pop('changes')
    print(json.dumps(result,ensure_ascii=False,indent=2))
