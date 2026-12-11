# -*- coding: utf-8 -*-
"""Snap sampled colours to the live tokens, and correct the cyan CTA.

Five values across the boards sit 1-3 away from a published token, which is
what sampling off a screenshot does. Two more - the cyan CTA's default and
hover - were never read off the site at all; the stylesheet's own comment said
so. The default theme's dark scope, which the live header and footer run,
carries all of them, so they can now be taken rather than guessed.
"""
import io, os, re, sys

BOARDS = sys.argv[1]

SNAP = {                     # sampled -> published token value
    '25D2FF': '26D2FF',      # default_dark --button-default-background
    '02244A': '002147',      # default_dark --primary
    'DFEDF9': 'E0EDF9',      # default_dark --heading
    'F2D25F': 'F2D25E',      # gr_dark --accent
    'F7F6F5': 'F6F6F5',      # gr_dark --body
    '00B6E8': '0083FF',      # default_dark --button-hover-background
}

OLD_RULES = (
    '.btn.cy{background:#25D2FF;color:#002147}\n'
    '.btn.cy:hover{background:#00B6E8;color:#002147}\n'
    '.btn.cy:active{background:#00B6E8;box-shadow:0 0 0 2px #fff}')
NEW_RULES = (
    '.btn.cy{background:var(--cy-bg);color:var(--cy-ink)}\n'
    '.btn.cy:hover,.btn.cy:active{background:var(--cy-bg-hover);color:var(--cy-ink)}\n'
    '.btn.cy:active{box-shadow:0 0 0 2px var(--cy-ring)}')
# the default theme's dark scope, declared once so the cyan is a token here too
CY_VARS = (':root{--cy-bg:#26D2FF;--cy-bg-hover:#0083FF;--cy-ink:#002147;'
           '--cy-ring:#0059E6}\n')

OLD_COMMENTS = [
    """/* the homepage's cyan CTA. There is no saved homepage archive, so this is the
   one hover pair not read off the live site: it follows the same darkening
   step the measured pairs use. */""",
    """/* the homepage's cyan CTA. There is no saved homepage archive, so this is the
   one pair not read off the live site, and the one colour the token layer
   does not carry: it follows the same darkening step the measured pairs use. */""",
]
NEW_COMMENT = """/* the homepage's cyan CTA. Read off the live site: these are the default
   theme's dark-scope button tokens, which the site's own header and footer
   run. They were previously guessed at; they are not guessed at now. */"""

changed = 0
for f in sorted(os.listdir(BOARDS)):
    if not f.endswith('.dc.html'):
        continue
    p = os.path.join(BOARDS, f)
    s = orig = io.open(p, encoding='utf-8').read()

    if OLD_RULES in s:
        s = s.replace(OLD_RULES, NEW_RULES)
        for c in OLD_COMMENTS:
            if c in s:
                s = s.replace(c, CY_VARS + NEW_COMMENT)
                break
        else:
            raise AssertionError('cyan rules found but no known comment in ' + f)

    for a, b in SNAP.items():
        s = re.sub('#' + a, '#' + b, s, flags=re.I)

    if s != orig:
        io.open(p, 'w', encoding='utf-8').write(s)
        changed += 1

print('boards rewritten: %d' % changed)
