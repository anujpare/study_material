"""Structural gates for the revised courses; not a substitute for prose review."""
from collections import Counter
from html.parser import HTMLParser
import importlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from course_build import COURSES

old_bookmarks = json.loads((ROOT/'tests/fixtures/teaching-bookmarks.json').read_text())


class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.cards, self.assets, self.hashes, self.aliases = [], [], [], [], {}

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
        if 'data-card-alias' in a:
            self.aliases[a['id']] = a['data-card-alias']


selected = sys.argv[1:] or COURSES
for key in selected:
    module, slug, title, lab_module = COURSES[key]
    content = importlib.import_module(module)
    cards = content.CARDS
    assert 1 <= len(cards) <= 40, (title, '40-card absolute maximum')
    expected_boxes = {'dp': 11, 'approx': 13, 'mpc': 9, 'anon': 4, 'learn': 7}[key]
    assert len(content.BOX_LABELS) >= expected_boxes, (title, 'Missing formal source statements')
    assert set(content.BOX_LABELS) == {box for card in cards for box in card.get('boxes', [])}
    seen = set()
    for card in cards:
        ident = card['id']
        assert ident not in seen, ('Duplicate card', ident)
        assert set(card.get('requires', [])) <= seen, ('Unintroduced prerequisite', ident)
        seen.add(ident)
        assert card['body'].strip() and card['concepts'] and card['sources'], ident
        assert not re.search(r'\b(?:TODO|TBD|lorem ipsum)\b', card['body'], re.I), ident
        assert not re.search(r'\bcoins?\b', card['body'], re.I), ('Unexplained randomness jargon', ident)
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', card['body']), ('Broken escapes', ident)
        assert not re.search(r'<script\b|\bon\w+\s*=', card['body'], re.I), ident
        for diagram in re.findall(r'<svg\b[^>]*>', card['body']):
            assert 'aria-label=' in diagram, ('Missing visual description', ident)
    # These are concrete author review records. Their existence does not prove
    # the explanations are sufficient; the independent review checks that.
    audit = getattr(content, 'REASONING_AUDIT', None)
    assert isinstance(audit, dict) and set(audit) == seen, (title, 'One reasoning review per card')
    assert all(audit.values())
    directory = ROOT/'docs'/slug
    raw = (directory/'index.html').read_text()
    parsed = Inspect()
    parsed.feed(raw)
    assert parsed.cards == [card['id'] for card in cards]
    assert all(n == 1 for n in Counter(parsed.ids).values()), ('Duplicate DOM ID', title)
    assert set(parsed.hashes) <= set(parsed.ids), ('Broken in-deck link', title)
    assert not re.search(r'data-mjx-error|data-mml-node="merror"|\\\(|\\\[', raw), ('Broken math', title)
    assert '<mjx-container' in raw and 'class="bottom-bar js-only"' in raw
    assert '<header' not in raw and f'data-lab-module="{lab_module}"' in raw
    assert '../teaching-decks.css?' in raw
    for url in parsed.assets:
        assert not url.startswith(('https:', 'http:', '//')), 'No external runtime dependency'
        assert (directory/url.split('?')[0]).is_file(), ('Missing asset', url)
    previous = list(old_bookmarks.get(slug, []))
    if key == 'approx':
        previous += old_bookmarks['approximate-dp-math']
    assert set(previous) <= set(parsed.ids), (title, 'Lost old bookmarks', set(previous)-set(parsed.ids))
    aliases = json.loads((directory/'bookmark-aliases.json').read_text())
    assert aliases == parsed.aliases
    assert set(aliases.values()) <= set(parsed.cards)
    source_map = json.loads((directory/'source-map.json').read_text())
    assert [item['id'] for item in source_map] == parsed.cards
    for card, record in zip(cards, source_map):
        for prop in ('title', 'section', 'sources', 'concepts'):
            assert record[prop] == card[prop], ('Stale source map', card['id'], prop)
        for prop in ('requires', 'boxes'):
            assert record[prop] == card.get(prop, [])
    sources = (directory/'sources.html').read_text()
    source_parser = Inspect()
    source_parser.feed(sources)
    assert set(parsed.cards) | set(aliases) <= set(source_parser.ids)
    assert not re.search(r'\\\(|\\\[|data-mml-node="merror"', sources)
    assert f'href="./{slug}/"' in (ROOT/'docs/index.html').read_text()
    print(f'PASS {title}: {len(cards)} cards; {len(content.BOX_LABELS)} source statements; ordered prerequisites; {len(aliases)} old bookmark aliases; local math and assets.')

if 'approx' in selected:
    for filename in ['index.html', 'sources.html']:
        redirect = (ROOT/'docs/approximate-dp-math'/filename).read_text()
        assert 'location.replace(' in redirect and 'location.hash' in redirect
        assert '../approximate-dp/' in redirect
