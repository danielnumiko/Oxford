# -*- coding: utf-8 -*-
"""Add a fifth canvas page carrying the two GAR Phase 2 boards.

Additive only: a new page, two new boards, five new notes. Asserts that
nothing it is about to write already exists, and touches nothing on the
four pages that are already there.
"""
import io, json

PAGE = dict(id='gar', name='05 GAR course components')

TITLE_Y, BOARD_Y, X0, STEP = 430, 860, 0, 2200

GROUP = ('GAR Phase 2 · research projects, drawn from the brief and the '
         '11 December call')

WHY_PROJECT = (
    "The live example project page, rebuilt with the Phase 2 fields. Every "
    "word is lifted from the live page; the gold \"New\" tags mark what the "
    "brief and the call add.\n\n"
    "NEW FIELDS: Reference ID, Application deadline, Subject area, Project "
    "collection, Funding status as a short visible value, Relevant background "
    "reading, Additional entry requirements, the application link with its "
    "fallback to the course page, and the standard legal snippet.\n\n"
    "WHAT MOVED: on the live page every one of the key facts sits inside a "
    "collapsed accordion, including the supervisors and the funding. The call "
    "asked for supervisors and funding status to be prominent near the top, so "
    "they are read out in full here instead. Funding splits in two, the way the "
    "call described it: a short status you can see at a glance, and the longer "
    "explanatory text underneath.\n\n"
    "STATUS: the hero carries the state and the deadline together. The call "
    "settled that a project stays visible after it closes, with the status "
    "changed and the apply button disabled, so the button and the closing date "
    "have to sit in the same eyeline.\n\n"
    "TWO THINGS ARE MARKED UNRESOLVED rather than quietly invented. The "
    "reference ID format is still open, and it matters more than it looks: "
    "applicants retype it into the application form, so the format decides how "
    "it is displayed and whether it needs to be copyable. And no subject-area "
    "taxonomy is published, so the connected course's discipline stands in."
)

WHY_FINDER = (
    "Find a research project, built on the furniture of Find your postgraduate "
    "course, which is what the brief asks it to resemble. The teal band, the "
    "gold controls, the full-width result rows and the 11px cards are all "
    "measured off that live page rather than designed here.\n\n"
    "THE FOUR FILTERS are the ones named in the brief: subject area, project "
    "collection, funding status, accepting applications. The result row carries "
    "title, summary, supervisors, connected course, subject area and deadline, "
    "which is the listing set from section 4.3.\n\n"
    "STATUS READS BEFORE YOU CLICK. The call was explicit that users should be "
    "able to identify closed projects without opening them, so a closed project "
    "takes a solid badge of the same weight as an open one and a muted ground. "
    "A quiet grey chip would not do that job.\n\n"
    "THIS PAGE IS NOW THE ONLY ROUTE IN. The call decided against embedding "
    "projects on course pages: each course page gets a link through to this "
    "listing, pre-filtered. Combined with the decision to exclude projects from "
    "the main site search, that leaves one way to reach a project.\n\n"
    "FIVE REAL PROJECTS ARE SHOWN, with their real supervisors, courses and "
    "deadlines, read off the live EIT collection pages. Nothing in the rows is "
    "written for the mock."
)

OPEN = (
    "WHAT THESE TWO BOARDS DO NOT ANSWER\n\n"
    "1. The per-course link is manual. Paul's position is that each course page "
    "carries a hand-entered link to this listing. That is the same manual "
    "maintenance the programme exists to remove: the connected-course field "
    "already knows the relationship. A course with no projects, or an editor who "
    "forgets, shows nothing and nobody finds out.\n\n"
    "2. There is no count on the course page. If the link were generated rather "
    "than typed, the course page could say how many projects there are. As drawn, "
    "the course page cannot tell an applicant that projects exist at all.\n\n"
    "3. The listing has no stated default. Projects persist after closing. If the "
    "listing shows everything by default then between admissions cycles it is "
    "entirely closed projects and reads as broken. Marked on the board.\n\n"
    "4. No empty state, no between-cycles state, no zero-results state is "
    "specified anywhere in the brief.\n\n"
    "5. UNIQplus is not drawn. It has different fields, its own subject grouping, "
    "no course connection and is hidden from this listing. It is a second product "
    "sharing a content type, and it needs its own board and its own estimate line."
)

NEW = [
    ('gar-project', 'Research project page · with Phase 2 fields', 4899,
     'blue', WHY_PROJECT),
    ('gar-finder', 'Find a research project · listing', 3249,
     'blue', WHY_FINDER),
]

P = 'oxford-canvas/project/canvas.json'
d = json.load(io.open(P, encoding='utf-8'))
before = (len(d['boards']), len(d['notes']), len(d['pages']))

assert all(p['id'] != PAGE['id'] for p in d['pages']), 'page already exists'
assert 'gar-grp' not in d['notes']
d['pages'].append(PAGE)

why_y = BOARD_Y + max(h for _s, _t, h, _f, _w in NEW) + 140

d['notes']['gar-grp'] = dict(kind='title1', maxW=8000, page=PAGE['id'],
                             text=GROUP, w=240, x=0, y=0)
d['notes']['gar-open'] = dict(fill='orange', page=PAGE['id'], text=OPEN,
                              w=1920, x=2 * STEP, y=why_y)
d['noteOrder'] += ['gar-grp', 'gar-open']

for i, (stem, name, h, fill, why) in enumerate(NEW):
    x = X0 + i * STEP
    key = stem + '.dc.html'
    assert key not in d['boards'], 'already on the canvas: ' + key
    d['boards'][key] = dict(h=h, page=PAGE['id'], title=name, w=1920, x=x, y=BOARD_Y)
    d['order'].append(key)
    d['notes']['gar-t-' + stem] = dict(kind='title1', maxW=1920, page=PAGE['id'],
                                       text=name, w=240, x=x, y=TITLE_Y)
    d['notes']['gar-n-' + stem] = dict(fill=fill, page=PAGE['id'], text=why,
                                       w=1920, x=x, y=why_y)
    d['noteOrder'] += ['gar-t-' + stem, 'gar-n-' + stem]

json.dump(d, io.open(P, 'w', encoding='utf-8'), indent=1, sort_keys=True)
print('boards %d -> %d, notes %d -> %d, pages %d -> %d; notes row y=%d'
      % (before[0], len(d['boards']), before[1], len(d['notes']),
         before[2], len(d['pages']), why_y))
