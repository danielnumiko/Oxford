"""After the spacing snap, spacing is meant to differ. This checks that
nothing else does: colour, type, borders, radius and element width.
"""
import io, os, re, sys, json, subprocess, tempfile, collections

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PROPS = ['color', 'background-color', 'border-top-color', 'border-bottom-color',
         'border-left-color', 'border-right-color', 'font-size', 'font-weight',
         'font-family', 'border-top-left-radius', 'text-decoration-color',
         'background-image', 'box-shadow', 'width']
PROBE = """<script>window.addEventListener('load',function(){
var P=%s, out=[], i=0;
var w=document.createTreeWalker(document.body,NodeFilter.SHOW_ELEMENT);
while(w.nextNode()){var e=w.currentNode,c=getComputedStyle(e),v=[];
 for(var k=0;k<P.length;k++)v.push(c.getPropertyValue(P[k]));
 out.push(i+'|'+e.tagName+'|'+v.join('~'));i++;}
var s=document.createElement('script');s.type='application/json';s.id='__probe';
s.textContent=JSON.stringify(out);document.body.appendChild(s);});</script>"""


def snap(path):
    html = io.open(path, encoding='utf-8').read()
    probe = PROBE % json.dumps(PROPS)
    html = html.replace('</body>', probe + '</body>') if '</body>' in html else html + probe
    fd, tmp = tempfile.mkstemp(suffix='.html', dir='/tmp')
    os.close(fd); io.open(tmp, 'w', encoding='utf-8').write(html)
    try:
        out = subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-first-run',
                              '--hide-scrollbars', '--virtual-time-budget=4000',
                              '--window-size=1920,1200', '--dump-dom', 'file://' + tmp],
                             capture_output=True, text=True, timeout=120).stdout
        m = re.search(r'<script type="application/json" id="__probe">(.*?)</script>', out, re.S)
        return json.loads(m.group(1)) if m else None
    finally:
        os.unlink(tmp)


OLD, NEW = sys.argv[1], sys.argv[2]
diffs = collections.Counter()
examples = {}
clean = 0
names = sorted(f for f in os.listdir(NEW) if f.endswith('.dc.html'))
for f in names:
    a, b = snap(os.path.join(OLD, f)), snap(os.path.join(NEW, f))
    if a is None or b is None:
        print('%-40s PROBE FAILED' % f); continue
    if len(a) != len(b):
        print('%-40s ELEMENT COUNT %d -> %d' % (f, len(a), len(b))); continue
    n = 0
    for ra, rb in zip(a, b):
        if ra == rb: continue
        va, vb = ra.split('|')[2].split('~'), rb.split('|')[2].split('~')
        for p, x, y in zip(PROPS, va, vb):
            if x != y:
                # width moves with padding; only flag it if it changed a lot
                if p == 'width':
                    try:
                        if abs(float(x[:-2]) - float(y[:-2])) < 12: continue
                    except ValueError: pass
                diffs[p] += 1; n += 1
                examples.setdefault((f, p), (ra.split('|')[1], x, y))
    if n == 0: clean += 1
    else: print('%-40s %d non-spacing differences' % (f, n))
print('\nboards with no non-spacing change: %d / %d' % (clean, len(names)))
print('\n=== non-spacing differences by property ===')
if not diffs: print('  none')
for p, c in diffs.most_common():
    print('  %-24s %d' % (p, c))
print('\n=== examples ===')
for (f, p), (tag, x, y) in list(examples.items())[:14]:
    print('  %-28s %-22s <%s> %s -> %s' % (f[:28], p, tag.lower(), x[:28], y[:28]))
