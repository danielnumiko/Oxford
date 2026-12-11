"""Board height before and after, so the canvas can be repositioned."""
import io, os, re, sys, json, subprocess, tempfile

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PROBE = """<script>window.addEventListener('load',function(){
var r=document.documentElement.getBoundingClientRect();
var t=document.title||'';
document.title='H:'+Math.round(document.documentElement.scrollHeight)
 +':'+Math.round(document.body.scrollWidth);});</script>"""

def height(path):
    html = io.open(path, encoding='utf-8').read()
    html = html.replace('</body>', PROBE + '</body>') if '</body>' in html else html + PROBE
    fd, tmp = tempfile.mkstemp(suffix='.html', dir='/tmp')
    os.close(fd); io.open(tmp, 'w', encoding='utf-8').write(html)
    try:
        out = subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-first-run',
                              '--hide-scrollbars', '--virtual-time-budget=4000',
                              '--window-size=1920,1200', '--dump-dom', 'file://' + tmp],
                             capture_output=True, text=True, timeout=90).stdout
        m = re.search(r'<title>H:(\d+):(\d+)</title>', out)
        return (int(m.group(1)), int(m.group(2))) if m else (None, None)
    finally:
        os.unlink(tmp)

OLD, NEW = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(os.listdir(NEW)):
    if not f.endswith('.dc.html'): continue
    ho, wo = height(os.path.join(OLD, f))
    hn, wn = height(os.path.join(NEW, f))
    rows.append((f, ho, hn, wo, wn))
    print('%-38s %6s -> %-6s  %+6s   width %s' % (
        f, ho, hn, (hn - ho) if (ho and hn) else '?', 'OK' if wn == wo else '%s->%s' % (wo, wn)))
json.dump([{'board': r[0], 'old': r[1], 'new': r[2]} for r in rows],
          io.open('heights.json', 'w'), indent=1)
ok = [r for r in rows if r[1] and r[2]]
print('\nboards measured: %d' % len(ok))
print('total height change: %+d px' % sum(r[2]-r[1] for r in ok))
print('largest growth: %s' % max(ok, key=lambda r: r[2]-r[1])[0])
print('largest shrink: %s' % min(ok, key=lambda r: r[2]-r[1])[0])
bad = [r for r in rows if r[3] != r[4]]
print('width changed (would mean overflow): %d' % len(bad))
