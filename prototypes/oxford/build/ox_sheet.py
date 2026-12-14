# -*- coding: utf-8 -*-
"""The one Oxford stylesheet, with colour lifted out into the live site's own
token layer.

Background. The current-state and promo-pattern boards all carry the same
4766-byte stylesheet, byte for byte, with every colour hard-coded. Reading
ox.ac.uk's aggregated theme CSS shows why that worked: those hard-coded values
ARE the undergraduate token set, inlined by hand. The site declares 32 token
names and gives them four value sets:

    [data-theme=undergraduate] light / dark
    [data-theme=graduate]      light / dark

Same names throughout. Graduate is not a different design, it is the same
components with teal and gold in place of navy and lavender.

So this module emits the identical stylesheet with `var(--token)` in place of
each themed hex, plus the token blocks themselves. A board picks its theme with
one attribute on the wrapper:

    <div data-theme="graduate">   or   <div data-theme="undergraduate">

and a dark ground inside it keeps using the `.ond` class the existing boards
already use, which now re-points the tokens rather than patching one colour.

Four colours stay literal because the site does not theme them: the page grey,
the accordion rule, the focus ring, and the homepage cyan CTA. That last one is
the pair the original sheet's own comment flags as not read off the live site.

Token values: ox.ac.uk aggregated theme CSS, read 11 December 2026.
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
TOKENS = json.load(io.open(os.path.join(HERE, '..', 'tokens', 'ox_tokens.json'),
                           encoding='utf-8'))

# neutrals the live site does not put through the theme layer
GREY  = '#F2F0F0'   # page ground
RULE  = '#C9C9CE'   # accordion hairline
INK   = '#61615F'   # --body happens to be this in both light scopes
FOCUS = '#000'

# the type ladder, measured off the live pages: 1.25 from 17.6 up
T = dict(xs=14.08, s=17.6, m=22, l=27.5, xl=34.38, xxl=42.97, h=53.71, hh=67.14)
# Live's section rhythm is --fl-xl and --fl-2xl exactly. These were 60 and
# 93, which snap_spacing rounded to 66 and 88 on the way out: the rendered
# pages were already right, but anything computed from the constants (the
# crumb's negative margin, which has to cancel the hero's top padding) was
# working from the wrong number.
PAD, PAD_BIG = 66, 88      # the site's two section rhythms
GUTTER, COLGAP = 66, 44    # page padding (--fl-sm-xl), 12-col gap (--fl-lg)
RHYTHM = 66                # section padding top and bottom (--fl-xl), uniform on live



PRIMS = json.load(io.open(os.path.join(HERE, '..', 'tokens', 'ox_primitives.json'),
                          encoding='utf-8'))


def primitive_layer():
    """Oxford's own primitive palette and type scale, as the live site declares
    them: 26 named ramps of 11 steps, and --f-xs..--f-6xl.

    The type steps are fluid on live, interpolating between a min at 320 and a
    max at 1920. These boards are 1920-only artefacts, so the max is written
    out as a fixed value - the figure the live site itself produces at that
    width. Both ends are kept in tokens/ox_primitives.json for the Figma build.
    """
    out = []
    for ramp in sorted(PRIMS['ramps']):
        steps = PRIMS['ramps'][ramp]
        out.append(''.join('--%s-%s:%s;' % (ramp, k, steps[k])
                           for k in sorted(steps, key=int)))
    for name, val in sorted(PRIMS['singles'].items()):
        out.append('%s:%s;' % (name, val))
    for name in sorted(PRIMS['type']):
        d = PRIMS['type'][name]
        if isinstance(d, dict):
            out.append('%s:%gpx;' % (name, d['max']))
    return ':root{' + ''.join(out)[:-1] + '}'


def _block(sel, values):
    return sel + '{' + ''.join('%s:%s;' % kv for kv in sorted(values.items()))[:-1] + '}'



# --- Sitekit / Still Water alias layer -------------------------------------
# The live Oxford names stay the source of truth: they are what the audit
# checks against ox.ac.uk. These aliases let a board be authored in the
# naming the Sitekit forks use (read out of Still Water, file
# mYwZcEQDxd1UzJBfNLATgf, 11 December 2026), so the eventual Figma rebuild
# is a 1:1 table rather than a translation.
#
# Still Water has no equivalent for Oxford's --hero-caption-* family, and
# Oxford has no equivalent for Sitekit's Primary/Secondary button split or
# its Core/Foreground muted. Those are left un-aliased rather than forced.
ALIAS = {
    '--core-default':          '--primary',
    '--core-foreground':       '--themed-text',
    '--core-foreground-strong': '--accent',
    '--core-border':           '--border',
    '--type-heading':          '--heading',
    '--type-body':             '--body',
    '--button-tags-default-bg':   '--tag-background',
    '--button-tags-default-text': '--tag-text',
    '--button-text-link-default-underline': '--link-underline',
}
for _state in ('default', 'hover', 'pressed', 'focus', 'disabled'):
    for _sk, _ox in (('bg', 'background'), ('text', 'text'),
                     ('border', 'border'), ('icon', 'icon')):
        ALIAS['--button-primary-%s-%s' % (_state, _sk)] = \
            '--button-%s-%s' % (_state, _ox)


def alias_block(selectors):
    """Aliases must be declared wherever the live tokens are.

    A custom property holding var(--x) is substituted at computed-value time
    on the element that declares it, and the result inherits. Declared only
    at :root it would freeze to the default theme, so it goes into every
    scope instead.
    """
    body = ''.join('%s:var(%s);' % (k, v) for k, v in sorted(ALIAS.items()))
    return ','.join(selectors) + '{' + body[:-1] + '}'



# Oxford's two spacing scales, both read off the live site.
#   --fl-*  fluid, used for layout rhythm; the value here is the 1920 end,
#           because a board is a fixed 1920 canvas (same reasoning as --f-*).
#   --sp-N  Tailwind's static scale, used for component padding; N is the
#           pixel value, so --sp-14 is 14px (Tailwind's p-3.5).
STATIC = (2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36, 40,
          44, 48, 56, 64, 72, 80, 96, 128)


def spacing_layer():
    out = []
    for name in sorted(PRIMS['spacing'], key=lambda k: PRIMS['spacing'][k]['max']
                       if isinstance(PRIMS['spacing'][k], dict) else -1):
        d = PRIMS['spacing'][name]
        if isinstance(d, dict):
            out.append('%s:%gpx;' % (name, d['max']))
    for n in STATIC:
        out.append('--sp-%d:%dpx;' % (n, n))
    # Oxford declares no radius custom properties; these name the values the
    # live site actually uses, rather than inventing a scale.
    for n in (5, 6, 8, 11):
        out.append('--radius-%d:%dpx;' % (n, n))
    out.append('--radius-pill:999px;')
    return ':root{' + ''.join(out)[:-1] + '}'


def token_layer():
    """The four scopes, written the way the live site writes them.

    `.ond` and `.btn.lav` are carried alongside [data-component-theme=dark]
    because the existing boards already use those two classes to mean exactly
    that: a dark ground, and a button sitting on one.
    """
    out = [primitive_layer(), spacing_layer()]                        # the palette the semantics are drawn from
    out.append(_block(':root', TOKENS['ug_light']))  # default, so unscoped markup still paints
    sel = [':root']
    for theme, light, dark in (('undergraduate', 'ug_light', 'ug_dark'),
                               ('graduate', 'gr_light', 'gr_dark')):
        t = '[data-theme=%s]' % theme
        out.append(_block('%s,%s [data-component-theme=light]' % (t, t), TOKENS[light]))
        out.append(_block('%s [data-component-theme=dark],%s .ond,%s .btn.lav'
                          % (t, t, t), TOKENS[dark]))
        sel.append('%s,%s [data-component-theme=light]' % (t, t))
        sel.append('%s [data-component-theme=dark],%s .ond,%s .btn.lav' % (t, t, t))
    out.append(alias_block(sel))
    return '\n'.join(out)


# The stylesheet itself: the existing 4766-byte sheet with every themed hex
# replaced by its token. Nothing else about it has changed - same selectors,
# same geometry, same transitions, same comments.
BODY = """
/* Oxford serves Tiempos Headline itself rather than from a font service,
   as one @font-face at weight 400 pointing at the Light cut, with headings
   set to 500. Only 400 exists, and 500 against 400 is below the threshold
   at which browsers synthesise bold, so live renders Light plain. Declaring
   it the same way here renders the same thing.
   Live's own stack falls back to sans-serif. The serif fallbacks are kept
   here so a board that cannot reach the file degrades to a serif rather
   than to DM Sans, which would read as a different design rather than a
   missing font. */
@font-face{font-family:"Tiempos Headline";font-weight:400;font-style:normal;
  font-display:swap;src:url("fonts/TiemposHeadline-Light.otf") format("opentype")}
*{box-sizing:border-box}
/* Keylines. Live rules light grounds with #61615F, which it names
   surface-primary-keyline, and dark grounds with white at 10%%. The token
   layer carries neither, and the boards had been drawing rules three
   different ways: a hardcoded #C9C9CE in this sheet, --body at full
   strength on the accordion, and --body at 30%% opacity in the hero. One
   name, defined once per scope, so every rule can say var(--keyline) and
   land correctly on whichever ground it sits on. */
:root{--keyline:#61615F}
[data-component-theme=dark],.ond{--keyline:rgba(255,255,255,.1)}
body{margin:0;background:%(GREY)s;color:%(INK)s;font-family:"DM Sans",Helvetica,Arial,sans-serif;font-size:22px;line-height:1.2;-webkit-font-smoothing:antialiased}
h1,h2,h3,h4{font-family:"Tiempos Headline","Source Serif 4",Georgia,serif;font-weight:500;margin:0;line-height:1.2}
p{margin:0 0 var(--sp-28)}
a{color:var(--themed-text)}
svg{display:inline-block;vertical-align:middle}
.c{max-width:1920px;margin:0 auto;padding:0 %(GUTTER)spx}
.g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:%(COLGAP)spx}
.btn{display:inline-flex;align-items:center;gap:var(--fl-2xs);background:var(--button-default-background);color:var(--button-default-text);font-family:inherit;font-size:17.6px;font-weight:500;line-height:1.2;padding:22px;text-decoration:none;border:0;border-radius:6px}
.btn>span{display:inline-flex;line-height:0}
.btn.out{background:transparent;border:2px solid var(--button-default-border);color:var(--button-default-background)}
.wm{position:relative;overflow:hidden}
.wm>*{position:relative;z-index:1}
.wm::before{content:"";position:absolute;left:50%%;top:50%%;width:1725px;height:1725px;transform:translate(-50%%,-50%%);background:url(img/logo-overlay.svg) center/contain no-repeat;opacity:.45;z-index:0;pointer-events:none}
.lnk{display:inline-flex;align-items:center;gap:var(--sp-12);color:var(--themed-text);font-size:17.6px;line-height:1.2;font-weight:500;text-decoration:none}

/* --- interaction ------------------------------------------------------
   Lifted from the live site's own rules. Links paint a 2px bar that wipes
   in from the left over 300ms instead of using text-decoration; buttons
   move to their hover token over 200ms; focus-visible is a 4px black ring
   inside a 2px white outline. The light/dark split is no longer written
   out by hand: `.ond` re-points the tokens, so one rule serves both. */
a{text-decoration:none}
a:hover,a:focus-visible{text-decoration:none}
.u{--ul-w:0;--ul-c:var(--link-underline);background-image:linear-gradient(to right,var(--ul-c),var(--ul-c));background-position:0 100%%;background-repeat:no-repeat;background-size:var(--ul-w) 2px;text-decoration:none;transition:background-size .3s cubic-bezier(.4,0,.2,1),color .3s}
.u:hover,a:hover .u,.grp:hover .u,summary:hover .u,label:hover .u{--ul-w:100%%}
.bd a,.prose a{--ul-w:100%%}        /* body copy arrives underlined ... */
.bd a:hover,.prose a:hover{--ul-w:0}  /* ... and retracts on hover */
:focus-visible{outline:2px solid #fff;outline-offset:0;box-shadow:0 0 0 4px %(FOCUS)s}
.grp,.card,label.tog{cursor:pointer}
.card{display:block;color:inherit;text-decoration:none}

.btn{transition:background-color .2s,color .2s,box-shadow .2s,border-color .2s;cursor:pointer}
.btn:hover{background:var(--button-hover-background);color:var(--button-hover-text)}
.btn:active{background:var(--button-pressed-background);box-shadow:0 0 0 2px var(--button-pressed-border)}
.btn.out:hover{background:transparent;color:var(--button-hover-background);border-color:var(--button-hover-border)}
.btn.out:active{box-shadow:0 0 0 2px var(--button-pressed-border)}
/* Accordion disclosure, done with a checkbox rather than script so it works
   wherever the board is rendered. An item opens on its own; Expand all is
   scoped to its panel with :has, so two accordions on a page stay apart. */
.acc-x{position:absolute;opacity:0;width:0;height:0;pointer-events:none}
.acc-h{display:flex;justify-content:space-between;align-items:center;gap:22px;cursor:pointer}
.acc-c{display:inline-flex;flex:none;line-height:0;transition:transform .15s ease}
.acc-b{display:none}
.acc-t:checked ~ .acc-b{display:block}
.acc-t:checked ~ h3 .acc-c{transform:rotate(180deg)}
.g:has(.xa:checked) .acc-b{display:block}
.g:has(.xa:checked) .acc-c{transform:rotate(180deg)}
.xa-h{display:inline-flex;align-items:center;gap:14px;cursor:pointer}
.xa-track{width:39px;height:23px;border-radius:999px;background:var(--white);border:1px solid var(--body);display:inline-flex;align-items:center;padding:2px}
.acc-k{width:17px;height:17px;border-radius:999px;background:var(--accent);transition:transform .15s ease}
.xa:checked ~ .xa-track .acc-k{transform:translateX(16px)}
.btn.dis,.btn.dis:hover,.btn.dis:active{background:var(--button-disabled-background);color:var(--button-disabled-text);box-shadow:none;cursor:not-allowed;pointer-events:none}
.btn.dis>span{color:var(--button-disabled-icon)}
.btn.out.dis,.btn.out.dis:hover{background:transparent;border-color:var(--button-disabled-border);color:var(--button-disabled-text)}
.btn[disabled],.btn.off{background:var(--button-disabled-background);color:var(--button-disabled-text);border-color:var(--button-disabled-border);cursor:not-allowed}
.btn[disabled]:hover,.btn.off:hover{background:var(--button-disabled-background);color:var(--button-disabled-text)}
:root{--cy-bg:#26D2FF;--cy-bg-hover:#0083FF;--cy-ink:#002147;--cy-ring:#0059E6}
/* the homepage's cyan CTA. Read off the live site: these are the default
   theme's dark-scope button tokens, which the site's own header and footer
   run. They were previously guessed at; they are not guessed at now. */
.btn.cy{background:var(--cy-bg);color:var(--cy-ink)}
.btn.cy:hover,.btn.cy:active{background:var(--cy-bg-hover);color:var(--cy-ink)}
.btn.cy:active{box-shadow:0 0 0 2px var(--cy-ring)}

/* round icon buttons: footer socials, carousel next */
.sq{background:var(--button-default-background);color:var(--button-default-text);cursor:pointer;transition:background-color .2s,color .2s,box-shadow .2s}
.sq:hover{background:var(--button-hover-background)}
.sq:active{background:var(--button-pressed-background);box-shadow:0 0 0 2px var(--button-pressed-border)}
.sq.off{background:var(--button-disabled-background);color:var(--button-disabled-text);cursor:not-allowed}
.sq.off:hover,.sq.off:active{background:var(--button-disabled-background);box-shadow:none}

/* the search field takes a ring on hover and focus */
.fld{transition:box-shadow .2s;cursor:text}
.fld:hover,.fld:focus-within{box-shadow:0 0 0 2px var(--accent)}

/* tags / pills: the site's own tag tokens. The light scope's tag ground is
   white, so the border token is what keeps it visible on a white card. */
.tag{display:inline-flex;align-items:center;gap:var(--sp-8);background:var(--tag-background);color:var(--tag-text);border:1px solid var(--border);font-size:14.08px;font-weight:500;line-height:1.2;padding:var(--fl-3xs) var(--fl-2xs);border-radius:5px}

details{border-bottom:1px solid var(--keyline)}
details:first-of-type{border-top:1px solid var(--keyline)}
details>summary{list-style:none;cursor:pointer;padding:var(--fl-sm) 0;font-size:22px;font-weight:500;line-height:1.2;color:var(--accent);display:flex;justify-content:space-between;align-items:center;gap:var(--fl-md)}
details>summary::-webkit-details-marker{display:none}
details>summary .ch{transition:transform .3s cubic-bezier(.4,0,.2,1)}
details[open]>summary .ch{transform:rotate(180deg)}
details .bd{padding:3px 0 33px;font-size:22px}
ol.steps{margin:0 0 var(--fl-md);padding:0;list-style:none;counter-reset:s}
ol.steps li{counter-increment:s;margin-bottom:var(--fl-sm)}
ol.steps li::before{content:counter(s) ". ";color:var(--accent);font-weight:500}
ul.bul{margin:0 0 var(--fl-md);padding-left:var(--fl-md)}
ul.bul li{margin-bottom:var(--sp-16)}
""" % dict(GREY=GREY, INK=INK, RULE=RULE, FOCUS=FOCUS,
           GUTTER=GUTTER, COLGAP=COLGAP)

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
         'family=DM+Sans:wght@400;500&family=Source+Serif+4:opsz,wght@'
         '8..60,300;8..60,400&display=swap">')


def helmet():
    return '<helmet>\n%s\n<style>\n%s\n%s</style>\n</helmet>' % (
        FONTS, token_layer(), BODY)


def tok(scope, name):
    """A token's literal value, for the places a board needs the hex itself
    (inline styles, and the contrast audit)."""
    return TOKENS[scope][name]


if __name__ == '__main__':
    h = helmet()
    print('helmet %d chars, token layer %d chars' % (len(h), len(token_layer())))
