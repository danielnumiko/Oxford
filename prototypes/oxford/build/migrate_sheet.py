# -*- coding: utf-8 -*-
"""Put every board on the one tokenised stylesheet.

The 52 older boards carry the sheet with colour inlined as hex. That sheet is
the undergraduate token set written out by hand - proved by the fact that the
five rules the tokenised sheet appears to be missing (.btn.lav and friends)
turn out to be exactly what the dark scope already produces. So this swap is
a refactor, not a restyle, and the render diff is expected to come back empty
apart from one known correction.

The theme attribute goes on <x-dc>, which already wraps the whole board, so
no element is added and no margin can collapse differently.
"""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ox_sheet as S

SRC, DST = sys.argv[1], sys.argv[2]
SHEET = S.token_layer() + '\n' + S.BODY
if not os.path.isdir(DST):
    os.makedirs(DST)

done = skipped = 0
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.dc.html'):
        continue
    s = io.open(os.path.join(SRC, f), encoding='utf-8').read()

    if f.startswith('gar-'):          # already tokenised, keeps its own wrapper
        theme = None
    else:
        theme = 'undergraduate'

    new = re.sub(r'(<style>)(.*?)(</style>)',
                 lambda m: m.group(1) + '\n' + SHEET + m.group(3),
                 s, count=1, flags=re.S)

    if theme and '<x-dc data-theme=' not in new:      # idempotent
        assert new.count('<x-dc>') == 1, f
        new = new.replace('<x-dc>', '<x-dc data-theme="%s">' % theme, 1)

    io.open(os.path.join(DST, f), 'w', encoding='utf-8').write(new)
    if new != s:
        done += 1
    else:
        skipped += 1

print('rewritten %d, unchanged %d' % (done, skipped))
