# -*- coding: utf-8 -*-
"""Roll the audit up per canvas page, which is how the work is presented."""
import io, json, os, re, sys, collections

BOARDS, TOKENS, CANVAS = sys.argv[1], json.load(io.open(sys.argv[2],encoding='utf-8')), json.load(io.open(sys.argv[3],encoding='utf-8'))

def norm(h):
    h=h.upper().lstrip('#')
    if len(h)==3: h=''.join(c*2 for c in h)
    return '#'+h
def rgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))

LIVE={norm(v) for k,d in TOKENS.items() if not k.startswith('_') for v in d.values()}
NEUTRAL={'#F2F0F0','#FFFFFF','#000000','#C9C9CE','#61615F'}
ANNOT={'#1B1B19','#8A5A00','#B07D1A'}
LADDER={14.08,17.6,22.0,27.5,34.38,42.97,53.71,67.14}
RADII={0,5,6,8,11}
PAGES={'current':'01 Current state','working':'02 Working copy','options':'03 Hero + sub-nav options',
       'patterns':'04 Promo patterns','gar':'05 GAR course components'}

def near(c):
    a=rgb(c); return min(max(abs(a[i]-rgb(t)[i]) for i in range(3)) for t in LIVE)

rows=collections.defaultdict(lambda: dict(boards=0,snap=set(),stray=set(),size=set(),rad=set()))
for f in sorted(os.listdir(BOARDS)):
    if not f.endswith('.dc.html'): continue
    pg=CANVAS['boards'][f]['page']
    r=rows[pg]; r['boards']+=1
    s=io.open(os.path.join(BOARDS,f),encoding='utf-8').read()
    for h in re.findall(r'#[0-9A-Fa-f]{3}(?:[0-9A-Fa-f]{3})?\b',s):
        c=norm(h)
        if c in LIVE or c in NEUTRAL or c in ANNOT: continue
        (r['snap'] if near(c)<=4 else r['stray']).add(c)
    for v in re.findall(r'font-size:\s*([0-9.]+)px',s):
        if round(float(v),2) not in LADDER: r['size'].add(float(v))
    for v in re.findall(r'border-radius:\s*([0-9.]+)px',s):
        if float(v) not in RADII: r['rad'].add(float(v))

print('%-26s %6s %7s %7s %10s %8s' % ('PAGE','BOARDS','SNAP','STRAY','OFF-LADDER','OFF-RAD'))
for k in ('current','working','options','patterns','gar'):
    r=rows[k]
    print('%-26s %6d %7d %7d %10d %8d' % (PAGES[k],r['boards'],len(r['snap']),len(r['stray']),len(r['size']),len(r['rad'])))
print()
for k in ('current','working','options','patterns','gar'):
    r=rows[k]
    if r['stray'] or r['size'] or r['rad']:
        print('%s:' % PAGES[k])
        if r['stray']: print('   colours outside the palette: %s' % ', '.join(sorted(r['stray'])))
        if r['size']:  print('   font sizes off the ladder  : %s' % ', '.join('%g'%v for v in sorted(r['size'])))
        if r['rad']:   print('   radii off the scale        : %s' % ', '.join('%g'%v for v in sorted(r['rad'])))
