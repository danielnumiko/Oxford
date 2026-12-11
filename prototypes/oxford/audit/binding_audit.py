# -*- coding: utf-8 -*-
"""How much of each board is actually bound to a token?

The stylesheet is fully tokenised, but a board can still carry literals in
inline style="" attributes, which bypass it entirely. This counts literals
against var() references in the MARKUP only - the <style> block is excluded,
because that is the sheet, not the board.
"""
import io, os, re, sys, json, collections

B, CAN = sys.argv[1], json.load(io.open(sys.argv[2], encoding='utf-8'))
PAGES = {'current': '01 Current state', 'working': '02 Working copy',
         'options': '03 Hero options', 'patterns': '04 Promo patterns',
         'gar': '05 GAR'}
ORDER = ['current', 'working', 'options', 'patterns', 'gar']

HEX = re.compile(r'#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b')
SIZE = re.compile(r'font-size:\s*([0-9.]+)px')
PADM = re.compile(r'(?:padding|margin|gap)[a-z-]*:\s*([^;"\']+)')
VAR = re.compile(r'var\(--[a-z0-9-]+\)')

stat = collections.defaultdict(lambda: collections.Counter())
hexes = collections.defaultdict(collections.Counter)

for f in sorted(os.listdir(B)):
    if not f.endswith('.dc.html'):
        continue
    pg = CAN['boards'][f]['page']
    s = io.open(os.path.join(B, f), encoding='utf-8').read()
    markup = re.sub(r'<style>.*?</style>', '', s, flags=re.S)   # drop the sheet
    markup = re.sub(r'<script.*?</script>', '', markup, flags=re.S)

    inline = re.findall(r'style="([^"]*)"', markup)
    blob = ';'.join(inline)

    st = stat[pg]
    st['boards'] += 1
    st['inline_attrs'] += len(inline)
    st['colour_var'] += len(VAR.findall(blob))
    for h in HEX.findall(blob):
        st['colour_literal'] += 1
        hexes[pg][h.upper()] += 1
    st['fontsize_literal'] += len(SIZE.findall(blob))
    for m in PADM.findall(blob):
        if 'var(' in m:
            st['space_var'] += 1
        elif re.search(r'\d', m):
            st['space_literal'] += 1

print('%-18s %6s %8s %10s %10s %9s %9s %9s' % (
    'page', 'boards', 'inline', 'colour', 'colour', 'font-size', 'spacing', 'spacing'))
print('%-18s %6s %8s %10s %10s %9s %9s %9s' % (
    '', '', 'styles', 'var()', 'literal', 'literal', 'var()', 'literal'))
tot = collections.Counter()
for k in ORDER:
    st = stat[k]
    tot.update(st)
    print('%-18s %6d %8d %10d %10d %9d %9d %9d' % (
        PAGES[k], st['boards'], st['inline_attrs'], st['colour_var'],
        st['colour_literal'], st['fontsize_literal'], st['space_var'], st['space_literal']))
print('%-18s %6d %8d %10d %10d %9d %9d %9d' % (
    'ALL', tot['boards'], tot['inline_attrs'], tot['colour_var'],
    tot['colour_literal'], tot['fontsize_literal'], tot['space_var'], tot['space_literal']))

print('\n=== colour literals still in markup, by page ===')
for k in ORDER:
    if not hexes[k]:
        print('  %-18s none - fully bound' % PAGES[k]); continue
    items = ', '.join('%s x%d' % (h, n) for h, n in hexes[k].most_common(12))
    print('  %-18s %s' % (PAGES[k], items))
