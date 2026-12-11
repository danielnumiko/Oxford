"""Snap inline spacing to Oxford's two live scales and bind it to tokens.

  * a <section>'s vertical padding becomes --fl-xl (66), the uniform live
    section rhythm; its horizontal padding is snapped like anything else
  * every other length goes to the nearest step across both live scales
  * exact matches bind without moving

Run with --dry to report and write nothing.
"""
import io, os, re, sys, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PRIMS = json.load(io.open(os.path.join(HERE, '..', 'tokens', 'ox_primitives.json'),
                          encoding='utf-8'))
FLUID = {k: v['max'] for k, v in PRIMS['spacing'].items() if isinstance(v, dict)}
STATIC = {'--sp-%d' % n: float(n) for n in
          (2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36, 40,
           44, 48, 56, 64, 72, 80, 96, 128)}
RHYTHM = '--fl-xl'
TOP = 132.0      # the largest step on either scale; above this, leave the literal
RHYTHM_LO, RHYTHM_HI = 50.0, 100.0   # a section's padding is the page rhythm
                                     # only when it is already in this band

# --fl-sm-xl and --fl-xl are both 66; prefer --fl-xl for ordinary lengths and
# keep --fl-sm-xl for the container gutter, which is what it means on live.
LOOKUP = []
for name, v in list(FLUID.items()) + list(STATIC.items()):
    if name == '--fl-sm-xl':
        continue
    LOOKUP.append((v, name))
EXACT = {}
for v, name in LOOKUP:
    EXACT.setdefault(v, name)


def nearest(v):
    """Closest step across both scales. Ties go to the fluid scale above 33px
    (layout territory) and the static scale below it."""
    best = min(LOOKUP, key=lambda s: (abs(s[0] - v),
                                      0 if (s[1].startswith('--fl') == (v >= 33)) else 1))
    return best[0], best[1]


SPACE_PROP = re.compile(r'\b(padding|margin|gap|row-gap|column-gap)([a-z-]*)\s*:\s*([^;]+)')
LEN = re.compile(r'(-?[0-9.]+)px')

stats = collections.Counter()
moved = collections.Counter()


def snap_decl(prop, suffix, value, in_section):
    """Rewrite one declaration's lengths."""
    parts = value.strip().split()
    is_pad = (prop == 'padding')
    out = []
    for i, part in enumerate(parts):
        m = LEN.fullmatch(part.strip())
        if not m:
            out.append(part)
            continue
        v = float(m.group(1))
        if v <= 0:
            out.append(part)
            continue
        # a section's vertical padding is the live rhythm
        vertical = (not suffix and is_pad and
                    ((len(parts) in (1, 2) and i == 0) or
                     (len(parts) == 3 and i in (0, 2)) or
                     (len(parts) == 4 and i in (0, 2)))) or \
                   suffix in ('-top', '-bottom')
        if v > TOP:
            stats['left'] += 1          # taller than anything Oxford declares
            out.append(part)
            continue
        if (in_section and is_pad and vertical
                and RHYTHM_LO <= v <= RHYTHM_HI):
            if v != FLUID[RHYTHM]:
                moved[(v, FLUID[RHYTHM])] += 1
                stats['rhythm'] += 1
            else:
                stats['exact'] += 1
            out.append('var(%s)' % RHYTHM)
            continue
        if v in EXACT:
            stats['exact'] += 1
            out.append('var(%s)' % EXACT[v])
            continue
        nv, name = nearest(v)
        moved[(v, nv)] += 1
        stats['snapped'] += 1
        out.append('var(%s)' % name)
    return '%s%s:%s' % (prop, suffix, ' '.join(out))


TAG = re.compile(r'<(/?)(\w+)([^<>]*)>')


def process(html):
    style_spans = [(m.start(), m.end()) for m in
                   re.finditer(r'<(style|script)\b.*?</\1>', html, re.S)]

    def protected(i):
        return any(a <= i < b for a, b in style_spans)

    depth_section = 0
    out, pos = [], 0
    for m in TAG.finditer(html):
        if protected(m.start()):
            continue
        closing, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if tag == 'section':
            if closing:
                depth_section = max(0, depth_section - 1)
                continue
            # the section's own padding is the rhythm; snap it, then descend
            new_attrs = rewrite_attrs(attrs, True)
            if new_attrs != attrs:
                out.append(html[pos:m.start()])
                out.append('<section%s>' % new_attrs)
                pos = m.end()
            depth_section += 1
            continue
        if closing:
            continue
        new_attrs = rewrite_attrs(attrs, False)
        if new_attrs != attrs:
            out.append(html[pos:m.start()])
            out.append('<%s%s>' % (m.group(2), new_attrs))
            pos = m.end()
    out.append(html[pos:])
    return ''.join(out)


def rewrite_attrs(attrs, in_section):
    m = re.search(r'style="([^"]*)"', attrs)
    if not m:
        return attrs
    style = m.group(1)
    new = SPACE_PROP.sub(
        lambda d: snap_decl(d.group(1), d.group(2), d.group(3), in_section), style)
    if new == style:
        return attrs
    return attrs[:m.start(1)] + new + attrs[m.end(1):]


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    src, dst = 'audit/boards', 'snapped'
    if not dry:
        os.path.isdir(dst) or os.makedirs(dst)
    n = 0
    for f in sorted(os.listdir(src)):
        if not f.endswith('.dc.html'):
            continue
        html = io.open(os.path.join(src, f), encoding='utf-8').read()
        new = process(html)
        n += 1
        if not dry:
            io.open(os.path.join(dst, f), 'w', encoding='utf-8').write(new)
    print('boards: %d' % n)
    print('  bound unchanged (already a live step) : %d' % stats['exact'])
    print('  snapped to nearest step               : %d' % stats['snapped'])
    print('  section rhythm set to 66              : %d' % stats['rhythm'])
    print('  left as a literal (above the scale)   : %d' % stats['left'])
    print('\nlargest moves:')
    for (a, b), c in sorted(moved.items(), key=lambda kv: (-abs(kv[0][0]-kv[0][1]), -kv[1]))[:14]:
        print('   %6gpx -> %-6s  (%+g)  x%d' % (a, '%gpx' % b, b - a, c))
    print('\nmost frequent moves:')
    for (a, b), c in moved.most_common(10):
        print('   %6gpx -> %-6s  (%+g)  x%d' % (a, '%gpx' % b, b - a, c))
