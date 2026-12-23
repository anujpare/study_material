"""Use the repository's build-time MathJax renderer, sharing glyphs per page."""
import html
import json
from pathlib import Path
import re
import subprocess

RENDER = Path(__file__).resolve().parents[1]/'render-cs279-math.cjs'
FORMULA = re.compile(r'(\${1,2})([^$]+?)\1([,.?!:;)]+)?')

def typeset(body, *, selectable=False):
    expressions = sorted({html.unescape(m[2]) for m in FORMULA.finditer(body)})
    proc = subprocess.run(['node',str(RENDER)],input=json.dumps(expressions),text=True,capture_output=True)
    if proc.returncode:
        raise ValueError(proc.stderr)
    glyphs = {}
    def glyph(m):
        key = glyphs.setdefault(m[0], 'ds-g'+str(len(glyphs)))
        return f'<use href="#{key}"></use>'
    rendered = {}
    for tex,svg in json.loads(proc.stdout).items():
        svg = re.sub(r'<path data-c="[\w-]+" d="[^"]+"></path>',glyph,svg)
        svg = re.sub(r' data-mml-node="[^"]+"','',svg)
        svg = svg.replace('<mjx-container ', '<mjx-container aria-hidden="true" ')
        rendered[tex] = svg
    def insert(m):
        cls,tag = ('mi','span') if m[1]=='$' else ('math','div')
        tex = html.unescape(m[2])
        # MathJax draws glyphs as paths. Supply text when a learner copies a passage.
        copy = f'<span aria-hidden="true" class="sr-only">{html.escape(tex)}</span>' if selectable else ''
        result = f'<{tag} class="{cls}" role="math" aria-label="{html.escape(tex)}">{copy}{rendered[tex]}</{tag}>'
        return f'<span class="unit">{result}{m[3]}</span>' if m[3] else result
    defs = ''.join(path.replace('<path ',f'<path id="{key}" ') for path,key in glyphs.items())
    cache = f'<svg class="glyphs" width="0" height="0" aria-hidden="true"><defs>{defs}</defs></svg>'
    formatted = FORMULA.sub(insert,body)
    assert '$' not in formatted, 'Unclosed math delimiter'
    return cache+formatted
