# -*- coding: utf-8 -*-
"""A weighted set of promotional patterns for the Oxford pages.

The client's note says teaser blocks are overused and indistinguishable, and
asks for visual differentiation and one or two further variants. The problem
underneath that is not variety for its own sake: it is that every promotion on
the page carries the same weight. A 12-word notice and a 130-word explainer
are rendered as the same object, so nothing can be more important than
anything else, and a reader has no way to tell an aside from the main point.

So this is a ladder rather than a collection. Eight patterns, heaviest first,
two of which already exist and are drawn here only to calibrate the rest. Each
one is the right answer to a different shape of content, and every piece of
copy below is lifted unchanged from the live pages.
"""
import io, json, os, re, importlib.util

spec = importlib.util.spec_from_file_location('r', 'zips/render2.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
icon, esc, tag = R.icon, R.esc, R.tag
BLUE, HEAD, INK, GREY, LAV, PALE, DEEP, RULE = (R.BLUE, R.HEAD, R.INK, R.GREY,
                                                R.LAV, R.PALE, R.DEEP, R.RULE)
NAVY = R.NAVY
NAVY_DEEP = '#002147'

# The live site's own type ladder, measured off the pages: a 1.25 ratio from
# 17.6 up. 42.97 and 67.14 are the steps above what the site currently uses,
# for the two patterns that have to be louder than anything on it. Patterns 2
# and 4 are drawn "as built today" and keep whatever the live page does, scale
# or not - they are a record, not a proposal.
T = dict(xs=14.08, s=17.6, m=22, l=27.5, xl=34.38, xxl=42.97, h=53.71, hh=67.14)
RAD = 8            # the site rounds 24 of its 27 corners at 8px
PAD, PAD_BIG = 60, 93   # its two section rhythms
# the warm wash is Oxford dusk, not the invented sand it started as
DUSK = '#C4A29E'

_CACHE = {}

def nodes(lv):
    if lv not in _CACHE:
        _CACHE[lv] = json.load(io.open('zips/json/%s.json' % lv, encoding='utf-8'))
    return _CACHE[lv]

def grab(lv, heading, level='h2', with_kids=False):
    """Every node of one section of the live page, copy untouched.

    Stops at the next heading of any level unless with_kids is set, which is
    for the sections that are meant to carry h3 children."""
    n, out, on = nodes(lv), [], False
    stop = ('h2',) if with_kids else ('h2', 'h3')
    for x in n:
        if on and x['k'] in stop:
            break
        if not on and x['k'] == level and x['t'] == heading:
            on = True
            continue
        if on:
            out.append(x)
    assert out, 'no section called %r' % heading
    return out

def paras(sec):
    return [x['t'] for x in sec if x['k'] == 'p']

def lead(sec):
    """Paragraphs that come before the first h3 child."""
    out = []
    for x in sec:
        if x['k'] == 'h3':
            break
        if x['k'] == 'p':
            out.append(x['t'])
    return out

def cta(sec):
    return next((x['t'] for x in sec if x['k'] == 'cta'), '')

def kids(sec):
    """h3 children of a section, each with its own paragraphs."""
    out, cur = [], None
    for x in sec:
        if x['k'] == 'h3':
            cur = {'h': x['t'], 'p': []}
            out.append(cur)
        elif x['k'] == 'p' and cur is not None:
            cur['p'].append(x['t'])
    return out

def link(label, dark=False, size=17.6, colour=None):
    # a link inside a tinted panel takes that panel's ink; the global heading
    # blue only clears 4.27:1 on the warmer grounds
    c = colour or ('#fff' if dark else HEAD)
    return ('<a href="#" class="grp" style="display:inline-flex;align-items:center;gap:11px;'
            f'color:{c};font-size:{size}px;line-height:1.3;font-weight:500;text-decoration:none">'
            f'<span class="u{" ond" if dark else ""}">{esc(label)}</span>'
            + icon('chevron-right', 18) + '</a>')

def linkline(label, size=17.6, colour=None):
    """The link line for use *inside* a card, which is itself an anchor."""
    return ('<span style="display:inline-flex;align-items:center;gap:11px;'
            f'color:{colour or HEAD};font-size:{size}px;line-height:1.3;font-weight:500">'
            f'<span class="u">{esc(label)}</span>' + icon('chevron-right', 18) + '</span>')

def body(texts, size=22, colour=None, maxw=None, mb=None):
    c = colour or INK
    w = f';max-width:{maxw}px' if maxw else ''
    m = f';margin-bottom:{mb}px' if mb is not None else ''
    return ''.join(f'<p style="font-size:{size}px;line-height:1.6;color:{c}{w}{m}">{esc(t)}</p>'
                   for t in texts)

# --------------------------------------------------------- 1 spotlight ---
# One per page, for the single thing the page most wants you to do. Nothing
# else on the ladder is allowed to be this loud, which is what makes it work.

def spotlight():
    sec = grab('l2', 'Come to an Open Day!')
    panel = ('<div class="c" style="position:relative;padding-top:110px;padding-bottom:110px;'
             'min-height:620px;display:flex;align-items:center">'
             '<div style="max-width:860px">'
             f'<h2 style="font-size:53.71px;line-height:1.15;color:#fff">Come to an Open Day!</h2>'
             # one style attribute, not two: a second one is dropped by the
             # parser, which was quietly losing the whole paragraph's type
             + body(paras(sec), T['m'], 'rgba(255,255,255,.93)', 760).replace(
                 '<p style="', '<p style="margin-top:26px;', 1)
             + f'<a href="#" class="btn lav" style="margin-top:12px">{esc(cta(sec))}'
             + icon('chevron-right', 18) + '</a></div></div>')
    return ('<section style="position:relative;background:#30425A">'
            '<img src="img/lmh.jpg" alt="" style="position:absolute;inset:0;width:100%;'
            'height:100%;object-fit:cover">'
            '<div style="position:absolute;inset:0;background:linear-gradient(to right,'
            'rgba(0,33,71,.95) 0,rgba(0,33,71,.92) 44%,rgba(0,33,71,.52) 70%,'
            'rgba(0,33,71,.26) 100%)"></div>'
            '<div style="position:relative">' + panel + '</div></section>')

# ------------------------------------------------- 3 pinned + compact ---
# The pinned item is not a bigger card in the same row: it comes out of the
# card entirely and is set over a photograph that runs the full width, with
# the supporting items floating across it on a stagger. Weight is carried by
# position and depth rather than by column span, so the difference between
# the flagship and the rest is obvious at a glance instead of on inspection.
#
# The eyebrows are the real section each promotion leads into, taken from the
# site's own menu - which is also what tells a reader that these three are
# from three different places.

def eyebrow(t, colour='#6B7280'):
    return (f'<span style="display:block;font-size:{T["xs"]}px;font-weight:500;'
            f'letter-spacing:.12em;text-transform:uppercase;color:{colour};'
            f'margin-bottom:14px">{esc(t)}</span>')

def pill(label, ground=None, ink='#fff'):
    g = ground or BLUE
    return ('<span style="display:inline-flex;align-items:center;gap:16px;'
            f'background:{g};color:{ink};border-radius:999px;padding:7px 7px 7px 24px;'
            f'font-size:{T["s"]}px;line-height:1.2;font-weight:500">'
            f'<span class="u{" ond" if ink == "#fff" else ""}">{esc(label)}</span>'
            f'<span style="width:34px;height:34px;border-radius:50%;background:{ink};'
            f'color:{g};display:inline-flex;align-items:center;justify-content:center;'
            'flex:none">' + icon('chevron-right', 16) + '</span></span>')

def _float_card(section, title, body_size=T['s'], img=None, chip=None, top=0):
    sec = grab('l2', title)
    pic_bit = ''
    if img:
        pic_bit = ('<div style="position:relative;margin:-30px -30px 26px;'
                   f'border-radius:{RAD}px {RAD}px 0 0;overflow:hidden">'
                   f'<img src="img/{img}" alt="" style="display:block;width:100%;'
                   'height:210px;object-fit:cover">'
                   + ('<span style="position:absolute;left:18px;bottom:18px;'
                      'background:rgba(255,255,255,.93);border-radius:999px;padding:6px 15px;'
                      f'font-size:{T["xs"]}px;font-weight:500;letter-spacing:.12em;'
                      f'text-transform:uppercase;color:{HEAD}">{esc(chip)}</span>'
                      if chip else '') + '</div>')
    return ('<a href="#" class="card grp" style="display:block;background:#fff;'
            f'border-radius:{RAD}px;padding:30px;box-shadow:0 24px 54px rgba(2,33,71,.26);'
            f'margin-top:{top}px">' + pic_bit
            + ('' if img else eyebrow(section))
            + f'<h3 style="font-size:{T["m"]}px;line-height:1.2;color:{HEAD};margin-bottom:14px">'
            f'<span class="u">{esc(title)}</span></h3>'
            + body(paras(sec)[:1], body_size, INK, mb=22) + pill(cta(sec)) + '</a>')

def pinned():
    lead = grab('l2', 'Have you heard about UNIQ?')
    cards = ('<div style="grid-column:7 / span 6;display:grid;'
             'grid-template-columns:1fr 1fr;gap:34px;align-items:start">'
             + _float_card('Applying', 'Coming from abroad?')
             + _float_card('College life', 'Oxford colleges - what are they?',
                           img='ug-cta-colleges-skyline-ouimages-johncai.jpg',
                           chip='College life', top=96)
             + '</div>')
    words = ('<div style="grid-column:span 5">'
             + eyebrow('Access Oxford', 'rgba(255,255,255,.7)')
             + '<h2 style="font-size:53.71px;line-height:1.12;color:#fff;margin-bottom:26px">'
             'Have you heard about UNIQ?</h2>'
             + body(paras(lead), T['m'], 'rgba(255,255,255,.88)', mb=30)
             + pill(cta(lead), ground='#fff', ink=NAVY_DEEP) + '</div>')
    return ('<section style="position:relative;background:#30425A">'
            '<img src="img/jonathan-web-radcliffe-square-jpg-avif.jpg" alt="" '
            'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
            '<div style="position:absolute;inset:0;background:linear-gradient(to right,'
            'rgba(0,25,54,.92) 0,rgba(0,25,54,.80) 36%,rgba(0,25,54,.46) 62%,'
            'rgba(0,25,54,.34) 100%)"></div>'
            '<div class="c g" style="position:relative;padding-top:86px;padding-bottom:120px;'
            'align-items:start">' + words + cards + '</div></section>')

# --------------------------------------------------------- 5 grouped ---
# Six teasers in a row read as six unrelated things. Inside a named container
# with its own ground they read as one offer with six doors, which is what the
# page actually means.

def grouped():
    sec = grab('l3', 'Dedicated guidance', with_kids=True)
    intro = lead(sec)
    items = kids(sec)
    cells = ''.join(
        f'<a href="#" class="card grp" style="display:block;background:#fff;border-radius:{RAD}px;'
        'padding:30px 32px">'
        '<h3 style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px;'
        f'font-size:{T["m"]}px;line-height:1.2;color:{HEAD};margin-bottom:14px">'
        f'<span class="u">{esc(it["h"])}</span>'
        + icon('chevron-circle-right', 22, style='color:%s;margin-top:3px' % HEAD) + '</h3>'
        + body(it['p'], T['s'], mb=0) + '</a>'
        for it in items)
    return (f'<section style="background:{GREY};padding:{PAD}px 0"><div class="c">'
            f'<div style="background:{LAV};border-radius:{RAD}px;padding:54px 56px">'
            f'<h2 style="font-size:{T["xxl"]}px;line-height:1.2;color:{HEAD}">Dedicated guidance</h2>'
            + body(intro, T['m'], DEEP, 1140).replace(
                '<p style="', '<p style="margin-top:20px;', 1)
            + f'<div style="height:1px;background:rgba(29,66,166,.18);margin:14px 0 36px"></div>'
            '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));'
            'gap:26px">' + cells + '</div>'
            '</div></div></section>')

# ----------------------------------------------------- 6 prose + link ---
# The pattern the undergraduate page is missing. Several of its CTA slices
# carry 100+ words of explanation and a link: body copy wearing a promo's
# clothes. Given a pattern of its own it stops competing with the real
# promotions, and the promotions stop being diluted by it.

def prose():
    sec = grab('l2', 'Why Oxford?')
    # Was a white rounded box with the heading stacked on 100-character lines
    # and the link orphaned at the foot. The box did no work and the heading
    # was the second-largest in the whole set, on the quietest pattern but one.
    # Now the block has a structural idea: heading and link hold the left
    # column, the prose runs in five columns beside them at a 68-character
    # measure. The white is a full band rather than a floating card.
    return (f'<section style="background:#fff;padding:{PAD_BIG}px 0"><div class="c g">'
            '<div style="grid-column:2 / span 3">'
            f'<h2 style="font-size:{T["xl"]}px;line-height:1.15;color:{HEAD};margin-bottom:28px">'
            'Why Oxford?</h2>'
            + link(cta(sec), size=T['s']) + '</div>'
            '<div style="grid-column:6 / span 5">'
            + body(paras(sec), T['m'], INK, mb=27) + '</div>'
            '</div></section>')

# ------------------------------------------------------- 7 index list ---
# Lowest weight that still carries an editor's choice. No cards, no images,
# just the titles and their own one-line summaries, so a page can point at
# eight things without eight more boxes.

def index_list():
    sec = grab('l3', 'Looking for a brief overview?', with_kids=True)
    items = kids(sec)
    # The chevron used to sit at the far right of the column, 500px from the
    # title it belonged to, which read as decoration rather than affordance.
    # It now follows the title directly. The row splits into title and summary
    # columns, so the summaries share one measure instead of running the full
    # width under titles that stop short.
    rows = ''.join(
        '<a href="#" class="grp" style="display:grid;grid-template-columns:5fr 7fr;'
        'column-gap:48px;align-items:start;'
        f'padding:28px 0;border-top:1px solid {RULE};text-decoration:none;break-inside:avoid">'
        f'<span style="display:block;font-size:{T["m"]}px;line-height:1.3;'
        f'font-weight:500;color:{HEAD}">'
        f'<span class="u">{esc(it["h"])}</span>'
        + icon('chevron-right', 18, style='margin-left:10px') + '</span>'
        f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;color:{INK}">'
        f'{esc(it["p"][0]) if it["p"] else ""}</span></a>'
        for it in items)
    return (f'<section style="background:{GREY};padding:{PAD}px 0"><div class="c g">'
            '<div style="grid-column:span 9">'
            f'<h2 style="font-size:{T["xl"]}px;line-height:1.2;color:{HEAD};margin-bottom:34px">'
            'Looking for a brief overview?</h2>' + rows + '</div></div></section>')

# ----------------------------------------------------------- 8 notice ---
# Time-bound, and the only pattern that is allowed to interrupt. It is not a
# card, carries no photograph and cannot be mistaken for one, which is exactly
# why it can sit between two teaser grids and still be seen.

def notice():
    sec = grab('l2', 'Good luck to all shortlisted applicants!')
    # No card and no stripe: the band runs the full width of the page, and that
    # is what makes it read as an interruption rather than one more teaser. A
    # thick colour bar down one side of a rounded box is the single most
    # recognisable tell of generated UI, and it does none of the work the full
    # bleed does. The ground colour carries the whole distinction.
    #
    # The heading used to be set at the body's own size. A serif at 22px over a
    # sans at 22px reads *smaller* than the text it heads, because of the lower
    # x-height, so the block had the flattest hierarchy of the sixteen. The
    # heading is now one step up the ladder and the icon sits in its own
    # column, a margin mark against the heading's cap line.
    return (f'<section style="background:{PALE};padding:{PAD}px 0"><div class="c g">'
            '<div style="grid-column:1;justify-self:end;padding-top:6px">'
            + icon('info-circle', 36, style='color:%s' % BLUE) + '</div>'
            '<div style="grid-column:2 / span 7">'
            f'<h3 style="font-size:{T["l"]}px;line-height:1.2;color:{HEAD};margin-bottom:16px">'
            'Good luck to all shortlisted applicants!</h3>'
            + body(paras(sec), T['m'], DEEP, mb=18)
            + link(cta(sec), size=T['s']) + '</div></div></section>')

# ------------------------------------------------- 2 + 4, as they are ---

def feature():
    sec = grab('l2', 'Have you heard about UNIQ?')
    sec = [{'k': 'h2', 't': 'Have you heard about UNIQ?'}] + sec
    return R.sec_split(sec)

def teaser_grid():
    out = [{'k': 'h2', 't': 'Life at Oxford'}]
    for h in ('Why Oxford?', 'Oxford colleges - what are they?', 'Belonging at Oxford'):
        out.append({'k': 'h3', 't': h})
        out += [x for x in grab('l2', h) if x['k'] in ('p', 'cta')]
    return R.sec_cards([out])


# =====================================================================
# More range.
#
# The eight above are a ladder: correct, and conservative. These six go
# after the other half of the complaint - that the promotions all look
# alike - by changing what a promotion can be made of, rather than only
# how big it is. Type as the image. A photograph that is not a rectangle.
# Colour doing the differentiating. A sequence instead of a set.
# Copy is still lifted from the live pages, unchanged.
# =====================================================================

# ------------------------------------------------- 9 editorial spread ---
# No card, no band, no equal columns. The heading is the loudest object on
# the page and the photograph breaks the foot of the section, so the block
# refuses to sit in a row with anything else.

def editorial():
    sec = grab('l2', 'Oxford colleges - what are they?')
    return (f'<section style="background:#fff;padding:{PAD_BIG}px 0 0"><div class="c g" '
            'style="align-items:start">'
            '<div style="grid-column:span 7">'
            f'<h2 style="font-size:67.14px;line-height:1.08;color:{HEAD};'
            'letter-spacing:-.01em;max-width:620px">Oxford colleges - what are they?</h2>'
            f'<div style="height:2px;background:{HEAD};width:120px;margin:40px 0 34px"></div>'
            '<div style="column-count:2;column-gap:44px">'
            + body(paras(sec), T['m'], INK, mb=22) + '</div>'
            + link(cta(sec), size=T['s']) + '</div>'
            '<div style="grid-column:8 / span 5;margin:-40px -66px -90px 0">'
            '<img src="img/ug-cta-colleges-skyline-ouimages-johncai.jpg" alt="" '
            'style="display:block;width:100%;height:660px;object-fit:cover;'
            f'border-radius:{RAD}px 0 0 {RAD}px"></div>'
            '</div><div style="height:120px"></div></section>'
            f'<div style="height:60px;background:{GREY}"></div>')

# -------------------------------------------------- 10 statement band ---
# A promotion made only of type. One real question from the page, set as
# large as the hero, and nothing else competing with it. The cheapest thing
# here to build and the hardest to ignore.

def statement():
    h = 'Are you studying outside the UK and want to spend some time studying in Oxford?'
    sec = grab('l3', h)
    return (f'<section style="background:{NAVY_DEEP};padding:{PAD_BIG}px 0"><div class="c g" '
            'style="align-items:end">'
            '<div style="grid-column:span 7">'
            f'<h2 style="font-size:{T["h"]}px;line-height:1.1;color:#fff;letter-spacing:-.01em">'
            f'{esc(h)}</h2></div>'
            '<div style="grid-column:9 / span 4">'
            + body(paras(sec), T['m'], 'rgba(255,255,255,.82)', mb=26)
            + link(cta(sec), dark=True, size=T['s']) + '</div>'
            '</div></section>')

# ---------------------------------------------------- 11 crest window ---
# The photograph stops being a rectangle. The University's own mark cuts the
# window it is seen through, so the block is recognisably Oxford before a
# word is read - and no other component on the page can look like it.

def crest():
    """A CSS mask pointing at an external SVG silently drops the whole box in
    some engines, so the mark is inlined as a real SVG mask instead: no second
    request, and the shape is part of the component."""
    sec = grab('l2', 'Undergraduate life at Oxford: A Very Short Introduction')
    raw = io.open('oxford-canvas/project/img/logo-overlay.svg', encoding='utf-8').read()
    vb = re.search(r'viewBox="([^"]+)"', raw).group(1)
    inner = re.search(r'<svg[^>]*>(.*)</svg>', raw, re.S).group(1).strip()
    w, h = [float(v) for v in vb.split()[2:4]]
    shape = ('<svg viewBox="%s" width="440" height="%d" aria-hidden="true" '
             'style="display:block">'
             '<defs><mask id="crestmask" maskUnits="userSpaceOnUse" '
             'x="0" y="0" width="%g" height="%g">%s</mask></defs>'
             '<image href="img/ug-christchurch-detail2-studentssteps-ia.jpg" '
             'x="0" y="0" width="%g" height="%g" preserveAspectRatio="xMidYMid slice" '
             'mask="url(#crestmask)"></image></svg>'
             % (vb, round(440 * h / w), w, h, inner, w, h))
    return (f'<section style="background:{LAV};padding:{PAD}px 0"><div class="c g" '
            'style="align-items:center">'
            '<div style="grid-column:span 4;display:flex;justify-content:center">'
            '<div style="position:relative;display:inline-block">'
            '<span style="position:absolute;left:50%;top:50%;width:420px;height:420px;'
            'transform:translate(-50%,-50%);border-radius:50%;'
            'background:radial-gradient(circle,rgba(29,66,166,.14) 0,'
            'rgba(29,66,166,0) 70%)"></span>'
            + shape + '</div></div>'
            '<div style="grid-column:6 / span 6">'
            f'<h2 style="font-size:{T["xxl"]}px;line-height:1.1;color:{HEAD};margin-bottom:26px">'
            'Undergraduate life at Oxford: A Very Short Introduction</h2>'
            + body(paras(sec), T['m'], DEEP, mb=30) + link(cta(sec), size=T['s']) + '</div>'
            '</div></section>')

# ----------------------------------------------------- 12 duotone pair ---
# Differentiation by treatment rather than by layout. Same component, two
# colour washes: a page can set a rhythm, or mark one strand of content as
# belonging together, without another template.

def _duo(title, sec, src, ground, ink):
    return (f'<div style="position:relative;border-radius:{RAD}px;overflow:hidden;'
            f'background:{ground};min-height:520px">'
            f'<img src="img/{src}" alt="" style="position:absolute;inset:0;width:100%;'
            'height:100%;object-fit:cover;mix-blend-mode:luminosity;opacity:.9;'
            'filter:grayscale(1) contrast(1.08)">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(to top,'
            f'{ground} 0,{ground} 44%,rgba(0,0,0,0) 80%)"></div>'
            '<div style="position:relative;padding:300px 40px 38px">'
            f'<h3 style="font-size:34.38px;line-height:1.15;color:{ink};margin-bottom:18px">'
            f'{esc(title)}</h3>'
            + body(paras(sec)[:1], T['s'], ink, mb=22)
            + link(cta(sec), dark=(ink == '#fff'), size=T['s'], colour=ink)
            + '</div></div>')

def duotone():
    a = grab('l2', 'Have you heard about UNIQ?')
    b = grab('l2', 'Access Oxford')
    return (f'<section style="background:{GREY};padding:{PAD}px 0"><div class="c" '
            'style="display:grid;grid-template-columns:1fr 1fr;gap:40px">'
            + _duo('Have you heard about UNIQ?', a,
                   'ug-uniq-3mbteaserwithcrankstart-mathslec.jpg', NAVY_DEEP, '#fff')
            + _duo('Access Oxford', b,
                   'ug-outreachprogrammes-3mbteaser-lecture.jpg', DUSK, NAVY_DEEP)
            + '</div></section>')

# -------------------------------------------------------- 13 stage rail ---
# Some content is a sequence, not a set. Six stages shown as one object with
# a spine through it says "there is an order to this and you are somewhere in
# it", which six identical cards cannot say however they are arranged. Stage
# names and their order are the client's own, from the Guide for applicants
# section menu.

STAGES = ['UCAS application', 'Admissions tests', 'Written work',
          'Interviews', 'Decisions', 'Results']

def stage_rail():
    sec = grab('l2', 'Submitted your application? Make sure you know what comes next...')
    cells = []
    for i, t in enumerate(STAGES):
        on = i == 3
        cells.append(
            '<a href="#" class="grp" style="position:relative;display:block;padding-top:54px;'
            'text-decoration:none">'
            f'<span style="position:absolute;top:0;left:0;width:34px;height:34px;'
            f'border-radius:50%;background:{"#fff" if on else BLUE};'
            f'border:3px solid {"#fff" if on else BLUE};color:{BLUE if on else "#fff"};'
            f'display:flex;align-items:center;justify-content:center;font-size:{T["xs"]}px;'
            f'font-weight:500">{i + 1}</span>'
            f'<span class="u ond" style="display:block;font-size:{T["m"]}px;line-height:1.2;'
            f'font-weight:{"500" if on else "400"};color:#fff">{esc(t)}</span></a>')
    return (f'<section style="background:{BLUE};padding:{PAD}px 0"><div class="c">'
            f'<h2 style="font-size:{T["xxl"]}px;line-height:1.2;color:#fff;max-width:1140px">'
            + esc('Submitted your application? Make sure you know what comes next...')
            + '</h2>'
            '<div style="position:relative;margin:54px 0 44px">'
            '<div style="position:absolute;left:17px;right:17px;top:17px;height:3px;'
            'background:rgba(255,255,255,.35)"></div>'
            '<div style="position:relative;display:grid;'
            'grid-template-columns:repeat(6,minmax(0,1fr));gap:26px">'
            + ''.join(cells) + '</div></div>'
            + f'<a href="#" class="btn lav">{esc(cta(sec))}' + icon('chevron-right', 18)
            + '</a></div></section>')

# ----------------------------------------------------- 14 overlap collage ---
# Two photographs that refuse to line up, with the copy straddling them. The
# grid is still there underneath; the block just declines to sit inside it,
# which is what makes it read as the page's own voice rather than a slot.

def collage():
    sec = grab('l2', 'Belonging at Oxford')
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c" '
            'style="position:relative;min-height:800px">'
            '<img src="img/ug-belonging-ouimages-johncairns-jpg-avi.jpg" alt="" '
            'style="position:absolute;left:0;top:0;width:58%;height:470px;object-fit:cover;'
            f'border-radius:{RAD}px">'
            '<img src="img/ug-college-teaser2-radcam-uao-jpg-avif.jpg" alt="" '
            'style="position:absolute;right:0;top:150px;width:34%;height:420px;'
            f'object-fit:cover;border-radius:{RAD}px">'
            '<div style="position:absolute;left:14%;top:330px;width:52%;background:#fff;'
            f'border-radius:{RAD}px;padding:46px 50px;box-shadow:0 26px 54px rgba(2,33,71,.2)">'
            f'<h2 style="font-size:{T["xxl"]}px;line-height:1.2;color:{HEAD};margin-bottom:22px">'
            'Belonging at Oxford</h2>'
            + body(paras(sec), T['m'], INK, mb=22) + link(cta(sec), size=T['s']) + '</div>'
            '</div></section>')


# ------------------------------------------------------- 15 folder tabs ---
# Four promotions in the vertical space of one. Each folder owns a shade, so
# the set is differentiated by construction rather than by an editor
# remembering to vary something, and the tab row says up front how much is
# behind it.
#
# The cost is that three of the four are unseen. That makes it a pattern for
# promotion, where a reader losing nothing by not clicking is acceptable, and
# not for navigation, where the client has told us the opposite.
#
# Tab labels are the real section each folder leads into, from the site's own
# menu; the content of each folder is a promotion lifted off the live page.

FOLDERS = [
    dict(tab='College life', title='Oxford colleges - what are they?',
         img='ug-cta-colleges-skyline-ouimages-johncai.jpg',
         ground='#002147', ink='#fff'),
    dict(tab='Wellbeing and community', title='Belonging at Oxford',
         img='ug-belonging-ouimages-johncairns-jpg-avi.jpg',
         ground='#16356F', ink='#fff'),
    dict(tab='Applying', title='Coming from abroad?',
         img='ug-homepage-international-ouimages-johnc.jpg',
         ground='#1D42A6', ink='#fff'),
    dict(tab='Access Oxford', title='Have you heard about UNIQ?',
         img='ug-uniq-3mbteaserwithcrankstart-mathslec.jpg',
         ground='#DED9F7', ink='#002147'),
]

TAB_BASE = ('display:flex;align-items:center;gap:16px;height:62px;padding:0 26px;'
            'border:0;border-radius:' + str(RAD) + 'px ' + str(RAD) + 'px 0 0;'
            'font-family:inherit;font-size:17.6px;'
            'line-height:1.2;font-weight:500;text-align:left;cursor:pointer;')

def _folder_panel(i):
    """The open folder. Copy is literal markup, lifted off the live page."""
    f = FOLDERS[i]
    sec = grab('l2', f['title'])
    dark = f['ink'] == '#fff'
    dim = 'rgba(255,255,255,.72)' if dark else 'rgba(0,33,71,.65)'
    words = ('<div>' + eyebrow(f['tab'], dim)
             + '<h3 style="font-size:' + str(T['xxl']) + 'px;line-height:1.1;color:' + f['ink'] + ';'
             'margin-bottom:22px;max-width:540px">' + esc(f['title']) + '</h3>'
             + body(paras(sec)[:1], T['m'],
                    'rgba(255,255,255,.88)' if dark else 'rgba(0,33,71,.78)', mb=30)
             + pill(cta(sec), ground='#fff' if dark else NAVY_DEEP,
                    ink=NAVY_DEEP if dark else '#fff') + '</div>')
    shot = ('<div style="background:rgba(255,255,255,'
            + ('.12' if dark else '.65')
            + ');border-radius:' + str(RAD) + 'px;padding:16px">'
            '<img src="img/' + f['img'] + '" alt="" style="display:block;width:100%;'
            'aspect-ratio:4/3;object-fit:cover;border-radius:' + str(RAD) + 'px"></div>')
    return ('<div style="position:relative;z-index:1;background:' + f['ground'] + ';'
            'border-radius:' + str(RAD) + 'px;padding:62px 56px;display:grid;'
            'grid-template-columns:1fr 1fr;gap:56px;align-items:center">'
            + words + shot + '</div>')

def _tab_style(i, active):
    f = FOLDERS[i]
    return (TAB_BASE + 'background:' + f['ground'] + ';color:' + f['ink'] + ';'
            + ('margin-bottom:-20px;padding-bottom:20px;position:relative;z-index:2'
               if i == active else 'opacity:.92'))

def _tab_inner(i):
    f = FOLDERS[i]
    # .55 put the numeral at 3.06:1 on the Applying tab; .78 clears AA on
    # all four grounds and still reads as secondary to the label
    return ('<span style="opacity:.78;font-variant-numeric:tabular-nums">'
            + '%02d' % (i + 1) + '</span>'
            '<span class="u' + (' ond' if f['ink'] == '#fff' else '') + '">'
            + esc(f['tab']) + '</span>')

def _tab_row(inner):
    return ('<div role="tablist" aria-label="Explore Oxford" '
            'style="position:relative;z-index:2;display:grid;'
            'grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;align-items:end">'
            + inner + '</div>')

def folder_tabs(active=0):
    """The static rendering, kept so the board can still be measured: a plain
    browser cannot resolve the live version's holes or <sc-if> panels."""
    tabs = ''.join(
        '<span class="grp" role="tab" aria-selected="'
        + ('true' if i == active else 'false') + '" style="'
        + _tab_style(i, active) + '">' + _tab_inner(i) + '</span>'
        for i in range(len(FOLDERS)))
    return ('<section style="background:' + GREY + ';padding:' + str(PAD) + 'px 0"><div class="c">'
            + _tab_row(tabs) + _folder_panel(active) + '</div></section>')

# The same component with the tabs actually working. Selection lives in the
# component's state; every tab is a real <button>, so it takes focus and fires
# on Enter and Space without help, and the arrow keys walk the row. All four
# panels carry their copy as literal markup - only the selected state and the
# tab's own styling come through holes, which is what holes are for.

def folder_tabs_live():
    tabs = ''.join(
        '<button type="button" role="tab" id="fold-tab-' + str(i) + '" '
        'aria-controls="fold-panel-' + str(i) + '" '
        'aria-selected="{{ t' + str(i) + '.sel }}" '
        'onClick="{{ t' + str(i) + '.pick }}" '
        'onKeyDown="{{ t' + str(i) + '.key }}" '
        'style="{{ t' + str(i) + '.style }}">' + _tab_inner(i) + '</button>'
        for i in range(len(FOLDERS)))
    panels = ''.join(
        '<sc-if value="{{ on' + str(i) + ' }}" hint-placeholder-val="{{ '
        + ('true' if i == 0 else 'false') + ' }}">'
        '<div role="tabpanel" id="fold-panel-' + str(i) + '" '
        'aria-labelledby="fold-tab-' + str(i) + '">'
        + _folder_panel(i) + '</div></sc-if>'
        for i in range(len(FOLDERS)))
    return ('<section style="background:' + GREY + ';padding:' + str(PAD) + 'px 0"><div class="c">'
            + _tab_row(tabs) + panels + '</div></section>')

FOLDER_JS = """class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { active: 0 };
  }
  renderVals() {
    var self = this;
    var a = this.state.active;
    var ground = [__GROUND__];
    var ink = [__INK__];
    var base = '__BASE__';
    var n = ground.length;
    var out = {};
    for (var i = 0; i < n; i++) {
      (function (i) {
        out['t' + i] = {
          sel: i === a ? 'true' : 'false',
          pick: function () { self.setState({ active: i }); },
          key: function (e) {
            var d = e.key === 'ArrowRight' ? 1 : (e.key === 'ArrowLeft' ? -1 : 0);
            if (!d) { return; }
            e.preventDefault();
            var to = (i + d + n) % n;
            self.setState({ active: to });
            var row = e.currentTarget.parentNode;
            var next = row && row.children[to];
            if (next && next.focus) { next.focus(); }
          },
          style: base + 'background:' + ground[i] + ';color:' + ink[i] + ';'
            + (i === a
               ? 'margin-bottom:-20px;padding-bottom:20px;position:relative;z-index:2'
               : 'opacity:.92')
        };
        out['on' + i] = i === a;
      })(i);
    }
    return out;
  }
}"""

def folder_tabs_logic():
    return (FOLDER_JS
            .replace('__GROUND__', ', '.join("'" + f['ground'] + "'" for f in FOLDERS))
            .replace('__INK__', ', '.join("'" + f['ink'] + "'" for f in FOLDERS))
            .replace('__BASE__', TAB_BASE))


# -------------------------------------------------- 16 get-to-know set ---
# After In Tandem's "Get to know our family of brands". The card splits down
# the middle - photograph on one half, a flat colour field on the other -
# instead of stacking a picture on top of text, and every card in the set
# takes a different tint. The copy sits at the top of the colour field, a
# hairline holds the foot, and the section it belongs to signs it off beside
# the arrow.
#
# It is the same content as pattern 5, deliberately, so the two can be put
# side by side: the grouped set holds six quietly, this holds four with a lot
# more voice.

# Grounds are the University's own secondary palette, read off the current
# brand guidelines rather than sampled off the live page. The guidance allows
# no more than three complementary colours in one piece, so this is three plus
# a neutral, and it says secondary colours never carry text: white, Oxford
# blue or black only. Everything here is Oxford blue, which also satisfies
# "always use some Oxford blue".
OX_BLUE = '#002147'   # Oxford blue, Pantone 282
# Cool grey and shell grey were the obvious third and fourth, but both sit
# within 1.05:1 of the Oxford off-white the page is set on, so those cards
# vanished. Dusk and stone grey hold their edge.
TINTS = [('#D4CDF4', OX_BLUE),   # Oxford lavender, Pantone 2635C
         ('#B9D6F2', OX_BLUE),   # Oxford sky blue, Pantone 277C
         ('#C4A29E', OX_BLUE),   # Oxford dusk, Pantone 6030C
         ('#D9D8D6', OX_BLUE)]   # Oxford stone grey, a neutral, Cool Gray 1C

KNOW_IMGS = ['ug-maturestudents-banner-jcr-uao-jpg-avi.jpg',
             'ug-disabledstudents-banner2-studentswalk.jpg',
             'ug-careexperienced-bridgeofsighs-ouimage.jpg',
             'ug-oppox-crankstart-teaser-uao-jpg-avif.jpg']

def arrow_circle(ink):
    return (f'<span style="width:46px;height:46px;border-radius:50%;border:1px solid {ink};'
            'display:inline-flex;align-items:center;justify-content:center;flex:none;'
            f'color:{ink}">'
            + icon('chevron-right', 18) + '</span>')

def get_to_know():
    sec = grab('l3', 'Dedicated guidance', with_kids=True)
    items = kids(sec)[:4]
    cards = []
    for i, it in enumerate(items):
        ground, ink = TINTS[i]
        cards.append(
            '<a href="#" class="card grp" style="display:grid;'
            f'grid-template-columns:1fr 1fr;border-radius:{RAD}px;overflow:hidden;'
            f'background:{ground};min-height:430px">'
            f'<img src="img/{KNOW_IMGS[i]}" alt="" style="display:block;width:100%;'
            'height:100%;object-fit:cover">'
            '<div style="padding:38px 36px;display:flex;flex-direction:column">'
            f'<h3 style="font-size:{T["xl"]}px;line-height:1.2;color:{ink}">'
            f'<span class="u" style="--ul-c:{ink}">{esc(it["h"])}</span></h3>'
            + ''.join(f'<p style="font-size:{T["s"]}px;line-height:1.6;color:{ink};'
                      f'opacity:.82;margin:20px 0 0">{esc(t)}</p>' for t in it['p'])
            + '<div style="margin-top:auto;padding-top:34px">'
            f'<div style="height:1px;background:{ink};opacity:.28;margin-bottom:20px"></div>'
            '<div style="display:flex;align-items:center;justify-content:space-between;gap:20px">'
            f'<span style="font-size:{T["xs"]}px;font-weight:500;letter-spacing:.12em;'
            f'text-transform:uppercase;color:{ink};opacity:.85">Applying</span>'
            + arrow_circle(ink) + '</div></div></div></a>')
    head = ('<div class="c g" style="align-items:start;margin-bottom:46px">'
            '<div style="grid-column:span 6">'
            f'<span style="display:inline-flex;align-items:center;gap:16px;font-size:{T["xs"]}px;'
            f'font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:{INK};'
            'margin-bottom:22px">'
            f'<span style="width:46px;height:1px;background:{INK};opacity:.5"></span>'
            'Applying</span>'
            f'<h2 style="font-size:{T["h"]}px;line-height:1.1;color:{OX_BLUE};max-width:560px">'
            'Dedicated guidance</h2></div>'
            '<div style="grid-column:8 / span 5;padding-top:66px">'
            + body(lead(sec), T['m'], INK, mb=0) + '</div></div>')
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c">'
            + head.replace('<div class="c g"', '<div class="g"')
            + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:34px">'
            + ''.join(cards) + '</div></div></section>')

# ====================================== beyond the card: 17 to 20 ======
# Drawn after a pass over editorial templates rather than marketing ones.
# What these four share is that none of them is a box. Separation is column,
# measure and whitespace, and each one is a different *density* - which is
# the half of the client note that range alone does not answer. A 12-word
# aside and a 130-word explainer cannot both be a teaser.
#
# Two devices recur and are new to the set:
#   - a kicker above the title, which buys a level of hierarchy for nothing
#     and needs no container to do it;
#   - numerals carrying the sequence instead of rules, boxes or chevrons.
# Oxford ash grey carries the kickers. The brand rule is that secondary
# colours never set text, so the kicker cannot take a tint, and a second
# blue above a blue title just reads as a mistake.

PICKS_IMG = {
    'Undergraduate life at Oxford: A Very Short Introduction':
        'ug-prospectushomepage-teaser-radcamarch.jpg',
    'Reasons to choose Oxford':   'ug-reasonstochooseoxford-banner1-radclif.jpg',
    'Admissions timeline':        'ug-admissionstimeline-teaser-studentssub.jpg',
    'Astrophoria Foundation Year':'ug-afy-teaser-radcliffecamerathroughwind.jpg',
}

# The six stages of the form itself, in the order the page puts them.
FORM_STAGES = ['Online application form', 'Personal statement', 'Academic reference',
               'Education', 'Special circumstances', 'Declaring your disability']


def colhead(t):
    return (f'<h2 style="font-size:{T["l"]}px;line-height:1.15;color:{HEAD};'
            'margin-bottom:30px">' + esc(t) + '</h2>')


def numeral(n):
    return (f'<span style="font-size:{T["xs"]}px;line-height:1.9;font-weight:500;'
            f'letter-spacing:.06em;color:{BLUE};flex:none">{n:02d}</span>')


def sect(lv, head):
    """One h2 section's own paragraphs, by heading."""
    return grab(lv, head)


# ------------------------------------------------ 17 mixed-density band ---
# One section, three columns, three different kinds of thing: a picks list
# with photographs, a numbered index with no images at all, and a single
# captioned photograph. The differentiation is density, not decoration, so
# three promotions sit in one band without any of them reading as the same
# object. This is the one that answers the brief most directly.
#
# The thumbnails are real photographs on purpose. The first draft pulled the
# timeline diagrams, and at 76px those are illegible blue smudges - an image
# that cannot be read at the size it is shown is worse than no image.

def mixed_band():
    picks = kids(grab('l3', 'Looking for a brief overview?', with_kids=True))
    # Was the eight stage titles. K2 below now discloses those eight with their
    # copy, and showing one list twice in a deck is padding, so this column
    # takes the section's own index - which is what an index column is for.
    index = [x['t'] for x in grab('l2', 'Pages in this section') if x['k'] == 'li'][:7]
    photo = grab('l2', 'Come to an Open Day!')

    # No kicker on these rows. The first draft put "Applying" above all four,
    # and a label that never varies is noise with a hierarchy's costume on.
    rows = ''.join(
        '<a href="#" class="grp" style="display:flex;gap:18px;align-items:center;'
        'padding:16px 0;text-decoration:none">'
        f'<img src="img/{PICKS_IMG[it["h"]]}" alt="" style="display:block;width:76px;'
        f'height:76px;flex:none;object-fit:cover;border-radius:{RAD}px">'
        f'<span class="u" style="font-size:{T["m"]}px;line-height:1.3;'
        f'color:{HEAD}">{esc(it["h"])}</span></a>'
        for it in picks)

    items = ''.join(
        '<a href="#" class="grp" style="display:flex;gap:20px;align-items:flex-start;'
        'padding:14px 0;text-decoration:none">' + numeral(i + 1)
        + f'<span class="u" style="font-size:{T["l"]}px;line-height:1.25;color:{HEAD}">'
        f'{esc(t)}</span></a>'
        for i, t in enumerate(index))

    cap = (f'<img src="img/ug-homepage-openday-bunting-uao-jpg-avif.jpg" alt="" '
           'style="display:block;width:100%;aspect-ratio:1;object-fit:cover;'
           f'border-radius:{RAD}px;margin-bottom:20px">'
           + eyebrow('Visiting', INK)
           + f'<p style="font-size:{T["s"]}px;line-height:1.55;color:{INK};'
           f'margin-bottom:18px">{esc(paras(photo)[0])}</p>'
           + link(cta(photo), size=T['s']))

    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c g" '
            'style="align-items:start">'
            '<div style="grid-column:1 / span 3">'
            + colhead('Looking for a brief overview?') + rows + '</div>'
            '<div style="grid-column:5 / span 4">'
            + colhead('Pages in this section') + items + '</div>'
            '<div style="grid-column:10 / span 3">' + cap + '</div>'
            '</div></section>')


# ----------------------------------------------------- 18 lead and stack ---
# One promotion large with its photograph, two small beside it with none.
# Size is the only thing doing the work, and it is the thing the live page
# refuses to use: everything there is rendered at one weight, so nothing can
# be more important than anything else. Two steps of the ladder between the
# lead and the stack, not one - at one step they read as a mistake.

def lead_stack():
    big = grab('l2', 'Why Oxford?')
    # Not 'Access Oxford' in the second slot: pattern 19 promotes that, and two
    # promotions of the same page in one deck is the fault being argued against.
    small = [('Newsletter', 'Support with your application'),
             ('Timeline', 'What you need to do and by when')]

    stack = ''
    for i, (kick, title) in enumerate(small):
        sec = grab('l2', title)
        rule = ('' if i == 0 else
                f'<div style="height:1px;background:{RULE};margin:34px 0"></div>')
        stack += (rule + '<div>' + eyebrow(kick, INK)
                  + f'<h3 style="font-size:{T["l"]}px;line-height:1.2;color:{HEAD};'
                  f'margin-bottom:14px">{esc(title)}</h3>'
                  + f'<p style="font-size:{T["s"]}px;line-height:1.55;color:{INK};'
                  f'margin-bottom:18px">{esc(paras(sec)[0])}</p>'
                  + link(cta(sec), size=T['s']) + '</div>')

    return (f'<section style="background:#fff;padding:{PAD_BIG}px 0"><div class="c g" '
            'style="align-items:start">'
            '<div style="grid-column:1 / span 7">'
            '<img src="img/ug-homepage-whyoxford-ouimages-ianwallma.jpg" alt="" '
            'style="display:block;width:100%;aspect-ratio:16/9;object-fit:cover;'
            f'border-radius:{RAD}px;margin-bottom:34px">'
            + eyebrow('About Oxford', INK)
            + f'<h2 style="font-size:{T["xxl"]}px;line-height:1.1;color:{HEAD};'
            'margin-bottom:22px">Why Oxford?</h2>'
            + body(paras(big)[:1], T['m'], INK, mb=26)
            + link(cta(big), size=T['s']) + '</div>'
            '<div style="grid-column:9 / span 4">' + stack + '</div>'
            '</div></section>')


# ----------------------------------------------------------- 19 in focus ---
# A standing slot rather than another teaser. The numeral and the label give
# the position an identity that survives the content changing, so a reader
# coming back next term recognises it before reading a word - which is
# precisely what a teaser among teasers cannot do.

def in_focus():
    sec = grab('l2', 'Access Oxford')
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c g" '
            'style="align-items:center">'
            '<div style="grid-column:1 / span 5">'
            '<div style="display:flex;align-items:baseline;gap:16px;margin-bottom:30px">'
            f'<span style="font-size:{T["xl"]}px;line-height:1;color:{BLUE}">N° 01</span>'
            f'<span style="font-size:{T["xs"]}px;font-weight:500;letter-spacing:.12em;'
            f'text-transform:uppercase;color:{INK}">In focus</span></div>'
            f'<h2 style="font-size:{T["hh"]}px;line-height:1.05;color:{HEAD};'
            'letter-spacing:-.01em;margin-bottom:26px">Access Oxford</h2>'
            + body(paras(sec), T['m'], INK, 560, mb=30)
            + link(cta(sec), size=T['s']) + '</div>'
            '<div style="grid-column:7 / span 6;margin-right:-66px">'
            '<img src="img/ug-outreachprogrammes-3mbteaser-lecture.jpg" alt="" '
            'style="display:block;width:100%;height:600px;object-fit:cover;'
            f'border-radius:{RAD}px 0 0 {RAD}px"></div>'
            '</div></section>')


# -------------------------------------------------------- 20 stage index ---
# The most content per pixel of anything in the set, and the least ink. Six
# stages of the form, numbered, each with its own line - no thumbnails, no
# rules, no chevrons. Six teasers would run to three screens; this runs to
# half of one, and a reader sees the whole process at once, which is the
# thing they actually came for.
#
# Set in CSS columns, not a two-column grid. A grid fills across, so the eye
# reading down the left-hand column would go 01, 03, 05 - wrong for anything
# numbered. Columns fill downwards, so the left column is 01 to 03.

def stage_index():
    intro = grab('l5', 'Where to begin')
    cells = ''
    for i, title in enumerate(FORM_STAGES):
        sec = grab('l5', title)
        cells += ('<a href="#" class="grp" style="display:flex;gap:22px;'
                  'align-items:flex-start;text-decoration:none;break-inside:avoid;'
                  'margin-bottom:44px">' + numeral(i + 1)
                  + '<span>'
                  f'<span class="u" style="display:block;font-size:{T["l"]}px;'
                  f'line-height:1.2;color:{HEAD};margin-bottom:10px">{esc(title)}</span>'
                  f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
                  f'color:{INK}">{esc(paras(sec)[0])}</span></span></a>')
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c g">'
            '<div style="grid-column:1 / span 10">'
            f'<h2 style="font-size:{T["xl"]}px;line-height:1.2;color:{HEAD};'
            'margin-bottom:18px">Where to begin</h2>'
            + body(paras(intro)[:1], T['m'], INK, 760, mb=52)
            + '<div style="column-count:2;column-gap:72px">' + cells + '</div>'
            '</div></div></section>')


# ================================= teaser variants: T1 to T5 ===========
# The section patterns above change how promotions are arranged. These change
# the promotion itself - the atomic unit the client called overused and
# indistinguishable.
#
# The saved pages carry no pull-quotes and no figures, so there is no raw
# material for a quote teaser or a stat teaser; everything here is built from
# the four ingredients a teaser actually has (photograph, heading, one
# paragraph, link) and differs only in crop, placement, ground, and what it
# chooses to leave out. The same three promotions run through all five, so
# the only variable on screen is the structure.
#
# Headings are deliberately uneven - 11 characters, 15, and 52 - because a
# teaser that only survives short headings is not a pattern, it is a lucky
# screenshot.

TEASERS = [
    ('Let us help', 'ug-stepbystep-teaser-studentfeet-uao-jpg.jpg'),
    ('Choosing Oxford', 'ug-perfectplaces-teaser1-studentsbench-u.jpg'),
    ('Are you interested in a second undergraduate degree?',
     'ug-seconddegree-studentsgardens-ouimages.jpg'),
]


def _tsr(title):
    sec = grab('l3', title)
    return sec, paras(sec)[0], cta(sec)


def _row(cells, cols=3):
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c">'
            f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);'
            'gap:48px;align-items:start">' + ''.join(cells) + '</div></div></section>')


# --------------------------------------------------- T1 as built today ---
# The control. Everything on the live page is this: a white card with a 16:9
# crop on top. Drawn here only so the other four have something to be
# measured against.

def t_today():
    cells = []
    for title, img in TEASERS:
        sec, para, go = _tsr(title)
        cells.append(
            '<a href="#" class="card grp" style="display:block;background:#fff;'
            f'border-radius:{RAD}px;overflow:hidden;text-decoration:none">'
            f'<img src="img/{img}" alt="" style="display:block;width:100%;'
            'aspect-ratio:16/9;object-fit:cover">'
            '<span style="display:block;padding:32px">'
            f'<span class="u" style="display:block;font-size:{T["l"]}px;line-height:1.2;'
            f'color:{HEAD};margin-bottom:14px">{esc(title)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
            f'color:{INK};margin-bottom:20px">{esc(para)}</span>'
            + linkline(go, size=T['s']) + '</span></a>')
    return _row(cells)


# ------------------------------------------------------- T2 landscape ---
# Image beside the words rather than above them, on a small fixed plate so
# the text decides the row height.
#
# Measured, three of these come to 806px against the control's 752, so this
# is not the denser option at three - per item the card grid is marginally
# tighter. What it buys is a list that works at any length and reads in one
# column: eight promotions is eight rows here, where the grid gives three
# across and a ragged third row with a hole in it. Heading leads, every row
# starts at the same x, and nothing has to be padded to match its neighbour.
#
# It does not go in a 3-up row - at a third of the width the plate is a
# stamp and the words are a column two inches wide. The variant changes the
# layout it belongs in, so the board shows it stacked, which is honest.

def t_landscape():
    rows = ''
    for i, (title, img) in enumerate(TEASERS):
        sec, para, go = _tsr(title)
        rows += (
            '<a href="#" class="grp" style="display:grid;'
            'grid-template-columns:220px 1fr;gap:40px;align-items:start;'
            f'padding:28px 0;border-top:1px solid {RULE};text-decoration:none">'
            f'<img src="img/{img}" alt="" style="display:block;width:100%;'
            f'aspect-ratio:3/2;object-fit:cover;border-radius:{RAD}px">'
            '<span>'
            f'<span class="u" style="display:block;font-size:{T["l"]}px;line-height:1.2;'
            f'color:{HEAD};margin-bottom:12px">{esc(title)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
            f'color:{INK};margin-bottom:20px">{esc(para)}</span>'
            + linkline(go, size=T['s']) + '</span></a>')
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c g">'
            '<div style="grid-column:1 / span 9">' + rows + '</div></div></section>')


# -------------------------------------------------------- T3 portrait ---
# A 3:4 crop and no card. Portrait suits people and places, which is most of
# what the Oxford library actually holds, and a row of three tall crops has
# a completely different rhythm from a row of three letterboxes without
# anything else on the page having to change.

def t_portrait():
    cells = []
    for title, img in TEASERS:
        sec, para, go = _tsr(title)
        cells.append(
            '<a href="#" class="grp" style="display:block;text-decoration:none">'
            f'<img src="img/{img}" alt="" style="display:block;width:100%;'
            f'aspect-ratio:3/4;object-fit:cover;border-radius:{RAD}px;margin-bottom:26px">'
            f'<span class="u" style="display:block;font-size:{T["l"]}px;line-height:1.2;'
            f'color:{HEAD};margin-bottom:14px">{esc(title)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
            f'color:{INK};margin-bottom:20px">{esc(para)}</span>'
            + linkline(go, size=T['s']) + '</a>')
    return _row(cells)


# ----------------------------------------------------------- T4 plain ---
# No photograph at all. Half the promotions on the live page are illustrated
# with a stock crop that carries no information - a lecture theatre, a lawn -
# chosen because the component demands an image, not because the picture says
# anything. Where there is no photograph worth using, this is the honest
# answer, and the heading gets to be larger for having the room.

def t_plain():
    cells = []
    for title, img in TEASERS:
        sec, para, go = _tsr(title)
        cells.append(
            '<a href="#" class="grp" style="display:block;text-decoration:none;'
            f'border-top:2px solid {HEAD};padding-top:26px">'
            f'<span class="u" style="display:block;font-size:{T["xl"]}px;line-height:1.15;'
            f'color:{HEAD};margin-bottom:18px">{esc(title)}</span>'
            f'<span style="display:block;font-size:{T["m"]}px;line-height:1.5;'
            f'color:{INK};margin-bottom:24px">{esc(para)}</span>'
            + linkline(go, size=T['s']) + '</a>')
    return _row(cells)


# --------------------------------------------------------- T5 overlay ---
# Words on the photograph. The loudest of the five and the one to ration:
# three of these together shout over each other and nothing is read.
#
# Heading and link only. The first draft carried the paragraph too, and three
# lines of body copy need a scrim solid over nearly half the frame - at which
# point the photograph has stopped being a photograph and the thing is a card
# with a picture stuck on top. So this variant is for promotions whose
# heading can stand on its own, and it is the one constraint that makes it
# work. The scrim is still solid under the type, to 28%: a scrim that starts
# fading under the words puts white type over whatever the picture is doing.

def t_overlay():
    cells = []
    for title, img in TEASERS:
        sec, para, go = _tsr(title)
        cells.append(
            '<a href="#" class="grp" style="position:relative;display:block;'
            f'border-radius:{RAD}px;overflow:hidden;text-decoration:none;'
            'aspect-ratio:3/4">'
            f'<img src="img/{img}" alt="" style="position:absolute;inset:0;width:100%;'
            'height:100%;object-fit:cover">'
            '<span style="position:absolute;inset:0;background:linear-gradient(to top,'
            f'{NAVY_DEEP} 0,{NAVY_DEEP} 28%,rgba(0,33,71,0) 72%)"></span>'
            '<span style="position:absolute;left:0;right:0;bottom:0;padding:34px">'
            f'<span class="u ond" style="display:block;font-size:{T["l"]}px;'
            f'line-height:1.2;color:#fff;margin-bottom:16px">{esc(title)}</span>'
            + linkline(go, size=T['s'], colour='#fff') + '</span></a>')
    return _row(cells)


# ============================== from the Kanso reference: K1, K2 =======
# Two structures taken from kanso.framer.media and translated rather than
# copied. Kanso is monochrome, sets everything in a grotesque, rounds to
# about 16px and leans on pill buttons. Oxford rounds to 8, heads in a serif
# and has one blue. What survives the translation is the structure, which is
# the part worth having.
#
# One thing in the reference does NOT survive: its category chips (Insights,
# Digital Design, Strategy). Those need a taxonomy, and the Oxford pages do
# not expose one - the only real section terms on the page are the "Pages in
# this section" list, which does not map onto these promotions. Inventing
# three category names would be inventing copy, so the chips are left out and
# the gap is worth raising with the client: they are cheap to add and they do
# real work.


def section_header(crumb, count, heading, standfirst, cta_label):
    # standfirst may be None. The reference's is two lines; most Oxford
    # section leads are a full paragraph, and dropping one in here buries
    # the action under eleven lines of type. Where there is no short lead,
    # the heading and the action carry the header on their own.
    """Breadcrumb and a count on one line, the heading under it, the
    standfirst and the action facing each other across the grid.

    Lifted from the reference, where it is doing most of the work: it tells
    you where you are, how much there is, what this is and what to do, before
    a single promotion is drawn. Nothing on the Oxford pages does that job.
    """
    return ('<div style="display:flex;justify-content:space-between;'
            f'align-items:baseline;border-top:1px solid {RULE};padding-top:18px;'
            'margin-bottom:34px">'
            f'<span style="font-size:{T["s"]}px;font-weight:500;color:{HEAD}">'
            f'/ {esc(crumb)}</span>'
            f'<span style="font-size:{T["s"]}px;color:{INK}">({count:02d})</span></div>'
            f'<h2 style="font-size:{T["h"]}px;line-height:1.05;color:{HEAD};'
            'letter-spacing:-.01em;margin-bottom:34px;max-width:1100px">'
            f'{esc(heading)}</h2>'
            '<div style="display:flex;justify-content:space-between;align-items:end;'
            'gap:48px;margin-bottom:60px">'
            + (f'<p style="font-size:{T["m"]}px;line-height:1.5;color:{INK};'
               f'max-width:520px;margin:0">{esc(standfirst)}</p>'
               if standfirst else '<span></span>')
            + pill(cta_label, ground='#fff', ink=HEAD) + '</div>')


# ------------------------------------------------- K1 feature and two ---
# One promotion given half the row as a tall overlay, two beside it at a
# third of the height with their words under the picture. The reference uses
# it for a blog index and it is the right shape for any page that has one
# thing it actually wants read and several it merely wants available.
#
# The two supporting promotions carry no card. Against the feature's solid
# block that is the contrast doing the work - put all three in cards and the
# feature stops being a feature.

def feature_two():
    lead_t = 'Undergraduate life at Oxford: A Very Short Introduction'
    lead_s = grab('l2', lead_t)
    subs = [('For teachers', 'ug-forteachers-botanicgardensteachingses.jpg'),
            ('For parents and families', 'ug-forfamilies-banner-openday-uao-jpg-av.jpg')]
    sup = kids(grab('l3', 'Make sure your support is well-informed', with_kids=True))
    byname = dict((k['h'], k) for k in sup)

    feature = (
        '<a href="#" class="grp" style="position:relative;display:block;'
        f'grid-column:1 / span 6;border-radius:{RAD}px;overflow:hidden;'
        'text-decoration:none;min-height:560px">'
        '<img src="img/ug-cta-colleges-ouimages-ianwallman-jpg.jpg" alt="" '
        'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
        '<span style="position:absolute;inset:0;background:linear-gradient(to top,'
        f'{NAVY_DEEP} 0,{NAVY_DEEP} 34%,rgba(0,33,71,0) 76%)"></span>'
        '<span style="position:absolute;left:0;right:0;bottom:0;padding:48px">'
        f'<span class="u ond" style="display:block;font-size:{T["xl"]}px;'
        f'line-height:1.15;color:#fff;margin-bottom:16px">{esc(lead_t)}</span>'
        f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
        f'color:rgba(255,255,255,.88);margin-bottom:20px;max-width:560px">'
        f'{esc(paras(lead_s)[0])}</span>'
        + linkline(cta(lead_s), size=T['s'], colour='#fff') + '</span></a>')

    cells = ''
    for title, img in subs:
        it = byname[title]
        cells += (
            '<a href="#" class="grp" style="display:block;text-decoration:none">'
            f'<img src="img/{img}" alt="" style="display:block;width:100%;'
            f'aspect-ratio:16/10;object-fit:cover;border-radius:{RAD}px;'
            'margin-bottom:22px">'
            f'<span class="u" style="display:block;font-size:{T["l"]}px;'
            f'line-height:1.2;color:{HEAD};margin-bottom:12px">{esc(title)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;line-height:1.55;'
            f'color:{INK}">{esc(it["p"][0]) if it["p"] else ""}</span></a>')

    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c">'
            + section_header('Applying', 9, 'Make sure your support is well-informed',
                             None, 'Guide for applicants')
            + '<div class="g" style="align-items:stretch">' + feature
            + '<div style="grid-column:8 / span 5;display:grid;gap:48px">'
            + cells + '</div></div></div></section>')


# --------------------------------------------- K2 numbered disclosure ---
# The reference's FAQ: a heading block holding one column while a numbered
# list of panels runs down the other. It suits any long set where the titles
# are the thing being scanned and the copy is only wanted on demand - which
# is exactly the eight admissions stages.
#
# Pattern 13 draws the six stages of the l2 timeline as a rail; this draws
# the eight of the Guide for applicants as a disclosure list. Different
# pages, different lists, different jobs - but if only one of them survives,
# that is a reasonable cut and worth making deliberately.

DISCLOSE_JS = """class Component extends DCLogic {
  constructor() { super(); this.state = { open: 0 }; }
  renderVals() {
    const open = this.state.open;
    const vals = { };
    for (let i = 0; i < 8; i++) {
      vals['on' + i] = open === i;
      vals['sel' + i] = open === i ? 'true' : 'false';
      vals['sign' + i] = open === i ? '\\u2212' : '+';
      vals['pick' + i] = () => this.setState({ open: open === i ? -1 : i });
    }
    return vals;
  }
}"""


def _disclose_rows(live, open_i=0):
    items = kids(grab('l4', 'Every stage explained', with_kids=True))[:8]
    out = ''
    for i, it in enumerate(items):
        body_ = (f'<div style="padding:0 30px 26px 76px;font-size:{T["s"]}px;'
                 f'line-height:1.6;color:{INK};max-width:760px">'
                 f'{esc(it["p"][0]) if it["p"] else ""}</div>')
        head = (f'<span style="font-size:{T["xs"]}px;font-weight:500;color:{BLUE};'
                'width:30px;flex:none">%02d</span>' % (i + 1)
                + f'<span style="flex:1;font-size:{T["m"]}px;line-height:1.3;'
                f'color:{HEAD}">{esc(it["h"])}</span>'
                + f'<span style="font-size:{T["l"]}px;line-height:1;color:{BLUE};'
                'flex:none">%s</span>')
        if live:
            out += ('<div style="background:#fff;border-radius:%dpx;overflow:hidden">'
                    '<button type="button" aria-expanded="{{sel%d}}" onClick="{{pick%d}}" '
                    'style="display:flex;align-items:center;gap:20px;width:100%%;'
                    'border:0;background:none;font-family:inherit;text-align:left;'
                    'cursor:pointer;padding:26px 30px">'
                    % (RAD, i, i) + (head % ('{{sign%d}}' % i)) + '</button>'
                    + '<sc-if value="{{on%d}}" hint-placeholder-val="{{%s}}">'
                    % (i, 'true' if i == 0 else 'false') + body_ + '</sc-if></div>')
        else:
            out += ('<div style="background:#fff;border-radius:%dpx;overflow:hidden">'
                    '<div style="display:flex;align-items:center;gap:20px;'
                    'padding:26px 30px">' % RAD
                    + (head % ('−' if i == open_i else '+')) + '</div>'
                    + (body_ if i == open_i else '') + '</div>')
    return out


def _disclose(live, open_i=0):
    return (f'<section style="background:{GREY};padding:{PAD_BIG}px 0"><div class="c g" '
            'style="align-items:start">'
            '<div style="grid-column:1 / span 4">'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline;'
            f'border-top:1px solid {RULE};padding-top:18px;margin-bottom:30px">'
            f'<span style="font-size:{T["s"]}px;font-weight:500;color:{HEAD}">'
            '/ Guide for applicants</span>'
            f'<span style="font-size:{T["s"]}px;color:{INK}">(08)</span></div>'
            f'<h2 style="font-size:{T["xxl"]}px;line-height:1.1;color:{HEAD};'
            'letter-spacing:-.01em;margin-bottom:24px">Every stage explained</h2>'
            f'<p style="font-size:{T["m"]}px;line-height:1.5;color:{INK};'
            'margin:0 0 32px">'
            + esc(paras(grab('l4', 'Take it step by step'))[0]) + '</p>'
            + pill('Take it step by step', ground='#fff', ink=HEAD) + '</div>'
            '<div style="grid-column:6 / span 7;display:grid;gap:12px">'
            + _disclose_rows(live, open_i) + '</div></div></section>')


def disclosure(open_i=0):
    """Static, for measuring and for looking at. Every row is measured open
    in turn, because the frame has to clear whichever body is longest - cut
    to the collapsed height it clips the moment anyone opens row 4."""
    return _disclose(False, open_i)


def disclosure_live():
    return _disclose(True)


def disclosure_logic():
    return DISCLOSE_JS
