"""Bind every remaining literal to a name Oxford declares.

Colour: each mapped by role where the role is known, else to the nearest
primitive. Nothing here is a colour Oxford lacks.
Type:   snapped to the nearest --f-* step.
Radius: snapped to the live set (5, 6, 8, 11); 50% and 9999 left alone.
"""
import io, os, re, sys, json, collections

COLOUR = {
    '#E3E1E6': '--off-white-200',     # hairlines and rules
    '#6B7280': '--ash-grey-600',      # Tailwind grey used as muted text;
                                      # ash-grey-600 IS Oxford's --body
    '#30425A': '--oxford-blue-950',   # hero fallback behind a full-bleed image,
                                      # same as the homepage fix
    '#C9C9CE': '--umber-200',
    '#E3E1E1': '--charcoal-100',
    '#1B1B19': '--umber-950',
    '#B9BAC6': '--white-300',
    '#D8D6D6': '--stone-grey-200',
    '#8A8A90': '--neutral-400',
    '#8A5A00': '--warning-yellow-800',   # the amber pair keeps its warning role
    '#B07D1A': '--warning-yellow-700',
    '#4A4A48': '--stone-grey-900',
    '#767674': '--stone-grey-600',
    '#0A2E58': '--royal-blue-950',
    '#DAD7DD': '--stone-grey-200',
    '#16356F': '--cerulean-900',
    '#D4CDF4': '--lavender-300',
    '#C4A29E': '--off-white-400',
}
RADII = (5, 6, 8, 11)

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(io.open(os.path.join(HERE, '..', 'tokens', 'ox_primitives.json'), encoding='utf-8'))
TYPE = {k: v['max'] for k, v in P['type'].items() if isinstance(v, dict)}
PRIM = {}
for ramp, steps in P['ramps'].items():
    for k, v in steps.items(): PRIM['--%s-%s' % (ramp, k)] = v
for k, v in P['singles'].items(): PRIM[k] = v
for name in COLOUR.values():
    assert name in PRIM, 'not an Oxford primitive: %s' % name

EXACT = {}
for _n, _v in PRIM.items():
    EXACT.setdefault(_v.upper(), _n)
EXACT.setdefault('#FFF', EXACT.get('#FFFFFF', '--white'))
EXACT.setdefault('#000', EXACT.get('#000000', '--black'))


def _rgb(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def nearest_primitive(h):
    ra = _rgb(h)
    def d(v):
        rb = _rgb(v); rm = (ra[0] + rb[0]) / 2.0
        dr, dg, db = ra[0] - rb[0], ra[1] - rb[1], ra[2] - rb[2]
        return ((2 + rm / 256.0) * dr * dr + 4.0 * dg * dg +
                (2 + (255 - rm) / 256.0) * db * db) ** 0.5
    return min(PRIM.items(), key=lambda kv: d(kv[1]))

stats = collections.Counter()
moves = collections.Counter()


def do_colour(attr):
    def rep(m):
        h = m.group(0).upper()
        if h in COLOUR:
            stats['colour'] += 1; moves[(h, COLOUR[h])] += 1
            return 'var(%s)' % COLOUR[h]
        if h in EXACT:                      # already an Oxford colour
            stats['colour_exact'] += 1
            return 'var(%s)' % EXACT[h]
        name, val = nearest_primitive(h)    # a new stray: bind, but say so
        stats['colour_new'] += 1
        moves[(h + ' NEW', name)] += 1
        return 'var(%s)' % name
    return re.sub(r'#[0-9a-fA-F]{3,6}\b', rep, attr)


def do_type(attr):
    def rep(m):
        v = float(m.group(1))
        d, name = min((abs(mx - v), k) for k, mx in TYPE.items())
        stats['type'] += 1
        if abs(TYPE[name] - v) > 0.01: moves[('%gpx' % v, name)] += 1
        return 'font-size:var(%s)' % name
    return re.sub(r'font-size:\s*([0-9.]+)px', rep, attr)


def do_radius(attr):
    def rep(m):
        v = float(m.group(2))
        if v > 20:                 # 999px / 9999px is the pill idiom, not a step
            stats['radius_pill'] += 1
            return m.group(0)
        near = min(RADII, key=lambda r: abs(r - v))
        if abs(near - v) > 0.01:
            stats['radius'] += 1; moves[('r%gpx' % v, 'r%dpx' % near)] += 1
        return '%s:%dpx' % (m.group(1), near)
    return re.sub(r'(border-radius|border-[a-z]+-radius):\s*([0-9.]+)px', rep, attr)


def process(html):
    style_spans = [(m.start(), m.end()) for m in
                   re.finditer(r'<(style|script)\b.*?</\1>', html, re.S)]
    def protected(i): return any(a <= i < b for a, b in style_spans)
    out, pos = [], 0
    for m in re.finditer(r'style="([^"]*)"', html):
        if protected(m.start()): continue
        new = do_radius(do_type(do_colour(m.group(1))))
        if new != m.group(1):
            out.append(html[pos:m.start(1)]); out.append(new); pos = m.end(1)
    out.append(html[pos:])
    return ''.join(out)


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    src = 'snapped'; dst = 'aligned'
    if not dry and not os.path.isdir(dst): os.makedirs(dst)
    for f in sorted(os.listdir(src)):
        if not f.endswith('.dc.html'): continue
        html = io.open(os.path.join(src, f), encoding='utf-8').read()
        new = process(html)
        if not dry:
            io.open(os.path.join(dst, f), 'w', encoding='utf-8').write(new)
    print('colour: mapped by role %d, already an Oxford colour %d, new strays bound to nearest %d'
          % (stats['colour'], stats['colour_exact'], stats['colour_new']))
    if stats['colour_new']:
        print('  ^ a new stray means the source introduced a colour Oxford does'
              ' not declare; check the NEW rows below')
    print('font sizes bound      : %d' % stats['type'])
    print('radii snapped         : %d   (pills left alone: %d)'
          % (stats['radius'], stats['radius_pill']))
    print('\nchanges that move a value:')
    for (a, b), c in moves.most_common(26):
        print('   %-9s -> %-24s x%d' % (a, b, c))
