"""Generate the static GitHub Pages quizzes from the lecture modules."""
import hashlib
from html import escape as esc
import importlib
from pathlib import Path
import re
from equations import typeset
from experiments import LABS

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/digital-signatures'
DECKS = [
    ('What makes a signature secure?', 'Follow a signed app update from Alice to Bob, then decide when a forgery counts.'),
    ('Hashing and Lamport signatures', 'Sign a long file with a short digest, then see which secrets a one-time signature reveals.'),
    ('One-time signatures from DLog and RSA', 'Work through small numbers before explaining how a second signature can expose a secret.'),
    ('From one signature to many', 'Certify a fresh key for each message and trace a short path through a Merkle tree.'),
    ('RSA and full-domain hashing', 'Check RSA signatures, simulate a random oracle and explain the cost of guessing the wrong message.'),
    ('RSA-PSS and GHR signatures', 'Recover a hidden salt, then see how GHR gives each message its own RSA exponent.'),
    ('Chameleon hashes and signatures', 'Keep a digest fixed while changing a message. Who can do this, and what can a recipient prove?'),
    ('Strong unforgeability', 'Decide when a second signature counts as a forgery, then follow a construction that protects the entire pair.'),
    ('Pairings and BLS signatures', 'Check a short signature using a pairing and compare the work of checking many signatures together.'),
    ('Schnorr signatures and the Fiat–Shamir transform', 'Follow Alice through three messages with Bob. Then turn their conversation into a signature anyone can check.'),
    ('The Fiat–Shamir proof and ECDSA', 'See which replies a proof can reuse, then add points on a curve and check an ECDSA signature.'),
    ('Lattice signatures and short vectors', 'Work through a tiny matrix, check a signature and see why a signer sometimes starts over.'),
    ('Multi-signatures and threshold signatures', 'Let any two of three participants approve a message. Combine their contributions into one signature.')
]
VERSION = hashlib.sha256(b''.join(p.read_bytes() for p in (OUT/'quiz.css',OUT/'quiz.js',OUT.parent/'compact-reader.css',OUT.parent/'compact-reader.js'))).hexdigest()[:10]

def prose(s):
    assert isinstance(s,str) and s.strip() and s.count('$')%2==0,s
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',esc(s,quote=False))

def flow(item):
    people = item['flow']
    n = len(people)
    assert n in (2,3) and item['steps']
    names = ''.join(f'<div><b>{prose(name)}</b>{prose(setup) if setup else ""}</div>' for name,setup in people)
    rows = []
    for src,dst,label in item['steps']:
        assert 0<=src<n and 0<=dst<n
        direction = 'local' if src==dst else ('right' if src<dst else 'left')
        desc = people[src][0]+(' works locally' if src==dst else ' to '+people[dst][0])
        rows.append(f'''<div class="exchange {direction} p{src} p{src}{dst}" style="--s:{min(src,dst)};--d:{abs(src-dst)}">
<span class="sr-only">{prose(desc)}. </span><span class="payload">{prose(label)}</span><i aria-hidden="true"></i></div>''')
    return f'''<figure class="sequence n{n}" style="--n:{n}" aria-label="Protocol steps">
<div class="players">{names}</div><div class="exchanges">{''.join(rows)}</div>
<div class="js-only steppers"><button type="button" class="earlier" aria-label="Previous step" disabled>←</button><output aria-live="polite">All steps</output><button type="button" class="rehearse" aria-pressed="false">Hide labels</button>
<button type="button" class="later" aria-label="Step through diagram">→</button></div></figure>'''

def block(item):
    if isinstance(item,str):
        txt = prose(item)
        return txt if txt.startswith('$$') else f'<p>{txt}</p>'
    if 'flow' in item:
        return flow(item)
    if 'encoding' in item:
        return '<figure class="encoding" aria-label="Encoded bytes in reading order">'+''.join('<span>'+prose(s)+'</span>' for s in item['encoding'])+'</figure>'
    if 'chain' in item:
        return '<figure class="chain">'+'<i aria-hidden="true">↓</i>'.join('<span>'+prose(s)+'</span>' for s in item['chain'])+'</figure>'
    rows = item['table']
    def row(r,t):
        assert len(r)==len(rows[0])
        return '<tr>'+''.join(f'<{t}>{prose(s)}</{t}>' for s in r)+'</tr>'
    return '<div class="table-wrap"><table><thead>'+row(rows[0],'th')+'</thead><tbody>'+''.join(row(r,'td') for r in rows[1:])+'</tbody></table></div>'

def header(title,desc,folder='../'):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#f5f7fb"><title>{esc(title)} · Digital Signatures</title>
<meta name="description" content="{esc(desc)}">
<link rel="stylesheet" href="{folder}../compact-reader.css?v={VERSION}">
<link rel="stylesheet" href="{folder}quiz.css?v={VERSION}">
<script defer src="{folder}quiz.js?v={VERSION}"></script>'''

def navigation(lec,cards):
    sections = list(dict.fromkeys(c['section'] for c in cards))
    section_options = ''.join(f'<option value="{esc(s)}">{esc(s)}</option>' for s in sections)
    card_options = ''.join(f'<option value="q{i}">{i}. {esc(c["title"])}</option>' for i,c in enumerate(cards,1))
    return f'''<div class="menu-backdrop" id="menu-backdrop" hidden aria-hidden="true"></div>
<section class="chapter-menu" id="chapter-menu" role="dialog" aria-modal="true" aria-labelledby="menu-title" hidden>
<div class="menu-heading"><h2 id="menu-title">Digital Signatures · L{lec}</h2><button class="menu-close" id="menu-close" aria-label="Close menu">✕</button></div>
<label for="section-select">Topic</label><select id="section-select"><option value="" selected disabled>Start a section…</option>{section_options}</select>
<label for="card-select">Question</label><select id="card-select">{card_options}</select>
<p class="progress-label"></p>
<div class="routes"><a href="./#q1">Start from the beginning</a><a href="?practice=oral" class="oral-link">Oral practice</a>
<a href="?practice=review" class="review-link" hidden>Review mistakes</a><a href="./" class="full-link" hidden>Return to the full lecture</a></div>
<div class="menu-links"><a href="../">All lectures</a><a href="../../">Study material</a></div></section>
<footer class="bottom-bar js-only" aria-label="Card navigation"><div class="bar-inner">
<button id="menu-toggle" class="icon-button" aria-label="Open lecture menu" aria-controls="chapter-menu" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
<button id="previous" class="icon-button" aria-label="Previous card" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg></button>
<div class="bar-middle"><div class="bar-title" id="bar-title"></div><div class="slider-row"><input id="deck-slider" type="range" min="1" max="{len(cards)}" step="1" value="1" aria-label="Jump to card"><output class="position" id="position" for="deck-slider"></output></div></div>
<button id="next" class="icon-button" aria-label="Next card"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button>
</div></footer><p id="reader-announcement" class="sr-only" aria-live="polite" aria-atomic="true"></p>'''

def article(n,c,i,count):
    choices = c.get('choices')
    assert all(c.get(key) for key in ('title','q','pages','a','section'))
    assert not c.get('teach') or choices
    assert not (c.get('teach') and c.get('setup'))
    assert not (choices and c.get('oral'))
    topic = esc(c['section'])
    kind = 'learn' if c.get('teach') else 'pick' if choices else 'say'
    label = dict(learn='Learn &amp; check',pick='Choose one',say='Oral exam' if c.get('oral') else 'Say it aloud')[kind]
    # A scenario can precede a short question in any of the three practice modes.
    intro = c.get('teach') or c.get('setup')
    teach = f'<p class="intro">{prose(intro)}</p>' if intro else ''
    assert not c.get('hint') or not choices
    hint = (f'<details class="hint" name="support-{i}"><summary>Hint</summary><p>{prose(c["hint"])}</p></details>'
            if c.get('hint') else '')
    options = feedback = ''
    if choices:
        assert len(choices)==3 and len(set(v for v,_ in choices))==3 and sum(w is None for v,w in choices)==1
        for num,(value,why) in enumerate(choices):
            key = chr(65+num)
            options += f'<button type="button" class="choice" data-key="{key}"><span class="letter">{key}</span><span>{prose(value)}</span></button>'
            if why is None:
                correct = f'<p class="result" data-correct="{key}">Answer {key}</p>'
            else:
                feedback += f'<p class="correction" data-why="{key}" hidden>{prose(why)}</p>'
        options = f'<div class="choices" role="group" aria-labelledby="question-{i}">{options}</div>'
        feedback = correct+feedback
    lab = LABS[n].get(c['title'])
    answer = ''.join(block(s) for s in c['a']) + (lab() if lab else '')
    action = 'Show explanation' if choices else 'Show model answer'
    if n <= 3:
        action = 'Show answer'
    onward = (f'<a href="#q{i+1}" class="advance">Next question →</a>' if i<count else
              f'<a href="../lecture-{n+1}/" class="advance">Lecture {n+1} →</a>' if n<len(DECKS) else '<a href="../" class="advance">All lectures →</a>')
    return f'''<article class="lesson-card {kind}" id="q{i}" data-number="{i}" data-title="{esc(c['title'])}" data-section="{topic}" aria-labelledby="question-{i}">
<div class="kicker"><a href="../" aria-label="All digital signatures lectures">L{n:02d}</a><span>{topic}</span></div>
<div class="lesson-body">
<div class="format">{label}</div>
{teach}<h1 id="question-{i}" tabindex="-1">{prose(c['q'])}</h1>
{options}{hint}
<details class="answer" name="support-{i}"><summary><span class="closed">{action}</span><span class="opened">Hide answer</span></summary>
<div class="answer-content"><div role="status">{feedback}</div>{answer}</div>
<div class="js-only grading" role="group" aria-label="How did you do?">
<button data-grade="again" aria-pressed="false">Review again</button>
<button data-grade="got" aria-pressed="false">Got it</button></div>
<div class="continue">{onward}</div>
<div class="source-note">Lecture {n} · PDF {'p.' if str(c['pages']).isnumeric() else 'pp.'} {esc(str(c["pages"]))}</div>
</details>
</div></article>'''

def build(n,cards):
    title,description = DECKS[n-1]
    assert 1 <= len(cards) <= 40
    assert set(LABS[n]) <= {c['title'] for c in cards}, set(LABS[n])-{c['title'] for c in cards}
    assert len({c['title'] for c in cards})==len(cards)
    body = '\n'.join(article(n,c,i,len(cards)) for i,c in enumerate(cards,1))
    head = header(f'Lecture {n} · {title}',description)
    if n <= 3:
        style = 'first-lectures.css'
        version = hashlib.sha256((OUT/style).read_bytes()).hexdigest()[:10]
        head += f'<link rel="stylesheet" href="../{style}?v={version}">'
    markup = f'''{head}<script defer src="../../compact-reader.js?v={VERSION}"></script></head><body>
{navigation(n,cards)}
<main class="reader" data-compact-reader data-deck-id="ds-lecture-{n}" data-lecture="{n}" data-deck-label="Digital Signatures · L{n}">
<noscript><p class="no-js-note"><a href="../">Lectures</a> · Read in order and expand each answer to check yourself. Turn on JavaScript for scoring, card navigation and diagrams you can change.</p></noscript>
{typeset(body, selectable=n in (1, 2, 3))}</main></body></html>'''
    path = OUT/f'lecture-{n}'/'index.html'
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(markup)
    print(f'L{n} · {len(cards)} cards · {len(markup):,} characters')

def index(counts):
    links = ''
    for n,(title,description) in enumerate(DECKS,1):
        links += f'''<li data-deck="{n}"><a class="deck" href="./lecture-{n}/">
<span class="deck-line"><b>Lecture {n:02d}</b><span>{counts[n-1]} cards</span></span>
<h2>{esc(title)}</h2><p>{esc(description)}</p>
<div class="progress"><div></div></div><div class="start"><span>Start lecture</span> →</div></a></li>'''
    (OUT/'index.html').write_text(header('Oral exam practice','Mobile practice for lectures 1–13, from signing an update to threshold signatures.','./')+f'''</head>
<body><main class="directory"><a class="back" href="../">← Study material</a>
<h1>Digital Signatures</h1>
<p>Choose an answer or try saying it aloud. Open the explanation to see each step. The menu lets you practise spoken questions or revisit mistakes.</p>
<ol>{links}</ol>
<p>These original questions draw on the lecture slides, exercises and oral exam reports. References count PDF pages, including repeated slides. Progress stays in this browser.</p>
</main></body></html>''')

if __name__ == '__main__':
    counts = []
    for n in range(1,len(DECKS)+1):
        cards = importlib.import_module(f'l{n}').cards
        build(n,cards)
        counts.append(len(cards))
    index(counts)
