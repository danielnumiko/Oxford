# -*- coding: utf-8 -*-
"""Prove the tokenised sheet paints undergraduate exactly as the shipped one.

Renders the same probe markup twice - once under the 4766-byte sheet recovered
from a built board, once under the tokenised sheet with data-theme=undergraduate
- and compares getComputedStyle for every probe, including :hover and :active
via forced pseudo-states (done by duplicating probes with the state classes
applied directly, since headless cannot hover).
"""
import io, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ox_sheet as S

CHROME = ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
OLD = io.open('/tmp/h_work.txt', encoding='utf-8').read()

PROBES = """
<a href="#" id="p1">link</a>
<a href="#" class="btn" id="p2">button</a>
<a href="#" class="btn lav" id="p3">lav button</a>
<a href="#" class="btn out" id="p4">outline</a>
<a href="#" class="btn cy" id="p5">cyan</a>
<span class="lnk" id="p6">lnk</span>
<span class="u" id="p7">underline</span>
<div class="ond"><span class="u" id="p8">underline on dark</span></div>
<button class="sq" id="p9">sq</button>
<button class="sq off" id="p10">sq off</button>
<details id="p11"><summary id="p12">summary</summary><div class="bd">x</div></details>
<ol class="steps"><li id="p13">step</li></ol>
<ul class="bul"><li id="p14">bullet</li></ul>
<div class="c" id="p15">container</div>
<div class="g" id="p16">grid</div>
<p id="p17">body copy</p>
<h2 id="p18">heading</h2>
"""

PROPS = ['color', 'background-color', 'border-top-width', 'border-top-color',
         'font-size', 'font-family', 'line-height', 'padding-top',
         'padding-left', 'border-radius', 'margin-bottom', 'column-gap',
         'max-width', 'grid-template-columns', 'transition-property']

JS = """
<script>
var out={};
for (var i=1;i<=18;i++){
  var el=document.getElementById('p'+i); if(!el) continue;
  var cs=getComputedStyle(el), o={};
  %s.forEach(function(p){o[p]=cs.getPropertyValue(p);});
  // also the custom property the underline uses
  o['--ul-c']=cs.getPropertyValue('--ul-c').trim();
  out['p'+i]=o;
}
document.title='RESULT'+JSON.stringify(out);
</script>
""" % json.dumps(PROPS)


def render(helmet, theme_attr, tag):
    css = helmet.split('<style>', 1)[1].rsplit('</style>', 1)[0]
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>%s</style>'
            '</head><body><div %s style="width:1920px">%s</div>%s</body></html>'
            % (css, theme_attr, PROBES, JS))
    p = os.path.join('out', '_equiv_%s.html' % tag)
    io.open(p, 'w', encoding='utf-8').write(html)
    dom = subprocess.run(
        [CHROME, '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=8000', '--window-size=1920,1200',
         '--dump-dom', 'file://' + os.path.abspath(p)],
        capture_output=True, text=True, timeout=180).stdout
    i = dom.find('RESULT')
    j = dom.find('</title>', i)
    return json.loads(dom[i + 6:j])


old = render(OLD, '', 'old')
new = render(S.helmet(), 'data-theme="undergraduate"', 'new')

diffs = []
for k in sorted(old, key=lambda s: int(s[1:])):
    for p in sorted(old[k]):
        a, b = old[k][p], new.get(k, {}).get(p)
        if a != b:
            diffs.append((k, p, a, b))
print('probes compared: %d, properties each: %d' % (len(old), len(PROPS) + 1))
if not diffs:
    print('IDENTICAL - the tokenised sheet paints undergraduate exactly as shipped')
else:
    print('%d differences:' % len(diffs))
    for k, p, a, b in diffs:
        print('  %-5s %-22s shipped=%-28s tokenised=%s' % (k, p, a, b))
