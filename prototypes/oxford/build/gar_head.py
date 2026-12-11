# -*- coding: utf-8 -*-
"""The GAR Phase 2 research project page and project finder.

Rebuilt on the same foundations as the current-state and promo-pattern boards:
the one shared stylesheet (`ox_sheet`), the same class vocabulary, the same
`data-block` annotations tying every section to its Numiko component. Graduate
is reached by one attribute on the wrapper:

    <div data-theme="graduate">

and a teal ground is `.ond`, exactly as the undergraduate boards already mark a
navy one. Colour is never written as a hex here: it comes from the live site's
token layer, so this page and the undergraduate pages differ only in the values
those 32 tokens hold.

Everything else is lifted, not invented. Every word of copy comes off a live
page: the example project, the four other EIT projects in the listing, and the
Find your postgraduate course furniture.

Three things cannot be lifted because they do not exist yet, and all three are
marked UNRESOLVED on the board rather than quietly made up: the reference ID
format, the subject-area taxonomy, and a status colour for a closed project
(the token layer has no "closed" state, so the neutral used here is a
placeholder that needs a real token defined).

Board annotations - the "New" and "Unresolved" tags - are deliberately NOT
themed. They are notes to the reader about the delta, not part of the design,
so they use their own flat colours and must never be mistaken for site tokens.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ox_sheet as S

T, PAD, PAD_BIG, GUTTER = S.T, S.PAD, S.PAD_BIG, S.GUTTER
MEASURE = 1034      # the hero's own text measure, off the live page
RAD_CARD = 11       # the graduate section rounds cards at 11

HELMET = S.helmet()

# board furniture, not design: flat, unthemed, and obviously annotation
ANN_NEW_BG, ANN_NEW_INK = '#1B1B19', '#FFFFFF'
ANN_UNR_INK, ANN_UNR_LINE = '#8A5A00', '#B07D1A'


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def icon(name, size=20, colour='currentColor', style=''):
    p = {
        'chevron-down': '<path d="M5 8l5 5 5-5" fill="none" stroke="CC" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
        'chevron-right': '<path d="M8 5l5 5-5 5" fill="none" stroke="CC" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
        'search': '<circle cx="9" cy="9" r="5.5" fill="none" stroke="CC" stroke-width="2"/><path d="M13 13l4.5 4.5" stroke="CC" stroke-width="2" stroke-linecap="round"/>',
        'arrow-right': '<path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="CC" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    }[name].replace('CC', colour)
    return ('<svg width="%d" height="%d" viewBox="0 0 20 20" aria-hidden="true" style="%s">%s</svg>'
            % (size, size, style, p))


def sec(block, inner, ground=None, dark=False, pad='%dpx 0' % PAD):
    """A page section carrying its component annotation, the way every other
    board on this canvas does."""
    cls = ' class="ond"' if dark else ''
    bg = ('background:%s;' % ground) if ground else ''
    return ('<section%s data-block="%s" style="%spadding:%s">'
            '<div class="c">%s</div></section>' % (cls, esc(block), bg, pad, inner))


def tag(text):
    """The site's own tag component: white on light grounds, #10808E on teal."""
    return '<span class="tag">%s</span>' % esc(text)


def tag_outline(text):
    return ('<span class="tag" style="background:transparent;'
            'color:var(--themed-text);border:1px solid var(--themed-text)">%s</span>'
            % esc(text))


def ann_new(label='New'):
    return ('<span class="tag" style="background:%s;color:%s;border-radius:5px">'
            '%s</span>' % (ANN_NEW_BG, ANN_NEW_INK, esc(label)))


def ann_unresolved(label='Format unresolved'):
    return ('<span class="tag" style="background:#fff;color:%s;'
            'border:1px dashed %s;border-radius:5px">%s</span>'
            % (ANN_UNR_INK, ANN_UNR_LINE, esc(label)))


def crumb(parts):
    out = []
    for i, p in enumerate(parts):
        if i:
            out.append('<span style="opacity:.6;margin:0 10px">'
                       + icon('chevron-right', 13, 'currentColor') + '</span>')
        last = i == len(parts) - 1
        out.append('<span style="%s">%s</span>'
                   % ('opacity:.85' if not last else 'opacity:1', esc(p)))
    # 17.6, which is what the current-state boards set a breadcrumb at.
    return ('<nav style="font-size:%gpx;line-height:1.4;color:var(--themed-text);'
            'display:flex;flex-wrap:wrap;align-items:center">%s</nav>'
            % (T['s'], ''.join(out)))


def measure(inner, w=MEASURE):
    return '<div style="max-width:%dpx">%s</div>' % (w, inner)
