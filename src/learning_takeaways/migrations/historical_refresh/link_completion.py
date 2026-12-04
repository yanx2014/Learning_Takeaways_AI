"""Compare a question's existing links with its indexed source links."""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from markdown_it import MarkdownIt
from bs4 import BeautifulSoup

from learning_takeaways.extraction.question_links import extract_file
from learning_takeaways.migrations.historical_refresh.markdown_patch import sections


def existing_urls(raw: bytes) -> list[str]:
    lo, hi = sections(raw)[b'Links']
    text = raw[lo:hi].decode('utf-8-sig')
    urls = []
    for token in MarkdownIt('commonmark', {'html': True}).parse(text):
        if token.type == 'inline':
            for child in token.children or []:
                if child.type == 'link_open':
                    url = child.attrGet('href') or ''
                    if re.match(r'^https?://', url, re.I):
                        urls.append(url)
    for anchor in BeautifulSoup(text, 'html.parser').find_all('a', href=True):
        if re.match(r'^https?://', anchor['href'], re.I):
            urls.append(anchor['href'])
    return urls


def compare(raw: bytes, source: Path, number: int) -> dict:
    links, metadata = extract_file(source, number)
    existing = existing_urls(raw)
    source_urls = {item['url'] for item in links}
    counts = Counter(existing)
    return {'links': links, 'metadata': metadata,
            'missing': [item for item in links if item['url'] not in counts],
            'duplicates': sorted(url for url, count in counts.items() if count > 1),
            'unexpected': sorted(set(existing) - source_urls)}
