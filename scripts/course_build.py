"""Shared build entry point for the compact PETS teaching courses."""
import importlib
import json
from pathlib import Path
import sys
from compact_deck import DeckConfig, build_deck

ROOT = Path(__file__).resolve().parents[1]
COURSES = {
    'mpc': ('mpc_rewrite', 'mpc-workbench', 'Secure MPC', 'MPCRewriteLabs'),
    'dp': ('dp_rewrite', 'differential-privacy', 'Differential Privacy', 'DPRewriteLabs'),
    'approx': ('approx_dp_rewrite', 'approximate-dp', 'Approximate DP', 'ApproxDPRewriteLabs'),
    'anon': ('anonymization', 'data-anonymization', 'Data Anonymization', 'AnonymizationLabs'),
    'learn': ('private_learning', 'private-learning', 'Private Learning', 'PrivateLearningLabs'),
}


def build_redirect():
    """Keep both former routes' deep links while maintaining one course."""
    out = ROOT/'docs/approximate-dp-math'
    out.mkdir(exist_ok=True)
    for filename, target in [('index.html', '../approximate-dp/'),
                             ('sources.html', '../approximate-dp/sources.html')]:
        (out/filename).write_text(
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Approximate DP</title>'
            f'<link rel="canonical" href="{target}">'
            '<link rel="stylesheet" href="../compact-reader.css">'
            '</head><body><main class="reader sources-page">'
            '<h1>Approximate DP</h1>'
            f'<p>The revised course is <a href="{target}">available here</a>.</p>'
            '<p>Your saved slide bookmark will open its corresponding explanation.</p>'
            f'<script>location.replace({json.dumps(target)}+location.search+location.hash);</script>'
            '</main></body></html>', encoding='utf-8')


def build_course(key):
    module, slug, title, lab_module = COURSES[key]
    content = importlib.import_module(module)
    lab_stem = 'labs' if key in {'anon', 'learn'} else 'rewrite-labs'
    applications = 'worked calculations' if key in {'anon', 'learn'} else 'worked exam applications'
    build_deck(content, DeckConfig(
        slug=slug, title=title, lab_module=lab_module,
        description=f'Learn {title} through connected explanations, explicit mathematical reasoning, interactive figures and {applications}.',
        style_path='../teaching-decks.css',
        lab_style_path=f'./{lab_stem}.css',
        lab_script_path=f'./{lab_stem}.js',
    ))
    if key == 'approx':
        build_redirect()


if __name__ == '__main__':
    for key in sys.argv[1:] or COURSES:
        if key not in COURSES:
            raise SystemExit('Choose one of: ' + ', '.join(COURSES))
        build_course(key)
