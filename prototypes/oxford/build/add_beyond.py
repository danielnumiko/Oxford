# -*- coding: utf-8 -*-
"""Add the four editorial patterns to the hand-edited patterns page.

Additive only. Daniel curated this page on 7 Dec: five boards, his own band
title, the brief/gaps/system stickies gone. Nothing already in canvas.json is
moved, renamed or removed here - the four new boards go in a fresh row below
his, following the spacing his rows already use.
"""
import io, json

NEW = [
    ('pat-17-band',   '17 · Mixed-density band', 898,
     'blue',
     "Three columns, three different kinds of thing: a picks list with "
     "photographs, a numbered index with no images at all, and one captioned "
     "photograph.\n\n"
     "The differentiation is density, not decoration, so three promotions can "
     "share a band without any of them reading as the same object. No card, no "
     "rule, no tint - separation is column and whitespace.\n\n"
     "This is the pattern that answers the client note most directly, because "
     "“indistinguishable” is a density problem before it is a styling one."),

    ('pat-18-lead',   '18 · Lead and stack', 1104,
     'blue',
     "One promotion large with its photograph, two small beside it with none.\n\n"
     "Size is the only thing doing the work here, and it is the thing the live "
     "page currently refuses to use: everything there is rendered at one weight, "
     "so nothing can be more important than anything else.\n\n"
     "Two steps of the type ladder between the lead and the stack, not one. At "
     "one step the difference reads as an error rather than a decision."),

    ('pat-19-focus',  '19 · In focus', 786,
     'green',
     "A standing slot rather than another teaser. The numeral and the label give "
     "the position an identity that survives the content changing.\n\n"
     "A reader coming back next term recognises it before reading a word, which "
     "is exactly what a teaser among teasers cannot do. Swap what sits in it "
     "each cycle; the slot stays.\n\n"
     "One per page, and never next to the spotlight."),

    ('pat-20-stages', '20 · Stage index', 1023,
     'green',
     "The most content per pixel in the set, and the least ink. Six stages of "
     "the form, numbered, each with its own line - no thumbnails, no rules, no "
     "chevrons.\n\n"
     "Six teasers would run to three screens. This runs to half of one, and the "
     "reader sees the whole process at once, which is the thing they came for.\n\n"
     "Set in CSS columns rather than a two-column grid, so the numbers read "
     "01-02-03 down the left and 04-05-06 down the right. A grid fills across, "
     "which would have the eye going 01, 03, 05."),
]

TITLE_Y, BOARD_Y, X0, STEP = 12530, 12960, 0, 2200

d = json.load(io.open('oxford-canvas/project/canvas.json', encoding='utf-8'))
before = (len(d['boards']), len(d['notes']))

tallest = max(h for _s, _t, h, _f, _w in NEW)
why_y = BOARD_Y + tallest + 140

d['notes']['pat-grp-beyond'] = dict(kind='title1', maxW=8000, page='patterns',
                                    text='The editorial set — density, not decoration',
                                    w=240, x=0, y=TITLE_Y - 430)
d['noteOrder'].append('pat-grp-beyond')

for i, (stem, name, h, fill, why) in enumerate(NEW):
    x = X0 + i * STEP
    key = stem + '.dc.html'
    assert key not in d['boards'], 'board already on the canvas: ' + key
    d['boards'][key] = dict(h=h, page='patterns', title=name + ' · new',
                            w=1920, x=x, y=BOARD_Y)
    d['order'].append(key)
    d['notes']['pat-t-' + stem] = dict(kind='title1', maxW=1920, page='patterns',
                                       text=name, w=240, x=x, y=TITLE_Y)
    d['notes']['pat-n-' + stem] = dict(fill=fill, page='patterns', text=why,
                                       w=1920, x=x, y=why_y)
    d['noteOrder'] += ['pat-t-' + stem, 'pat-n-' + stem]

json.dump(d, io.open('oxford-canvas/project/canvas.json', 'w', encoding='utf-8'),
          indent=1, sort_keys=True)
print('boards %d -> %d, notes %d -> %d' % (before[0], len(d['boards']),
                                           before[1], len(d['notes'])))
print('new row at y=%d, why notes at y=%d' % (BOARD_Y, why_y))
