# -*- coding: utf-8 -*-
"""Audit every board on the canvas against the live site's own token layer.

Reads the boards as data (never executes them) and answers four questions:

  1. How many distinct stylesheets are in play across the 54 boards?
  2. Is every colour one the live site publishes, or a documented neutral?
  3. Is every font-size on the ladder measured off the live site at 1920?
  4. Is every radius on the scale the live site uses?

Anything that is not traceable to the live site is listed by name, with the
boards it appears on. No value is excused silently.
"""
import io, json, os, re, sys, hashlib, collections

BOARDS = sys.argv[1]
TOKENS = json.load(io.open(sys.argv[2], encoding='utf-8'))

def norm(h):
    h = h.upper().lstrip('#')
    if len(h) == 3:
        h = ''.join(ch * 2 for ch in h)
    return '#' + h

# every value the live theme CSS publishes, across all four scopes
LIVE = {}
for scope, d in TOKENS.items():
    if scope.startswith('_'):
        continue
    for name, val in d.items():
        LIVE.setdefault(norm(val), set()).add('%s %s' % (scope, name))

# neutrals the live site does not put through the theme layer. Each one is
# here because it was read off the site or is a browser default, not because
# it was convenient.
NEUTRAL = {
    '#F2F0F0': 'page ground, global in the live CSS (not themed)',
    '#FFFFFF': 'white',
    '#000000': 'focus ring',
    '#C9C9CE': 'accordion hairline, read off the live accordion',
    '#61615F': 'body ink (also --body in both light scopes)',
}
# board furniture: annotations about the work, deliberately not site design
ANNOTATION = {
    '#1B1B19': 'New tag ground (board annotation)',
    '#8A5A00': 'Unresolved tag ink (board annotation)',
    '#B07D1A': 'Unresolved tag border (board annotation)',
}

LADDER = {14.08, 17.6, 22.0, 27.5, 34.38, 42.97, 53.71, 67.14}
RADII = {0, 5, 6, 8, 11}

sheets = collections.defaultdict(list)
colour_use = collections.defaultdict(set)
size_use = collections.defaultdict(set)
radius_use = collections.defaultdict(set)

files = sorted(f for f in os.listdir(BOARDS) if f.endswith('.dc.html'))
for f in files:
    s = io.open(os.path.join(BOARDS, f), encoding='utf-8').read()
    m = re.search(r'<helmet>(.*?)</helmet>', s, re.S)
    sheets[hashlib.sha256((m.group(1) if m else '').encode()).hexdigest()[:12]].append(f)
    for h in re.findall(r'#[0-9A-Fa-f]{3}(?:[0-9A-Fa-f]{3})?\b', s):
        colour_use[norm(h)].add(f)
    for v in re.findall(r'font-size:\s*([0-9.]+)px', s):
        size_use[float(v)].add(f)
    for v in re.findall(r'border-radius:\s*([0-9.]+)px', s):
        radius_use[float(v)].add(f)

print('BOARDS AUDITED: %d\n' % len(files))

print('1. STYLESHEETS')
for h, fs in sorted(sheets.items(), key=lambda kv: -len(kv[1])):
    print('   sheet %s  %2d boards  e.g. %s' % (h, len(fs), fs[0]))
    if len(fs) <= 4:
        print('        %s' % ', '.join(fs))
print()

def classify(c):
    if c in LIVE:
        return 'LIVE TOKEN', sorted(LIVE[c])[0]
    if c in NEUTRAL:
        return 'NEUTRAL', NEUTRAL[c]
    if c in ANNOTATION:
        return 'ANNOTATION', ANNOTATION[c]
    return 'UNVERIFIED', ''

buckets = collections.defaultdict(list)
for c in sorted(colour_use):
    k, why = classify(c)
    buckets[k].append((c, why, sorted(colour_use[c])))

print('2. COLOURS  (%d distinct across all boards)' % len(colour_use))
for k in ('LIVE TOKEN', 'NEUTRAL', 'ANNOTATION', 'UNVERIFIED'):
    print('   %-11s %d' % (k, len(buckets[k])))
print()
if buckets['UNVERIFIED']:
    print('   NOT TRACEABLE TO THE LIVE SITE:')
    for c, _why, fs in buckets['UNVERIFIED']:
        print('     %-9s on %2d board(s): %s' % (c, len(fs), ', '.join(fs[:5]) + (' ...' if len(fs) > 5 else '')))
print()

print('3. FONT SIZES')
off = [v for v in sorted(size_use) if round(v, 2) not in LADDER]
print('   sizes used: %s' % ', '.join('%g' % v for v in sorted(size_use)))
print('   off the measured ladder: %s' % (', '.join('%g' % v for v in off) if off else 'none'))
for v in off:
    print('     %gpx on: %s' % (v, ', '.join(sorted(size_use[v])[:6])))
print()

print('4. RADII')
offr = [v for v in sorted(radius_use) if v not in RADII]
print('   radii used: %s' % ', '.join('%g' % v for v in sorted(radius_use)))
print('   off the scale: %s' % (', '.join('%g' % v for v in offr) if offr else 'none'))
for v in offr:
    print('     %gpx on: %s' % (v, ', '.join(sorted(radius_use[v])[:6])))
