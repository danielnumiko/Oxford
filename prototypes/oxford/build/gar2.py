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
import ox_chrome as chrome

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
        'time': '<circle cx="10" cy="10" r="7.5" fill="none" stroke="CC" stroke-width="1.6"/><path d="M10 5.5V10l3 2" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        'calendar': '<rect x="2.75" y="4" width="14.5" height="13.25" rx="1.5" fill="none" stroke="CC" stroke-width="1.6"/><path d="M2.75 8h14.5M6.5 2.75v2.5M13.5 2.75v2.5" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round"/>',
        'person': '<circle cx="10" cy="7" r="3.25" fill="none" stroke="CC" stroke-width="1.6"/><path d="M4 16.5c0-3 2.7-4.75 6-4.75s6 1.75 6 4.75" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round"/>',
        'funding': '<circle cx="10" cy="10" r="7.5" fill="none" stroke="CC" stroke-width="1.6"/><path d="M12.2 7.9a2.4 2.4 0 00-4.3 1.5v3.1c0 1-.4 1.6-1.1 2.1h6.5M7 11.4h4" fill="none" stroke="CC" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
        'close': '<path d="M5.5 5.5l9 9M14.5 5.5l-9 9" fill="none" stroke="CC" stroke-width="2" stroke-linecap="round"/>',
        'book': '<path d="M3.5 4.5h5.1c.8 0 1.4.6 1.4 1.4v10c0-.8-.6-1.4-1.4-1.4H3.5zM16.5 4.5h-5.1c-.8 0-1.4.6-1.4 1.4v10c0-.8.6-1.4 1.4-1.4h5.1z" fill="none" stroke="CC" stroke-width="1.6" stroke-linejoin="round"/>',
        'tag': '<path d="M10.2 2.8H17v6.8l-7.4 7.4a1.4 1.4 0 01-2 0l-4.8-4.8a1.4 1.4 0 010-2z" fill="none" stroke="CC" stroke-width="1.6" stroke-linejoin="round"/><circle cx="13.5" cy="6.3" r="1.05" fill="CC"/>',
        'collection': '<path d="M10 2.6l7 3.6-7 3.6-7-3.6z" fill="none" stroke="CC" stroke-width="1.6" stroke-linejoin="round"/><path d="M3 10.2l7 3.6 7-3.6M3 13.9l7 3.6 7-3.6" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        'hash': '<path d="M7.6 3l-1.6 14M14.4 3l-1.6 14M3.2 7.2h13.6M2.6 12.8h13.6" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round"/>',
        'people': '<circle cx="7.6" cy="7" r="2.9" fill="none" stroke="CC" stroke-width="1.6"/><path d="M2.2 16.4c0-2.7 2.4-4.3 5.4-4.3s5.4 1.6 5.4 4.3" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round"/><path d="M13.4 4.6a2.9 2.9 0 010 5.6M14.6 12.4c2.1.4 3.4 1.8 3.4 4" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round"/>',
        'hourglass': '<path d="M5.5 2.8h9M5.5 17.2h9M6.6 2.8v3.1c0 1.9 3.4 2.7 3.4 4.1s-3.4 2.2-3.4 4.1v3.1M13.4 2.8v3.1c0 1.9-3.4 2.7-3.4 4.1s3.4 2.2 3.4 4.1v3.1" fill="none" stroke="CC" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        'info': '<circle cx="10" cy="10" r="7.5" fill="none" stroke="CC" stroke-width="1.6"/><path d="M10 9.25v4.25" fill="none" stroke="CC" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="6.4" r="1" fill="CC"/>',
        'language': '<circle cx="10" cy="10" r="7.5" fill="none" stroke="CC" stroke-width="1.6"/><path d="M2.5 10h15M10 2.5c2 2.2 3 4.8 3 7.5s-1 5.3-3 7.5c-2-2.2-3-4.8-3-7.5s1-5.3 3-7.5z" fill="none" stroke="CC" stroke-width="1.6" stroke-linejoin="round"/>',
    }[name].replace('CC', colour)
    return ('<svg width="%d" height="%d" viewBox="0 0 20 20" aria-hidden="true" style="%s">%s</svg>'
            % (size, size, style, p))


def sec(block, inner, ground=None, dark=False, pad='%dpx 0' % PAD,
        crest=False, extra=''):
    """A page section carrying its component annotation, the way every other
    board on this canvas does.

    crest draws the Oxford logo overlay the live site puts behind this part of
    the page: the same asset, the same two blend modes and the same third of
    the way in from the left. Live fixes it to the viewport; a board is one
    long static page, so here it is absolute within the section."""
    cls = ' class="ond"' if dark else ''
    bg = ('background:%s;' % ground) if ground else ''
    mark = ('<div style="position:absolute;left:33.333%;top:-5%;width:1280px;'
            'mix-blend-mode:overlay;opacity:.33;z-index:0;pointer-events:none">'
            '<img src="logo-overlay.svg" alt="" style="display:block;width:100%;'
            'height:auto;mix-blend-mode:plus-lighter"></div>') if crest else ''
    pos = 'position:relative;overflow:hidden;' if crest else ''
    inner = ('<div class="c" style="position:relative;z-index:1">%s</div>' % inner
             if crest else '<div class="c">%s</div>' % inner)
    return ('<section%s data-block="%s" style="%s%s%spadding:%s">%s%s</section>'
            % (cls, esc(block), pos, bg, extra, pad, mark, inner))


def grey_region(inner):
    """Everything below the hero on one grey ground with the crest behind it.

    Live runs its course page this way: below the hero nothing paints a band
    at all, so the page grey shows through (#F2F0F0, our --off-white-100),
    with the crest fixed to the viewport at a third from the left, 1280 wide,
    pulled up 5%, at 33% on overlay and behind everything. The blocks then
    sit on top of it.

    A board is one long static page with no viewport to fix to, so the crest
    is absolute and this region is what it spans. It replaces the per-section
    crest, which clipped the mark to one block and left the promo below it
    sitting on its own ground rather than on the page.
    """
    return ('<div style="position:relative;overflow:hidden;'
            'background:' + GREY_GROUND + ';">'
            '<div style="position:absolute;left:33.333%;top:-5%;width:1280px;'
            'mix-blend-mode:overlay;opacity:.33;z-index:0;pointer-events:none">'
            '<img src="logo-overlay.svg" alt="" style="display:block;'
            'width:100%;height:auto;mix-blend-mode:plus-lighter"></div>'
            '<div style="position:relative;z-index:1">' + inner + '</div>'
            '</div>')


def tag(text):
    """The site's own tag component: white on light grounds, #10808E on teal."""
    return '<span class="tag">%s</span>' % esc(text)


def tag_status(text):
    """Live's status chip: gold outline, gold text, nothing behind it.

    It does the same job in three places on these pages, and live uses one
    component for all three: the eyebrow above the page title, and Open on
    each mode card. The sheet's .tag is Sitekit's own filled tag and paints
    differently, so this is the one that answers to live.
    """
    return (f'<span style="display:inline-flex;align-items:center;flex:none;'
            f'font-size:{T["xs"]}px;font-weight:500;line-height:1.2;'
            'color:var(--accent);border:1px solid var(--accent);'
            'border-radius:5px;padding:5.5px 11px">%s</span>' % esc(text))


def tag_outline(text):
    return ('<span class="tag" style="background:transparent;'
            'color:var(--themed-text);border:1px solid var(--themed-text)">%s</span>'
            % esc(text))


def tag_outline_link(text, href):
    """An outline chip that goes somewhere.

    The project collection was named twice in the hero, once as a chip and
    once as a field, and only the field was a link. Putting the link on the
    chip lets the field go without losing the route to the collection page.
    """
    return ('<a class="tag" href="%s" style="background:transparent;'
            'color:var(--themed-text);border:1px solid var(--themed-text);'
            'text-decoration:none">%s</a>' % (href, esc(text)))


def ann_new(label='New'):
    """Annotations are off: these boards show only what the front end shows.
    The call sites stay in place so the marked-up version can be rebuilt by
    returning the tag again."""
    return ''


def ann_unresolved(label='Format unresolved'):
    return ''


def crumb(parts):
    """A part is a label, or (label, board) to point it at another board.

    The current-state boards on this canvas already link to one another this
    way, so the journey hops are the same mechanism, not a new one.
    """
    out = []
    for i, part in enumerate(parts):
        label, dest = part if isinstance(part, tuple) else (part, None)
        if i:
            out.append('<span style="opacity:.6;margin:0 10px">'
                       + icon('chevron-right', 13, 'currentColor') + '</span>')
        last = i == len(parts) - 1
        body = esc(label)
        if dest:
            body = ('<a href="%s" class="u ond" style="color:inherit">'
                    '%s</a>' % (dest, body))
        out.append('<span style="%s">%s</span>'
                   % ('opacity:.85;font-weight:500' if not last
                      else 'opacity:1', body))
    # 17.6, which is what the current-state boards set a breadcrumb at.
    # The crumb is a strip of its own between the header and the hero, so
    # it sits flush under the header rather than inside the hero's top
    # padding: the negative top margin cancels that padding, and the side
    # margins take its rule out to the band's full width. The bottom margin
    # then puts that padding back underneath, because the band's own 66 is
    # what live leaves between the crumb and the first thing in the hero.
    # The rule above the crumb is the header's own bottom keyline, so the
    # crumb carries only one, on the underside.
    return ('<nav style="font-size:%gpx;color:var(--themed-text);'
            'display:flex;flex-wrap:wrap;align-items:center;'
            'margin:calc(var(--fl-xl) * -1) -%dpx var(--fl-xl);'
            'padding:11px %dpx;'
            'border-bottom:1px solid var(--keyline)">%s</nav>'
            % (T['s'], GUTTER, GUTTER, ''.join(out)))


def measure(inner, w=MEASURE):
    return '<div style="max-width:%dpx">%s</div>' % (w, inner)
P = dict(
    title='Virome metagenomics from clinical samples',
    summary=("Contribute to EIT's Pathogen Program, transforming how the world "
             "understands and responds to infectious disease, as a Graduate "
             "Ellison Scholar."),
    course='DPhil in Biology',
    # real Oxford course titles, used only to test the stacked treatment
    courses_demo=('DPhil in Biology',
                  'DPhil in Clinical Medicine',
                  'DPhil in Physiology, Anatomy and Genetics'),
    sup_eit="Professor Justin O'Grady and Dr Vicky Enne",
    sup_ox='Professor Aris Katzourakis',
    funding_status='Fully funded',
    funding_text=("If you are successful applicant who is offered a place on this "
                  "project, you will be offered a fully-funded scholarship, covering "
                  "all course fees for the duration of your course and a living "
                  "stipend. This project is funded by Ellison Institute of "
                  "Technology (EIT)."),
    places='Tbc',
    mode='Full time: 3-4 years',
    entry='2027-28',
    deadline='5pm UK time on Tuesday 1 December 2026',
    collection='Ellison Institute of Technology',
    subject='Biology',
    ref='BIOL-2027-0012',
)

P_DESC = [
    ("This joint DPhil studentship, based between the Department of Biology at the "
     "University of Oxford and the Ellison Institute of Technology (EIT) Pathogen "
     "Program, will focus on metagenomic analysis of clinical samples. The project "
     "will involve developing and applying computational approaches to virome "
     "metagenomic data from patient cohorts to investigate the diversity, evolution "
     "and impact of viruses."),
    ("Viruses are the most abundant biological entities on Earth, yet much of the "
     "global virome remains uncharacterised. Similarly, the virome of the microcosm "
     "present even within a single clinical sample, and its biological consequences, "
     "are not well understood. Advances in metagenomic sequencing technology have "
     "made it possible to detect viruses directly from complex samples in an "
     "unbiased way (3,4). This creates new opportunities to discover previously "
     "unknown viruses, understand the diversity of circulating viruses, and "
     "understand their biological roles."),
    ("The student will generate and analyse virome metagenomic datasets from "
     "clinical respiratory samples to identify and characterise circulating viruses, "
     "including retroviruses as well as a broad range of RNA and DNA viruses. A "
     "central component of the project will be the development, evaluation and "
     "application of computational workflows for viral sequence detection, genome "
     "assembly, taxonomic classification and evolutionary analysis."),
]

P_SKILLS_REQ = ['Critical thinking and problem solving',
                'Good general background in biology and/or virology',
                'Basic molecular biology laboratory skills in the life sciences field',
                'Basic skills in computational biology',
                'Good communication skills']

P_SKILLS_DEV = ['Advanced understanding of viral evolution',
                'Advanced computational biology skills',
                'Metagenomic analysis',
                'Molecular biology skills such as nucleic acid extraction, '
                'amplification and sequencing']

P_READING = [
    ('Markov, P.V., Ghafari, M., Beer, M. et al. The evolution of SARS-CoV-2. '
     'Nat Rev Microbiol 21, 361-379 (2023).'),
    ('Katzourakis A, Gifford RJ (2010) Endogenous Viral Elements in Animal Genomes. '
     'PLOS Genetics 6(11): e1001191.'),
    ('Charalampous, T., Kay, G.L., Richardson, H. et al. Nanopore metagenomics '
     'enables rapid clinical diagnosis of bacterial lower respiratory infection. '
     'Nat Biotechnol 37, 783-792 (2019).'),
]

P_ELIGIBILITY = [
    ("Please refer to the course page for further details about the entry "
     "requirements, including the required level of English language proficiency. "
     "However, please follow the application instructions on this page (not the "
     "course page) to apply for this specific project."),
    ("If you have the option of stating a college preference for this project, the "
     "available colleges will be confirmed within the application form."),
]

P_APPLY = [
    ('Stage 1: Apply to Ellison Institute of Technology',
     ["Submit an application to Ellison Institute of Technology (EIT) by 5pm UK "
      "time on Tuesday 1 December 2026.",
      "We encourage you to apply early, as applications will be reviewed as they "
      "are received."]),
    ('Stage 2: Apply to the University of Oxford',
     ["If selected by EIT, you will receive conditional funding and will be invited "
      "to apply to the University of Oxford by following the instructions on the "
      "course page.",
      "Your application will then follow the standard graduate admissions process "
      "and will be assessed against the entry requirements shown on the course "
      "page."]),
]

# The other four projects in the listing, each read off its own live page.
LISTING = [
    dict(title='Virome metagenomics from clinical samples',
         summary=P['summary'], course='DPhil in Biology', subject='Biology',
         sup="Professor Justin O'Grady, Dr Vicky Enne and Professor Aris Katzourakis",
         deadline='1 December 2026', open=True),
    dict(title=('Developing a human Biomimetic 3D platform to model deep tissue '
                'bacterial infections'),
         summary=("Contribute to Materials & Devices for Life Sciences at EIT, "
                  "redefining nanopore technologies and progressing new approaches "
                  "in tissue engineering, as a Graduate Ellison Scholar."),
         course='DPhil in Biochemistry', subject='Biochemistry',
         sup='Dr Linna Zhou and Dr Joao Monteiro',
         deadline='1 December 2026', open=True),
    dict(title=('Next-generation nanopore technologies for biomolecular analysis '
                'and diagnostics'),
         summary=("Contribute to Materials & Devices for Life Sciences at EIT, "
                  "redefining nanopore technologies and progressing new approaches "
                  "in tissue engineering, as a Graduate Ellison Scholar."),
         course='DPhil in Chemistry', subject='Chemistry',
         sup=('Professor Yujia Qing, Professor Hagan Bayley and '
              'Professor Matthew Langton'),
         deadline='1 December 2026', open=True),
    dict(title='Decoding protective immunity against extraintestinal Escherichia coli infection',
         summary=("Contribute to the Correlates of Immunity Program, pursuing a new "
                  "leap in antibody and vaccine discovery, as a Graduate Ellison "
                  "Scholar."),
         course='DPhil in Clinical Medicine', subject='Clinical Medicine',
         sup=('Professor Daniela Ferreira, Professor Susanna Dunachie and '
              'Professor Paul Klenerman'),
         deadline='16 November 2026', open=False),
    dict(title='Engineering 3D brain circuits for modelling neurodegenerative diseases',
         summary=("Contribute to Materials & Devices for Life Sciences at EIT, "
                  "redefining nanopore technologies and progressing new approaches "
                  "in tissue engineering, as a Graduate Ellison Scholar."),
         course='DPhil in Physiology, Anatomy and Genetics', subject='Physiology, Anatomy and Genetics',
         sup='Dr Linna Zhou, Professor Richard Wade-Martins and Dr Ricardo Marquez Gomez',
         deadline='1 December 2026', open=True),
]


# ============================== board 1: the project page ==============


FILTERS = ['Subject area', 'Project collection', 'Funding status',
           'Accepting applications']

# The finder is entered from a course page, so it opens on that course's
# subject rather than on everything. The listing below it still carries the
# five projects lifted from the EIT collection, whose own subjects run wider
# than this term: which subject area each project belongs to is one of the
# three things the taxonomy does not yet answer, and it is flagged on the
# board rather than settled here.
PREFILTER = 'Biology'
# -*- coding: utf-8 -*-
# The two page builders. Appended to gar_head.py + the lifted content.

def promo(image, heading, body, label, href, alt=''):
    """The CTA promo: a photograph beside a teal panel.

    It closes the course page and now the project page too, so it is one
    component rather than two that drift. `body` is raw HTML because the
    course copy carries links inside its paragraphs.

    The panel carries .ond because only that half is dark, which is why
    nothing inside it restates a colour: --heading, --body and the button
    all resolve from that scope, the way they do in the hero.
    """
    return (
        '<div style="display:grid;grid-template-columns:1fr 1fr;'
        'border-radius:var(--radius-8);overflow:hidden">'
        f'<img src="{image}" alt="{esc(alt)}" '
        'style="display:block;width:100%;height:100%;min-height:510px;'
        'object-fit:cover">'
        '<div class="ond" style="background:var(--primary);'
        'padding:var(--fl-2xl) var(--sp-72);display:flex;'
        'flex-direction:column;justify-content:center">'
        + f'<h2 style="font-size:{T["h"]}px;color:var(--heading);'
          f'margin:0 0 var(--sp-28)">{esc(heading)}</h2>'
        + body
        + f'<a class="btn" href="{href}" style="align-self:flex-start">'
          f'{esc(label)}<span>' + icon('arrow-right', 18) + '</span></a>'
        + '</div></div>')


def promo_para(html, last=False):
    """A paragraph inside the promo panel, at the panel's own measure."""
    return (f'<p style="font-size:{T["m"]}px;line-height:1.6;color:var(--body);'
            'margin:0 0 %s">%s</p>' % ('33px' if last else '22px', html))


def panel(inner, pad=GUTTER, extra=''):
    return ('<div style="background:#fff;border-radius:%dpx;padding:%dpx;%s">%s</div>'
            % (RAD_CARD, pad, extra, inner))


def panel_live(inner):
    """Live's card, measured on the project page at 1920: 66px of padding top
    and bottom and none at the sides, an 11px radius, and a 10px gold edge
    drawn as a gradient rather than a border so it sits inside the corner.
    The columns pad on their outer side only, which puts the heading at 132
    and leaves the accordion on the grid line at 677, 1111 wide."""
    return ('<div style="background:linear-gradient(to right,var(--primary) 10px,'
            'var(--white) 10px);border-radius:%dpx;padding:66px 0">%s</div>'
            % (RAD_CARD, inner))


PANEL_L = 'grid-column:1 / span 4;padding-left:66px'
PANEL_R = 'grid-column:5 / span 8;padding-right:66px' 


def _fact(label, value, flags=''):
    """One field of the content type, read straight out rather than typed
    into a slice. Ruled above, so a list of them reads as one block."""
    return (
        '<div style="display:grid;grid-template-columns:320px 1fr;gap:44px;'
        'padding:22px 0;border-top:1px solid var(--keyline)">'
        f'<dt style="font-size:{T["s"]}px;font-weight:500;'
        f'color:var(--accent)">{esc(label)}</dt>'
        f'<dd style="margin:0;font-size:{T["m"]}px;line-height:1.6;'
        f'color:var(--body)">{value}{flags}</dd></div>')


def _ul(items, size=None):
    s = size or T['m']
    li = ''.join('<li>%s</li>' % esc(x) for x in items)
    # ul.bul comes from the shared sheet: 33px indent, 15px between items.
    return measure('<ul class="bul" style="font-size:%gpx;line-height:1.6;'
                   'color:var(--body)">%s</ul>' % (s, li))


def _paras(items, size=None):
    s = size or T['m']
    return ''.join(
        f'<p style="font-size:{s}px;line-height:1.6;color:var(--body);'
        f'max-width:{MEASURE}px">{esc(x)}</p>' for x in items)


def _h2(text, flag=''):
    return (f'<h2 style="font-size:{T["h"]}px;color:var(--heading);'
            'margin:0 0 33px;display:flex;align-items:center;gap:16px;'
            f'flex-wrap:wrap">{esc(text)}{flag}</h2>')


def _h3(text):
    return (f'<h3 style="font-size:{T["l"]}px;color:var(--heading);'
            f'margin:33px 0 16px">{esc(text)}</h3>')


# ============================== board 1: the project page ==============

def _course_links(titles):
    """One link per connected course, each on its own line so a long title
    wraps on itself rather than against the next one."""
    return ''.join(
        '<span style="display:block;margin-top:%gpx">'
        '<a href="gar-course.dc.html" class="u">%s</a></span>'
        % (0 if i == 0 else 5.5, esc(t))
        for i, t in enumerate(titles))


def _courses():
    """The courses this project is offered through.

    The brief asks the design to carry several, and several long ones, so
    the field shows three real Oxford course titles rather than the single
    one this particular project happens to have. They stack, one per line,
    which is the same treatment every other field gets: a label with its
    value underneath. Nothing special is done for the plural case, which is
    the point - a project with one course and a project with three look
    like the same field.
    """
    return _course_links(P['courses_demo'])


def _split(heading, body, flag=''):
    """Live puts the section heading in columns 1-4 and the prose in 5-12,
    on the page ground with no panel around it. Measured at 1920: heading
    left 66 width 567, body left 677 width 1177."""
    return ('<div class="g">'
            '<div style="grid-column:1 / span 4">'
            + _h2(heading, flag) +
            '</div>'
            '<div style="grid-column:5 / span 8">' + body + '</div>'
            '</div>')


def splits(*rows):
    """Several splits stacked inside one section.

    The gap lives on the stack rather than on each row, so the last row
    cannot push space out of the section and double the distance to the
    next one."""
    return ('<div style="display:flex;flex-direction:column;gap:66px">'
            + ''.join(rows) + '</div>')


def tag_closed(text):
    """A closed project reads as muted, not as an error: the brief describes
    no error state and the token layer declares none."""
    return ('<span class="tag" style="background:transparent;'
            'color:var(--body);border:1px solid var(--body)">%s</span>'
            % esc(text))


def _state(label, chip, btn, note, flag=''):
    """One column of the open/closed comparison."""
    return (
        '<div style="flex:1;min-width:430px">'
        f'<div style="font-size:{T["s"]}px;font-weight:500;color:var(--accent);'
        f'margin-bottom:22px">{esc(label)}</div>'
        '<div style="display:flex;gap:11px;flex-wrap:wrap;margin-bottom:27px">'
        + chip + '</div>'
        + '<div style="display:flex;align-items:center;gap:22px;flex-wrap:wrap">'
        + btn + '</div>'
        + f'<p style="margin:22px 0 0;font-size:{T["s"]}px;line-height:1.5;'
          f'color:var(--body)">{esc(note)}</p>'
        + (f'<div style="margin-top:16px">{flag}</div>' if flag else '')
        + '</div>')


def status_states():
    """The brief: a project stays visible after its deadline, its status
    becomes Closed and the apply button is disabled. Both states are drawn so
    the difference can be read at a glance."""
    open_btn = ('<a class="btn" href="#">Apply for this project<span>'
                + icon('arrow-right', 18) + '</span></a>'
                + f'<span style="font-size:{T["s"]}px;color:var(--body)">'
                  f'Closes {esc(P["deadline"])}</span>')
    shut_btn = ('<span class="btn dis" aria-disabled="true">Applications closed'
                '<span>' + icon('arrow-right', 18) + '</span></span>'
                + f'<span style="font-size:{T["s"]}px;color:var(--body)">'
                  f'Closed {esc(P["deadline"])}</span>')
    return sec(
        'Status: open and closed|numiko:hero (state)',
        panel('<div class="g"><div style="grid-column:1 / span 12">'
              + _h2('Status', ann_new())
              + f'<p style="margin:0 0 44px;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body);max-width:900px">Status follows the deadline '
                'rather than being entered. The project stays on the site after '
                'it closes so applicants can still read it, and the apply '
                'button is disabled rather than removed.</p>'
              + '<div style="display:flex;gap:66px;flex-wrap:wrap">'
              + _state('Open', tag('Accepting applications')
                       + tag_outline(P['funding_status']), open_btn,
                       'The button goes to the application form, or falls back '
                       'to the connected course page.')
              + _state('Closed', tag_closed('Closed')
                       + tag_outline(P['funding_status']), shut_btn,
                       "Disabled button, using the graduate theme's own "
                       "disabled tokens. The page itself is unchanged.",
                       ann_unresolved('Disabled pair is 1.42:1 - readable enough?'))
              + '</div></div></div>'),
        pad='%dpx 0' % PAD)


def project_hero(closed=False):
    """The hero in one of its two states. A project that has closed keeps the
    page and loses the action: the chip reads Closed and the button is
    disabled rather than removed, so the deadline is still legible."""
    # The button is the action and nothing else. The status chips that used
    # to sit above the card and the date that used to sit beside this button
    # are both fields in the card now, so repeating either here would put a
    # reader back to looking in two places.
    if closed:
        action = ('<span class="btn dis" aria-disabled="true">Applications '
                  'closed<span>' + icon('arrow-right', 18) + '</span></span>')
    else:
        action = ('<a class="btn" href="#">Apply for this project<span>'
                  + icon('arrow-right', 18) + '</span></a>')
    # Two columns on live's own 12-column grid: what the project IS on the
    # left, in columns 1-5, and what it RUNS ON on the right, in 7-12. The
    # facts stop being a slab under the summary and become the other half of
    # a spread, which costs the hero no height at all because the left side
    # was always going to be that tall. Narrower, so the box runs two
    # columns rather than three.
    left = (f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
            f'margin:0">{esc(P["title"])}</h1>'
            + f'<p style="font-size:{T["m"]}px;line-height:1.6;'
              f'color:var(--body);margin:33px 0 0">{esc(P["summary"])}</p>'
            + '<div style="display:flex;align-items:center;gap:27px;'
              'flex-wrap:wrap;margin-top:44px">' + action + ann_new()
            + '</div>')
    return sec(
        'Hero: title + summary|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses',
               ('Research projects', 'gar-finder.dc.html'),
               P['title']])
        + '<div class="g" style="align-items:start">'
          '<div style="grid-column:1 / span 5">' + left + '</div>'
          '<div style="grid-column:7 / span 6">'
        + _project_facts(closed, columns=2, flush=True)
        + '</div></div>',
        ground='var(--primary)', dark=True,
        pad='%dpx 0 %dpx' % (PAD, PAD_BIG))


def _project_facts(closed=False, columns=3, flush=False):
    """Every structured field of the project, in the smallest honest box.

    Grouping the fields under headings made the box taller, not calmer: a
    card heading, three group headings and two rules cost about 200px of
    height to organise eleven items that were never hard to find. All of
    that is gone. What is left is the information itself, on the tightest
    grid it can sit on without crowding: three columns, 18px icons, the
    label and its value stacked, 16.5 between rows.

    The multi-line fields are ordered last, so the tall row is the bottom
    one rather than a step in the middle.
    """
    def cell(ic, label, value):
        return (
            '<div style="display:flex;gap:11px;break-inside:avoid;'
            'padding-bottom:16.5px">'
            + icon(ic, 18, 'var(--accent)', 'flex:none;margin-top:2px')
            + '<div>'
            f'<span style="display:block;font-size:{T["xs"]}px;line-height:1.2;'
            f'color:var(--body)">{esc(label)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;line-height:1.3;'
            f'color:var(--heading)">{value}</span>'
            '</div></div>')
    sup = (f'{esc(P["sup_eit"])}<span style="display:block">'
           f'{esc(P["sup_ox"])}</span>')
    collection = (f'<a href="gar-collection.dc.html" class="u" '
                  f'style="color:inherit">{esc(P["collection"])}</a>')
    ref = (f'<span style="font-variant-numeric:tabular-nums">'
           f'{esc(P["ref"])}</span>')
    return (
        '<div style="background:var(--border);border-radius:5px;'
        # A grid aligns rows, so one tall cell (the supervisors, the course
        # list) sets the height of every cell beside it and strands the one
        # below in white space. These are independent facts with no reason
        # to line up across the box, so they flow in columns instead and
        # pack against each other. break-inside keeps a cell whole.
        'padding:22px 33px 5.5px;%s;column-count:%d;column-gap:44px">'
        % ('margin:0' if flush else 'margin-top:44px', columns)
        # single-line fields first, so the grid stays on a steady step
        + cell('info', 'Status',
               'Closed' if closed else 'Accepting applications')
        + cell('calendar', 'Application deadline', esc(P['deadline']))
        + cell('time', 'Year of entry', esc(P['entry']))
        + cell('funding', 'Funding status', esc(P['funding_status']))
        + cell('collection', 'Project collection', collection)
        + cell('hourglass', 'Mode of study and expected length',
               esc(P['mode']))
        + cell('people', 'Places available', esc(P['places']))
        + cell('tag', 'Subject area', esc(P['subject']))
        + cell('hash', 'Reference ID', ref)
        # and the two that run to several lines, together, at the bottom
        + cell('person', 'Supervisor(s)', sup)
        + cell('book', 'Course offering this project', _courses())
        + '</div>')


def project_page():
    hero = project_hero()

    # the gold contents strip the live page carries. --primary is gold in the
    # graduate light scope, so this is the token, not a painted-in colour.
    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;'
                'color:var(--themed-text)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='%dpx 0' % 33,
                extra='border-top:1px solid var(--keyline);')


    body = sec(
        'Rich text|numiko:rich-text',
        splits(
        _split('Funding', _paras([P['funding_text']]), ann_new('New: status'))
        , _split('Project description',
               _paras(P_DESC)
               + _h3('Skills required') + _ul(P_SKILLS_REQ)
               + _h3('Skills to be developed') + _ul(P_SKILLS_DEV))
        , _split('Relevant background reading',
                 _ul(P_READING, size=T['s']), ann_new())
        , _split('Additional entry requirements',
                 _paras(P_ELIGIBILITY), ann_new())
        , _split('How to apply',
                 ''.join(_h3(h) + _paras(ps) for h, ps in P_APPLY))),
        pad='%dpx 0' % PAD)

    # The page closed on a button in an empty white card, which gave the
    # journey nowhere to land. It now ends on the same promo the course page
    # ends on. Every word is already on this page: the heading is the agreed
    # button label, the two paragraphs are stage one of How to apply, and the
    # link is that stage's own heading without its number.
    stage1_title, stage1_paras = P_APPLY[0]
    cta = sec(
        'Apply CTA|numiko:cta',
        promo('img/lab-research.webp', 'Apply for this project',
              ''.join(promo_para(esc(t), last=(i == len(stage1_paras) - 1))
                      for i, t in enumerate(stage1_paras)),
              stage1_title.split(': ', 1)[1], '#',
              alt='A researcher at the bench'),
        pad='0 0 %dpx' % PAD)

    # The brief appends a standard legal disclaimer to every description.
    # GAR have not supplied the wording, so there is nothing to draw: an
    # invented disclaimer would be worse than an absent one.

    return ('<div data-theme="graduate">'
            + chrome.header() + hero + strip
            + grey_region(body + cta)
            + chrome.footer() + '</div>')


# ============================== board 2: the project finder ============

def _meta(label, value):
    return ('<div style="margin-bottom:8px">'
            f'<span style="font-size:{T["s"]}px;font-weight:500;'
            f'color:var(--accent)">{esc(label)}:</span> '
            f'<span style="font-size:{T["s"]}px;color:var(--body)">'
            f'{esc(value)}</span></div>')


# The token layer carries no "closed" state - the site has never needed one -
# so this neutral is a placeholder, flagged on the board. The call was explicit
# that a closed project must read in the listing without being opened, so it
# cannot just be a quiet grey chip: it keeps a solid badge and a muted ground.
CLOSED_BG, CLOSED_INK, CLOSED_GROUND = '#4A4A48', '#FFFFFF', '#F6F6F5'

# The listing ground. Live's course results sit on --off-white-100 with white
# cards on top; the boards took it from the body rule, which a board cannot
# rely on, so the sections carry it themselves.
GREY_GROUND = 'var(--off-white-100)'


def _result(it, flag=False):
    board = ('gar-project.dc.html' if it['open']
             else 'gar-project-closed.dc.html')
    # Live's course results set the status tag solid and leave the rest
    # outlined, so the state reads first and the facets sit behind it.
    # Measured on find-your-course at 1920: solid is --primary on --accent,
    # outlined is the same shape in white with a 1px --accent edge; both
    # 14.08/500, 5.5x11 padding, 5px radius, 11 between them.
    solid = 'background:var(--accent);color:var(--primary);border:0'
    outline = ('background:var(--white);color:var(--accent);'
               'border:1px solid var(--accent)')
    if it['open']:
        status = ('<span class="tag" style="%s">Accepting applications</span>'
                  % solid)
        ground, title_colour = 'var(--white)', 'var(--heading)'
    else:
        status = ('<span class="tag" style="background:%s;color:%s;border:0">'
                  'Closed</span>' % (CLOSED_BG, CLOSED_INK))
        ground, title_colour = CLOSED_GROUND, CLOSED_BG
    pills = (status
             + '<span class="tag" style="%s">Fully funded</span>' % outline
             + '<span class="tag" style="%s">Ellison Institute of Technology'
               '</span>' % outline)
    if flag:
        pills += ann_unresolved('No token for a closed state yet')
    return (
        f'<article class="card grp" style="margin-bottom:33px;background:{ground};'
        f'border-radius:{RAD_CARD}px;padding:{GUTTER}px">'
        '<div style="display:flex;gap:11px;flex-wrap:wrap;align-items:center;'
        'margin-bottom:33px">' + pills + '</div>'
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:66px">'
        f'<div><h3 style="font-size:{T["xl"]}px;margin:0">'
        f'<a href="{board}" class="u" style="color:{title_colour}">'
        f'{esc(it["title"])}</a>'
        '</h3></div>'
        '<div>'
        f'<p style="margin:0 0 22px;font-size:{T["s"]}px;line-height:1.6;'
        f'color:var(--body)">{esc(it["summary"])}</p>'
        + _meta('Supervisor(s)', it['sup'])
        + _meta('Course', it['course'])
        + _meta('Subject area', it['subject'])
        + _meta('Deadline', it['deadline'])
        + '</div></div></article>')


def finder_page():
    hero_inner = (
        # The finder is entered from the course page, so the course sits in
        # the trail and is the way back to it. The crumb follows the journey
        # the prototype walks; a real build would vary it by entry point.
        crumb(['Home', 'Admissions', 'Graduate', 'Courses',
               (C['title'], 'gar-course.dc.html'),
               'Find a research project'])
        + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:66px;'
          'align-items:end;margin-top:40px">'
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);margin:0">'
          'Find a research project</h1>'
        + f'<p style="margin:0 0 8px;font-size:{T["m"]}px;line-height:1.6;'
          'color:var(--body);max-width:760px">As a student enrolled on a '
          'postgraduate research course at Oxford, you will typically focus on '
          'a research project, working with an academic supervisor who will '
          'oversee your studies.</p></div>'
        + '<div style="display:flex;gap:16px;margin-top:40px;max-width:%dpx">'
          % MEASURE
        # The finder is reached from a course, so it arrives already filtered
        # to that course's subject: the field carries the term rather than
        # the placeholder, and the applied filter is shown below the controls.
        + '<span class="fld" style="flex:1;display:flex;align-items:center;'
          'background:#fff;border-radius:6px;padding:0 22px;height:62px;'
          f'font-size:{T["s"]}px;color:var(--ash-grey-800)">'
          f'{esc(PREFILTER)}</span>'
        + '<span class="btn" style="height:62px">Search<span>'
        + icon('search', 18) + '</span></span></div>')
    hero = sec('Hero: title + summary|numiko:hero + numiko:course-search',
               hero_inner, ground='var(--primary)', dark=True,
               pad='%dpx 0 %dpx' % (PAD, PAD))

    controls = ''.join(
        '<span style="display:flex;align-items:center;justify-content:'
        'space-between;background:var(--accent);color:var(--primary);'
        f'border-radius:6px;padding:0 22px;height:58px;font-size:{T["s"]}px;'
        f'font-weight:500">{esc(f)}' + icon('chevron-down', 18) + '</span>'
        for f in FILTERS)
    filters = sec(
        'Filter results|numiko:course-filters',
        f'<h2 style="font-size:{T["xxl"]}px;color:var(--heading);'
        'margin:0 0 33px">Filter results</h2>'
        '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px">'
        + controls + '</div>'
        # Measured on live's find-your-course with a term applied: a row 33
        # below the controls, the label at 22 in --themed-text, the term as a
        # removable chip in --accent on --primary at 14/500 with 5.5x11 and a
        # 4px radius, and Clear filters at 17.6 hard right.
        + '<div style="display:flex;flex-wrap:wrap;align-items:center;'
          'gap:22px;margin-top:33px">'
        + f'<span style="font-size:{T["m"]}px;line-height:1.6;'
          'color:var(--themed-text)">'
          'Showing results for:</span>'
        + '<span style="display:inline-flex;align-items:center;gap:5.5px;'
          'background:var(--accent);color:var(--primary);border-radius:4px;'
          f'padding:5.5px 11px;font-size:{T["xs"]}px;font-weight:500">'
          f'{esc(PREFILTER)}' + icon('close', 14) + '</span>'
        + '<span style="margin-left:auto;display:inline-flex;'
          'align-items:center;gap:5.5px;'
          f'font-size:{T["s"]}px;color:var(--themed-text)">Clear filters'
        + icon('close', 16) + '</span>'
        + '</div>',
        # live opens this block with a full 66 above the heading; it ran
        # straight on from the search field before
        ground='var(--primary)', dark=True, pad='%dpx 0 %dpx' % (PAD, PAD))

    count = sec(
        'Result count|numiko:course-results',
        '<div style="display:flex;align-items:center;gap:22px;flex-wrap:wrap">'
        f'<span style="font-size:{T["m"]}px;font-weight:500;'
        'color:var(--heading)">1 - 5 of 12 Results</span>'
        + ann_unresolved('Unresolved: does this default to projects still open?')
        + '</div>', pad='48px 0 33px')

    closed_seen = [False]
    def row(it):
        flag = (not it['open']) and not closed_seen[0]
        if flag:
            closed_seen[0] = True
        return _result(it, flag)
    results = sec('Result list|numiko:project-result',
                  ''.join(row(it) for it in LISTING),
                  pad='0 0 22px')

    pager = sec(
        'Pagination|numiko:pager',
        '<div style="display:flex;align-items:center;gap:22px;'
        f'font-size:{T["s"]}px;font-weight:500;color:var(--accent)">'
        '<span style="opacity:.45">Previous page</span>'
        + ''.join(
            '<span style="display:inline-flex;align-items:center;'
            'justify-content:center;width:44px;height:44px;border-radius:6px;'
            'background:%s;color:%s;border:1px solid var(--accent)">%s</span>'
            % ('var(--accent)' if n == '1' else 'transparent',
               'var(--primary)' if n == '1' else 'var(--accent)', n)
            for n in ('1', '2', '3', '4', '5'))
        + '<span style="display:inline-flex;align-items:center;gap:10px">'
          'Next page' + icon('chevron-right', 18) + '</span></div>',
        pad='0 0 %dpx' % PAD)

    return ('<div data-theme="graduate">'
            + chrome.header() + hero + filters
            + grey_region(count + results + pager)
            + chrome.footer() + '</div>')


# ============================== board 3: the project collection page ===
#
# Everything below is lifted from the live EIT collection page at
# /admissions/graduate/courses/research-projects/ellison-institute-of-technology
# read on 11 December 2026. The course-by-course lists on that page are
# written by hand today; section 5 of the brief replaces them with a slice.

COLL = dict(
    title='Ellison Institute of Technology (EIT)',
    summary=('The Ellison Institute of Technology (EIT) offers fully-funded '
             'opportunities for DPhil study at the University of Oxford for '
             'exceptional graduate students.'),
)

COLL_ABOUT = [
    ('The Ellison Institute of Technology (EIT) and the University of Oxford '
     'are collaborating on a range of joint doctoral research projects across '
     'several research areas.'),
    ('These projects bring together Oxford’s academic expertise and '
     'EIT’s mission-driven research, enabling researchers from both '
     'organisations to tackle global challenges through science and '
     'technology. EIT-funded students undertake significant, original '
     'doctoral research leading to a University of Oxford DPhil, while '
     'contributing directly to ambitious EIT research programmes.'),
    ('Students receive full funding for their doctoral studies and become '
     'part of EIT’s wider research community, working alongside leading '
     'researchers and contributing to work with real-world impact.'),
]

# course -> its projects, in the order the live page lists them
COLL_COURSES = [
    ('DPhil in Biochemistry', [
        ('Developing a human Biomimetic 3D platform to model deep tissue '
         'bacterial infections', 'open')]),
    ('DPhil in Biology', [
        ('Virome metagenomics from clinical samples', 'closed'),
        ('Cell-state-aware AI for predicting antifungal treatment response '
         'and resistance emergence', 'open'),
        ('Engineering carbon allocation in plant cells', 'open'),
        ('Molecular regulation of terpene biosynthesis', 'open')]),
    ('DPhil in Chemistry', [
        ('Next-generation nanopore technologies for biomolecular analysis '
         'and diagnostics', 'open'),
        ('Programmable membrane proteins for nanoscale transport and '
         'sensing', 'open')]),
    ('DPhil in Clinical Medicine', [
        ('AI for predicting and understanding antibiotic resistance in '
         'Mycobacteria: learning from genomes and protein structures', 'open'),
        ('Decoding protective immunity against extraintestinal '
         'Escherichia coli', 'closed')]),
    ('DPhil in Paediatrics', [
        ('Discovery of antigenic targets and correlates of protection for '
         'next generation gonorrhoea vaccine development', 'open'),
        ('AI-guided discovery and structure-informed engineering of '
         'Staphylococcus aureus antigens using human nasal-colonisation '
         'immune signatures', 'open'),
        ('AI-guided discovery and structure-informed design of '
         'serotype-independent pneumococcal protein antigens using human '
         'challenge immune signatures', 'open')]),
    ('DPhil in Primary Healthcare', [
        ('Optimising the implementation of metagenomic sequencing for lower '
         'respiratory tract and bloodstream infections through integrated '
         'epidemiological, behavioural and health-economic modelling',
         'open')]),
    ('DPhil in Physiology, Anatomy and Genetics', [
        ('Engineering 3D brain circuits for modelling neurodegenerative '
         'diseases', 'open'),
        ('Biocomputing with 3D printed neural tissues', 'open'),
        ('3D cardiac Tissues integrated with soft iontronic devices', 'open')]),
]


_ACC_N = [0]


def _acc_item(title, body='', open_=False, flag=''):
    """One accordion item, drawn to the live component: a full-width trigger
    row with the title left and the control right, 22px of padding above and
    below, items separated by a single keyline.

    The trigger is a label over a hidden checkbox, so the item really opens
    and closes with no script. The label sits inside the h3 so the heading
    keeps its level and the whole row stays clickable.
    """
    flag = (flag or '').strip()
    _ACC_N[0] += 1
    cid = 'a%d' % _ACC_N[0]
    ctrl = (f'<span style="display:flex;align-items:center;gap:16px">{flag}'
            if flag else '<span style="display:flex;align-items:center">')
    return (
        # position:relative matters. The trigger is a hidden checkbox the
        # label points at, and clicking the label focuses it. An absolutely
        # positioned box with no offsets resolves against the nearest
        # positioned ancestor, which here is the page's grey region, so the
        # checkbox landed at the top of the region and the browser scrolled
        # the page up to the element it had just focused. Anchoring it to its
        # own item keeps that scroll a no-op. Live gives its own triggers a
        # scroll margin for the same reason, so one is carried here too.
        '<div style="position:relative;scroll-margin-top:44px;'
        'padding:22px 0;border-top:1px solid var(--keyline)">'
        '<input type="checkbox" class="acc-t acc-x" id="%s"%s>'
        % (cid, ' checked' if open_ else '')
        + f'<h3 style="margin:0;font-size:{T["m"]}px;font-weight:500;'
          'font-family:inherit;'   # live's accordion heading is DM Sans, not the serif
          f'color:var(--accent)">'
          f'<label class="acc-h" for="{cid}"><span>{esc(title)}</span>'
        + ctrl + '<span class="acc-c">'
        + icon('chevron-down', 33, 'var(--accent)') + '</span></span></label>'
          '</h3>'
        + (f'<div class="acc-b" style="padding-top:22px">{body}</div>'
           if body else '')
        + '</div>')


def accordion(items, label=None, expand_all=True):
    """The live accordion: a keyline above the first item and below the last,
    with the Expand all toggle sitting with the heading, not in the list.

    The toggle is a checkbox inside its own label, and the sheet scopes its
    effect to the surrounding .g with :has, so a page can carry more than one
    accordion without one toggle opening the other.
    """
    head = ''
    if label is not None:
        head = (_h2(label[0], label[1] if len(label) > 1 else '')
                + '<div style="margin-bottom:27px">'
                + ('<label class="xa-h">'
                   '<input type="checkbox" class="xa acc-x">'
                   f'<span style="font-size:{T["s"]}px;font-weight:500;'
                   'color:var(--themed-text)">Expand all</span>'
                   '<span class="xa-track"><span class="acc-k"></span></span>'
                   '</label>' if expand_all else '')
                + '</div>')
    return (head, '<div style="border-bottom:1px solid var(--body)">%s</div>'
            % ''.join(items))


def _proj_row(title, status):
    """A project inside a course: title, status, and a link. The brief asks
    for all three."""
    chip = tag('Open') if status == 'open' else tag_closed('Closed')
    board = ('gar-project.dc.html' if status == 'open'
             else 'gar-project-closed.dc.html')
    return (
        '<div style="display:flex;justify-content:space-between;gap:33px;'
        'align-items:flex-start;padding:16px 0">'
        f'<a href="{board}" class="u" style="font-size:{T["s"]}px;'
        f'font-weight:500;'
        f'color:var(--themed-text);flex:1">{esc(title)}</a>'
        '<span style="flex:none">' + chip + '</span></div>')


def collection_page():
    hero = sec(
        'Hero: collection|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses',
               ('Research projects', 'gar-finder.dc.html'),
               COLL['title']])
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'max-width:{MEASURE}px;margin:40px 0 0">{esc(COLL["title"])}</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.6;color:var(--body);'
          f'max-width:{MEASURE}px;margin:44px 0 0">{esc(COLL["summary"])}</p>',
        ground='var(--primary)', dark=True,
        pad='%dpx 0 %dpx' % (PAD, PAD))

    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;'
                'color:var(--themed-text)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='%dpx 0' % 33,
                extra='border-top:1px solid var(--keyline);')

    about = sec('Rich text|numiko:rich-text',
                _split('About', _paras(COLL_ABOUT)),
                pad='%dpx 0' % PAD)

    items = [_acc_item(course,
                       ''.join(_proj_row(t, s) for t, s in projects),
                       open_=False)
             for i, (course, projects) in enumerate(COLL_COURSES)]
    head, body = accordion(items, label=('Research projects', ann_new('New slice')))

    slice_ = sec(
        'Project collection|numiko:project-collection',
        panel_live('<div class="g">'
              f'<div style="{PANEL_L}">' + head
              + '</div>'
              f'<div style="{PANEL_R}">' + body
              + '</div></div>'),
        pad='%dpx 0' % PAD)

    return ('<div data-theme="graduate">'
            + chrome.header() + hero + strip
            + grey_region(about + slice_)
            + chrome.footer() + '</div>')


# ============================== board 5: the course page ===============
#
# Section 4 of the brief: a course page gains a link to the research
# projects that belong to it. Reproduced from the live DPhil in Biology
# page, which is the course this example project is attached to, so the
# journey has a real front door. Cropped below "About the course": the
# rest of that page is long and unchanged.
#
# Measured on live at 1920: hero on #15616D, h1 Tiempos 67.14 in --heading,
# study-mode cards 878 wide at x=66 and x=976, #175662, 5px radius, 22x33
# padding; mode heading Tiempos 27.5; Open in --primary at 14.08; the apply
# button gold on teal, 6px radius, right-aligned in the card.

C = dict(
    title='DPhil in Biology',
    eyebrow='Graduate',
    summary=('A postgraduate research degree based on a supervised original '
             'project and training in transferrable skills at a Biology '
             'department consistently among the top-ranked worldwide.'),
    deadline_label='Upcoming application deadline for 2027-28 entry:',
    deadline='12:00 midday UK time on Wednesday 6 January 2027',
    start='3 October 2027',
    english='Higher level required',
)

MODES = (('Full time', '3-4 years'), ('Part time', '6-8 years'))

ABOUT = (
    # The full live text. These are HTML fragments, not plain strings: the
    # second and the Research areas reference carry links, so they are not
    # passed through esc(). Every word is live's.
    'As a doctoral student, your primary focus will be your research, which '
    'will be conducted within one or more of the existing research groups. '
    'You will be expected to develop an original research project under the '
    'guidance of your academic supervisors and normally on a topic related '
    'to their areas of expertise. In addition, you will be encouraged to '
    'make the most of the career services, doctoral training and research '
    'methods provision available across the University. The DPhil in Biology '
    'offers high employability across a range of career trajectories in and '
    'outside academia.',

    'To learn more about the research topics you\u2019ll have the opportunity '
    'to explore, please refer to the <a class="u" href="https://www.ox.ac.uk'
    '/admissions/graduate/courses/dphil-biology#research-areas">Research '
    'areas</a> section of this page.',

    'Doctoral research projects can be based on fieldwork (sometimes in '
    'remote places), laboratory experiments, analysis of existing data sets, '
    'mathematical theory, bioinformatic tools or a combination of these '
    'approaches. In all cases, doctoral projects must be original and '
    'rigorous, leading to publications in peer-reviewed scientific journals. '
    'The majority of your time will, therefore, be spent in independent '
    'self-directed research and will involve a mixture of experimental, '
    'computational and observational activities.',

    'You will be part of a vibrant educational research community that '
    'includes an active set of doctoral student-led events, seminars and '
    'workshops. You will have the opportunity to present and discuss your '
    'work in progress with your supervisor, other faculty members and peers, '
    'informally day-to-day and by attending a variety of seminars and '
    'workshops in the department and at conferences elsewhere.',

    'The department has a friendly graduate community which provides a '
    'welcoming network to new students. The graduate student community '
    'offers a supportive environment, both social and scientific, allowing '
    'new graduates to develop into well-rounded and confident scientists. '
    'Graduates are a valued part of the department\u2019s research community '
    'and their work is showcased annually at the departmental Graduate '
    'Symposium.',
)

# Measured on live at 1920: the box is --border at a 5px radius with 22x33
# of padding and 16.5 between its rows; the heading is a gold calendar icon
# and Tiempos 27.5 in --heading; each row gives a third of its width to the
# time and date, 14.08 of --body over 17.6 bold of --themed-text, with the
# note beside it in 17.6 of --accent; rows rule off at 10% white.
DEADLINES = (
    ('12:00 midday UK time', 'Wednesday, 6 January, 2027',
     'You must submit by this deadline to be considered for Oxford '
     'scholarships'),
    ('12:00 midday UK time', 'Tuesday, 2 March, 2027',
     'Expected to be the final application deadline for entry in 2027-28'),
)
DEADLINE_NOTE = ('After the final application deadline has passed, this '
                 'course may remain open or reopen if places are available.')

# Live runs a 16:9 photograph the full width of the container under the
# deadlines, 1788x660 at 1920, square-cornered and cropped to fill.
HERO_IMAGE = 'img/biology-hero.webp'


def _deadline_box():
    rows = []
    for label, date, note in DEADLINES:
        rows.append(
            '<div style="display:flex;align-items:center;gap:22px;'
            'padding-bottom:22px;'
            'border-bottom:1px solid var(--keyline)">'
            '<div style="display:flex;flex-direction:column;gap:5.5px;'
            'flex:0 0 33.333%">'
            f'<span style="font-size:{T["xs"]}px;'
            f'color:var(--body)">{esc(label)}</span>'
            f'<span style="font-size:{T["s"]}px;font-weight:700;'
            f'color:var(--themed-text)">{esc(date)}</span>'
            '</div>'
            f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.2;'
            f'color:var(--accent)">{esc(note)}</p>'
            '</div>')
    return (
        '<div data-block="Application deadlines|numiko:deadlines" '
        'style="background:var(--border);border-radius:5px;padding:22px 33px;'
        'display:flex;flex-direction:column;gap:16.5px;margin-top:44px">'
        '<h3 style="display:flex;align-items:center;gap:16.5px;'
        'margin:0 0 22px;'
        f'font-size:{T["l"]}px;font-weight:500;color:var(--heading)">'
        + icon('calendar', 22, 'var(--accent)', 'flex:none')
        + 'Application deadlines</h3>'
        + ''.join(rows)
        + f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.2;'
          f'color:var(--themed-text)">{esc(DEADLINE_NOTE)}</p>'
        '</div>')


HERO_CAPTION = ('The Life and Mind Building is home to the Department of '
                'Biology')


def hero_media():
    """The photograph and its caption, as one rounded block on the grey.

    Live does not run this inside the teal band. The band ends and the image
    begins at the same y, on the page ground: 1788 wide with 8px on the top
    two corners and the image clipped to them. The caption carries the bottom
    two, cream with an info icon and the credit in --body at 14.08/500, and
    the section menu begins exactly where the caption ends. Nothing pads
    above or below.

    Sitting outside the band also puts this in the light scope, which is
    where the hero-caption tokens already carry the values live uses, so none
    of the three colours has to be named here.
    """
    return sec(
        'Hero image|numiko:media',
        '<div style="overflow:hidden;border-radius:8px 8px 0 0">'
        + f'<img src="{HERO_IMAGE}" alt="" style="display:block;width:100%;'
          'height:660px;object-fit:cover"></div>'
        + '<div style="display:flex;align-items:center;gap:5.5px;'
          'padding:16.5px;background:var(--hero-caption-background);'
          'border-radius:0 0 8px 8px">'
        + icon('info', 22, 'var(--hero-caption-icon)', 'flex:none')
        + f'<span style="font-size:{T["xs"]}px;font-weight:500;'
          f'color:var(--body)">{esc(HERO_CAPTION)}</span>'
        + '</div>',
        # Daniel's call, and a change from live: live drops the photograph
        # onto the page grey and butts the section menu straight under the
        # caption. Here the teal carries on behind it instead, so the band
        # reads as one piece, with 44 of it showing between the caption and
        # the menu. The caption keeps the light scope, which is where its
        # own tokens live, so only the ground moves.
        # The band's teal is --primary only inside the dark scope. This block
        # stays in the light scope, because that is where the caption's own
        # tokens carry live's cream and grey, and there the same teal is
        # --accent. Naming the scope's own token keeps it a token; flipping
        # the block to dark would take the caption's colours with it.
        ground='var(--accent)', pad='0 0 44px')


def _mode_card(name, length):
    """One study-mode card, as live draws it.

    The card sits inside the hero, which is already the dark scope, so every
    colour here is read from that scope rather than reapplied: --border is
    the card ground (#175662), --accent the gold, --themed-text the deadline
    label, --body the small labels, --heading the values. Measured on live:
    878 wide, 5px radius, 22x33 padding, detail rows a 22px icon and 16.5 to
    a label/value stack.
    """
    def row(name_, label, value):
        return (
            '<div style="display:flex;gap:16.5px">'
            + icon(name_, 22, 'var(--accent)', 'flex:none')
            + '<div>'
            f'<span style="display:block;font-size:{T["xs"]}px;'
            f'color:var(--body)">{esc(label)}</span>'
            f'<span style="display:block;font-size:{T["s"]}px;'
            f'color:var(--heading)">{esc(value)}</span>'
            '</div></div>')
    return (
        '<div style="display:flex;flex-direction:column;gap:22px;'
        'background:var(--border);border-radius:5px;'
        'padding:22px 33px">'
        '<div style="display:flex;align-items:center;'
        'justify-content:space-between;gap:22px">'
        f'<h2 style="margin:0;font-size:{T["l"]}px;color:var(--heading)">'
        f'{esc(name)}</h2>'
        # live draws the status as an outlined chip, not loose text
        + tag_status('Open') + '</div>'
        # the deadline and the apply button share a row on live
        '<div style="display:flex;align-items:center;'
        'justify-content:space-between;gap:22px">'
        '<div>'
        f'<p style="margin:0;font-size:{T["s"]}px;'
        f'color:var(--themed-text)">{esc(C["deadline_label"])}</p>'
        # live gives this one prose leading, not the card's 1.2: it is a
        # full sentence that wraps
        f'<p style="margin:4px 0 0;font-size:{T["s"]}px;line-height:1.6;'
        f'color:var(--accent)">{esc(C["deadline"])}</p>'
        '</div>'
        '<a class="btn" href="#" style="flex:none">Apply</a>'
        '</div>'
        '<hr style="border:0;border-top:1px solid var(--keyline);'
        'margin:0">'
        + row('time', 'Expected length', length)
        + row('calendar', 'Expected start date', C['start'])
        + row('language', 'English language level', C['english'])
        + '</div>')


def course_page():
    hero = sec(
        'Hero: course|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses', C['title']])
        # Daniel asked for a pill. Live sets this as plain cream text with a
        # hover underline, so this is a change from live, not a correction to
        # it. The colours are the site's own tag component; only the radius
        # is carried to a full round.
        # Live's eyebrow is not a pill of its own: it is the same chip the
        # mode cards use for Open and Closed, outlined in gold at a 5px
        # radius. One component, three jobs.
        # The band's own 66 is the space above the chip; live adds none.
        + '<div>' + tag_status(C['eyebrow']) + '</div>'
        # live gives the h1 44 above and below (my-fl-lg)
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'margin:44px 0 0">{esc(C["title"])}</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.6;'
          f'color:var(--themed-text);'
          f'max-width:{MEASURE}px;margin:44px 0 0">{esc(C["summary"])}</p>'
        # measured on live: 878-wide cards with 33 between them, sitting 77
        # below the summary
        + '<div style="display:grid;grid-template-columns:repeat(2,1fr);'
          'gap:33px;margin-top:77px">'
        + ''.join(_mode_card(n, l) for n, l in MODES)
        + '</div>'
        # live's order below the cards: deadlines, then the photograph
        + _deadline_box(),
        # live's hero band is padding:66px 0, the same top and bottom
        ground='var(--primary)', dark=True, pad='%dpx 0' % PAD)

    # The one change section 4 asks for, built as the site's own CTA promo
    # rather than a button on its own: the same two-column block, radius and
    # 510px image the promos on the undergraduate boards use, themed for
    # graduate. Every word is copy that already exists in this journey. The
    # heading and the paragraph are the finder's own h1 and standfirst, so
    # the promo previews the page it opens; the label is the agreed wording.
    # The panel carries .ond because only that half is dark, which is why
    # nothing inside it restates a colour: --heading, --body and the button
    # all resolve from that scope, the way they do in the hero.
    projects = sec(
        'Research projects CTA|numiko:cta',
        # Live copy from the course page, supplied verbatim. The links go
        # to the Department of Biology, which is where live sends them.
        promo('img/387a8873-jpg-avif.jpg', 'Find a research project',
              promo_para('You will have the opportunity to undertake '
                         'research within the specialised themes of this '
                         'course.')
              + promo_para(
                  'Before you apply, you will need to identify the area of '
                  'research that interests you and named '
                  '<a class="u" href="https://www.biology.ox.ac.uk/people">'
                  'potential supervisor(s)</a> within the Department of '
                  'Biology. Information on '
                  '<a class="u" href="https://www.biology.ox.ac.uk/people">'
                  'academic and research staff</a> and '
                  '<a class="u" href="https://www.biology.ox.ac.uk/research">'
                  'departmental research</a> can be found on the '
                  'department\u2019s website.', last=True),
              'View research projects for this course',
              'gar-finder.dc.html'))

    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;'
                'color:var(--themed-text)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='%dpx 0' % 33,
                extra='border-top:1px solid var(--keyline);')

    about = sec(
        'Rich text|numiko:rich-text',
        _split('About the course',
               # ABOUT carries links, so it is already markup
               ''.join(f'<p style="margin:0 0 27px;font-size:{T["m"]}px;'
                       f'line-height:1.6;color:var(--body)">{p}</p>'
                       for p in ABOUT)),
        pad='%dpx 0' % PAD)

    return ('<div data-theme="graduate">'
            + chrome.header() + hero + hero_media() + strip
            + grey_region(about + projects)
            + chrome.footer() + '</div>')


def project_closed():
    """The same page once its deadline has passed. Cropped to the only part
    that differs, the way the page-reproduction boards on this canvas are
    cropped: a window onto a longer page, not a shorter page."""
    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;'
                'color:var(--themed-text)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='%dpx 0' % 33,
                extra='border-top:1px solid var(--keyline);')
    return ('<div data-theme="graduate">'
            + chrome.header() + project_hero(closed=True) + strip + '</div>')
