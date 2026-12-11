# -*- coding: utf-8 -*-
"""Render a board before and after migration and diff every element's paint.

Walks the whole DOM in document order and records the properties a stylesheet
swap could plausibly change. Any difference is reported with the element's
path, so a regression is traceable rather than just a count.
"""
import io, os, re, json, subprocess, sys, tempfile

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PROPS = ['color', 'background-color', 'border-top-color', 'border-bottom-color',
         'border-left-color', 'border-right-color', 'font-size', 'font-weight',
         'border-top-left-radius', 'text-decoration-color', 'background-image',
         'box-shadow', 'padding-top', 'padding-left', 'margin-top', 'width']

PROBE = '''
<pre id="__p" style="display:none"></pre><script>
var P=%s, out=[], n=0;
(function walk(e,path){
  var cs=getComputedStyle(e), row=[path];
  for(var i=0;i<P.length;i++) row.push(cs.getPropertyValue(P[i]).trim());
  out.push(row); n++;
  for(var i=0;i<e.children.length;i++) walk(e.children[i], path+'/'+e.children[i].tagName+'['+i+']');
})(document.body,'body');
document.getElementById('__p').textContent=JSON.stringify(out);
</script>''' % json.dumps(PROPS)


def snap(path):
    s = io.open(path, encoding='utf-8').read()
    s = s.replace('</body>', PROBE + '</body>')
    fd, tmp = tempfile.mkstemp(suffix='.html', dir=os.path.dirname(path))
    io.open(tmp, 'w', encoding='utf-8').write(s)
    try:
        dom = subprocess.run(
            [CHROME, '--headless', '--disable-gpu', '--no-first-run',
             '--hide-scrollbars', '--virtual-time-budget=2500',
             '--window-size=1920,1200', '--dump-dom', tmp],
            capture_output=True, text=True, timeout=120).stdout
    finally:
        os.unlink(tmp)
    m = re.search(r'<pre id="__p"[^>]*>(.*?)</pre>', dom, re.S)
    if not m:
        return None
    txt = m.group(1)
    for a, b in (('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'), ('&quot;', '"')):
        txt = txt.replace(a, b)
    return json.loads(txt)


OLD, NEW = sys.argv[1], sys.argv[2]
names = sys.argv[3:] or sorted(f for f in os.listdir(NEW) if f.endswith('.dc.html'))

total_diff = 0
bykind = {}
for f in names:
    a = snap(os.path.join(OLD, f))
    b = snap(os.path.join(NEW, f))
    if a is None or b is None:
        print('%-36s PROBE FAILED' % f); continue
    if len(a) != len(b):
        print('%-36s ELEMENT COUNT %d -> %d' % (f, len(a), len(b))); total_diff += 1; continue
    d = 0
    for ra, rb in zip(a, b):
        for i, p in enumerate(PROPS, start=1):
            if ra[i] != rb[i]:
                d += 1
                bykind.setdefault((p, ra[i], rb[i]), [0, ra[0]])[0] += 1
    total_diff += d
    print('%-36s %5d elements  %s' % (f, len(a), 'IDENTICAL' if d == 0 else '%d property diffs' % d))

print('\n=== every difference, grouped ===')
if not bykind:
    print('  none')
for (p, x, y), (n, where) in sorted(bykind.items(), key=lambda kv: -kv[1][0]):
    print('  %-22s %-24s -> %-24s  x%d   e.g. %s' % (p, x or "''", y or "''", n, where))
