# -*- coding: utf-8 -*-
"""Site chrome shared by the boards on this canvas.

The footer is read straight out of the saved homepage board at build time
rather than copied into this file, so there is one footer on the canvas and
every board points at the same markup. It is already fully tokenised and
uses only the shared classes, so it drops into any board unchanged.

The header is rebuilt rather than lifted, because the homepage one is the
wrong variant: it sits transparent over a photo hero, and the undergraduate
interior pages paint it royal blue. Measured on the live graduate research
project page at 1920, the graduate header is teal #15616D, which is what
var(--primary) resolves to inside .ond in the graduate theme, so the band
comes from the token and follows the theme rather than being painted in.

Measured on live at 1920:
  band 132 high, logo 88x87 at x=66
  nav links DM Sans 17.6/400 in --themed-text, 22 apart
  68 between the nav and Search, 22 between Search and Menu
  Search and Menu 17.6/500 with 22x22 icons, 5.5 gap
"""

import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HOMEPAGE = os.path.join(os.path.dirname(HERE), 'oxford-canvas', 'project',
                        'Main.dc.html')

# the two icons live's header uses, at the size it draws them
_SEARCH = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" '
           'focusable="false" style="flex:none"><path d="M19.6 21L13.3 14.7C12.8 '
           '15.1 12.225 15.4167 11.575 15.65C10.925 15.8833 10.2333 16 9.5 '
           '16C7.68333 16 6.14583 15.3708 4.8875 14.1125C3.62917 12.8542 3 '
           '11.3167 3 9.5C3 7.68333 3.62917 6.14583 4.8875 4.8875C6.14583 '
           '3.62917 7.68333 3 9.5 3C11.3167 3 12.8542 3.62917 14.1125 '
           '4.8875C15.3708 6.14583 16 7.68333 16 9.5C16 10.2333 15.8833 10.925 '
           '15.65 11.575C15.4167 12.225 15.1 12.8 14.7 13.3L21 19.6L19.6 21ZM9.5 '
           '14C10.75 14 11.8125 13.5625 12.6875 12.6875C13.5625 11.8125 14 10.75 '
           '14 9.5C14 8.25 13.5625 7.1875 12.6875 6.3125C11.8125 5.4375 10.75 5 '
           '9.5 5C8.25 5 7.1875 5.4375 6.3125 6.3125C5.4375 7.1875 5 8.25 5 '
           '9.5C5 10.75 5.4375 11.8125 6.3125 12.6875C7.1875 13.5625 8.25 14 9.5 '
           '14Z" fill="currentColor"/></svg>')
_MENU = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" '
         'focusable="false" style="flex:none"><path d="M3 18V16H21V18H3ZM3 '
         '13V11H21V13H3ZM3 8V6H21V8H3Z" fill="currentColor"/></svg>')

_LINK = ('<a href="#" class="u ond" style="color:var(--themed-text);'
         'font-size:17.6px;font-weight:400">%s</a>')
# Live puts Search and Menu together in ONE box, 226x46: a keyline at a 5px
# radius, 11x22 of padding, 22 between the two controls and 11 between each
# label and its icon. The icons are gold, the labels cream.
_CTRL = ('<span style="display:inline-flex;align-items:center;gap:11px;'
         'font-size:17.6px;font-weight:500;color:var(--themed-text);'
         'cursor:pointer">%s'
         '<span style="display:inline-flex;color:var(--accent)">%s</span>'
         '</span>')
_CTRL_BOX = ('<div style="display:inline-flex;align-items:center;gap:22px;'
             'background:var(--primary);border:1px solid var(--keyline);'
             'border-radius:5px;padding:11px 22px">%s</div>')


def header():
    """The site header as the live graduate pages draw it.

    Sits inside the board's data-theme wrapper and carries .ond itself, so
    the band and its text both come from the graduate dark scope: teal
    ground, cream text. On a differently themed page the same markup
    repaints without being touched.
    """
    return (
        '<header class="ond" data-block="Header region|'
        'numiko:search-dropdown + numiko:menu-drilldown" '
        # live closes the header band with a keyline before the crumb
        'style="background:var(--primary);'
        'border-bottom:1px solid var(--keyline)">'
        '<div class="c" style="display:flex;align-items:center;'
        'justify-content:space-between;height:132px">'
        '<a href="#" style="flex:none">'
        '<img src="img/oxford-logo.svg" alt="University of Oxford" '
        'width="88" height="87" style="display:block;width:88px;height:87px">'
        '</a>'
        '<div style="display:flex;align-items:center;gap:68px">'
        # live boxes the header links: 1px keyline all round at a 5px
        # radius, 302x45 with 22 between them
        '<nav aria-label="Primary" style="display:flex;align-items:center;'
        'gap:22px;border:1px solid var(--keyline);border-radius:5px;'
        'padding:11px 16.5px">'
        + ''.join(_LINK % t for t in ('Admissions', 'News', 'Research')) +
        '</nav>'
        + (_CTRL_BOX % ((_CTRL % ('Search', _SEARCH))
                        + (_CTRL % ('Menu', _MENU)))) +
        '</div></div></header>')


def footer():
    """The university footer, read out of the saved homepage board.

    Site wide and identical on the graduate pages (checked against live:
    white ground, Oxford blue text). It carries no raw colours and no
    classes beyond the shared sheet, so it needs nothing else to render.
    """
    s = io.open(HOMEPAGE, encoding='utf-8').read()
    start = s.index('<footer')
    end = s.index('</footer>') + len('</footer>')
    f = s[start:end]
    stray = re.findall(r'#[0-9a-fA-F]{3,6}\b', f)
    assert not stray, 'footer carries raw colours: %s' % stray[:5]
    # The saved boards all read "Visitors/tourists"; live capitalises the T.
    # Corrected here rather than in the saved boards, so this task does not
    # rewrite 21 current-state files over one letter. The same slip is still
    # on those boards if they are ever swept.
    return f.replace('Visitors/tourists', 'Visitors/Tourists')
