"""Build a visible teaching deck using the shared compact reader.

Content modules provide CARDS, SOURCES, BOX_LABELS and SOURCE_ISSUES. They may
also provide SOURCE_INTRO and SOURCE_CONTEXT as authored HTML. Mathematics in
HTML text is compiled to self-contained SVG by the existing MathJax renderer.
The legacy deck generators remain independent of this reusable entry point.
"""
from dataclasses import dataclass
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
MATH_WITH_PUNCTUATION = re.compile(
    r'\\\((?P<inline>.*?)\\\)(?P<punctuation>[.,;:!?)\]]*)|\\\[(?P<display>.*?)\\\]', re.S)


@dataclass(frozen=True)
class DeckConfig:
    slug: str
    title: str
    lab_module: str
    description: str
    subject: str = 'PETS'
    style_path: str = './style.css'
    lab_style_path: str = './labs.css'
    lab_script_path: str = './labs.js'

    @property
    def label(self):
        return f'{self.subject} · {self.title}'


def escape(value):
    return html.escape(str(value), quote=True)


class MathContextValidator(HTMLParser):
    """Prevent MathJax HTML from being inserted into attributes or SVG text."""
    void_tags = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
                 'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self, card_id):
        super().__init__(convert_charrefs=True)
        self.card_id = card_id
        self.stack = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            assert not (value and MATH.search(value)), (
                self.card_id, 'Put TeX in HTML text, not an attribute:', key)
        if tag not in self.void_tags:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void_tags:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]

    def handle_data(self, data):
        if MATH.search(data):
            assert not {'select', 'option', 'textarea', 'script', 'style'}.intersection(self.stack), (
                self.card_id, 'Put TeX outside native text-only controls.')
            if 'svg' in self.stack:
                assert 'foreignobject' in self.stack, (
                    self.card_id, 'Use HTML labels for TeX rather than SVG text.')


def build_deck(content, config):
    """Validate authoring records and write index, sources and coverage JSON."""
    assert re.fullmatch(r'[a-z][a-z0-9-]+', config.slug), config.slug
    assert re.fullmatch(r'[A-Za-z][A-Za-z0-9]*', config.lab_module), config.lab_module
    cards = content.CARDS
    assert 1 <= len(cards) <= 30, 'A compact teaching deck must contain at most 30 cards.'
    ids = [card['id'] for card in cards]
    assert len(set(ids)) == len(ids), 'Duplicate card ID.'
    sections = list(dict.fromkeys(card['section'] for card in cards))
    seen = set()
    for card in cards:
        assert all(card.get(key) for key in ('id', 'title', 'section', 'body', 'sources', 'concepts')), card['id']
        assert re.fullmatch(r'[a-z][a-z0-9-]+', card['id']), card['id']
        for key in ('title', 'section'):
            assert not MATH.search(card[key]), (card['id'], 'Use verbal navigation labels:', key)
        assert isinstance(card['sources'], list) and all(isinstance(s, str) for s in card['sources']), card['id']
        assert not re.search(r'<script\b|\bon\w+\s*=', card['body'], re.I), card['id']
        parser = MathContextValidator(card['id'])
        parser.feed(card['body'])
        for requirement in card.get('requires', []):
            assert requirement in seen, (card['id'], 'Missing or later prerequisite:', requirement)
        seen.add(card['id'])

    aliases = getattr(content, 'ALIASES', {})
    for old, target in aliases.items():
        assert re.fullmatch(r'[a-z][a-z0-9-]+', old), old
        assert target in ids, ('Unknown bookmark target', old, target)
        assert old not in ids or old == target, ('Alias would shadow a card', old)
    aliases = {old: target for old, target in aliases.items() if old != target}
    aliases_by_target = {target: [old for old, new in aliases.items() if new == target] for target in ids}

    sources = content.SOURCES
    box_labels = content.BOX_LABELS
    issues = content.SOURCE_ISSUES
    coverage = {key: [card for card in cards if key in card.get('boxes', [])] for key in box_labels}
    assert all(coverage.values()), 'Unmapped source statements: ' + ', '.join(key for key, mapped in coverage.items() if not mapped)
    unknown_boxes = {box for card in cards for box in card.get('boxes', [])} - box_labels.keys()
    assert not unknown_boxes, 'Unknown source statement IDs: ' + ', '.join(sorted(unknown_boxes))

    count = len(cards)
    source_intro = getattr(content, 'SOURCE_INTRO', f'<p>The {count} slides teach {escape(config.title.lower())}. The source map below identifies the lecture and practice material used for each explanation.</p>')
    source_context = getattr(content, 'SOURCE_CONTEXT', '<p>Core explanations and proofs are visible directly. Optional checks alone may conceal an answer. Original diagrams use the same quantities as the surrounding explanation.</p>')
    metadata_text = [source_intro, source_context, *map(str, box_labels.values()), *issues]
    metadata_text += [' '.join(card['concepts'] + card['sources']) for card in cards]
    expressions = sorted({html.unescape(match[1] or match[2]) for text in [*(card['body'] for card in cards), *metadata_text] for match in MATH.finditer(text)})
    compiled = subprocess.run(['node', str(ROOT/'scripts/render-cs279-math.cjs')], input=json.dumps(expressions), capture_output=True, text=True)
    if compiled.returncode:
        raise ValueError('MathJax could not compile the authored notation:\n' + compiled.stderr.strip())
    rendered = json.loads(compiled.stdout)

    def math(text):
        def replace(match):
            inline = match.group('inline') is not None
            tex = html.unescape(match.group('inline') if inline else match.group('display'))
            tag, cls = ('span', 'mi') if inline else ('div', 'math')
            svg = rendered[tex].replace('<mjx-container ', '<mjx-container aria-hidden="true" ')
            result = f'<{tag} class="{cls}" role="math" aria-label="{escape(tex)}">{svg}</{tag}>'
            # Inline SVGs permit a break before punctuation even with a word
            # joiner. Keep the formula and punctuation in one wrapping unit.
            if inline and match.group('punctuation'):
                return '<span class="math-word" style="white-space:nowrap">' + result + escape(match.group('punctuation')) + '</span>'
            return result
        text = re.sub(r'<div class="math">\s*(\\\[.*?\\\])\s*</div>', r'\1', text, flags=re.S)
        return MATH_WITH_PUNCTUATION.sub(replace, text)

    out = ROOT/'docs'/config.slug
    out.mkdir(exist_ok=True)
    assets = [ROOT/'docs/compact-reader.css', ROOT/'docs/compact-reader.js',
              out/config.style_path, out/config.lab_style_path, out/config.lab_script_path]
    for asset in assets:
        assert asset.exists(), 'Missing reader asset: ' + str(asset)
    version = hashlib.sha256(b''.join(asset.read_bytes() for asset in assets)).hexdigest()[:12]

    def article(card, index):
        ident = card['id']
        anchors = ''.join(f'<span id="{old}" class="bookmark-alias" data-card-alias="{ident}" aria-hidden="true"></span>' for old in aliases_by_target[ident])
        previous = f'<a href="#{cards[index-1]["id"]}">← Previous slide</a>' if index else '<a href="../">All study decks</a>'
        following = f'<a href="#{cards[index+1]["id"]}">Next slide →</a>' if index+1<count else f'<a href="#{cards[0]["id"]}">Back to the beginning →</a>'
        refs = math(escape(' · '.join(card['sources'])))
        return f'''<article class="lesson-card" id="{ident}" data-title="{escape(card['title'])}" data-number="{index+1}" data-section="{escape(card['section'])}" aria-labelledby="title-{ident}">
{anchors}
<p class="lesson-label">{escape(config.subject)} · {escape(card['section'])}</p>
<h1 id="title-{ident}" tabindex="-1">{escape(card['title'])}</h1>
<div class="lesson-body">{math(card['body'])}</div>
<p class="source-note">{refs}. <a href="./sources.html#{ident}">Source map</a>.</p>
<nav class="static-nav" aria-label="Slide navigation">{previous}{following}</nav>
</article>'''

    section_options = '<option value="" disabled selected>Choose a section…</option>'
    section_options += ''.join(f'<option value="{escape(section)}">{escape(section)}</option>' for section in sections)
    card_options = ''
    for section in sections:
        card_options += f'<optgroup label="{escape(section)}">'
        card_options += ''.join(f'<option value="{card["id"]}">{index+1}. {escape(card["title"])}</option>' for index, card in enumerate(cards) if card['section'] == section)
        card_options += '</optgroup>'

    head = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#f3f3f2">
<title>{escape(config.label)}</title><meta name="description" content="{escape(config.description)}">
<link rel="stylesheet" href="../compact-reader.css?v={version}"><link rel="stylesheet" href="{escape(config.style_path)}?v={version}"><link rel="stylesheet" href="{escape(config.lab_style_path)}?v={version}">
<script defer src="{escape(config.lab_script_path)}?v={version}"></script><script defer src="../compact-reader.js?v={version}"></script>
</head><body>'''
    menu = f'''<div class="menu-backdrop" id="menu-backdrop" hidden aria-hidden="true"></div>
<section class="chapter-menu" id="chapter-menu" role="dialog" aria-modal="true" aria-labelledby="menu-title" hidden>
<div class="menu-heading"><h2 id="menu-title">{escape(config.label)}</h2><button class="menu-close" id="menu-close" type="button" aria-label="Close menu">✕</button></div>
<label for="section-select">Start a section</label><select id="section-select">{section_options}</select>
<label for="card-select">Jump to a slide</label><select id="card-select">{card_options}</select>
<div class="menu-links"><a href="../">All study decks</a><a href="./sources.html">Sources and definition coverage</a></div>
</section>'''
    footer = f'''<footer class="bottom-bar js-only" aria-label="Slide navigation"><div class="bar-inner">
<button id="menu-toggle" class="icon-button" type="button" aria-label="Choose section or slide" aria-controls="chapter-menu" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6h14M5 12h14M5 18h14"/></svg></button>
<button id="previous" class="icon-button" type="button" aria-label="Previous slide" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6.5-5.5 5.5 5.5 5.5"/></svg></button>
<div class="bar-middle"><div class="bar-title" id="bar-title">{escape(cards[0]['title'])}</div><div class="slider-row"><input id="deck-slider" type="range" min="1" max="{count}" step="1" value="1" aria-label="Jump to slide"><output class="position" id="position" for="deck-slider">1 / {count}</output></div></div>
<button id="next" class="icon-button" type="button" aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6.5 5.5 5.5-5.5 5.5"/></svg></button>
</div></footer><p id="reader-announcement" class="sr-only" aria-live="polite" aria-atomic="true"></p>'''
    body = f'<main class="reader" id="reader" data-compact-reader data-deck-id="{config.slug}" data-deck-label="{escape(config.label)}" data-lab-module="{config.lab_module}"><noscript><p class="no-js-note">All slides appear below in learning order. Equations and static figures remain readable. JavaScript adds one-slide navigation and interactive controls.</p></noscript>'
    body += '\n'.join(article(card, index) for index, card in enumerate(cards)) + '</main>'
    (out/'index.html').write_text(head+menu+body+footer+'</body></html>', encoding='utf-8')

    source_map = []
    for index, card in enumerate(cards):
        prose = re.sub(r'<svg\b.*?</svg>', '', card['body'], flags=re.S)
        prose = re.sub(r'<[^>]+>', ' ', MATH.sub(' ', prose))
        source_map.append({
            'number': index+1,
            **{key:card[key] for key in ('id', 'title', 'section', 'sources', 'concepts')},
            'requires':card.get('requires', []), 'boxes':card.get('boxes', []),
            'words':len(re.findall(r"\b[\w’-]+\b", html.unescape(prose))),
            'interactive':bool(re.search(r'<(?:input|select|button)\b', card['body'])),
            'figures':len(re.findall(r'<figure\b', card['body'])) + len(re.findall(r'<svg\b', re.sub(r'<figure\b.*?</figure>', '', card['body'], flags=re.S))),
        })
    (out/'source-map.json').write_text(json.dumps(source_map, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    (out/'bookmark-aliases.json').write_text(json.dumps(aliases, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

    def source_description(value):
        if isinstance(value, dict):
            return ' · '.join(str(value[key]) for key in ('title', 'file', 'filename', 'pages', 'description') if value.get(key))
        return str(value)

    sources_html = ''.join(f'<li><strong>{escape(code)}</strong> · {escape(source_description(description))}</li>' for code, description in sources.items())
    sections_html = ''
    for section in sections:
        group = [(index, card) for index, card in enumerate(cards) if card['section'] == section]
        sections_html += f'<h2>{escape(section)}</h2><ol class="coverage-list" start="{group[0][0]+1}">'
        for _, card in group:
            refs = math(escape(' · '.join(card['sources'])))
            concepts = math(escape('; '.join(card['concepts'])))
            anchors = ''.join(f'<span id="{old}" class="bookmark-alias" aria-hidden="true"></span>' for old in aliases_by_target[card['id']])
            sections_html += f'<li id="{card["id"]}">{anchors}<a href="./#{card["id"]}">{escape(card["title"])}</a><small>{refs}.</small><small>Concepts: {concepts}.</small></li>'
        sections_html += '</ol>'
    box_rows = ''
    for box, label in box_labels.items():
        links = ', '.join(f'<a href="./#{card["id"]}">{ids.index(card["id"])+1}</a>' for card in coverage[box])
        box_rows += f'<tr><th scope="row">{math(escape(label))}</th><td>{links}</td></tr>'
    issues_html = ''.join(f'<li>{math(escape(issue))}</li>' for issue in issues)
    clarifications = f'<h2>Source clarifications</h2><ul>{issues_html}</ul>' if issues else ''
    sources_page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(config.label)} sources</title><link rel="stylesheet" href="../compact-reader.css?v={version}"><link rel="stylesheet" href="{escape(config.style_path)}?v={version}"></head><body><main class="reader sources-page">
<p><a href="./">← Return to {escape(config.title)}</a></p><h1>{escape(config.title)} · Sources and coverage</h1>
{math(source_intro)}{math(source_context)}
<h2>Supplied sources</h2><ul>{sources_html}</ul>
<p>These are source labels and citations. The uploaded PDFs and handwritten pages are not republished here.</p>
<h2>Definitions and theorem coverage</h2><div class="table-wrap"><table class="box-coverage"><thead><tr><th>Source statement</th><th>Slides</th></tr></thead><tbody>{box_rows}</tbody></table></div>
{clarifications}<h2>Reading and navigation</h2><p>The page scrolls normally. The compact bottom controls switch slides, and the menu jumps to any section or slide. Each slide has a stable bookmark. This browser remembers the last slide; there is no required self-assessment or account.</p>
<p>Without JavaScript, the complete sequence, formulas, and static diagrams remain available with ordinary previous/next links. MathJax renders notation during the build, so the deck needs no runtime math service.</p>
<h2>Slide-by-slide source map</h2>{sections_html}<p><a href="./">Return to {escape(config.title)} →</a></p>
</main></body></html>'''
    (out/'sources.html').write_text(sources_page, encoding='utf-8')
    print(f'{config.title}: {count} cards, {len(sections)} sections, {len(expressions)} MathJax expressions, {len(coverage)} mapped source statements, {(out/"index.html").stat().st_size:,} bytes')
