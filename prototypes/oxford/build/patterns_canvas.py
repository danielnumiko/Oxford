"""DISABLED - the promo-patterns page is hand-edited now.

On 7 Dec 2026 Daniel deleted eleven of the sixteen boards, dropped the brief,
gaps and system stickies, and retitled the band "More range - beyond the
card". Re-running this script would lay all sixteen out again and wipe that.

The canvas layout on page `patterns` is his. To change a board, rebuild just
that .dc.html with patterns_build.py and publish the file on its own; leave
canvas.json alone unless he asks for a relayout.
"""
import sys
sys.exit('patterns_canvas.py is disabled: the patterns page is hand-edited. '
         'See the docstring.')

# -*- coding: utf-8 -*-
import io, json, importlib.util

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

B = load('b', 'tools/patterns_build.py')

CJ = 'oxford-canvas/project/canvas.json'
PAGE = 'patterns'
X_STEP, PER_ROW, NOTE_H, BAND_GAP = 2200, 4, 1180, 560

WHY = {
 'pat-1-spotlight': ('green',
  "One per page, for the single thing the page most wants you to do. Full-bleed photograph, "
  "the copy on the dark side of it, one button.\n\n"
  "Nothing else on the ladder is allowed to be this loud, which is the only reason it works. "
  "Two spotlights on a page and you are back where you started.\n\n"
  "For: open days, application deadlines, the one campaign in season."),
 'pat-2-feature': ('gray',
  "The component as built today, drawn unchanged so the rest of the ladder has something to be "
  "measured against. Half image, half text, alternating down the page.\n\n"
  "It is a good pattern. The problem is that it and the teaser grid are currently the only two, "
  "so everything from a 12-word notice to a 130-word explainer ends up in one of them."),
 'pat-3-pinned': ('green',
  "The client asked for pinning. The pinned item does not become a bigger card in the same row "
  "\u2014 it leaves the card altogether and is set straight over a photograph that runs the full "
  "width, with the supporting items floating across it on a stagger.\n\n"
  "Weight is carried by position and depth rather than by column span, so the difference between "
  "the flagship and the rest is obvious at a glance instead of on inspection. The offset also "
  "breaks the horizontal line that makes a row of teasers read as a row of equals.\n\n"
  "The eyebrows are the real section each promotion leads into, taken from the site's own menu, "
  "which is also what tells a reader these three come from three different places.\n\n"
  "Needs a photograph that can take type on one side and white cards on the other, so the "
  "picture choice is doing real work here, not decoration."),
 'pat-4-teasers': ('gray',
  "The other half of the current set, unchanged. Three or four equal cards, each with an image, "
  "a heading, a body and a link.\n\n"
  "It is doing far too much work. On the undergraduate page, nine consecutive blocks use this or "
  "the feature — which is precisely the “overused and indistinguishable” complaint, and why "
  "adding one more variant would not have fixed it."),
 'pat-5-grouped': ('green',
  "Six teasers in a row read as six unrelated things. Inside a named container with its own "
  "ground and an introduction, they read as one offer with six doors — which is what the page "
  "actually means.\n\n"
  "No photographs, so it scales to six or ten items without becoming a wall of images, and the "
  "group heading carries the meaning the cards cannot.\n\n"
  "For: “Dedicated guidance”, “Make sure your support is well-informed”, any set that "
  "belongs together."),
 'pat-6-prose': ('green',
  "The pattern the undergraduate page is missing. Several of its CTA slices carry 100+ words of "
  "explanation and a link: body copy wearing a promo's clothes.\n\n"
  "Given a pattern of its own it stops competing with the real promotions, and the promotions "
  "stop being diluted by it. No image, a single measure, and it reads as what it is — the page "
  "talking rather than selling.\n\n"
  "Heading and link hold a narrow left column; the prose runs beside them at a 68-character "
  "measure. The left column gives the block a composition and keeps the link where the reader "
  "arrives, not stranded at the foot of a wall of text.\n\n"
  "This is the one that would change the undergraduate page most, without a word of copy moving."),
 'pat-7-index': ('green',
  "The lowest weight that still carries an editor's choice. No cards, no images, just titles and "
  "their own one-line summaries on hairlines.\n\n"
  "It lets a page point at eight things without adding eight more boxes — and unlike “Pages "
  "in this section” it is chosen, ordered and introduced by whoever writes the page.\n\n"
  "Each row splits into title and summary columns, so every summary shares one measure. The "
  "chevron follows the title it belongs to rather than parking at the far edge of the row.\n\n"
  "For: “Looking for a brief overview?”, related reading, anything long-tail."),
 'pat-8-notice': ('orange',
  "Time-bound, and the only pattern allowed to interrupt. It is not a card, carries no "
  "photograph and cannot be mistaken for one — which is exactly why it can sit between two "
  "teaser grids and still be seen.\n\n"
  "“Good luck to all shortlisted applicants!” is currently a full teaser with a photograph, "
  "competing with the evergreen content around it. It is a notice. It should look like one.\n\n"
  "The heading sits one step above the body on the type ladder. Set at the same size, a serif "
  "heading reads smaller than the sans beneath it, and the notice loses the hierarchy it needs "
  "to be read first. The icon holds the first column as a margin mark.\n\n"
  "For: deadlines, seasonal messages, service interruptions."),
 'pat-9-editorial': ('green',
  "No card, no band, no equal columns. The heading is the loudest object in the block, the copy "
  "sits in two narrow measures beneath it, and the photograph crosses the gutter and leaves the "
  "page.\n\n"
  "It refuses to sit in a row with anything else, which is the point: once or twice on a long "
  "page it breaks the rhythm that makes everything look alike.\n\n"
  "Needs 80+ words to earn the space. Below that it reads as a mistake."),
 'pat-10-statement': ('green',
  "A promotion made only of type. One real question from the page, set at the hero's own "
  "size, with the answer and the link held off to one side.\n\n"
  "No photograph to source, no crop to get right, and nothing else on the page can be mistaken "
  "for it. The cheapest thing here to build and the hardest to ignore.\n\n"
  "It works because the questions on these pages are genuinely good. With weak copy it would be "
  "embarrassing, so it is a pattern that polices its own use."),
 'pat-11-crest': ('orange',
  "The photograph stops being a rectangle. The University's own mark cuts the window it is seen "
  "through, so the block is recognisably Oxford before a word is read.\n\n"
  "The most brand-dependent idea in the set and the one that needs sign-off first. The mark is "
  "fine linework, so the photograph reads as texture rather than as a picture — that holds at "
  "this size and falls apart smaller.\n\n"
  "Once a page at most, or it stops being a device and becomes wallpaper."),
 'pat-12-duotone': ('green',
  "Differentiation by treatment rather than by layout: the same component twice, under two "
  "colour washes.\n\n"
  "This is the cheapest possible answer to “they all look the same” — no new template, no "
  "new fields, one setting. A page can set a rhythm with it, or mark a strand of content as "
  "belonging together.\n\n"
  "It does hand a colour decision to editors, so it wants a fixed palette of two or three washes "
  "rather than a colour picker \u2014 here Oxford blue and Oxford dusk.\n\n"
  "The scrim under the copy is doing real work. It used to fade out well above the text, which left the heading sitting on bare photograph; it now holds the ground colour solid behind every line."),
 'pat-13-stages': ('green',
  "Some content is a sequence, not a set. Six stages as one object with a spine through it says "
  "“there is an order to this and you are somewhere in it”, which six identical cards cannot "
  "say however they are arranged.\n\n"
  "The undergraduate page currently renders this exact content as a teaser carousel, which "
  "loses the order altogether.\n\n"
  "Stage names and their order are the client's own, taken from the Guide for applicants "
  "section menu."),
 'pat-14-collage': ('orange',
  "Two photographs that refuse to line up, with the copy straddling them. The grid is still "
  "there underneath; the block simply declines to sit inside it.\n\n"
  "Gives long copy somewhere generous to live without becoming a wall of text, and lets the "
  "photography be photography rather than another 3:2 crop.\n\n"
  "The most expensive of the six to make work responsively, and it needs two images that sit "
  "well together. An occasion, not a default."),
 'pat-15-folders': ('green',
  "Working: click a tab, or focus the row and use the arrow keys, and that folder comes forward. Hit Play on the frame to try it.\n\n"
  "Four promotions in the vertical space of one. Each folder owns a shade, and the shade carries from the tab through to the whole panel, so the set is differentiated by construction rather than by an editor remembering to vary something.\n\n"
  "The tab row also states up front how much is behind it, which is the thing a carousel never does. It goes at the 'very long pages' complaint and the 'all the teasers look alike' complaint in one move.\n\n"
  "The cost: three of the four are unseen. That makes it a pattern for promotion, where a reader loses nothing by not clicking, and explicitly not for navigation \u2014 where the client has told us the opposite.\n\n"
  "Each tab is a real button, so it takes focus and fires on Enter and Space. A production build should add roving tabindex so the row is one tab stop rather than four, and fade the panel in on change \u2014 Osmo brings the text up line by line. Worth keeping that restrained: the panel changing colour is already a large movement on a page this long.\n\n"
  "Tab labels are the real section each folder leads into, from the site's own menu; each folder's content is a promotion lifted off the live page. After Osmo's 'Folder Tabs'."),
 'pat-16-know': ('green',
  "The same six-door group as pattern 5, deliberately, so the two can be compared. This one holds four and gives each of them a voice.\n\n"
  "The card splits down the middle instead of stacking a picture on top of text, and each card takes its own ground. That is what does the differentiating \u2014 not the layout, which is identical four times over, so an editor cannot get it wrong.\n\n"
  "Grounds are the University's own secondary palette rather than tints sampled off the live page: Oxford lavender, Oxford sky blue, Oxford dusk and Oxford stone grey. The guidance allows no more than three complementary colours in one piece, so this is three plus a neutral, and it says secondary colours never carry text \u2014 every word here is Oxford blue, which also satisfies 'always use some Oxford blue'.\n\n"
  "Oxford cool grey and shell grey were the obvious third and fourth and both failed: they sit within 1.05:1 of the Oxford off-white the page is set on, so those cards disappeared. Dusk and stone grey hold their edge. Oxford blue on all four grounds clears 6.8:1.\n\n"
  "The empty space under the copy is deliberate and should survive the build. It is what stops four cards in a 2x2 reading as a table, and it is the first thing that gets optimised away. After In Tandem Families."),
}

BRIEF = (
 "What this answers. The client's note says teaser blocks are overused and indistinguishable, "
 "and asks for visual differentiation — background colour, pinning — plus one or two further "
 "variants.\n\n"
 "The problem underneath is not variety for its own sake. It is that every promotion on the page "
 "carries the same weight. A 12-word notice and a 130-word explainer are rendered as the same "
 "object, so nothing can be more important than anything else, and a reader has no way to tell "
 "an aside from the main point.\n\n"
 "So this is a ladder rather than a collection: eight patterns, heaviest first. Two of them "
 "exist today and are drawn unchanged to calibrate the rest. Every word of copy is lifted from "
 "the live pages — nothing rewritten, nothing trimmed.")

GAPS = (
 "Two patterns are deliberately absent.\n\n"
 "A student voice block — portrait, pull quote, attribution — is the obvious ninth and would "
 "sit around weight 3. So would a figures band. Drawing either would mean inventing a quote or a "
 "statistic and attributing it to Oxford, so both need real copy from the client first.\n\n"
 "One thing to settle before any of this is built: is weight an editor's choice per block, or a "
 "property of the content? The first is flexible and will drift back to everything-is-a-teaser "
 "within a year. The second holds its shape and will frustrate people. The honest answer is "
 "probably a short allow-list per content type.")

d = json.load(io.open(CJ, encoding='utf-8'))
heights = json.load(io.open('measure/patterns.json', encoding='utf-8'))

if not any(p['id'] == PAGE for p in d['pages']):
    d['pages'].append({'id': PAGE, 'name': '04 Promo patterns'})
d['boards'] = {k: v for k, v in d['boards'].items() if v.get('page') != PAGE}
d['notes'] = {k: v for k, v in d.get('notes', {}).items() if v.get('page') != PAGE}
d['order'] = [k for k in d['order'] if k in d['boards']]

GROUPS = [(None, B.LADDER),
          ('More range \u2014 beyond the card', B.RANGE)]

y = 0
for heading, items in GROUPS:
    if heading:
        y += 360
        d['notes']['pat-grp-%d' % y] = dict(x=0, y=y - 300, kind='title1',
                                            maxW=(PER_ROW - 1) * X_STEP + 1920,
                                            text=heading, page=PAGE)
        y += 500
    bands = [items[i:i + PER_ROW] for i in range(0, len(items), PER_ROW)]
    for band in bands:
        noteY = y + max(heights[s] for s, _n, _k, _f in band) + 140
        for col, (stem, name, kind, _fn) in enumerate(band):
            x = col * X_STEP
            d['notes']['pat-t-' + stem] = dict(x=x, y=y - 430, kind='title1', maxW=1920,
                                               text=name, page=PAGE)
            f = stem + '.dc.html'
            d['boards'][f] = dict(x=x, y=y, w=1920, h=heights[stem], page=PAGE,
                                  is_interactive=stem in B.LIVE,
                                  title='%s \u00b7 %s' % (name, 'new' if kind == 'new'
                                                          else 'as built today'))
            d['order'].append(f)
            fill, text = WHY[stem]
            d['notes']['pat-n-' + stem] = dict(x=x, y=noteY, w=1920, fill=fill, size='s',
                                               text=text, page=PAGE)
        y = noteY + NOTE_H + BAND_GAP

span = (PER_ROW - 1) * X_STEP + 1920
d['notes']['pat-title'] = dict(x=0, y=-1240, kind='title1', maxW=span, page=PAGE,
    text='Promotional patterns — a ladder of weight')
d['notes']['pat-brief'] = dict(x=0, y=-1020, w=4200, fill='gray', size='s',
                               text=BRIEF, page=PAGE)
d['notes']['pat-system'] = dict(x=2200, y=-1020, w=1920, fill='blue', size='s', page=PAGE,
  text=("The system these are drawn on, taken from the live site rather than invented.\n\n"
        "Type: a 1.25 ratio, 17.6 / 22 / 27.5 / 34.38 / 53.71, measured off the pages. 42.97 "
        "and 67.14 are the two steps above anything the site currently uses, for the patterns "
        "that have to be louder than it. Every size on this page is on that ladder.\n\n"
        "Corners: 8px. The live site rounds 24 of its 27 corners there. Pills stay full.\n\n"
        "Section rhythm: 60px standard, 93px for the four heaviest. Both are the site's own.\n\n"
        "Patterns 2 and 4 are drawn as built today and keep whatever the live page does, on "
        "the ladder or not \u2014 they are a record, not a proposal.\n\n"
        "Every line of text on this page clears WCAG AA against its actual ground, checked in "
        "a browser rather than by eye."))
d['notes']['pat-gaps'] = dict(x=4400, y=-1020, w=1920, fill='orange', size='s',
                              text=GAPS, page=PAGE)

json.dump(d, io.open(CJ, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%d patterns, foot y=%d' % (len(B.LADDER) + len(B.RANGE), y))
