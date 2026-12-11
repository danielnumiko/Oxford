# -*- coding: utf-8 -*-
"""Every colour on the boards, against the FULL live palette.

The first audit only knew the 32 semantic tokens. The live site also declares
286 primitives across 26 named ramps, so a colour that looked invented may in
fact be a primitive the semantic layer never references.
"""
import io, os, re, json, sys, collections

B = sys.argv[1]
SEM = json.load(io.open('tokens/ox_tokens.json', encoding='utf-8'))
PRI = json.load(io.open('tokens/ox_primitives.json', encoding='utf-8'))

live = {}
for scope, d in SEM.items():
    if not isinstance(d, dict): continue
    for name, hexv in d.items():
        live.setdefault(hexv.upper(), []).append('%s %s' % (scope, name))
for ramp, steps in PRI['ramps'].items():
    for step, hexv in steps.items():
        live.setdefault(hexv.upper(), []).append('%s-%s' % (ramp, step))
for n, v in PRI['singles'].items():
    live.setdefault(v.upper(), []).append(n)

HEX = re.compile(r'#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b')
def norm(h):
    h = h.upper().lstrip('#')
    if len(h) == 3: h = ''.join(c*2 for c in h)
    return '#' + h

used = collections.Counter()
where = collections.defaultdict(set)
for f in sorted(os.listdir(B)):
    if not f.endswith('.dc.html'): continue
    s = io.open(os.path.join(B, f), encoding='utf-8').read()
    s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)   # markup only
    for h in HEX.findall(s):
        used[norm(h)] += 1
        where[norm(h)].add(f)

def dist(a, b):
    a, b = a.lstrip('#'), b.lstrip('#')
    return sum(abs(int(a[i:i+2],16) - int(b[i:i+2],16)) for i in (0,2,4))

hit, miss = [], []
for h, n in used.most_common():
    if h in live:
        hit.append((h, n, live[h][0]))
    else:
        near = min(live, key=lambda L: dist(h, L))
        miss.append((h, n, near, live[near][0], dist(h, near), sorted(where[h])))

print('distinct colours in board markup: %d' % len(used))
print('  resolve to a live token/primitive: %d  (%d uses)'
      % (len(hit), sum(n for _, n, _ in hit)))
print('  do not resolve:                   %d  (%d uses)'
      % (len(miss), sum(m[1] for m in miss)))

print('\n=== RESOLVED ===')
for h, n, name in hit:
    print('  %-9s x%-5d %s' % (h, n, name))

print('\n=== STILL UNRESOLVED ===')
for h, n, near, nname, d, ws in miss:
    tag = 'MINE/ANNOTATION' if h in ('#1B1B19','#8A5A00','#B07D1A','#4A4A48','#767674') else ''
    print('  %-9s x%-5d nearest %s (%s, dist %d) %s' % (h, n, near, nname, d, tag))
    print('            on: %s' % ', '.join(w.replace('.dc.html','') for w in ws[:6]))
