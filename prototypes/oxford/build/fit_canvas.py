"""Update canvas.json board heights after a layout change, and reflow any
column where a stacked board would now overlap the one below it.

The page-reproduction boards (current, working) carry a fixed crop frame, so
their height is fixed by design and this only touches the flowing boards.
"""
import io, os, re, sys, json, subprocess, tempfile, collections

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FRAME = re.compile(r'<div style="height:(\d+)px;overflow:hidden">')
PROBE = ("<script>window.addEventListener('load',function(){document.title="
         "'H:'+Math.round(document.documentElement.scrollHeight);});</script>")


def height(path):
    html = io.open(path, encoding='utf-8').read()
    m = FRAME.search(html)
    if m:
        return int(m.group(1))          # the crop frame is the board height
    html = html.replace('</body>', PROBE + '</body>') if '</body>' in html else html + PROBE
    fd, tmp = tempfile.mkstemp(suffix='.html', dir='/tmp')
    os.close(fd); io.open(tmp, 'w', encoding='utf-8').write(html)
    try:
        out = subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-first-run',
                              '--hide-scrollbars', '--virtual-time-budget=4000',
                              '--window-size=1920,1200', '--dump-dom', 'file://' + tmp],
                             capture_output=True, text=True, timeout=90).stdout
        mm = re.search(r'<title>H:(\d+)</title>', out)
        return int(mm.group(1)) if mm else None
    finally:
        os.unlink(tmp)


d, cpath = sys.argv[1], sys.argv[2]
apply = '--apply' in sys.argv
can = json.load(io.open(cpath, encoding='utf-8'))
B = can['boards']
changed, reflowed = 0, 0
for f in sorted(B):
    p = os.path.join(d, f)
    if not os.path.exists(p):
        print('%-40s MISSING' % f); continue
    h = height(p)
    if h is None:
        print('%-40s height unreadable' % f); continue
    old = B[f]['h']
    if h != old:
        print('%-40s h %5d -> %5d  (%+d)' % (f, old, h, h - old))
        changed += 1
        if apply: B[f]['h'] = h

# reflow each column: keep the original gap between stacked boards
cols = collections.defaultdict(list)
for f, v in B.items():
    cols[(v['page'], v['x'])].append(f)
for key, names in cols.items():
    names.sort(key=lambda f: B[f]['y'])
    for i in range(1, len(names)):
        prev, cur = B[names[i-1]], B[names[i]]
        gap_before = cur['y'] - (prev['y'] + prev['h'])
        if gap_before < 0:
            newy = prev['y'] + prev['h']
            print('  overlap in %s: %s moves y %d -> %d' % (key[0], names[i], cur['y'], newy))
            reflowed += 1
            if apply: cur['y'] = newy

print('\nheights changed: %d   boards reflowed: %d' % (changed, reflowed))
if apply:
    json.dump(can, io.open(cpath, 'w', encoding='utf-8'), indent=1)
    print('canvas.json written')
