# -*- coding: utf-8 -*-
"""Add the five teaser variants to the hand-edited patterns page. Additive only."""
import io, json

NEW = [
    ('pat-t1-today', 'T1 · As built today', 752, 'grey',
     "The control. Every promotion on the live page is this object: a white card "
     "with a 16:9 crop on top, a heading, two lines and a link.\n\n"
     "Drawn here only so the other four have something to be measured against. "
     "Note what it already does badly - the three cards are different heights "
     "because the copy is, so the links land at three different places and the "
     "row has a ragged foot."),

    ('pat-t2-landscape', 'T2 · Landscape', 806, 'blue',
     "Image beside the words on a small fixed plate, so the text decides the row "
     "height rather than the picture.\n\n"
     "Measured, three of these come to 806px against the control's 752 - so this "
     "is not the denser option at three, and per item the card grid is marginally "
     "tighter. What it buys is a list that works at any length: eight promotions "
     "is eight rows here, where the grid gives three across and a ragged third "
     "row with a hole in it.\n\n"
     "Does not go in a 3-up row. At a third of the width the plate is a stamp."),

    ('pat-t3-portrait', 'T3 · Portrait', 1127, 'blue',
     "A 3:4 crop and no card at all.\n\n"
     "Portrait suits people and places, which is most of what the Oxford library "
     "actually holds - the landscape crop is currently cutting the top off every "
     "photograph of a person. A row of three tall crops reads completely "
     "differently from a row of three letterboxes without anything else on the "
     "page having to change.\n\n"
     "The most direct answer to “they all look the same” that costs "
     "nothing but a crop."),

    ('pat-t4-plain', 'T4 · No photograph', 430, 'green',
     "No image. Heading, one paragraph, link, under a 2px rule.\n\n"
     "Half the promotions on the live page are illustrated with a stock crop that "
     "carries no information - a lecture theatre, a lawn - chosen because the "
     "component demands an image, not because the picture says anything. Where "
     "there is no photograph worth using, this is the honest answer.\n\n"
     "430px for three promotions, against 752 for the same three as cards. It is "
     "the cheapest pattern in the set and the heading gets to be larger for "
     "having the room."),

    ('pat-t5-overlay', 'T5 · Overlay', 938, 'orange',
     "Words on the photograph. The loudest of the five and the one to ration - "
     "three together shout over each other.\n\n"
     "Heading and link only, no body copy. The first draft carried the paragraph "
     "too, and three lines of text need a scrim solid over nearly half the frame, "
     "at which point the photograph has stopped being a photograph and the thing "
     "is a card with a picture stuck on it. So this variant is for promotions "
     "whose heading stands on its own, and that constraint is what makes it work.\n\n"
     "Checked by sampling the rendered pixels behind the type rather than by eye: "
     "the worst ground anywhere the white type sits is solid Oxford blue, 16:1."),
]

TITLE_Y, BOARD_Y, X0, STEP = 15514, 15944, 0, 2200

d = json.load(io.open('oxford-canvas/project/canvas.json', encoding='utf-8'))
before = (len(d['boards']), len(d['notes']))
why_y = BOARD_Y + max(h for _s, _t, h, _f, _w in NEW) + 140

d['notes']['pat-grp-teasers'] = dict(
    kind='title1', maxW=8000, page='patterns',
    text='The teaser itself — same copy, five ways', w=240, x=0, y=TITLE_Y - 430)
d['noteOrder'].append('pat-grp-teasers')

for i, (stem, name, h, fill, why) in enumerate(NEW):
    x = X0 + i * STEP
    key = stem + '.dc.html'
    assert key not in d['boards'], 'already on the canvas: ' + key
    d['boards'][key] = dict(h=h, page='patterns',
                            title=name + (' · today' if 't1' in stem else ' · new'),
                            w=1920, x=x, y=BOARD_Y)
    d['order'].append(key)
    d['notes']['pat-t-' + stem] = dict(kind='title1', maxW=1920, page='patterns',
                                       text=name, w=240, x=x, y=TITLE_Y)
    d['notes']['pat-n-' + stem] = dict(fill=fill, page='patterns', text=why,
                                       w=1920, x=x, y=why_y)
    d['noteOrder'] += ['pat-t-' + stem, 'pat-n-' + stem]

json.dump(d, io.open('oxford-canvas/project/canvas.json', 'w', encoding='utf-8'),
          indent=1, sort_keys=True)
print('boards %d -> %d, notes %d -> %d; row y=%d, notes y=%d'
      % (before[0], len(d['boards']), before[1], len(d['notes']), BOARD_Y, why_y))
