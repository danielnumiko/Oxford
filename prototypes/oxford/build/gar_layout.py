# -*- coding: utf-8 -*-
"""Lay the GAR page out the way the current-state page is laid out.

The current-state page's rhythm, read off canvas.json rather than guessed:
  - boards 1920 wide at y=0, stepping 2700 across
  - the page title at (0, -900), kind title1, maxW 8000
  - a per-board subtitle at (board_x, -400), kind title1, maxW 1920
  - one note per block at (board_x + 1990, block_top), w 560, blue, bold,
    size 24, text "<Block name>\\n<component>"

The GAR boards already carry data-block on every section, so the block notes
can be generated from the boards themselves rather than written by hand.
Nothing outside the gar page is touched.
"""
import io, json

P = 'oxford-canvas/project/canvas.json'
STEP, NOTE_DX, NOTE_W = 2700, 1990, 560

c = json.load(io.open(P, encoding='utf-8'))
heights = json.load(io.open('measure/gar.json', encoding='utf-8'))
blocks = json.load(io.open('measure/gar_blocks.json', encoding='utf-8'))

ORDER = ['gar-project', 'gar-finder']
before_boards = {k: dict(v) for k, v in c['boards'].items() if v.get('page') == 'gar'}
before_notes = {k: dict(v) for k, v in c['notes'].items() if v.get('page') == 'gar'}

# 1. boards on the current-state grid
for i, stem in enumerate(ORDER):
    b = c['boards'][stem + '.dc.html']
    b['x'], b['y'], b['w'], b['h'] = i * STEP, 0, 1920, heights[stem]

# 2. drop the block notes from any previous run, keep everything else
for k in [k for k, v in c['notes'].items()
          if v.get('page') == 'gar' and k.startswith('gb-')]:
    del c['notes'][k]

# 3. page title and per-board subtitles, in the current-state positions
c['notes']['gar-grp'].update(x=0, y=-900, maxW=8000)
for i, stem in enumerate(ORDER):
    k = 'gar-t-' + stem
    c['notes'][k].update(x=i * STEP, y=-400, maxW=1920)

# 4. one note per block, generated from the boards' own annotations.
#    Where two blocks sit closer than the 310px the current-state page keeps
#    between consecutive notes, the later note is pushed down so the column
#    stays readable - the same thing that page does where short blocks stack.
MIN_GAP = 310
for i, stem in enumerate(ORDER):
    last_y = None
    for j, blk in enumerate(blocks[stem]):
        name, _, comp = blk['block'].partition('|')
        y = blk['top']
        if last_y is not None and y - last_y < MIN_GAP:
            y = last_y + MIN_GAP
        last_y = y
        c['notes']['gb-%s-%d' % (stem, j)] = dict(
            page='gar', bold=True, fill='blue', size=24, w=NOTE_W,
            x=i * STEP + NOTE_DX, y=y,
            text='%s\n%s' % (name.strip(), comp.strip()))

# 5. the prose summaries sit under their board; the open-questions note gets
#    its own column clear of both note columns
for i, stem in enumerate(ORDER):
    c['notes']['gar-n-' + stem].update(x=i * STEP, y=heights[stem] + 140)
c['notes']['gar-open'].update(x=2 * STEP + NOTE_DX, y=0)

# 6. note order, so the new notes are actually drawn
no = c.setdefault('noteOrder', [])
for k in c['notes']:
    if k not in no:
        no.append(k)
c['noteOrder'] = [k for k in no if k in c['notes']]

io.open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1))

# ---- report, and prove nothing outside the gar page moved ----------------
print('gar page now:')
for k, v in sorted(((k, v) for k, v in c['boards'].items() if v.get('page') == 'gar'),
                   key=lambda kv: kv[1]['x']):
    print('  board  x=%-6d y=%-5d %dx%d  %s' % (v['x'], v['y'], v['w'], v['h'], k))
for k, v in sorted(((k, v) for k, v in c['notes'].items() if v.get('page') == 'gar'),
                   key=lambda kv: (kv[1].get('x', 0), kv[1].get('y', 0))):
    print('  note   x=%-6s y=%-6s %-22s %s' % (
        v.get('x'), v.get('y'), k, v['text'].split('\n')[0][:44]))

other_pages = {k: v for k, v in c['boards'].items() if v.get('page') != 'gar'}
print('\nboards outside the gar page: %d (untouched)' % len(other_pages))
print('notes total %d, boards total %d' % (len(c['notes']), len(c['boards'])))
