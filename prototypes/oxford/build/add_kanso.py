# -*- coding: utf-8 -*-
"""Add the two Kanso-derived patterns to the hand-edited patterns page.

Additive only: asserts the keys are absent, touches nothing already there.
"""
import io, json

NEW = [
    ('pat-k1-feature', 'K1 - Feature and two', 1681, 'blue', False,
     "Kanso's blog index, translated. One tall overlay feature beside two plain "
     "teasers, under a header that carries a breadcrumb, a count and the action.\n\n"
     "The point is the hierarchy. The live page gives every promotion the same "
     "card, so nothing is first; this says one of these matters more and the "
     "other two are the rest of the shelf. The count does real work too - "
     "\"(09)\" tells you there are nine and the pill tells you where they are, "
     "which the live page leaves you to guess.\n\n"
     "The feature is set to a minimum height and the pair stretch to meet it, so "
     "the row has a flat foot whatever the copy does. White type is on solid "
     "Oxford blue at the foot of the photograph: checked by sampling the "
     "rendered pixels, worst ground 16:1.\n\n"
     "One thing in the reference does not survive. Its category chips (Insights, "
     "Digital Design, Strategy) need a taxonomy, and these pages do not expose "
     "one. Inventing three category names would be inventing copy, so the chips "
     "are out - but they are cheap to add and they do real work, so they are "
     "worth putting to the client."),

    ('pat-k2-disclose', 'K2 - Numbered disclosure', 1082, 'green', True,
     "Kanso's FAQ page, translated. The heading and the action hold the left "
     "column and stay put; the right column is eight numbered panels that open "
     "one at a time.\n\n"
     "This is the answer to the stage list being eight separate pages. Eight "
     "rounded panels at 1082px collapsed show the whole shape of the process on "
     "one screen, and the numerals make it a sequence rather than a menu - which "
     "is what it is. Nobody has to open anything to learn that there are eight "
     "steps and what they are.\n\n"
     "Interactive: the panels are real buttons, click them. Measured at 1082px "
     "across all eight open states, so the board never clips whichever one is "
     "showing."),
]

TITLE_Y, BOARD_Y, X0, STEP = 18521, 18951, 0, 2200
GROUP = 'From the Kanso reference - two structures, translated'

P = 'oxford-canvas/project/canvas.json'
d = json.load(io.open(P, encoding='utf-8'))
before = (len(d['boards']), len(d['notes']))
why_y = BOARD_Y + max(h for _s, _t, h, _f, _i, _w in NEW) + 140

assert 'pat-grp-kanso' not in d['notes']
assert max(v['y'] for v in list(d['boards'].values()) + list(d['notes'].values())
           if v.get('page') == 'patterns') < TITLE_Y - 430, 'row would overlap'

d['notes']['pat-grp-kanso'] = dict(
    kind='title1', maxW=8000, page='patterns',
    text=GROUP, w=240, x=0, y=TITLE_Y - 430)
d['noteOrder'].append('pat-grp-kanso')

for i, (stem, name, h, fill, live, why) in enumerate(NEW):
    x = X0 + i * STEP
    key = stem + '.dc.html'
    assert key not in d['boards'], 'already on the canvas: ' + key
    b = dict(h=h, page='patterns', title=name + ' - new', w=1920, x=x, y=BOARD_Y)
    if live:
        b['is_interactive'] = True
    d['boards'][key] = b
    d['order'].append(key)
    d['notes']['pat-t-' + stem] = dict(kind='title1', maxW=1920, page='patterns',
                                       text=name, w=240, x=x, y=TITLE_Y)
    d['notes']['pat-n-' + stem] = dict(fill=fill, page='patterns', text=why,
                                       w=1920, x=x, y=why_y)
    d['noteOrder'] += ['pat-t-' + stem, 'pat-n-' + stem]

json.dump(d, io.open(P, 'w', encoding='utf-8'), indent=1, sort_keys=True)
print('boards %d -> %d, notes %d -> %d; row y=%d, notes y=%d'
      % (before[0], len(d['boards']), before[1], len(d['notes']), BOARD_Y, why_y))
