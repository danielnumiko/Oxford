# -*- coding: utf-8 -*-
"""Structural audit of the two GAR boards.

Same four checks as the pattern boards: an attribute written twice on one
tag (the second silently wins), an <a> nested inside an <a>, a radius off
this section's scale, and a font-size off the measured ladder. The radius
scale here is the graduate one (5 pills, 6 controls, 11 cards), not the
undergraduate 8px scale.
"""
import re, importlib.util
from html.parser import HTMLParser

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

G = load('g', 'tools/gar2.py')
B = load('b', 'tools/gar_build.py')

RAD_OK = {0, 5, 6, 11}
SIZE_OK = set(round(v, 2) for v in G.T.values())

class Scan(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.depth_a, s.bad = 0, []
    def handle_starttag(s, tag, attrs):
        seen = {}
        for k, v in attrs:
            if k in seen:
                s.bad.append('duplicate %s= on <%s>' % (k, tag))
            seen[k] = v
        if tag == 'a':
            if s.depth_a:
                s.bad.append('nested <a> inside <a>')
            s.depth_a += 1
        st = seen.get('style') or ''
        for m in re.finditer(r'border-radius:\s*([\d.]+)px', st):
            if float(m.group(1)) not in RAD_OK:
                s.bad.append('radius %spx off the scale' % m.group(1))
        for m in re.finditer(r'font-size:\s*([\d.]+)px', st):
            if round(float(m.group(1)), 2) not in SIZE_OK:
                s.bad.append('font-size %spx off the ladder' % m.group(1))
    def handle_endtag(s, tag):
        if tag == 'a':
            s.depth_a = max(0, s.depth_a - 1)

total = 0
for stem, name, fn in B.BOARDS:
    sc = Scan(); sc.feed(fn())
    found = {}
    for b in sc.bad:
        found[b] = found.get(b, 0) + 1
    if found:
        total += sum(found.values())
        print('%s  %s' % (stem, name))
        for b, n in sorted(found.items()):
            print('    %3dx  %s' % (n, b))
print('\n%d structural problems across %d boards' % (total, len(B.BOARDS)))
