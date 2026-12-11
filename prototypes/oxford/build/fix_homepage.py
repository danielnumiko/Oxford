"""Correct the homepage boards against the live ox.ac.uk homepage.

Every replacement below was read off the live page at 1920, not sampled from
a screenshot:

  #8A8A90  meta text ("Last updated", "Reading time")  -> #15616D green-800
  #B9BAC6  carousel dot                                -> #1D42A6 royal-blue-800
  #9FB4DF  carousel arrow control                      -> #93C9FD royal-blue-300
  #30425A  hero fallback, never visible (a full-bleed  -> Oxford navy, the
           image covers it), so live has no counterpart   brand fallback
  18px     live has no 18 on the type ladder           -> --f-sm (17.6)
  4px      live uses 5 for this radius                 -> 5px
"""
import io, os, re, sys

BOARDS = ('Main.dc.html', 'Main-2.dc.html',
          'work-Main.dc.html', 'work-Main-2.dc.html')
COLOUR = (('#8A8A90', 'var(--green-800)'),
          ('#B9BAC6', 'var(--royal-blue-800)'),
          ('#9FB4DF', 'var(--royal-blue-300)'),
          ('#30425A', 'var(--oxford-blue-950)'))

src = sys.argv[1] if len(sys.argv) > 1 else 'snapped'
n = tot = 0
for f in BOARDS:
    p = os.path.join(src, f)
    s = io.open(p, encoding='utf-8').read()
    head, sheet, tail = re.split(r'(<style>.*?</style>)', s, maxsplit=1, flags=re.S)
    before = tail
    for old, new in COLOUR:
        tail = re.sub(re.escape(old), new, tail, flags=re.I)
    tail = re.sub(r'font-size:\s*18px', 'font-size:var(--f-sm)', tail)
    tail = re.sub(r'border-radius:\s*4px', 'border-radius:5px', tail)
    if tail != before:
        io.open(p, 'w', encoding='utf-8').write(head + sheet + tail)
        n += 1
    # report
    for old, _ in COLOUR:
        c = len(re.findall(re.escape(old), before, flags=re.I))
        if c: print('  %-22s %s x%d' % (f, old, c)); tot += c
print('homepage boards corrected: %d (%d colour literals replaced)' % (n, tot))
