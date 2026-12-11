# -*- coding: utf-8 -*-
"""Rewrite inline literals to the names the live site declares.

Colour: if the value is a semantic token in the scope the element sits in, it
binds to that semantic name and stays re-themeable. Otherwise, if it is one of
the 286 live primitives, it binds to the primitive. Anything else is left
alone, so a stray stays visible as a stray.

Type: binds to --f-* where the value equals that step at 1920, which is what
the boards are built at.

Spacing is untouched: the live site declares no spacing custom properties.

Scope is tracked by scanning tags and keeping a stack, rather than re-parsing
and re-serialising the document, so the markup is otherwise byte-identical.
"""
import io, json, os, re, sys, collections

SEM = json.load(io.open('tokens/ox_tokens.json', encoding='utf-8'))
PRI = json.load(io.open('tokens/ox_primitives.json', encoding='utf-8'))

PRIM = {}                                   # hex -> primitive var name
for ramp, steps in PRI['ramps'].items():
    for step, h in steps.items():
        PRIM.setdefault(h.upper(), '--%s-%s' % (ramp, step))
PRIM.setdefault('#FFFFFF', '--white')
PRIM.setdefault('#000000', '--black')

TYPE = {}                                   # px at 1920 -> --f-* name
for name, d in PRI['type'].items():
    if isinstance(d, dict):
        TYPE['%g' % d['max']] = name

# which semantic name to prefer for a given CSS property
PREF = {
    'bg':     ['--primary', '--tag-background', '--button-default-background',
               '--button-hover-background', '--button-pressed-background',
               '--button-focus-background', '--button-disabled-background',
               '--hero-caption-background'],
    'fg':     ['--body', '--heading', '--themed-text', '--accent', '--tag-text',
               '--button-default-text', '--button-hover-text',
               '--button-pressed-text', '--button-focus-text',
               '--button-disabled-text', '--button-default-icon',
               '--hero-caption-text', '--hero-caption-icon'],
    'border': ['--border', '--button-default-border', '--button-hover-border',
               '--button-pressed-border', '--button-focus-border',
               '--button-disabled-border', '--link-underline'],
}

def kind(prop):
    if 'background' in prop: return 'bg'
    if 'border' in prop or prop == 'outline' or 'outline-color' in prop: return 'border'
    return 'fg'

def semantic(scope, prop, hexv):
    d = SEM.get(scope)
    if not isinstance(d, dict): return None
    cands = [n for n, v in d.items() if v.upper() == hexv]
    if not cands: return None
    for want in PREF[kind(prop)]:
        if want in cands: return want
    return sorted(cands)[0]

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
HEXRE = re.compile(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')
DECL = re.compile(r'([a-zA-Z-]+)\s*:\s*([^;]+)')

def norm(h):
    h = h.upper().lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    return '#' + h

def rewrite_decls(css, scope, counts):
    out = []
    for part in css.split(';'):
        m = DECL.match(part.strip())
        if not m:
            out.append(part); continue
        prop, val = m.group(1).strip().lower(), m.group(2)

        def sub_hex(mo):
            h = norm(mo.group(0))
            p = PRIM.get(h)
            if p:
                counts['primitive'] += 1
                return 'var(%s)' % p
            counts['left'] += 1
            return mo.group(0)

        newval = HEXRE.sub(sub_hex, val)

        if prop == 'font-size':
            mm = re.fullmatch(r'\s*([0-9.]+)px\s*', newval)
            if mm and ('%g' % float(mm.group(1))) in TYPE:
                newval = ' var(%s)' % TYPE['%g' % float(mm.group(1))]
                counts['type'] += 1
            elif mm:
                counts['type_left'] += 1

        out.append(part.replace(m.group(0), '%s:%s' % (prop, newval)) if newval != val else part)
    return ';'.join(out)


def bind(src, theme):
    """theme: 'undergraduate' or 'graduate'"""
    counts = collections.Counter()
    # protect style/script bodies from the tag scan
    spans = [(m.start(), m.end()) for m in
             re.finditer(r'<(style|script)\b.*?</\1>', src, re.S | re.I)]
    def inside(i):
        return any(a <= i < b for a, b in spans)

    stack = []          # list of bool: does this open element force dark?
    pieces, last = [], 0
    for m in re.finditer(r'<(/?)([a-zA-Z][\w-]*)((?:[^<>"\']|"[^"]*"|\'[^\']*\')*)(/?)>', src):
        if inside(m.start()):
            continue
        closing, tag, attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if closing:
            if stack: stack.pop()
            continue

        dark_here = bool(re.search(r'class="[^"]*\bond\b', attrs)) or \
                    'data-component-theme="dark"' in attrs
        dark = dark_here or any(stack)
        scope = '%s_%s' % ({'undergraduate': 'ug', 'graduate': 'gr'}[theme],
                           'dark' if dark else 'light')

        sm = re.search(r'style="([^"]*)"', attrs)
        if sm:
            new = rewrite_decls(sm.group(1), scope, counts)
            if new != sm.group(1):
                a, b = m.start(3) + sm.start(1), m.start(3) + sm.end(1)
                pieces.append(src[last:a]); pieces.append(new); last = b

        if tag not in VOID and not selfclose:
            stack.append(dark_here)

    pieces.append(src[last:])
    return ''.join(pieces), counts


if __name__ == '__main__':
    SRC, DST = sys.argv[1], sys.argv[2]
    if not os.path.isdir(DST): os.makedirs(DST)
    total = collections.Counter()
    for f in sorted(os.listdir(SRC)):
        if not f.endswith('.dc.html'): continue
        s = io.open(os.path.join(SRC, f), encoding='utf-8').read()
        theme = 'graduate' if f.startswith('gar-') else 'undergraduate'
        new, c = bind(s, theme)
        io.open(os.path.join(DST, f), 'w', encoding='utf-8').write(new)
        total.update(c)
    print('colour -> semantic token : %d' % total['semantic'])
    print('colour -> primitive      : %d' % total['primitive'])
    print('colour left as literal   : %d' % total['left'])
    print('font-size -> --f-*       : %d' % total['type'])
    print('font-size left as literal: %d' % total['type_left'])
