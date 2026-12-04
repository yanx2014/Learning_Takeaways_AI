"""Conservative byte-preserving edits to historical takeaway sections."""
from __future__ import annotations

import re

HEAD = re.compile(rb'^(#{1,6})[ \t]+([^\r\n]+?)[ \t]*\r?$', re.M)
FIELDS = (b'CS Concepts', b'Agentic Engineering Concepts', b'Links')
BULLET = re.compile(rb'^-[ \t]+(.+?)[ \t]*\r?$', re.M)
VERIFICATION = re.compile(rb'^Verification:.*?$', re.M)
QUESTION = re.compile(rb'^# Question ([1-9][0-9]*)\r?$', re.M)


def question_slice(raw: bytes, number: int) -> tuple[int, int]:
    headings = list(QUESTION.finditer(raw))
    numbers = [int(h.group(1)) for h in headings]
    if len(numbers) != len(set(numbers)) or numbers.count(number) != 1:
        raise ValueError(f'Missing or duplicate question boundary: {number}')
    index = numbers.index(number)
    return headings[index].start(), headings[index + 1].start() if index + 1 < len(headings) else len(raw)


def patch_full_exam(raw: bytes, number: int, assignments: dict, links: list[dict]) -> bytes:
    lo, hi = question_slice(raw, number)
    block = replace_concepts(raw[lo:hi], assignments)
    block, _ = add_missing_links(block, links)
    return raw[:lo] + block + raw[hi:]


def sections(raw: bytes) -> dict[bytes, tuple[int, int]]:
    headings = list(HEAD.finditer(raw))
    result = {}
    for i, h in enumerate(headings):
        name = h.group(2).strip()
        if name not in FIELDS:
            continue
        if name in result:
            raise ValueError(f'duplicate section: {name!r}')
        end = next((x.start() for x in headings[i+1:] if len(x.group(1)) <= len(h.group(1))),len(raw))
        start = raw.find(b'\n',h.start()) + 1
        if start <= 0: raise ValueError('heading missing newline')
        result[name] = (start,end)
    if set(result) != set(FIELDS):
        raise ValueError(f'missing sections: {set(FIELDS)-set(result)}')
    return result


def concepts(raw: bytes) -> dict[str, list[str]]:
    found = sections(raw)
    out = {}
    for section,key in ((b'CS Concepts','cs'),(b'Agentic Engineering Concepts','agentic')):
        lo,hi = found[section]
        out[key] = [m.group(1).decode('utf-8').strip() for m in BULLET.finditer(raw[lo:hi])
                    if m.group(1).strip().lower() not in {b'none',b'none found'}]
    return out


def replace_concepts(raw: bytes, assignments: dict[str,list[str]]) -> bytes:
    found = sections(raw)
    edits = []
    for section,key in ((b'CS Concepts','cs'),(b'Agentic Engineering Concepts','agentic')):
        lo,hi = found[section]
        part = raw[lo:hi]
        matches = list(BULLET.finditer(part))
        if not matches: raise ValueError(f'No concept list in {section!r}; refusing ambiguous edit')
        previous = [m.group(1).decode('utf-8').strip() for m in matches
                    if m.group(1).strip().lower() not in {b'none', b'none found'}]
        if previous == assignments[key]:
            continue
        for left, right in zip(matches, matches[1:]):
            if part[left.end():right.start()].strip():
                raise ValueError(f'Non-list content within {section!r}; refusing ambiguous edit')
        newline = b'\r\n' if b'\r\n' in raw else b'\n'
        start,end = matches[0].start(),matches[-1].end()
        replacement = newline.join(b'- '+x.encode('utf-8') for x in assignments[key]) or b'- None'
        part = part[:start]+replacement+part[end:]
        # A score describes the historical classification and is not recomputed.
        score = VERIFICATION.search(part)
        if score and b'Historical verification of previous classification:' not in part:
            part = part[:score.start()]+b'Historical verification of previous classification: '+part[score.start():]
        edits.append((lo,hi,part))
    for lo,hi,part in sorted(edits,reverse=True): raw=raw[:lo]+part+raw[hi:]
    return raw


def add_missing_links(raw: bytes, links: list[dict]) -> tuple[bytes,list[str]]:
    from learning_takeaways.migrations.historical_refresh.link_completion import existing_urls
    lo,hi = sections(raw)[b'Links']
    part = raw[lo:hi]
    existing = set(existing_urls(raw))
    missing = [link for link in links if link['url'] not in existing]
    if not missing: return raw,[]
    newline = b'\r\n' if b'\r\n' in raw else b'\n'
    rows=[]
    for link in missing:
        if any(c in link['title'] for c in '\r\n') or any(c in link['url'] for c in '\r\n <>'):
            raise ValueError('Link cannot be safely rendered without changing its source title or URL')
        title = link['title'].replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')
        rows.append(f"- [{title}](<{link['url']}>) (source: {', '.join(link['source_sections'])})".encode('utf-8'))
    placeholder=re.search(rb'^-[ \t]+(?:None|None found)[ \t]*\r?$',part,re.M|re.I)
    if placeholder: part=part[:placeholder.start()]+newline.join(rows)+part[placeholder.end():]
    else: part=part.rstrip(b'\r\n')+newline+newline.join(rows)+newline+newline
    return raw[:lo]+part+raw[hi:],[x['url'] for x in missing]
