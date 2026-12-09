"""Build the pure-DP teaching deck with shared compact-reader navigation.

Edit dp_content.py and the DP lab assets; generated HTML is not an authoring copy.
Math uses the same self-contained MathJax SVG renderer as the CS279 reader.
"""
from collections import Counter
import hashlib
import html
import importlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/differential-privacy'
OUT.mkdir(exist_ok=True)
content = importlib.import_module('dp_content')
CARDS = content.CARDS
assert 1 <= len(CARDS) <= 30, 'The DP deck must contain at most 30 cards.'
ids = [card['id'] for card in CARDS]
assert len(set(ids)) == len(ids), 'Duplicate DP card ID.'
sections = list(dict.fromkeys(card['section'] for card in CARDS))
seen = set()
for card in CARDS:
    assert all(card.get(key) for key in ('id', 'title', 'section', 'body', 'sources', 'concepts')), card['id']
    assert re.fullmatch(r'[a-z][a-z0-9-]+', card['id']), card['id']
    assert isinstance(card['sources'], list) and all(isinstance(s, str) for s in card['sources']), card['id']
    assert not re.search(r'<script\b|\bon\w+\s*=', card['body'], re.I), card['id']
    for requirement in card.get('requires', []):
        if requirement in ids:
            assert requirement in seen, (card['id'], 'Prerequisite occurs later:', requirement)
    seen.add(card['id'])

SOURCES = getattr(content, 'SOURCES', {
    'L': 'lecture23-24-25_dp(3).pdf · typed lecture notes, 11 PDF pages',
    'C': 'lecture23-24-25_notes_carol(3).pdf · Carol’s handwritten notes, 4 PDF pages',
    'H': 'lecture23-24-25_notes(3).pdf · handwritten lecture notes, 18 PDF pages',
    'E': '2025 Privacy Enhancing Technologies Endterm (Solution)',
    'W7': 'hw7_sol.pdf · Exercise Sheet 7',
    'W8': 'hw8_sol.pdf · Exercise Sheet 8',
})
BOX_LABELS = {
    'promise': 'The privacy promise to one participant',
    'def-neighbors': 'Definition 1 · Neighboring databases',
    'def-dp': 'Definition 2 · Differential privacy',
    'thm-postprocessing': 'Theorem 1 · Post-processing',
    'thm-composition': 'Theorem 2 · Basic composition',
    'thm-group': 'Theorem 3 · Group privacy',
    'def-sensitivity': 'Definition 3 · ℓ₁ sensitivity',
    'def-laplace': 'Definition 4 · Laplace distribution',
    'def-mechanism': 'Definition 5 · Laplace mechanism',
    'thm-laplace': 'Theorem 4 · Privacy of the Laplace mechanism',
    'laplace-tail': 'Laplace tail bound',
    **getattr(content, 'BOX_LABELS', {}),
}
coverage = {key: [card for card in CARDS if key in card.get('boxes', [])] for key in BOX_LABELS}
missing_boxes = [key for key, cards in coverage.items() if not cards]
assert not missing_boxes, 'Unmapped source boxes: ' + ', '.join(missing_boxes)
SOURCE_ISSUES = getattr(content, 'SOURCE_ISSUES', [
    'The typed post-processing proof drops its factor e^ε in the final equality. The teaching retains it.',
    'The typed randomized-response example obtains failure probability 2/√n. This decreases polynomially, not exponentially, after that threshold is substituted.',
    'Randomized-response concentration applies to every fixed database; it does not require all underlying bits to be zero.',
    'The course uses replacement of one row, so a count histogram has ℓ₁ sensitivity 2 rather than the add/remove value 1.',
])

MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
expressions = sorted({html.unescape(match[1] or match[2]) for card in CARDS for match in MATH.finditer(card['body'])})
compiled = subprocess.run(['node', str(ROOT/'scripts/render-cs279-math.cjs')], input=json.dumps(expressions), capture_output=True, text=True, check=True)
rendered = json.loads(compiled.stdout)

def e(value):
    return html.escape(str(value), quote=True)

def math(text):
    def replace(match):
        tex = html.unescape(match[1] or match[2])
        tag, cls = ('span', 'mi') if match[1] is not None else ('div', 'math')
        svg = rendered[tex].replace('<mjx-container ', '<mjx-container aria-hidden="true" ')
        return f'<{tag} class="{cls}" role="math" aria-label="{e(tex)}">{svg}</{tag}>'
    text = re.sub(r'<div class="math">\s*(\\\[.*?\\\])\s*</div>', r'\1', text, flags=re.S)
    return MATH.sub(replace, text)

assets = [ROOT/'docs/compact-reader.css', ROOT/'docs/compact-reader.js', OUT/'style.css', OUT/'labs.css', OUT/'labs.js']
for asset in assets:
    assert asset.exists(), 'Missing reader asset: ' + str(asset)
version = hashlib.sha256(b''.join(asset.read_bytes() for asset in assets)).hexdigest()[:12]
count = len(CARDS)

def article(card, index):
    ident = card['id']
    previous = f'<a href="#{CARDS[index-1]["id"]}">← Previous slide</a>' if index else '<a href="../">All study decks</a>'
    following = f'<a href="#{CARDS[index+1]["id"]}">Next slide →</a>' if index+1<count else f'<a href="#{CARDS[0]["id"]}">Back to the beginning →</a>'
    sources = ' · '.join(card['sources'])
    return f'''<article class="lesson-card" id="{ident}" data-title="{e(card['title'])}" data-number="{index+1}" data-section="{e(card['section'])}" aria-labelledby="title-{ident}">
<p class="lesson-label">PETS · {e(card['section'])}</p>
<h1 id="title-{ident}" tabindex="-1">{e(card['title'])}</h1>
<div class="lesson-body">{math(card['body'])}</div>
<p class="source-note">{e(sources)}. <a href="./sources.html#{ident}">Source map</a>.</p>
<nav class="static-nav" aria-label="Slide navigation">{previous}{following}</nav>
</article>'''

section_options = '<option value="" disabled selected>Choose a section…</option>'
section_options += ''.join(f'<option value="{e(section)}">{e(section)}</option>' for section in sections)
card_options = ''
for section in sections:
    card_options += f'<optgroup label="{e(section)}">'
    card_options += ''.join(f'<option value="{card["id"]}">{index+1}. {e(card["title"])}</option>' for index,card in enumerate(CARDS) if card['section'] == section)
    card_options += '</optgroup>'

head = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#f3f3f2">
<title>PETS · Differential Privacy</title><meta name="description" content="Learn pure differential privacy through {count} connected lessons, explained definitions and proofs, interactive figures, and exam applications from lectures 23–25.">
<link rel="stylesheet" href="../compact-reader.css?v={version}"><link rel="stylesheet" href="./style.css?v={version}"><link rel="stylesheet" href="./labs.css?v={version}">
<script defer src="./labs.js?v={version}"></script><script defer src="../compact-reader.js?v={version}"></script>
</head><body>'''
menu = f'''<div class="menu-backdrop" id="menu-backdrop" hidden aria-hidden="true"></div>
<section class="chapter-menu" id="chapter-menu" role="dialog" aria-modal="true" aria-labelledby="menu-title" hidden>
<div class="menu-heading"><h2 id="menu-title">PETS · Differential Privacy</h2><button class="menu-close" id="menu-close" type="button" aria-label="Close menu">✕</button></div>
<label for="section-select">Start a section</label><select id="section-select">{section_options}</select>
<label for="card-select">Jump to a slide</label><select id="card-select">{card_options}</select>
<div class="menu-links"><a href="../">All study decks</a><a href="./sources.html">Sources and definition coverage</a></div>
</section>'''
footer = f'''<footer class="bottom-bar js-only" aria-label="Slide navigation"><div class="bar-inner">
<button id="menu-toggle" class="icon-button" type="button" aria-label="Choose section or slide" aria-controls="chapter-menu" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6h14M5 12h14M5 18h14"/></svg></button>
<button id="previous" class="icon-button" type="button" aria-label="Previous slide" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6.5-5.5 5.5 5.5 5.5"/></svg></button>
<div class="bar-middle"><div class="bar-title" id="bar-title">{e(CARDS[0]['title'])}</div><div class="slider-row"><input id="deck-slider" type="range" min="1" max="{count}" step="1" value="1" aria-label="Jump to slide"><output class="position" id="position" for="deck-slider">1 / {count}</output></div></div>
<button id="next" class="icon-button" type="button" aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6.5 5.5 5.5-5.5 5.5"/></svg></button>
</div></footer><p id="reader-announcement" class="sr-only" aria-live="polite" aria-atomic="true"></p>'''
body = '<main class="reader" id="reader" data-compact-reader data-deck-id="differential-privacy" data-deck-label="PETS · Differential Privacy" data-lab-module="DPLabs"><noscript><p class="no-js-note">All slides appear below in learning order. Equations and static figures remain readable. JavaScript adds one-slide navigation and interactive controls.</p></noscript>'
body += '\n'.join(article(card, index) for index,card in enumerate(CARDS)) + '</main>'
(OUT/'index.html').write_text(head+menu+body+footer+'</body></html>')

source_map = []
for index,card in enumerate(CARDS):
    prose = re.sub(r'<svg\b.*?</svg>', '', card['body'], flags=re.S)
    prose = re.sub(r'<[^>]+>', ' ', MATH.sub(' ',prose))
    source_map.append({
        'number': index+1,
        **{key:card[key] for key in ('id','title','section','sources','concepts')},
        'requires':card.get('requires',[]),
        'boxes':card.get('boxes',[]),
        'words':len(re.findall(r"\b[\w’-]+\b",html.unescape(prose))),
        'interactive':bool(re.search(r'<(?:input|select|button)\b',card['body'])),
        'figures':len(re.findall(r'<figure\b',card['body'])) + len(re.findall(r'<svg\b',re.sub(r'<figure\b.*?</figure>','',card['body'],flags=re.S))),
    })
(OUT/'source-map.json').write_text(json.dumps(source_map,indent=2,ensure_ascii=False)+'\n')

def source_description(value):
    if isinstance(value, dict):
        return ' · '.join(str(value[key]) for key in ('title','file','filename','pages','description') if value.get(key))
    return str(value)

sources_html = ''.join(f'<li><strong>{e(code)}</strong> · {e(source_description(description))}</li>' for code,description in SOURCES.items())
sections_html = ''
for section in sections:
    group = [(index,card) for index,card in enumerate(CARDS) if card['section'] == section]
    sections_html += f'<h2>{e(section)}</h2><ol class="coverage-list" start="{group[0][0]+1}">'
    for _,card in group:
        refs = ' · '.join(card['sources'])
        sections_html += f'<li id="{card["id"]}"><a href="./#{card["id"]}">{e(card["title"])}</a><small>{e(refs)}.</small><small>Concepts: {e("; ".join(card["concepts"]))}.</small></li>'
    sections_html += '</ol>'
box_rows = ''
for box,label in BOX_LABELS.items():
    links = ', '.join(f'<a href="./#{card["id"]}">{ids.index(card["id"])+1}</a>' for card in coverage[box])
    box_rows += f'<tr><th scope="row">{e(label)}</th><td>{links}</td></tr>'
issues_html = ''.join(f'<li>{e(issue)}</li>' for issue in SOURCE_ISSUES)
sources_page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PETS · Differential Privacy sources</title><link rel="stylesheet" href="../compact-reader.css?v={version}"><link rel="stylesheet" href="./style.css?v={version}"></head><body><main class="reader sources-page">
<p><a href="./">← Return to Differential Privacy</a></p><h1>Differential Privacy · Sources and coverage</h1>
<p>The {count} slides teach pure differential privacy from lectures 23–25. The typed notes determine the formal scope; the two handwritten sets identify the live lecture’s emphasis. Worked applications use the available 2025 endterm and HW7–HW8. Approximate DP, advanced composition, DP-SGD, and later membership-inference material require their own lecture blocks.</p>
<p>Definitions use the course’s replacement convention: neighboring databases have the same size and differ in at most one row. Core explanations and proofs are visible directly. Optional checks alone may conceal an answer. Original diagrams use the same quantities as the surrounding explanation.</p>
<h2>Supplied sources</h2><ul>{sources_html}</ul>
<p>These are source labels and citations. The uploaded PDFs and handwritten pages are not republished here.</p>
<h2>Definitions and theorem coverage</h2><div class="table-wrap"><table class="box-coverage"><thead><tr><th>Source statement</th><th>Slides</th></tr></thead><tbody>{box_rows}</tbody></table></div>
<h2>Source clarifications</h2><ul>{issues_html}</ul>
<h2>Reading and navigation</h2><p>The page scrolls normally. The compact bottom controls switch slides, and the menu jumps to any section or slide. Each slide has a stable bookmark. This browser remembers the last slide; there is no required self-assessment or account.</p>
<p>Without JavaScript, the complete sequence, formulas, and static diagrams remain available with ordinary previous/next links. MathJax renders notation during the build, so the deck needs no runtime math service.</p>
<h2>Slide-by-slide source map</h2>{sections_html}<p><a href="./">Return to Differential Privacy →</a></p>
</main></body></html>'''
(OUT/'sources.html').write_text(sources_page)
print(f'Differential Privacy: {count} cards, {len(sections)} sections, {len(expressions)} MathJax expressions, {len(coverage)} mapped source statements, {(OUT/"index.html").stat().st_size:,} bytes')
