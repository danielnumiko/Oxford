"""True content height: the lowest bottom edge of the body's own children.
scrollHeight is clamped to the viewport, so short boards all read the same.
"""
import io, os, re, sys, json, subprocess, tempfile

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FRAME = re.compile(r'<div style="height:(\d+)px;overflow:hidden">')
PROBE = ("<script>window.addEventListener('load',function(){var b=0;"
         "for(var i=0;i<document.body.children.length;i++){var e=document.body.children[i];"
         "if(e.tagName==='SCRIPT'||e.tagName==='STYLE')continue;"
         "var r=e.getBoundingClientRect();if(r.bottom>b)b=r.bottom;}"
         "document.title='H:'+Math.round(b+window.scrollY);});</script>")


def measure(path):
    html = io.open(path, encoding='utf-8').read()
    m = FRAME.search(html)
    if m:
        return int(m.group(1)), 'frame'
    html = html.replace('</body>', PROBE + '</body>') if '</body>' in html else html + PROBE
    fd, tmp = tempfile.mkstemp(suffix='.html', dir='/tmp')
    os.close(fd); io.open(tmp, 'w', encoding='utf-8').write(html)
    try:
        out = subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-first-run',
                              '--hide-scrollbars', '--virtual-time-budget=4000',
                              '--window-size=1920,1200', '--dump-dom', 'file://' + tmp],
                             capture_output=True, text=True, timeout=90).stdout
        mm = re.search(r'<title>H:(\d+)</title>', out)
        return (int(mm.group(1)), 'content') if mm else (None, 'failed')
    finally:
        os.unlink(tmp)


OLD, NEW = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(os.listdir(NEW)):
    if not f.endswith('.dc.html'): continue
    a, ka = measure(os.path.join(OLD, f))
    b, kb = measure(os.path.join(NEW, f))
    if ka == 'frame': continue              # crop frames are fixed by design
    rows.append((f, a, b))
rows.sort(key=lambda r: -abs((r[2] or 0) - (r[1] or 0)))
for f, a, b in rows:
    if a is None or b is None:
        print('%-36s measurement failed' % f); continue
    if a != b: print('%-36s %5d -> %-5d  %+d' % (f, a, b, b - a))
ok = [r for r in rows if r[1] and r[2]]
ch = [r for r in ok if r[1] != r[2]]
print('\nflowing boards: %d   heights changed: %d' % (len(ok), len(ch)))
if ch:
    print('largest change: %+d px' % max(abs(r[2]-r[1]) for r in ch))
json.dump({r[0]: r[2] for r in ok}, io.open('content_heights.json', 'w'), indent=1)
