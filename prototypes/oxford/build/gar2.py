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


def sec(block, inner, ground=None, dark=False, pad='%dpx 0' % PAD, crest=False):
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
    return ('<section%s data-block="%s" style="%s%spadding:%s">%s%s</section>'
            % (cls, esc(block), pos, bg, pad, mark, inner))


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
# -*- coding: utf-8 -*-
# The two page builders. Appended to gar_head.py + the lifted content.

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
    return (
        '<div style="display:grid;grid-template-columns:320px 1fr;gap:48px;'
        'padding:26px 0;border-top:1px solid var(--border)">'
        f'<dt style="font-size:{T["s"]}px;line-height:1.4;font-weight:500;'
        f'color:var(--accent)">{esc(label)}</dt>'
        f'<dd style="margin:0;font-size:{T["m"]}px;line-height:1.5;'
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
        '<span style="display:block;margin-top:%dpx">'
        '<a href="#" class="u">%s</a></span>' % (0 if i == 0 else 14, esc(t))
        for i, t in enumerate(titles))


def _courses():
    """The project has one connected course. The brief asks the design to
    carry several long ones, so the same treatment is shown with three real
    course titles underneath, marked as a check rather than as fact."""
    return (
        _course_links([P['course']])
        + '<div style="margin-top:33px;padding-top:22px;'
          'border-top:1px dashed var(--border)">'
        + f'<span style="display:block;font-size:{T["s"]}px;line-height:1.5;'
          'color:var(--body);margin-bottom:14px">Courses offering this project '
          '&mdash; shown with three to check the design. This project has one.</span>'
        + _course_links(P['courses_demo'])
        + '</div>')


def _split(heading, body, flag=''):
    """Live puts the section heading in columns 1-4 and the prose in 5-12,
    on the page ground with no panel around it. Measured at 1920: heading
    left 66 width 567, body left 677 width 1177."""
    return ('<div class="g" style="margin-bottom:66px">'
            '<div style="grid-column:1 / span 4">'
            + _h2(heading, flag) +
            '</div>'
            '<div style="grid-column:5 / span 8">' + body + '</div>'
            '</div>')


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
        'Status: open and closed|numiko:hero (state) (NEW)',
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
    if closed:
        status = tag_closed('Closed')
        action = ('<span class="btn dis" aria-disabled="true">Applications '
                  'closed<span>' + icon('arrow-right', 18) + '</span></span>'
                  + f'<span style="font-size:{T["s"]}px;line-height:1.4;'
                    f'color:var(--body)">Closed {esc(P["deadline"])}</span>')
    else:
        status = tag('Accepting applications')
        action = ('<a class="btn" href="#">Apply for this project<span>'
                  + icon('arrow-right', 18) + '</span></a>'
                  + f'<span style="font-size:{T["s"]}px;line-height:1.4;'
                    f'color:var(--body)">Closes {esc(P["deadline"])}</span>')
    return sec(
        'Hero: title + summary|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses', 'Research projects',
               P['title']])
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'max-width:{MEASURE}px;margin:40px 0 0">{esc(P["title"])}</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.5;color:var(--body);'
          f'max-width:{MEASURE}px;margin:27px 0 0">{esc(P["summary"])}</p>'
        + '<div style="display:flex;gap:11px;flex-wrap:wrap;margin-top:40px">'
        + status
        + tag_outline(P['funding_status'])
        + tag_outline(P['collection'])
        + '</div>'
        + '<div style="display:flex;align-items:center;gap:27px;flex-wrap:wrap;'
          'margin-top:40px">' + action + ann_new() + '</div>',
        ground='var(--primary)', dark=True,
        pad='%dpx 0 %dpx' % (PAD, PAD_BIG))


def project_page():
    hero = project_hero()

    # the gold contents strip the live page carries. --primary is gold in the
    # graduate light scope, so this is the token, not a painted-in colour.
    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;color:var(--accent)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='18px 0')

    # label, value, flag, open-by-default.
    # The brief puts supervisors, funding status and the key dates near the
    # top, so those three are open; the rest follow live and stay collapsed.
    FACTS = [
        ('Supervisor(s)',
         '<span style="display:block">Ellison Institute of Technology: '
         f'{esc(P["sup_eit"])}</span>'
         '<span style="display:block;margin-top:8px">University of Oxford: '
         f'{esc(P["sup_ox"])}</span>', '', True),
        ('Funding',
         tag(P['funding_status'])
         + f'<span style="display:block;margin-top:14px;font-size:{T["s"]}px;'
           'line-height:1.6;color:var(--body)">' + esc(P['funding_text'])
         + '</span>', ann_new('New: status'), True),
        ('Application deadline', esc(P['deadline']), ann_new(), True),
        ('Year of entry', esc(P['entry']), ann_new(), False),
        ('Reference ID',
         f'<span style="font-variant-numeric:tabular-nums">{esc(P["ref"])}</span>'
         f'<span style="display:block;margin-top:11px;font-size:{T["s"]}px;'
         'line-height:1.5">Proposed format: department, year of entry, '
         'number. Shown here for Biology; the brief\'s example is '
         'CHEM-2027-0012.</span>',
         ann_new() + ' '
         + ann_unresolved('Proposed - auto-generated, or dept-entered too?'),
         False),
        ('Course offering this project', _courses(), '', False),
        ('Subject area', esc(P['subject']),
         ann_new() + ' ' + ann_unresolved('Taxonomy not yet defined'), False),
        ('Project collection',
         f'<a href="#" class="u">{esc(P["collection"])}</a>', ann_new(), False),
        ('Places available', esc(P['places']), '', False),
        ('Mode of study and expected length', esc(P['mode']), '', False),
    ]
    items = [_acc_item(lbl,
                       f'<div style="font-size:{T["s"]}px;line-height:1.6;'
                       f'color:var(--body)">{val}</div>',
                       open_=op, flag=flag)
             for lbl, val, flag, op in FACTS]
    head, acc = accordion(items, label=('Key facts',))

    keyfacts = sec(
        'Key facts|numiko:accordion',
        panel_live('<div class="g">'
              f'<div style="{PANEL_L}">' + head
              + f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">Live collapses every one of these. The '
                'brief puts supervisors, funding status and the key dates '
                'near the top, so those three open by default here and the '
                'rest stay closed.</p>'
              + ' <span style="display:inline-block;margin-top:16px">'
              + ann_unresolved('Is that the right default?') + '</span>'
              + '</div>'
              f'<div style="{PANEL_R}">' + acc
              + '</div></div>'),
        pad='%dpx 0' % PAD)

    body = sec(
        'Rich text|numiko:rich-text',
        _split('Project description',
               _paras(P_DESC)
               + _h3('Skills required') + _ul(P_SKILLS_REQ)
               + _h3('Skills to be developed') + _ul(P_SKILLS_DEV))
        + _split('Relevant background reading',
                 _ul(P_READING, size=T['s']), ann_new())
        + _split('Additional entry requirements',
                 _paras(P_ELIGIBILITY), ann_new())
        + _split('How to apply',
                 ''.join(_h3(h) + _paras(ps) for h, ps in P_APPLY)),
        pad='%dpx 0' % PAD, crest=True)

    cta = sec(
        'CTA|numiko:cta',
        panel('<div style="display:flex;align-items:center;gap:27px;'
              'flex-wrap:wrap">'
              '<a class="btn" href="#">Apply for this project<span>'
              + icon('arrow-right', 18) + '</span></a>'
              + f'<span style="font-size:{T["s"]}px;color:var(--body)">'
                'If no application link is set, this falls back to the course '
                'page.</span>' + ann_new('New: fallback') + '</div>'),
        pad='0 0 33px')

    notice = sec(
        'Notice|numiko:notice',
        measure('<div style="border:1px solid var(--border);border-radius:6px;'
                'padding:33px;background:#fff">'
                '<div style="display:flex;align-items:center;gap:14px;'
                'margin-bottom:14px">'
                f'<strong style="font-size:{T["s"]}px;color:var(--accent)">'
                'Standard snippet</strong>' + ann_new() + '</div>'
                f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">The brief appends a standard legal '
                'disclaimer to the description field of every component type. '
                'Wording to be supplied by GAR.</p></div>'),
        pad='0 0 %dpx' % PAD)

    return ('<div data-theme="graduate">'
            + hero + strip + keyfacts + body + cta + notice + '</div>')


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


def _result(it, flag=False):
    if it['open']:
        status = tag('Accepting applications')
        ground, title_colour = '#fff', 'var(--heading)'
    else:
        status = ('<span class="tag" style="background:%s;color:%s">Closed</span>'
                  % (CLOSED_BG, CLOSED_INK))
        ground, title_colour = CLOSED_GROUND, CLOSED_BG
    outline = ('background:transparent;color:var(--accent);'
               'border:1px solid var(--accent)')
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
        f'<a href="#" class="u" style="color:{title_colour}">{esc(it["title"])}</a>'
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
        crumb(['Home', 'Admissions', 'Graduate', 'Courses',
               'Find a research project'])
        + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:66px;'
          'align-items:end;margin-top:40px">'
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);margin:0">'
          'Find a research project</h1>'
        + f'<p style="margin:0 0 8px;font-size:{T["m"]}px;line-height:1.5;'
          'color:var(--body);max-width:760px">As a student enrolled on a '
          'postgraduate research course at Oxford, you will typically focus on '
          'a research project, working with an academic supervisor who will '
          'oversee your studies.</p></div>'
        + '<div style="display:flex;gap:16px;margin-top:40px;max-width:%dpx">'
          % MEASURE
        + '<span class="fld" style="flex:1;display:flex;align-items:center;'
          'background:#fff;border-radius:6px;padding:0 22px;height:62px;'
          f'font-size:{T["s"]}px;color:#767674">'
          'Search by keyword eg Mathematics</span>'
        + '<span class="btn" style="height:62px">Search<span>'
        + icon('search', 18) + '</span></span></div>')
    hero = sec('Hero: title + summary|numiko:hero + numiko:course-search '
               '(reuse - confirm machine name)',
               hero_inner, ground='var(--primary)', dark=True,
               pad='%dpx 0 %dpx' % (PAD, PAD))

    controls = ''.join(
        '<span style="display:flex;align-items:center;justify-content:'
        'space-between;background:var(--accent);color:var(--primary);'
        f'border-radius:6px;padding:0 22px;height:58px;font-size:{T["s"]}px;'
        f'font-weight:500">{esc(f)}' + icon('chevron-down', 18) + '</span>'
        for f in FILTERS)
    filters = sec(
        'Filter results|numiko:course-filters (reuse - confirm machine name)',
        f'<h2 style="font-size:{T["xxl"]}px;color:var(--themed-text);'
        'margin:0 0 33px">Filter results</h2>'
        '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px">'
        + controls + '</div>',
        ground='var(--primary)', dark=True, pad='0 0 %dpx' % PAD)

    count = sec(
        'Result count|numiko:course-results (reuse - confirm machine name)',
        '<div style="display:flex;align-items:center;gap:22px;flex-wrap:wrap">'
        f'<span style="font-size:{T["m"]}px;font-weight:500;'
        'color:var(--heading)">1 - 5 of 47 Results</span>'
        + ann_unresolved('Unresolved: does this default to projects still open?')
        + '</div>', pad='48px 0 33px')

    closed_seen = [False]
    def row(it):
        flag = (not it['open']) and not closed_seen[0]
        if flag:
            closed_seen[0] = True
        return _result(it, flag)
    results = sec('Result list|numiko:project-result (NEW)',
                  ''.join(row(it) for it in LISTING), pad='0 0 22px')

    pager = sec(
        'Pagination|numiko:pager (reuse - confirm machine name)',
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
            + hero + filters + count + results + pager + '</div>')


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


def _acc_item(title, body='', open_=False, flag=''):
    """One accordion item, drawn to the live component: a full-width trigger
    row with the title left and the control right, 22px of padding above and
    below, items separated by a single keyline."""
    chev = ('<span style="flex:none;transform:rotate(180deg);line-height:0">'
            if open_ else '<span style="flex:none;line-height:0">')
    return (
        '<div style="padding:22px 0;border-top:1px solid var(--body)">'
        '<div style="display:flex;justify-content:space-between;'
        'align-items:center;gap:22px;cursor:pointer">'
        f'<h3 style="margin:0;font-size:{T["m"]}px;font-weight:500;'
        'font-family:inherit;'   # live's accordion heading is DM Sans, not the serif
        f'color:var(--accent)">{esc(title)}</h3>'
        + (f'<span style="display:flex;align-items:center;gap:16px">{flag}' if flag
           else '<span style="display:flex;align-items:center">')
        + chev + icon('chevron-down', 33, 'var(--accent)') + '</span></span>'
        '</div>'
        + (f'<div style="padding-top:22px">{body}</div>' if open_ and body else '')
        + '</div>')


def accordion(items, label=None, expand_all=True):
    """The live accordion: a keyline above the first item and below the last,
    with the Expand all toggle sitting with the heading, not in the list."""
    head = ''
    if label is not None:
        head = (_h2(label[0], label[1] if len(label) > 1 else '')
                + '<div style="display:flex;align-items:center;gap:14px;'
                  'margin-bottom:27px">'
                + (f'<span style="font-size:{T["s"]}px;font-weight:500;'
                   f'color:var(--themed-text)">Expand all</span>'
                   '<span style="width:39px;height:23px;border-radius:999px;'
                   'background:var(--white);border:1px solid var(--body);'
                   'display:inline-flex;align-items:center;padding:2px">'
                   '<span style="width:17px;height:17px;border-radius:999px;'
                   'background:var(--accent)"></span></span>'
                   if expand_all else '')
                + '</div>')
    return (head, '<div style="border-bottom:1px solid var(--body)">%s</div>'
            % ''.join(items))


def _proj_row(title, status):
    """A project inside a course: title, status, and a link. The brief asks
    for all three."""
    chip = tag('Open') if status == 'open' else tag_closed('Closed')
    return (
        '<div style="display:flex;justify-content:space-between;gap:33px;'
        'align-items:flex-start;padding:16px 0">'
        f'<a href="#" class="u" style="font-size:{T["s"]}px;font-weight:500;'
        f'color:var(--themed-text);flex:1">{esc(title)}</a>'
        '<span style="flex:none">' + chip + '</span></div>')


def collection_page():
    hero = sec(
        'Hero: collection|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses', 'Research projects',
               COLL['title']])
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'max-width:{MEASURE}px;margin:40px 0 0">{esc(COLL["title"])}</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.5;color:var(--body);'
          f'max-width:{MEASURE}px;margin:27px 0 0">{esc(COLL["summary"])}</p>',
        ground='var(--primary)', dark=True,
        pad='%dpx 0 %dpx' % (PAD, PAD))

    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;color:var(--accent)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='18px 0')

    about = sec('Rich text|numiko:rich-text',
                _split('About', _paras(COLL_ABOUT)),
                pad='%dpx 0' % PAD, crest=True)

    items = [_acc_item(course,
                       ''.join(_proj_row(t, s) for t, s in projects),
                       open_=(i == 1))
             for i, (course, projects) in enumerate(COLL_COURSES)]
    head, body = accordion(items, label=('Research projects', ann_new('New slice')))

    slice_ = sec(
        'Project collection|numiko:project-collection (NEW)',
        panel_live('<div class="g">'
              f'<div style="{PANEL_L}">' + head
              + f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">One item per course, listing that '
                'course’s projects in this collection. A project on '
                'several courses appears under each of them.</p>'
              + '</div>'
              f'<div style="{PANEL_R}">' + body
              + '</div></div>'),
        pad='%dpx 0' % PAD)

    note = sec(
        'Note|annotation',
        measure('<div style="border:1px solid var(--border);border-radius:6px;'
                'padding:33px;background:var(--white)">'
                '<div style="display:flex;align-items:center;gap:14px;'
                'margin-bottom:14px">'
                f'<strong style="font-size:{T["s"]}px;color:var(--accent)">'
                'What this replaces</strong>' + ann_new() + '</div>'
                f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">Today this page carries one rich-text '
                'section per course, each repeating the same sentence and '
                'listing its projects by hand. Seven sections, sixteen '
                'projects, all maintained manually. The slice above draws the '
                'same thing from the projects themselves.</p>'
                '<p style="margin:16px 0 0;font-size:%gpx;line-height:1.6;'
                'color:var(--body)">Status is a new field, so live does not '
                'carry it yet. The states shown here are illustrative, except '
                'Virome metagenomics, whose deadline of 1 December 2026 has '
                'in fact passed — on live it still reads as accepting '
                'applications, which is the problem the automatic status '
                'solves.</p>' % T['s']
                + '</div>'),
        pad='0 0 %dpx' % PAD)

    return ('<div data-theme="graduate">'
            + hero + strip + about + slice_ + note + '</div>')


# ============================== retired: course page changes ===========
#
# Dropped from the canvas on 11 December 2026. Section 4 needs no mockup:
# the deliverable is one line of copy on a button and slice that already
# exist. Section 7 is a decision, not a page. Kept here only so the module
# comparison can be rebuilt if GAR asks to see it.
#
# Section 4 of the brief: course pages link to the finder instead of listing
# projects. Section 7: taught modules stay as accordion items, and course
# information sheets need a short version of each.
#
# The modules below are lifted verbatim from the live Core components
# accordion on /admissions/graduate/courses/msc-clinical-embryology, read on
# 11 December 2026. The stray bracket in the second one is on the live page.

MODULES = [
    ('Core module: Essential cellular and molecular biology',
     'Covering nucleic acids, genes, protein structure and function, cell '
     'biology, principles of molecular biology techniques, cell cycle and '
     'cell division, proteomics and metabolomics, and clinical genetics.'),
    ('Core module: Assisted conception – skills and techniques',
     'Covering superovulation protocols, intrauterine insemination, in vitro '
     'fertilisation, in vitro maturation, oocyte/embryo culture and grading, '
     'regulation of fertility treatment in the UK, ethics and assisted '
     'reproduction, carrier screening and pre-implantation genetic testing, '
     'and cryopreservation of ovarian/testicular tissue and gametes for '
     'fertility preservation).'),
    ('Core module: Fertilisation and early embryogenesis',
     'Covering sperm physiology, fertilisation and egg activation, '
     'inheritance of mitochondrial DNA, embryo development and embryo '
     'implantation.'),
]


def _field(label, value, note='', flag=''):
    """An editor-facing field, drawn so the three options can be compared."""
    return (
        '<div style="padding:16px 0;border-top:1px solid var(--border)">'
        '<div style="display:flex;align-items:center;gap:14px;'
        'margin-bottom:8px;flex-wrap:wrap">'
        f'<span style="font-size:{T["xs"]}px;font-weight:500;'
        f'letter-spacing:.04em;text-transform:uppercase;'
        f'color:var(--accent)">{esc(label)}</span>'
        + (f'<span style="flex:none;white-space:nowrap">{flag}</span>'
           if flag else '') + '</div>'
        f'<div style="font-size:{T["s"]}px;line-height:1.5;'
        f'color:var(--body)">{value}</div>'
        + (f'<p style="margin:8px 0 0;font-size:{T["xs"]}px;line-height:1.5;'
           f'color:var(--body);font-style:italic">{esc(note)}</p>'
           if note else '')
        + '</div>')


def _option(letter, name, inner, verdict):
    return (
        '<div style="flex:1;min-width:480px;border:1px solid var(--border);'
        'border-radius:11px;padding:33px;background:var(--white)">'
        '<div style="display:flex;align-items:baseline;gap:14px;'
        'margin-bottom:22px">'
        f'<span style="font-size:{T["l"]}px;font-weight:500;'
        f'color:var(--heading)">{esc(letter)}</span>'
        f'<span style="font-size:{T["m"]}px;font-weight:500;'
        f'color:var(--heading)">{esc(name)}</span></div>'
        + inner
        + f'<p style="margin:22px 0 0;font-size:{T["s"]}px;line-height:1.5;'
          f'color:var(--body)">{esc(verdict)}</p>'
        '</div>')


def course_page():
    hero = sec(
        'Hero: course|numiko:breadcrumb + numiko:hero',
        crumb(['Home', 'Admissions', 'Graduate', 'Courses', 'DPhil in Biology'])
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'max-width:{MEASURE}px;margin:40px 0 0">Course page changes</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.5;color:var(--body);'
          f'max-width:{MEASURE}px;margin:27px 0 0">Two changes the brief asks '
          'for on course pages: a link to the filtered finder instead of a '
          'list of projects, and a shorter version of each taught module for '
          'course information sheets.</p>',
        ground='var(--primary)', dark=True,
        pad='%dpx 0 %dpx' % (PAD, PAD))

    # --- section 4: the link to the finder ------------------------------
    link_block = sec(
        'Course page: link to the finder|numiko:cta (existing slice) (NEW use)',
        panel('<div class="g">'
              '<div style="grid-column:1 / span 4">'
              + _h2('Research projects', ann_new())
              + f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">Course pages do not list projects: some '
                'courses have dozens and the page would run long. The editor '
                'adds this link once, using the course page slices that '
                'already exist, and it does not need changing again.</p>'
              '</div>'
              '<div style="grid-column:5 / span 8">'
              + f'<p style="margin:0 0 33px;font-size:{T["m"]}px;'
                f'line-height:1.6;color:var(--body);max-width:{MEASURE}px">'
                'This course offers research projects funded by the Ellison '
                'Institute of Technology (EIT), in addition to the projects '
                'shown on this page.</p>'
              + '<a class="btn" href="#">View research projects for this '
                'course<span>' + icon('arrow-right', 18) + '</span></a>'
              + f'<p style="margin:27px 0 0;font-size:{T["s"]}px;'
                f'line-height:1.5;color:var(--body)">Opens Find a research '
                'project, already filtered to DPhil in Biology.</p>'
              '</div></div>'),
        pad='%dpx 0' % PAD)

    # --- section 7: modules as they stand today -------------------------
    items = [_acc_item(t, f'<p style="margin:0;font-size:{T["s"]}px;'
                          f'line-height:1.6;color:var(--body)">{esc(b)}</p>',
                       open_=(i == 1))
             for i, (t, b) in enumerate(MODULES)]
    head, body = accordion(items, label=('Core components',))
    modules_now = sec(
        'Course page: taught modules|numiko:accordion (unchanged)',
        panel_live('<div class="g">'
              f'<div style="{PANEL_L}">' + head
              + f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">Modules stay exactly as they are on the '
                'course page. Only the course information sheet needs a '
                'shorter version.</p>'
              '</div>'
              f'<div style="{PANEL_R}">' + body
              + '</div></div>'),
        pad='%dpx 0' % PAD)

    # --- the three options ----------------------------------------------
    t2, b2 = MODULES[2]
    short = ('Sperm physiology, fertilisation and egg activation, embryo '
             'development and implantation.')
    opt_a = _option(
        'A', 'New module accordion item',
        _field('Title', esc(t2))
        + _field('Description', esc(b2))
        + _field('Course information sheet summary', esc(short),
                 flag=' ' + ann_new('New field')),
        'Clear for editors, but every existing module has to be re-entered as '
        'the new item before it can carry a summary.')
    opt_b = _option(
        'B', 'Short summary on the item that exists',
        _field('Title', esc(t2))
        + _field('Description', esc(b2))
        + _field('Course information sheet summary (optional)', esc(short),
                 'Empty, and the sheet falls back to the full description, '
                 'exactly as it behaves now.',
                 flag=' ' + ann_new('New field')),
        'Nothing to re-enter. Editors fill it in as they revise modules, and '
        'the sheet improves course by course.')
    opt_c = _option(
        'C', 'First two sentences, automatically',
        _field('Title', esc(t2))
        + _field('Description', esc(b2))
        + _field('What the sheet would show', esc(b2),
                 'The whole description, unchanged.'),
        'No editor work, but no saving either on this course: every module in '
        'Core components is a single sentence, so two sentences is all of it.')

    options = sec(
        'Course information sheets: options A, B and C|decision (NEW)',
        panel('<div class="g"><div style="grid-column:1 / span 12">'
              + _h2('Course information sheets',
                    ann_unresolved('Question 6 — which option?'))
              + f'<p style="margin:0 0 44px;font-size:{T["s"]}px;'
                f'line-height:1.6;color:var(--body);max-width:1100px">'
                'The sheets need about two sentences per module. All three '
                'options are drawn with the same real module so the '
                'difference is visible rather than described.</p>'
              + '<div style="display:flex;gap:33px;flex-wrap:wrap">'
              + opt_a + opt_b + opt_c + '</div>'
              + f'<p style="margin:44px 0 0;font-size:{T["s"]}px;'
                f'line-height:1.6;color:var(--body);max-width:1100px">'
                'Read on the live MSc in Clinical Embryology page, all eleven '
                'Core components modules are one sentence each, the longest '
                '367 characters. Option C would return the full text for '
                'every one of them. Option B is the only one that needs no '
                're-entering and still gives GAR control of the wording.</p>'
              + '</div></div>'),
        pad='0 0 %dpx' % PAD)

    return ('<div data-theme="graduate">'
            + hero + link_block + modules_now + options + '</div>')


# ============================== board 4: the closed state ==============

def project_closed():
    """The same page once its deadline has passed. Cropped to the only part
    that differs, the way the page-reproduction boards on this canvas are
    cropped: a window onto a longer page, not a shorter page."""
    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;color:var(--accent)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='18px 0')
    note = sec(
        'Note|annotation',
        measure('<div style="border:1px solid var(--border);border-radius:6px;'
                'padding:33px;background:var(--white)">'
                '<div style="display:flex;align-items:center;gap:14px;'
                'margin-bottom:14px">'
                f'<strong style="font-size:{T["s"]}px;color:var(--accent)">'
                'Closed</strong>' + ann_new()
                + ' ' + ann_unresolved('Button label is 1.57:1 - readable?')
                + '</div>'
                f'<p style="margin:0;font-size:{T["s"]}px;line-height:1.6;'
                'color:var(--body)">The status follows the deadline rather '
                'than being set by hand. Everything below the hero is '
                'unchanged, which is the point: the project stays readable '
                'after it closes, and only the action goes away. The button '
                'is disabled rather than removed so the deadline keeps its '
                'context.</p>'
                f'<p style="margin:16px 0 0;font-size:{T["s"]}px;'
                'line-height:1.6;color:var(--body)">Oxford\'s own disabled '
                'colours put the button label at 1.57:1 against its fill, '
                'which is below the point of being readable. Accessibility '
                'rules exempt disabled controls, so it passes, but the chip '
                'and the date are carrying the meaning here, not the '
                'button.</p></div>'),
        pad='%dpx 0' % PAD)
    return ('<div data-theme="graduate">'
            + project_hero(closed=True) + strip + note + '</div>')
