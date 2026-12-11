# -*- coding: utf-8 -*-
"""Measure the two GAR boards in headless Chrome, then write them.

The canvas needs an explicit height per board. Measuring beats guessing:
render the body at 1920 wide, ask the document how tall it actually is,
and use that. The control block exists to catch the day Chrome's default
margins or the font load change the answer underneath us.
"""
import io, os, re, json, subprocess, importlib.util

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

G = load('g', 'tools/gar2.py')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
OUT = 'oxford-canvas/project/'

SHELL = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<base href="file://{cwd}/oxford-canvas/project/">
{helmet}</head><body>{body}
<pre id="h" style="display:none"></pre>
<script>
function go(){{document.getElementById('h').textContent=
  Math.ceil(document.documentElement.getBoundingClientRect().height);
  document.title='done';}}
if(document.fonts&&document.fonts.ready){{document.fonts.ready.then(function(){{setTimeout(go,150);}});}}
else{{setTimeout(go,700);}}
</script></body></html>"""

BOARD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{helmet}
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1920,"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""

CONTROL = ('<div style="height:416px;background:#fff"></div>')


def measure(body, title='m'):
    html = SHELL.format(title=title, cwd=os.getcwd(), helmet=G.HELMET, body=body)
    src = os.path.abspath('out/_gar_measure.html')
    io.open(src, 'w', encoding='utf-8').write(html)
    dom = subprocess.run(
        [CHROME, '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=10000', '--window-size=1920,800',
         '--dump-dom', 'file://' + src],
        capture_output=True, text=True).stdout
    m = re.search(r'<pre id="h"[^>]*>(\d+)</pre>', dom)
    assert m, 'no height came back for ' + title
    return int(m.group(1))


BOARDS = [
    ('gar-project', 'Research project page · with Phase 2 fields', G.project_page),
    ('gar-finder', 'Find a research project · listing', G.finder_page),
    ('gar-project-closed', 'Research project page · closed', G.project_closed),
    ('gar-collection', 'Project collection page · new slice', G.collection_page),
    ('gar-course', 'Course page · DPhil in Biology, with the projects link', G.course_page),
]

if __name__ == '__main__':
    c = measure(CONTROL, 'control')
    print('control: %d (416 expected)' % c)
    heights = {}
    for stem, title, fn in BOARDS:
        body = fn()
        h = measure(body, stem)
        heights[stem] = h
        io.open(OUT + stem + '.dc.html', 'w', encoding='utf-8').write(
            BOARD.format(title=title, helmet=G.HELMET, body=body, h=h))
        print('  %-14s %5d  ->  %s' % (stem, h, OUT + stem + '.dc.html'))
    json.dump(heights, io.open('measure/gar.json', 'w', encoding='utf-8'), indent=1)
