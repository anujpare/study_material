"""Build the CS279 exam reader from lecture-grounded authoring modules.

Uploaded lecture PDFs/transcripts remain source material, not published assets.
MathJax renders at build time; all text, math and diagram defaults work offline.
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
OUT = ROOT / 'docs/cs279'
OUT.mkdir(exist_ok=True)
MODULES = ['cs279_molecular', 'cs279_imaging', 'cs279_experimental']
LECTURES = {
    2: ('Biomolecular structure', 'lecture2.pdf', 66),
    3: ('Energy functions and populations', 'lecture3_energy functions__2026_v2.pdf', 38),
    4: ('Molecular dynamics', 'lecture4 MD__2026_v2.pdf', 45),
    5: ('Protein structure prediction', 'lecture5_protein structure prediction__2026_v3.pdf', 92),
    6: ('Fourier transforms and convolution', 'lecture6_FT convolution 2026_1.pdf', 39),
    7: ('Image analysis', 'lecture7_image analysis 2026_1.pdf', 38),
    8: ('Microscopy', 'lecture8_microscopy 2026 v2.pdf', 25),
    9: ('Diffusion and cellular simulation', 'lecture9_diffusion 2026 v3.pdf', 40),
    10: ('Protein design', 'lecture10_protein design_2026_v3.pdf', 36),
    12: ('Ligand docking and virtual screening', 'lecture12_ligand docking_2026_v4.pdf', 45),
    13: ('X-ray crystallography', 'lecture13_lecture crystallography_2026_3.pdf', 29),
    14: ('Cryo-electron microscopy', 'lecture14_EM 2026 1.pdf', 27),
}
EXPECTED = {2:9,3:10,4:8,5:13,6:8,7:8,8:8,9:9,10:8,12:9,13:7,14:10}
QUESTIONS = []
SOURCE_ISSUES = []
for name in MODULES:
    module = importlib.import_module(name)
    QUESTIONS.extend(module.QUESTIONS)
    SOURCE_ISSUES.extend(getattr(module, 'SOURCE_ISSUES', []))
QUESTIONS.sort(key=lambda q: (q['lecture'], q['id']))
assert len(QUESTIONS) <= 120
assert Counter(q['lecture'] for q in QUESTIONS) == Counter(EXPECTED), 'Unexpected lecture allocation'
assert len({q['id'] for q in QUESTIONS}) == len(QUESTIONS), 'Duplicate question ID'
for q in QUESTIONS:
    assert all(q.get(k) for k in ('id', 'title', 'question', 'answer', 'sources', 'concepts')), q['id']
    assert q['lecture'] in LECTURES, q['id']
    assert re.fullmatch(r'l\d{2}-q\d{2}', q['id']), q['id']
    assert not re.search(r'<script\b|\bon\w+\s*=', q['question']+q['answer'], re.I), q['id']
    for source in q['sources']:
        assert source['lecture'] in LECTURES, (q['id'], source)

MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
expressions = sorted({html.unescape(m[1] or m[2]) for q in QUESTIONS for key in ('question', 'answer') for m in MATH.finditer(q[key])})
compiled = subprocess.run(['node', str(ROOT/'scripts/render-cs279-math.cjs')], input=json.dumps(expressions), capture_output=True, text=True, check=True)
rendered = json.loads(compiled.stdout)

def math(text):
    def replace(m):
        tex = html.unescape(m[1] or m[2])
        tag, cls = ('span', 'mi') if m[1] is not None else ('div', 'math')
        svg = rendered[tex].replace('<mjx-container ', '<mjx-container aria-hidden="true" ')
        return f'<{tag} class="{cls}" role="math" aria-label="{html.escape(tex, quote=True)}">{svg}</{tag}>'
    text = re.sub(r'<div class="math">\s*(\\\[.*?\\\])\s*</div>', r'\1', text, flags=re.S)
    return MATH.sub(replace, text)

def e(value):
    return html.escape(str(value), quote=True)

def source_label(source):
    label = f'Lecture {source["lecture"]}'
    pages = str(source.get('pages', ''))
    if pages and re.search(r'\d', pages):
        label += f', PDF pp. {pages}'
    elif pages:
        label += f', {pages.lower()}'
    transcripts = source.get('transcripts', [])
    if transcripts:
        label += ' · transcript' + ('s ' if len(transcripts)>1 else ' ') + ', '.join(str(t).zfill(2) for t in transcripts)
    return label

assets = ['style.css', 'app.js', 'labs-molecular.js', 'labs-imaging.js', 'labs-experimental.js']
version = hashlib.sha256(b''.join((OUT/name).read_bytes() for name in assets)).hexdigest()[:12]
count = len(QUESTIONS)

def article(q, index):
    ident = q['id']
    label = f'Lecture {q["lecture"]} · {LECTURES[q["lecture"]][0]}'
    sources = ' / '.join(source_label(s) for s in q['sources'])
    prev = f'<a href="#{QUESTIONS[index-1]["id"]}">← Previous question</a>' if index else '<a href="../">All study decks</a>'
    nxt = f'<a href="#{QUESTIONS[index+1]["id"]}">Next question →</a>' if index+1<count else '<a href="#l02-q01">Back to the beginning →</a>'
    return f'''<article class="question-card" id="{ident}" data-title="{e(q['title'])}" data-number="{index+1}" data-lecture="{q['lecture']}" data-lecture-label="L{q['lecture']}" aria-labelledby="title-{ident}">
<p class="lecture-label">{e(label)}</p>
<h1 id="title-{ident}" tabindex="-1">{e(q['title'])}</h1>
<div class="question">{math(q['question'])}</div>
<details class="answer"><summary><span class="answer-label">Expand answer</span></summary>
<div class="answer-content">{math(q['answer'])}</div>
<div class="study-check js-only" role="group" aria-label="Your understanding"><button type="button" data-mark="revisit" aria-pressed="false">Revisit this</button><button type="button" data-mark="understood" aria-pressed="false">Understood</button></div>
<p class="study-status" aria-live="polite"></p>
<p class="source-note">{e(sources)}. <a href="./sources.html#{ident}">Source and topic map</a>.</p>
</details><nav class="static-nav" aria-label="Question navigation">{prev}{nxt}</nav>
</article>'''

lecture_options = ''.join(f'<option value="{n}">L{n} · {e(title)} ({EXPECTED[n]})</option>' for n,(title,_,_) in LECTURES.items())
question_options = ''
for lecture,(title,_,_) in LECTURES.items():
    question_options += f'<optgroup label="Lecture {lecture} · {e(title)}">'
    question_options += ''.join(f'<option value="{q["id"]}">{i+1}. {e(q["title"])}</option>' for i,q in enumerate(QUESTIONS) if q['lecture']==lecture)
    question_options += '</optgroup>'

head = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#f3f3f2">
<title>CS279 · Computational Biology Exam Practice</title><meta name="description" content="{count} application questions across 12 CS279 lectures. Reveal foundational teaching answers, explore interactive diagrams, and prepare for the final exam.">
<link rel="stylesheet" href="./style.css?v={version}">
<script defer src="./labs-molecular.js?v={version}"></script><script defer src="./labs-imaging.js?v={version}"></script><script defer src="./labs-experimental.js?v={version}"></script><script defer src="./app.js?v={version}"></script>
</head><body>'''
menu = f'''<div class="menu-backdrop" id="menu-backdrop" hidden aria-hidden="true"></div>
<section class="chapter-menu" id="chapter-menu" role="dialog" aria-modal="true" aria-labelledby="menu-title" hidden>
<div class="menu-heading"><h2 id="menu-title">CS279 · Exam practice</h2><button class="menu-close" id="menu-close" aria-label="Close menu" type="button">✕</button></div>
<label for="study-mode">Study route</label><select id="study-mode"><option value="all">All {count} questions · lecture order</option><option value="review">Questions I marked to revisit</option></select>
<label for="lecture-select">Start a lecture</label><select id="lecture-select">{lecture_options}</select>
<label for="question-select">Jump to a question</label><select id="question-select">{question_options}</select>
<p id="saved-progress">Your progress stays in this browser.</p>
<details id="marked-section" hidden><summary id="review-count">Marked questions</summary><div class="saved-list" id="saved-list"></div></details>
<div class="menu-links"><a href="../">All study decks</a><a href="./sources.html">Course coverage and sources</a></div>
</section>'''
footer = f'''<footer class="bottom-bar js-only" aria-label="Question navigation"><div class="bar-inner">
<button id="menu-toggle" class="icon-button" type="button" aria-label="Choose lecture or question" aria-controls="chapter-menu" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6h14M5 12h14M5 18h14"/></svg></button>
<button id="previous" class="icon-button" type="button" aria-label="Previous question" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6.5-5.5 5.5 5.5 5.5"/></svg></button>
<div class="bar-middle"><div class="bar-title" id="bar-title">CS279 · {e(QUESTIONS[0]['title'])}</div><div class="slider-row"><input id="deck-slider" type="range" min="1" max="{count}" step="1" value="1" aria-label="Jump to question"><output class="position" id="position" for="deck-slider">1 / {count}</output></div></div>
<button id="next" class="icon-button" type="button" aria-label="Next question"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6.5 5.5 5.5-5.5 5.5"/></svg></button>
</div></footer>'''
body = '<main class="reader" id="reader"><noscript><p class="no-js-note">Read the questions in lecture order and open each answer below. All equations and diagrams remain available; JavaScript adds one-question navigation and interactive experiments.</p></noscript>'
body += '\n'.join(article(q, i) for i,q in enumerate(QUESTIONS))
body += '<section id="empty-state" class="empty-state" hidden><h1 tabindex="-1">No questions marked to revisit</h1><p>After reading an answer, choose “Revisit this” to save it for another attempt.</p><button id="return-all" type="button">Return to all questions</button></section></main>'
(OUT/'index.html').write_text(head+menu+body+footer+'</body></html>')

source_map = []
for index,q in enumerate(QUESTIONS):
    # Counts omit SVG labels and equation internals; they guide reading-length review.
    prose = re.sub(r'<svg\b.*?</svg>', '', q['question']+q['answer'], flags=re.S)
    prose = re.sub(r'<[^>]+>', ' ', MATH.sub(' ',prose))
    source_map.append({'number':index+1, **{k:q[k] for k in ('id','lecture','title','sources','concepts')}, 'requires':q.get('requires',[]), 'words':len(re.findall(r"\b[\w’-]+\b",html.unescape(prose))), 'interactive': bool(re.search(r'<(?:input|select|button)\b', q['answer'])), 'figures':len(re.findall(r'<svg\b',q['answer']))})
(OUT/'source-map.json').write_text(json.dumps(source_map,indent=2,ensure_ascii=False)+'\n')

rows = ''
for n,(title,filename,pages) in LECTURES.items():
    indices = [i+1 for i,q in enumerate(QUESTIONS) if q['lecture']==n]
    rows += f'<tr><th scope="row"><a href="./#{QUESTIONS[indices[0]-1]["id"]}">L{n} · {e(title)}</a></th><td>{indices[0]}–{indices[-1]}</td><td>{len(indices)}</td></tr>'
questions_html = ''
for n,(title,_,_) in LECTURES.items():
    questions_html += f'<h2>Lecture {n} · {e(title)}</h2><ol class="coverage-list" start="{next(i+1 for i,q in enumerate(QUESTIONS) if q["lecture"]==n)}">'
    for q in QUESTIONS:
        if q['lecture'] != n: continue
        refs=' / '.join(source_label(s) for s in q['sources'])
        questions_html += f'<li id="{q["id"]}"><a href="./#{q["id"]}">{e(q["title"])}</a><small>{e(refs)}.</small><small>Concepts: {e("; ".join(q["concepts"]))}.</small></li>'
    questions_html += '</ol>'
files_html = ''.join(f'<li><strong>L{n}:</strong> {e(filename)} ({pages} PDF pages).</li>' for n,(_,filename,pages) in LECTURES.items())
issues_html = ''.join(f'<li>{e(issue)}</li>' for issue in SOURCE_ISSUES)
sources_page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CS279 · Course coverage and sources</title><link rel="stylesheet" href="./style.css?v={version}"></head><body><main class="reader sources-page">
<p><a href="./">← Return to exam practice</a></p><h1>CS279 · Course coverage and sources</h1>
<p>This reader contains {count} newly written application questions in lecture order. The questions follow the reasoning style of the supplied <em>CS279 Practice Exam Solutions 2026</em>: compare methods, interpret observations, test an assumption, or apply a concept to a small scenario. They are practice questions, not additional official exam questions.</p>
<p>Each answer teaches the lecture concepts needed to reason through its question. The figures are original teaching diagrams, and numerical examples are simplified models whose assumptions are stated locally. Interactive controls change a quantity that matters to the explanation.</p>
<h2>What is included</h2><p>The 12 examinable lecture topics are covered below. Lectures 1 (introduction) and 11 (project topics), assignment-only content, administrative material, and material explicitly marked optional are excluded. Transcript 11 states that the exam emphasizes high-level concepts and excludes optional material. Mathematical examples make those concepts concrete; they do not imply that long derivations will be required on the exam.</p>
<p>The selection aims to cover the major concepts rather than every slide or minor example. It is not a measured guarantee of a particular percentage of exam coverage. Lecture 14 has substantial transcript-only coverage because the supplied 27-page PDF ends at particle picking. Reconstruction, validation, heterogeneity, and atomic interpretation are drawn from the continuation in transcripts 17 and 18. Transcript 19 provides the lecturer’s final synthesis. Transcript numbers identify class recordings and therefore do not coincide with slide-deck lecture numbers.</p>
<div class="table-wrap"><table><thead><tr><th>Lecture</th><th>Questions</th><th>Count</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Supplied sources</h2><ul>{files_html}<li><strong>Exam format:</strong> CS279_Practice_Exam_Solutions_2026.pdf, all 3 pages.</li><li><strong>Spoken teaching:</strong> supplied recordings transcribed as 02.txt–15.txt, 17.txt–19.txt, used by topic. The per-question map identifies the relevant files.</li></ul>
<h2>Clarifications when learning from the sources</h2><ul><li>A fixed potential-energy function does not change just because temperature changes. Its Boltzmann probabilities do change. Free energies of groups of conformations can also change with temperature.</li><li>Equilibrium populations, transition rates, prediction confidence, and binding affinity answer different questions. Their distinctions are made explicit in the relevant answers.</li>{issues_html}</ul>
<h2>Using the reader</h2><p>Think about the question before expanding its answer. Use the controls beside a diagram to check a prediction, then choose “Understood” or “Revisit this”. The bottom menu can start any lecture or open only marked questions. Progress is stored on the current browser and device. It is a self-assessment, not automatic grading.</p>
<p>All explanations, equations, and static diagrams remain readable without JavaScript. Mathematical notation is rendered with MathJax during the build and needs no external rendering service.</p>
<h2>Question-by-question source map</h2>{questions_html}<p><a href="./">Return to exam practice →</a></p></main></body></html>'''
(OUT/'sources.html').write_text(sources_page)
print(f'CS279: {count} questions, {len(expressions)} MathJax expressions, {sum(x["interactive"] for x in source_map)} interactive answers, {(OUT/"index.html").stat().st_size:,} bytes')
