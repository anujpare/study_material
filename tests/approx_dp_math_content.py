"""Check lecture coverage, the user's notation contract, and published assets."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from approx_dp_math_content import CARDS, SOURCES, BOX_LABELS

# These are the boxed statements in the supplied typed lectures 26–28.
required_boxes = {
    'def-approx-dp', 'thm-basic-composition', 'def-privacy-loss',
    'def-l2-sensitivity', 'def-gaussian', 'def-gaussian-mechanism',
    'thm-gaussian', 'gaussian-tail', 'thm-advanced-composition',
    'def-selection', 'def-exponential', 'thm-exponential-privacy',
    'thm-exponential-utility',
}
assert 1 <= len(CARDS) <= 30, 'User-set maximum is 30 cards.'
assert set(BOX_LABELS) == required_boxes
assert required_boxes <= {box for card in CARDS for box in card['boxes']}
assert CARDS[0]['boxes'] == ['def-approx-dp'], 'Introduce formal notation with its meaning from the start.'

class Prose(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
    def handle_data(self, text):
        self.parts.append(text)

seen = set()
for card in CARDS:
    ident = card['id']
    assert ident not in seen, ('Duplicate card', ident)
    assert set(card['requires']) <= seen, ('Unintroduced prerequisite', ident, card['requires'])
    seen.add(ident)
    assert card['body'].strip() and card['concepts'] and card['sources'], ident
    for source in card['sources']:
        assert source.split()[0] in SOURCES, (ident, source)
    body = card['body']
    assert not re.search(r'\b(?:TODO|TBD|lorem ipsum)\b', body, re.I), ident
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', body), ('Broken TeX escapes', ident)
    assert not re.search(r'<script\b|\bon\w+\s*=', body, re.I), ident
    assert r'\ast' in body or '^*' not in body, ('Use mathematical star notation', ident)
    for diagram in re.findall(r'<(?:svg|figure)\b[^>]*>', body):
        assert 'aria-label=' in diagram, ('Diagram needs a text alternative', ident)
    # Scan prose after removing math, rather than confusing TeX commands with text.
    prose = Prose()
    prose.feed(re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', ' ', body, flags=re.S))
    plain = ' '.join(prose.parts)
    assert not re.search(r'[α-ωΑ-Ω]|\b(?:D|M|S|Y|Z|L|q|k|n|t|h|r|b|sigma|epsilon|delta)\b', plain), (
        'Mathematical objects must use TeX in prose and labels', ident)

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

directory = ROOT / 'docs/approximate-dp-math'
raw = (directory / 'index.html').read_text()
parsed = Inspect()
parsed.feed(raw)
assert parsed.cards == [card['id'] for card in CARDS]
assert all(n == 1 for n in Counter(parsed.ids).values()), 'Duplicate DOM ID.'
assert set(parsed.hashes) <= set(parsed.ids), 'Broken card bookmark.'
assert not re.search(r'data-mjx-error|data-mml-node="merror"|\\\(|\\\[', raw), 'Broken/unrendered math.'
assert '<mjx-container' in raw
assert 'class="bottom-bar js-only"' in raw
assert 'class="head"' not in raw and '<header' not in raw, 'Unwanted top header.'
assert 'data-compact-reader' in raw and 'data-lab-module="ApproxDPLabs"' in raw
assert not any(url.startswith(('https:', 'http:', '//')) for url in parsed.assets), 'External runtime dependency.'
for url in parsed.assets:
    assert (directory / url.split('?')[0]).is_file(), ('Missing asset', url)

source_map = json.loads((directory / 'source-map.json').read_text())
assert [item['id'] for item in source_map] == parsed.cards
for card, record in zip(CARDS, source_map):
    for key in ('title', 'section', 'sources', 'concepts', 'requires', 'boxes'):
        assert record[key] == card[key], ('Stale generated source map', card['id'], key)
assert sum(item['interactive'] for item in source_map) == 6
sources = (directory / 'sources.html').read_text()
assert not re.search(r'data-mjx-error|data-mml-node="merror"|\\\(|\\\[', sources), 'Broken source-page math.'
for card in CARDS:
    assert 'id="' + card['id'] + '"' in sources
homepage = (ROOT / 'docs/index.html').read_text()
for route in ('approximate-dp-math', 'approximate-dp', 'differential-privacy', 'cs279'):
    assert f'href="./{route}/"' in homepage
print(f'PASS Approximate DP: {len(CARDS)} cards; all 13 boxed statements; ordered prerequisites; consistent TeX; source mapping; local assets; six interactive figures.')
