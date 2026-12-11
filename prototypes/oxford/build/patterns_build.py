# -*- coding: utf-8 -*-
"""Render the promo-pattern ladder onto its own canvas page."""
import io, json, os, importlib.util

def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

P = load('p', 'tools/patterns.py')
M = load('m', 'tools/measure_local.py')
R = P.R

pairs = json.load(io.open('zips/json/pairs_l2.json', encoding='utf-8'))
R.IMG = {R.norm(h): f for h, f in pairs if os.path.exists('oxford-canvas/project/img/' + f)}

LADDER = [
    ('pat-1-spotlight', '1 · Spotlight', 'new', P.spotlight),
    ('pat-2-feature',   '2 · Feature',   'today', P.feature),
    ('pat-3-pinned',    '3 · Pinned and compact', 'new', P.pinned),
    ('pat-4-teasers',   '4 · Teaser grid', 'today', P.teaser_grid),
    ('pat-5-grouped',   '5 · Grouped set', 'new', P.grouped),
    ('pat-6-prose',     '6 · Prose with a link', 'new', P.prose),
    ('pat-7-index',     '7 · Index list', 'new', P.index_list),
    ('pat-8-notice',    '8 · Notice', 'new', P.notice),
]

RANGE = [
    ('pat-9-editorial', '9 \u00b7 Editorial spread', 'new', P.editorial),
    ('pat-10-statement', '10 \u00b7 Statement band', 'new', P.statement),
    ('pat-11-crest',     '11 \u00b7 Crest window', 'new', P.crest),
    ('pat-12-duotone',   '12 \u00b7 Duotone pair', 'new', P.duotone),
    ('pat-13-stages',    '13 \u00b7 Stage rail', 'new', P.stage_rail),
    ('pat-14-collage',   '14 \u00b7 Overlap collage', 'new', P.collage),
    ('pat-15-folders',   '15 \u00b7 Folder tabs', 'new', P.folder_tabs_live),
    ('pat-16-know',      '16 \u00b7 Get to know the set', 'new', P.get_to_know),
]

BLOCK = {
    'pat-9-editorial':  'Editorial spread|numiko:editorial (NEW)',
    'pat-10-statement': 'Statement band|numiko:statement (NEW)',
    'pat-11-crest':     'Crest window|numiko:crest-promo (NEW)',
    'pat-12-duotone':   'Duotone pair|numiko:teaser-duotone x2 (NEW)',
    'pat-13-stages':    'Stage rail|numiko:stage-rail (NEW)',
    'pat-14-collage':   'Overlap collage|numiko:collage (NEW)',
    'pat-15-folders':   'Folder tabs|numiko:folder-tabs (NEW)',
    'pat-16-know':      'Get to know the set|numiko:split-tint-cards (NEW)',
    'pat-1-spotlight': 'Spotlight|numiko:spotlight (NEW)',
    'pat-2-feature':   'CTA|numiko:cta',
    'pat-3-pinned':    'Pinned teaser + compact teasers|numiko:teaser-pinned (NEW)',
    'pat-4-teasers':   'Teaser grid|numiko:teaser x3',
    'pat-5-grouped':   'Grouped set|numiko:teaser-group (NEW)',
    'pat-6-prose':     'Prose with a link|numiko:rich-text-cta (NEW)',
    'pat-7-index':     'Index list|numiko:index-list (NEW)',
    'pat-8-notice':    'Notice|numiko:notice (NEW)',
}

# Boards whose live markup a plain browser cannot resolve (holes, <sc-if>) are
# measured from static stand-ins instead. The folder set takes the tallest of
# its four panels, so the frame never clips whichever folder is forward.
STANDIN = {'pat-15-folders': [lambda i=i: P.folder_tabs(i) for i in range(4)]}

# Only boards that genuinely respond to a click are marked interactive, so the
# Play button means something on this page.
LIVE = {'pat-15-folders': P.folder_tabs_logic}

PAGE_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%(title)s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
%(helmet)s
%(body)s
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1920,"height":%(h)d}}'>
%(logic)s
</script>
</body>
</html>
"""

# Daniel cut the page down to five on 7 Dec 2026 and retitled it
# "More range - beyond the card". The weight ladder (1-8) and the crest,
# duotone and collage boards are gone from the canvas. They are kept in
# patterns.py as code, but they are NOT rebuilt: regenerating them would put
# deleted boards back into the artifact.
KEEP = {'pat-9-editorial', 'pat-10-statement', 'pat-13-stages',
        'pat-15-folders', 'pat-16-know',
        # the editorial set, built 8 Dec 2026
        'pat-17-band', 'pat-18-lead', 'pat-19-focus', 'pat-20-stages'}

# Added after a pass over editorial (not marketing) templates. None is a box.
BEYOND = [
    ('pat-17-band',   '17 \u00b7 Mixed-density band', 'new', P.mixed_band),
    ('pat-18-lead',   '18 \u00b7 Lead and stack',     'new', P.lead_stack),
    ('pat-19-focus',  '19 \u00b7 In focus',           'new', P.in_focus),
    ('pat-20-stages', '20 \u00b7 Stage index',        'new', P.stage_index),
]
for _s, _n, _k, _f in BEYOND:
    BLOCK[_s] = {'pat-17-band':   'Mixed-density band|numiko:mixed-band (NEW)',
                 'pat-18-lead':   'Lead and stack|numiko:lead-stack (NEW)',
                 'pat-19-focus':  'In focus|numiko:in-focus (NEW)',
                 'pat-20-stages': 'Stage index|numiko:stage-index (NEW)'}[_s]

# Module level, not inside __main__: tools/contrast.py imports this file and
# reads ALL. While it lived in __main__ the import quietly fell back to
# LADDER + RANGE, so the probe skipped every board added after that list and
# still printed "0 failures".
# The teaser itself, five ways. Same three promotions through each, so the
# only variable between the boards is the structure.
TEASER = [
    ('pat-t1-today',     'T1 \u00b7 As built today', 'today', P.t_today),
    ('pat-t2-landscape', 'T2 \u00b7 Landscape',      'new',   P.t_landscape),
    ('pat-t3-portrait',  'T3 \u00b7 Portrait',       'new',   P.t_portrait),
    ('pat-t4-plain',     'T4 \u00b7 No photograph',  'new',   P.t_plain),
    ('pat-t5-overlay',   'T5 \u00b7 Overlay',        'new',   P.t_overlay),
]
for _s, _n, _k, _f in TEASER:
    BLOCK[_s] = {'pat-t1-today':     'Teaser x3|numiko:teaser',
                 'pat-t2-landscape': 'Teaser, landscape|numiko:teaser-landscape (NEW)',
                 'pat-t3-portrait':  'Teaser, portrait|numiko:teaser-portrait (NEW)',
                 'pat-t4-plain':     'Teaser, no image|numiko:teaser-plain (NEW)',
                 'pat-t5-overlay':   'Teaser, overlay|numiko:teaser-overlay (NEW)'}[_s]
KEEP |= set(e[0] for e in TEASER)

# Structures taken from the Kanso reference and translated into Oxford's
# system. K2 is a real disclosure list, so it is measured from a stand-in and
# published live, the same way the folder tabs are.
KANSO = [
    ('pat-k1-feature', 'K1 \u00b7 Feature and two',      'new', P.feature_two),
    ('pat-k2-disclose', 'K2 \u00b7 Numbered disclosure', 'new', P.disclosure_live),
]
for _s, _n, _k, _f in KANSO:
    BLOCK[_s] = {'pat-k1-feature':  'Feature and two|numiko:feature-two (NEW)',
                 'pat-k2-disclose': 'Numbered disclosure|numiko:disclosure (NEW)'}[_s]
KEEP |= set(e[0] for e in KANSO)
STANDIN['pat-k2-disclose'] = [lambda i=i: P.disclosure(i) for i in range(8)]
LIVE['pat-k2-disclose'] = P.disclosure_logic

ALL = [e for e in LADDER + RANGE + BEYOND + TEASER + KANSO if e[0] in KEEP]

if __name__ == '__main__':
    blocks = {'__control__': R.pages_in_section([(t, '#') for t in M.L2])}
    for stem, _n, _k, fn in ALL:
        for j, alt in enumerate(STANDIN.get(stem, [fn])):
            blocks['%s@%d' % (stem, j)] = R.tag(alt(), BLOCK[stem])
    raw = M.run(blocks)
    got = {}
    for key, h in raw.items():
        if key == '__control__':
            got[key] = h
        else:
            stem = key.rsplit('@', 1)[0]
            got[stem] = max(got.get(stem, 0), h)
    ctrl = got.pop('__control__')
    print('control: %d (416 expected)' % ctrl)
    assert abs(ctrl - 416) <= 2, 'measurement drifted'
    json.dump(got, io.open('measure/patterns.json', 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    for stem, name, _k, fn in ALL:
        io.open('oxford-canvas/project/%s.dc.html' % stem, 'w', encoding='utf-8').write(
            PAGE_HTML % dict(title=name, helmet=R.HELMET,
                             body=R.tag(fn(), BLOCK[stem]), h=got[stem],
                             logic=(LIVE[stem]() if stem in LIVE else
                                    'class Component extends DCLogic {\n'
                                    '  renderVals() { return {}; }\n}')))
        print('  %-18s %5d' % (stem, got[stem]))
