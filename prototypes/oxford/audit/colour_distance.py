# -*- coding: utf-8 -*-
"""For each colour that is not a live token, how far is the nearest one?

A distance of 1-3 per channel almost always means the value was sampled off a
screenshot instead of read from the CSS, and can simply be snapped. A large
distance means the colour genuinely is not in the live palette and needs a
decision rather than a correction.
"""
import io, json, os, re, sys, collections

BOARDS, TOKENS = sys.argv[1], json.load(io.open(sys.argv[2], encoding='utf-8'))

def norm(h):
    h = h.upper().lstrip('#')
    if len(h) == 3: h = ''.join(c*2 for c in h)
    return '#' + h

def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

LIVE = {}
for scope, d in TOKENS.items():
    if scope.startswith('_'): continue
    for name, val in d.items():
        LIVE.setdefault(norm(val), []).append('%s %s' % (scope, name))

NEUTRAL = {'#F2F0F0', '#FFFFFF', '#000000', '#C9C9CE', '#61615F'}
ANNOT = {'#1B1B19', '#8A5A00', '#B07D1A'}

use = collections.defaultdict(set)
for f in sorted(os.listdir(BOARDS)):
    if not f.endswith('.dc.html'): continue
    s = io.open(os.path.join(BOARDS, f), encoding='utf-8').read()
    for h in re.findall(r'#[0-9A-Fa-f]{3}(?:[0-9A-Fa-f]{3})?\b', s):
        use[norm(h)].add(f)

rows = []
for c in use:
    if c in LIVE or c in NEUTRAL or c in ANNOT: continue
    a = rgb(c)
    best, bd = None, 10**9
    for t in LIVE:
        b = rgb(t)
        d = max(abs(a[i]-b[i]) for i in range(3))
        if d < bd: bd, best = d, t
    rows.append((bd, c, best, sorted(LIVE[best])[0], sorted(use[c])))

rows.sort()
print('%-9s %-9s %-5s %-34s %s' % ('COLOUR', 'NEAREST', 'DIST', 'TOKEN', 'BOARDS'))
for d, c, t, name, fs in rows:
    flag = 'SNAP' if d <= 4 else ('near' if d <= 16 else '')
    print('%-9s %-9s %-5d %-34s %2d  %s' % (c, t, d, name, len(fs), flag))
print()
print('within 4 of a live token (sampling error): %d' % sum(1 for d,*_ in rows if d <= 4))
print('genuinely outside the live palette       : %d' % sum(1 for d,*_ in rows if d > 4))
