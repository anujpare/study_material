"""Verify the learner's DP scope and the published deck's content contract."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from dp_content import CARDS, SOURCES, BOX_LABELS

# These are the boxed statements in the supplied typed lectures 23–25.
required_boxes = {
    'promise', 'def-neighbors', 'def-dp', 'thm-postprocessing',
    'thm-composition', 'thm-group', 'def-sensitivity', 'def-laplace',
    'def-mechanism', 'thm-laplace', 'laplace-tail',
}
assert 1 <= len(CARDS) <= 30, 'User-set maximum is 30 cards.'
assert set(BOX_LABELS) == required_boxes
assert required_boxes <= {box for card in CARDS for box in card['boxes']}
seen = set()
for card in CARDS:
    ident = card['id']
    assert ident not in seen, ('Duplicate card', ident)
    assert set(card['requires']) <= seen, ('Unintroduced prerequisite', ident, card['requires'])
    seen.add(ident)
    assert card['body'].strip() and card['concepts'] and card['sources'], ident
    for source in card['sources']:
        assert re.match(r'^(L|C|H|E|W7|W8) (?:p|Q)', source), (ident, source)
        assert source.split()[0] in SOURCES
    assert not re.search(r'\b(?:TODO|TBD|lorem ipsum)\b', card['body'], re.I), ident
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', card['body']), ('Broken LaTeX escapes', ident)
    assert not re.search(r'<script\b|\bon\w+\s*=', card['body'], re.I), ident
    for diagram in re.findall(r'<(?:svg|figure)\b[^>]*>', card['body']):
        assert 'aria-label=' in diagram, ('Diagram needs a text alternative', ident)

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.cards, self.assets, self.hashes = [], [], [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'article' and 'lesson-card' in a.get('class', '').split():
            self.cards.append(a['id'])
        if tag == 'script' and a.get('src'):
            self.assets.append(a['src'])
        if tag == 'link' and a.get('rel') == 'stylesheet':
            self.assets.append(a['href'])
        if tag == 'a' and a.get('href', '').startswith('#'):
            self.hashes.append(a['href'][1:])

directory = ROOT / 'docs/differential-privacy'
raw = (directory / 'index.html').read_text()
parsed = Inspect()
parsed.feed(raw)
assert parsed.cards == [card['id'] for card in CARDS]
assert all(n == 1 for n in Counter(parsed.ids).values()), 'Duplicate DOM ID.'
assert set(parsed.hashes) <= set(parsed.ids), 'Broken slide bookmark.'
assert not re.search(r'data-mjx-error|data-mml-node="merror"|\\\(|\\\[', raw), 'Broken/unrendered math.'
assert '<mjx-container' in raw
assert 'class="bottom-bar js-only"' in raw
assert 'class="head"' not in raw and '<header' not in raw, 'Unwanted top header.'
assert 'data-compact-reader' in raw and 'data-lab-module="DPLabs"' in raw
assert not any(url.startswith(('https:', 'http:', '//')) for url in parsed.assets), 'External runtime dependency.'
for url in parsed.assets:
    assert (directory / url.split('?')[0]).is_file(), ('Missing asset', url)

source_map = json.loads((directory / 'source-map.json').read_text())
assert [item['id'] for item in source_map] == parsed.cards
assert all(item['sources'] for item in source_map)
for card, record in zip(CARDS, source_map):
    for key in ('title', 'section', 'sources', 'concepts', 'requires', 'boxes'):
        assert record[key] == card[key], ('Stale generated source map', card['id'], key)
assert sum(item['interactive'] for item in source_map) == 6
sources = (directory / 'sources.html').read_text()
for card in CARDS:
    assert 'id="' + card['id'] + '"' in sources
assert 'href="./differential-privacy/"' in (ROOT / 'docs/index.html').read_text()
print(f'PASS Differential Privacy: {len(CARDS)} cards; all 11 source boxes; prerequisite order, citations, static math, local assets, and stable source links.')
