"""Question-scoped link extraction. Offsets are zero-based, end-exclusive characters.

Markdown reference definitions are resolved only inside the current question. HTML
containers must be balanced Udemy question wrappers; ambiguous numbering fails.
No model relevance judgment or link score is produced.
"""
from __future__ import annotations

import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

SECTIONS = {"question", "correct_answer", "explanation", "references"}


def _http(url):
    value = urlsplit(url)
    if value.scheme.lower() not in {"http", "https"} or not value.netloc:
        raise ValueError(f"Invalid absolute HTTP(S) link: {url!r}")
    return url


class _HTMLSpans(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.text = text
        self.lines = [0] + [m.end() for m in re.finditer('\n', text)]
        self.stack = []
        self.nodes = []

    def _position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        node = {"tag": tag, "attrs": dict(attrs), "start": self._position(),
                "parent": self.stack[-1] if self.stack else None}
        self.nodes.append(node)
        if tag in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            node["end"] = self._position() + len(self.get_starttag_text())
        else:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1]["start"] == self._position():
            self.stack.pop()["end"] = self._position() + len(self.get_starttag_text())

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                end = self.text.find('>', self._position()) + 1
                for node in self.stack[i:]:
                    node["end"] = end
                del self.stack[i:]
                break


def _ancestors(node):
    while node:
        yield node
        node = node['parent']


def _html_occurrences(text, start, end):
    fragment = text[start:end]
    parser = _HTMLSpans(fragment)
    parser.feed(fragment)
    found = []
    for node in parser.nodes:
        if node['tag'] != 'a' or 'href' not in node['attrs']:
            continue
        url = node['attrs']['href'].strip()
        if not re.match(r'^https?://', url, re.I):
            continue
        _http(url)
        if 'end' not in node:
            raise ValueError('Unclosed HTML link')
        markup = fragment[node['start']:node['end']]
        anchor = BeautifulSoup(markup, 'html.parser').find('a')
        title = anchor.get_text(' ', strip=True) or anchor.get('title') or anchor.get('aria-label') or 'Untitled link'
        ids = {x['attrs'].get('id') for x in _ancestors(node)}
        section = 'question'
        if 'answer-text' in ids:
            section = 'correct_answer'
        elif 'overall-explanation' in ids:
            section = 'explanation'
            # References heading applies until another explanation heading.
            prefix = BeautifulSoup(fragment[:node['start']], 'html.parser')
            for p in prefix.find_all('p'):
                label = p.get_text(' ', strip=True)
                if re.fullmatch(r'References\s*:?', label, re.I):
                    section = 'references'
                elif re.fullmatch(r'(?:Correct|Incorrect)\s+options?\s*:?', label, re.I):
                    section = 'explanation'
        found.append((title, url, [section], start + node['start'], start + node['end']))
    return found


def extract_question_links(text, number, *, format='markdown', source_path=''):
    if type(number) is not int or number < 1:
        raise ValueError('Question number must be a positive integer')
    found = []
    if format == 'markdown':
        parser = MarkdownIt('commonmark', {'html': True})
        tokens = parser.parse(text)
        lines = [0] + [m.end() for m in re.finditer('\n', text)]
        def line_offset(n):
            return lines[n] if n < len(lines) else len(text)
        headings = []
        for i, token in enumerate(tokens):
            if token.type == 'heading_open' and token.tag == 'h1':
                match = re.fullmatch(r'Question ([1-9]\d*)', tokens[i+1].content.strip())
                if match:
                    headings.append((int(match[1]), line_offset(token.map[0])))
        numbers = [n for n, _ in headings]
        if len(set(numbers)) != len(numbers) or numbers.count(number) != 1:
            raise ValueError(f'Missing or duplicate question boundary for Question {number}')
        index = numbers.index(number)
        start = headings[index][1]
        end = headings[index+1][1] if index+1 < len(headings) else len(text)
        block = text[start:end]
        local_lines = [0] + [m.end() for m in re.finditer('\n', block)]
        local_tokens = parser.parse(block)  # isolate reference definitions to this question
        section = 'question'
        for i, token in enumerate(local_tokens):
            if token.type == 'heading_open' and token.tag == 'h2':
                heading = local_tokens[i+1].content.strip()
                section = {'Correct answer(s)': 'correct_answer', 'Explanation': 'explanation', 'Links': 'references'}.get(heading)
                if section is None:
                    raise ValueError(f'Unexpected question section: {heading}')
            if token.type not in {'inline', 'html_block'} or not token.map:
                continue
            lo = start + local_lines[token.map[0]]
            hi = start + (local_lines[token.map[1]] if token.map[1] < len(local_lines) else len(block))
            if token.type == 'html_block':
                for title,url,_,a,b in _html_occurrences(text,lo,hi):
                    found.append((title,url,[section],a,b))
                continue
            children = token.children or []
            for j, child in enumerate(children):
                if child.type == 'html_inline' and re.match(r'<a\s', child.content, re.I):
                    # Traverse in token order so HTML/Markdown mixtures retain
                    # source order; the paragraph span is the provenance unit.
                    markup = child.content
                    for follow in children[j+1:]:
                        markup += follow.content
                        if follow.type == 'html_inline' and re.match(r'</a\s*>', follow.content, re.I):
                            break
                    for title,url,_,a,b in _html_occurrences(markup,0,len(markup)):
                        found.append((title,url,[section],lo,hi))
                if child.type != 'link_open':
                    continue
                url = child.attrGet('href') or ''
                if not re.match(r'^https?://',url,re.I):
                    continue
                _http(url)
                title_parts = []
                for follow in children[j+1:]:
                    if follow.type == 'link_close':
                        break
                    title_parts.append(follow.content)
                title = ''.join(title_parts) or url
                # The handoff's Links list declares original source sections.
                sections = [section]
                annotation = re.search(r'\)\s+\((?:source:\s*)?([a-z_, ]+)\)\s*$', token.content)
                if section == 'references' and annotation:
                    values = [x.strip() for x in annotation[1].split(',')]
                    if not set(values).issubset(SECTIONS):
                        raise ValueError('Invalid source section annotation')
                    sections = values
                found.append((title,url,sections,lo,hi))
    elif format == 'html':
        parser = _HTMLSpans(text)
        parser.feed(text)
        candidates = []
        for node in parser.nodes:
            if node['tag'] != 'div' or 'question-result-pane-wrapper' not in node['attrs'].get('class',''):
                continue
            if 'end' not in node:
                raise ValueError('Unclosed question container')
            soup = BeautifulSoup(text[node['start']:node['end']], 'html.parser')
            header = soup.select_one('[class*="question-header-collapsed-text"]')
            match = re.search(r'Question\s+(\d+)', header.get_text(' ',strip=True)) if header else None
            if not match:
                raise ValueError('Question container lacks a number')
            candidates.append((int(match[1]),node))
        numbers = [n for n,_ in candidates]
        for i, (_, outer) in enumerate(candidates):
            if any(outer['start'] < inner['start'] < outer['end'] for _,inner in candidates[i+1:]):
                raise ValueError('Overlapping question containers')
        if len(set(numbers)) != len(numbers) or numbers.count(number) != 1:
            raise ValueError(f'Missing or duplicate question container for Question {number}')
        node = candidates[numbers.index(number)][1]
        start,end = node['start'],node['end']
        found = _html_occurrences(text,start,end)
    elif format == 'json':
        # Preserve the skill's existing pre-extracted JSON entry point. Capture
        # actual serialized object spans without guessing offsets via str.find.
        objects, stack = [], []
        quoted, escaped = False, False
        for i, char in enumerate(text):
            if quoted:
                if escaped: escaped = False
                elif char == '\\': escaped = True
                elif char == '"': quoted = False
                continue
            if char == '"': quoted = True
            elif char == '{': stack.append(i)
            elif char == '}':
                if not stack: raise ValueError('Unbalanced JSON object')
                lo = stack.pop()
                objects.append((json.loads(text[lo:i+1]), lo, i+1))
        json.loads(text)  # Reject trailing garbage or invalid list/envelope syntax.
        candidates = [(o,a,b) for o,a,b in objects if o.get('question_number') == number
                      and {'question','correct_answers','explanation','links'}.issubset(o)]
        if len(candidates) != 1:
            raise ValueError(f'Missing or duplicate JSON source record for Question {number}')
        record,start,end = candidates[0]
        for link in record['links']:
            _http(link['url'])
            spans = [(a,b) for o,a,b in objects if start < a < b < end and o == link]
            if len(spans) != 1:
                raise ValueError('Ambiguous JSON link object')
            sections = link['source_sections']
            if not sections or not set(sections).issubset(SECTIONS):
                raise ValueError('Invalid JSON link source sections')
            a,b = spans[0]
            found.append((link['title'],link['url'],sections,a,b))
    else:
        raise ValueError(f'Unsupported indexed source format: {format}')
    links = {}
    occurrences = []
    for title,url,sections,lo,hi in sorted(found,key=lambda row: row[3]):
        record = links.setdefault(url, {'title':title, 'url':url, 'source_sections':[]})
        for section in sections:
            if section not in record['source_sections']:
                record['source_sections'].append(section)
        occurrences.append({'url':url,'start':lo,'end':hi,'source_sections':sections})
    metadata = {'format':format,'source_path':str(source_path),'source_sha256':hashlib.sha256(text.encode('utf-8')).hexdigest(),
                'index_unit':'unicode_codepoint','question_number':number,'question_start':start,'question_end':end,'occurrences':occurrences}
    return list(links.values()),metadata


def extract_file(path, number):
    path = Path(path).resolve()
    with path.open(encoding='utf-8-sig', newline='') as stream:
        text = stream.read()
    suffix = path.suffix.lower()
    format = 'markdown' if suffix in {'.md','.markdown'} else ('json' if suffix == '.json' else 'html')
    if suffix in {'.mhtml','.mht'}:
        from email import policy
        from email.parser import BytesParser
        parts = [p for p in BytesParser(policy=policy.default).parsebytes(path.read_bytes()).walk()
                 if p.get_content_type().lower() == 'text/html']
        if not parts: raise ValueError('MHTML has no HTML payload')
        text = parts[0].get_content()
    return extract_question_links(text,number,format=format,source_path=str(path))


def provenance_errors(document, source=None):
    """No scores: structural completeness, bounds, and optional source comparison."""
    errors = []
    metadata = document.get('link_extraction',{})
    links = document.get('takeaway',{}).get('links',[])
    if not isinstance(metadata,dict):
        return ['links extraction metadata must be an object']
    try:
        start,end = metadata['question_start'],metadata['question_end']
        if metadata['question_number'] != document['question_number'] or not (0 <= start < end):
            errors.append('links extraction question boundary is invalid')
        occurrences = metadata['occurrences']
        for item in occurrences:
            if not (start <= item['start'] < item['end'] <= end):
                errors.append('links occurrence crosses question boundary')
        if {x['url'] for x in occurrences} != {x['url'] for x in links}:
            errors.append('links extraction occurrence coverage differs from links')
        if source is not None:
            if links != source.get('links') or metadata != source.get('link_extraction'):
                errors.append('links or extraction provenance differ from deterministic source')
            path = source.get('_link_source_path') or metadata.get('source_path')
            if path:
                try:
                    expected_links, expected_metadata = extract_file(path,document['question_number'])
                    if links != expected_links or metadata != expected_metadata:
                        errors.append('links source content or indexed extraction changed')
                except (OSError,ValueError) as exc:
                    errors.append(f'links source cannot be re-extracted: {exc}')
    except (KeyError,TypeError,ValueError):
        errors.append('links extraction metadata is incomplete')
    return errors
