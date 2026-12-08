"""Check the authored syllabus, generated reader and source attribution contract."""
from collections import Counter
from html.parser import HTMLParser
import html
import importlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
questions=[]
for name in ['cs279_molecular','cs279_imaging','cs279_experimental']:
    questions.extend(importlib.import_module(name).QUESTIONS)
questions.sort(key=lambda q:(q['lecture'],q['id']))
expected={2:9,3:10,4:8,5:13,6:8,7:8,8:8,9:9,10:8,12:9,13:7,14:10}
assert Counter(q['lecture'] for q in questions)==Counter(expected)
assert len(questions)==107 and len(questions)<=120
assert len({q['id'] for q in questions})==len(questions)
seen=set()
for q in questions:
    for requirement in q.get('requires',[]):
        if re.fullmatch(r'l\d{2}-q\d{2}',requirement):
            assert requirement in seen,(q['id'],'prerequisite follows its use',requirement)
    seen.add(q['id'])
    assert q['question'].strip() and q['answer'].strip() and q['concepts'] and q['sources'],q['id']
    assert not re.search(r'\b(?:TODO|TBD|lorem ipsum)\b',q['question']+q['answer'],re.I),q['id']
    assert not re.search(r'\\begin\{align\}|\\\*',q['answer']),q['id']
    for expr in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',q['question']+q['answer'],re.S):
        value=expr[1] or expr[2]
        assert '\\(' not in value and '\\[' not in value,(q['id'],'nested math delimiters',value)
    for expr in re.findall(r'<div class="math">(.*?)</div>',q['answer'],re.S):
        assert '\\[' in expr,(q['id'],'display equation lacks LaTeX delimiters')
    for source in q['sources']:
        assert source['lecture'] in expected,(q['id'],source)
        assert source.get('pages') or source.get('transcripts'),(q['id'],'missing source location')
    for svg in re.findall(r'<svg\b.*?</svg>',q['answer'],re.S):
        assert 'viewBox=' in svg,(q['id'],'nonresponsive diagram')
        assert 'aria-label=' in svg or '<title' in svg,(q['id'],'unlabelled diagram')

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.cards=[];self.answers=0;self.open_answers=0;self.assets=[];self.hashes=[]
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='article' and 'question-card' in a.get('class','').split():self.cards.append(a['id'])
        if tag=='details' and a.get('class')=='answer':
            self.answers+=1;self.open_answers+=int('open' in a)
        if tag=='script' and a.get('src'):self.assets.append(a['src'])
        if tag=='a' and a.get('href','').startswith('#'):self.hashes.append(a['href'][1:])

raw=(ROOT/'docs/cs279/index.html').read_text();p=Inspect();p.feed(raw)
assert p.cards==[q['id'] for q in questions]
assert p.answers==107 and p.open_answers==0
duplicates=[i for i,n in Counter(p.ids).items() if n>1]
assert not duplicates,('duplicate DOM IDs',duplicates[:12])
assert set(p.hashes)<=set(p.ids),'Broken question bookmark'
assert not re.search(r'data-mjx-error|data-mml-node="merror"|\\\(|\\\[',raw),'Unrendered or invalid MathJax'
assert '<mjx-container' in raw
assert not any(url.startswith(('https:','http:','//')) for url in p.assets),'Runtime external dependency'
for url in p.assets:assert (ROOT/'docs/cs279'/url.split('?')[0]).is_file(),url
assert 'class="bottom-bar js-only"' in raw
assert 'class="head"' not in raw and 'id="counter"' not in raw,'Unwanted top header'

source_map=json.loads((ROOT/'docs/cs279/source-map.json').read_text())
assert [x['id'] for x in source_map]==p.cards
assert min(x['words'] for x in source_map)>=100,'Answer too short to teach its subject'
assert max(x['words'] for x in source_map)<=600,'Answer exceeds the authoring budget'
assert all(x['sources'] for x in source_map)
assert any('Transcript' in str(x['sources']) or any(s.get('transcripts') and not re.search(r'\d',str(s.get('pages',''))) for s in x['sources']) for x in source_map if x['lecture']==14),'Missing transcript-only cryo-EM continuation'
home=(ROOT/'docs/index.html').read_text()
assert home.index('id="cs279-title"')<home.index('id="pets-title"')
assert 'href="./cs279/"' in home
for deck in ['commitment','zero-knowledge','snarks','pir','mpc-workbench','hw6','hw1','hw2','hw3','hw4','midterm-2025','zk-workbench','snarg-workbench']:
    assert f'href="./{deck}/"' in home,('Lost existing deck',deck)
print(f'PASS CS279: {len(questions)} questions across 12 lectures; source mapping, prerequisite order, initially concealed answers, standalone MathJax and retained PETS links')
print(f'Reading audit: {min(x["words"] for x in source_map)}–{max(x["words"] for x in source_map)} words per question/answer; {sum(x["interactive"] for x in source_map)} interactive answers; {sum(x["figures"] for x in source_map)} static SVG diagrams')
