"""Which elements changed width, and are any of them layout containers?"""
import io, os, re, sys, json, subprocess, tempfile, collections

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PROBE = """<script>window.addEventListener('load',function(){
var out=[],i=0,w=document.createTreeWalker(document.body,NodeFilter.SHOW_ELEMENT);
while(w.nextNode()){var e=w.currentNode,r=e.getBoundingClientRect(),c=getComputedStyle(e);
out.push([i,e.tagName,Math.round(r.width),Math.round(r.height),c.display,
 (e.className||'').toString().slice(0,18)].join('|'));i++;}
var s=document.createElement('script');s.type='application/json';s.id='__p';
s.textContent=JSON.stringify(out);document.body.appendChild(s);});</script>"""

def snap(path):
    html = io.open(path, encoding='utf-8').read()
    html = html.replace('</body>', PROBE+'</body>') if '</body>' in html else html+PROBE
    fd, tmp = tempfile.mkstemp(suffix='.html', dir='/tmp'); os.close(fd)
    io.open(tmp,'w',encoding='utf-8').write(html)
    try:
        out = subprocess.run([CHROME,'--headless','--disable-gpu','--no-first-run',
            '--hide-scrollbars','--virtual-time-budget=4000','--window-size=1920,1200',
            '--dump-dom','file://'+tmp], capture_output=True, text=True, timeout=120).stdout
        m = re.search(r'<script type="application/json" id="__p">(.*?)</script>', out, re.S)
        return json.loads(m.group(1)) if m else None
    finally: os.unlink(tmp)

OLD, NEW = sys.argv[1], sys.argv[2]
tags = collections.Counter(); big = []
for f in sorted(os.listdir(NEW)):
    if not f.endswith('.dc.html'): continue
    a, b = snap(os.path.join(OLD,f)), snap(os.path.join(NEW,f))
    if not a or not b or len(a) != len(b): 
        print('%-38s probe mismatch' % f); continue
    for ra, rb in zip(a, b):
        pa, pb = ra.split('|'), rb.split('|')
        dw = int(pb[2]) - int(pa[2]); dh = int(pb[3]) - int(pa[3])
        if abs(dw) > 12:
            tags[(pb[1].lower(), pb[4])] += 1
            if abs(dw) > 60: big.append((f, pb[1].lower(), pb[5], int(pa[2]), int(pb[2]), dh))
print('\n=== elements whose width moved >12px, by tag and display ===')
for (t, d), c in tags.most_common(12):
    print('   <%-6s display:%-14s x%d' % (t, d, c))
print('\n=== the biggest (>60px), with their height change ===')
for f, t, cls, wa, wb, dh in sorted(big, key=lambda r: -abs(r[4]-r[3]))[:14]:
    print('   %-30s <%-5s %-18s %4d -> %-4d  height %+d' % (f[:30], t, cls, wa, wb, dh))
print('\ntotal >12px: %d   of which >60px: %d' % (sum(tags.values()), len(big)))
