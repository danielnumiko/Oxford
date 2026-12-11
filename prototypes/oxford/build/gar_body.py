# -*- coding: utf-8 -*-
# The two page builders. Appended to gar_head.py + the lifted content.

def panel(inner, pad=GUTTER, extra=''):
    return ('<div style="background:#fff;border-radius:%dpx;padding:%dpx;%s">%s</div>'
            % (RAD_CARD, pad, extra, inner))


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

def project_page():
    hero_inner = (
        crumb(['Home', 'Admissions', 'Graduate', 'Courses', 'Research projects',
               P['title']])
        + f'<h1 style="font-size:{T["hh"]}px;color:var(--heading);'
          f'max-width:{MEASURE}px;margin:40px 0 0">{esc(P["title"])}</h1>'
        + f'<p style="font-size:{T["m"]}px;line-height:1.5;color:var(--body);'
          f'max-width:{MEASURE}px;margin:27px 0 0">{esc(P["summary"])}</p>'
        + '<div style="display:flex;gap:11px;flex-wrap:wrap;margin-top:40px">'
        + tag('Accepting applications')
        + tag_outline(P['funding_status'])
        + tag_outline(P['collection'])
        + '</div>'
        + '<div style="display:flex;align-items:center;gap:27px;flex-wrap:wrap;'
          'margin-top:40px">'
        + '<a class="btn" href="#">Apply for this project<span>'
        + icon('arrow-right', 18) + '</span></a>'
        + f'<span style="font-size:{T["s"]}px;line-height:1.4;'
          f'color:var(--body)">Closes {esc(P["deadline"])}</span>'
        + ann_new() + '</div>')
    hero = sec('Hero: title + summary|numiko:breadcrumb + numiko:hero',
               hero_inner, ground='var(--primary)', dark=True,
               pad='%dpx 0 %dpx' % (PAD, PAD_BIG))

    # the gold contents strip the live page carries. --primary is gold in the
    # graduate light scope, so this is the token, not a painted-in colour.
    strip = sec('Section menu|nav in block-numiko-mainpagecontent',
                '<span style="display:inline-flex;align-items:center;gap:10px;'
                f'font-size:{T["s"]}px;font-weight:500;color:var(--accent)">'
                'Show contents' + icon('chevron-down', 18) + '</span>',
                ground='var(--primary)', pad='18px 0')

    facts = ''.join([
        _fact('Reference ID',
              f'<span style="font-variant-numeric:tabular-nums">{esc(P["ref"])}</span>',
              ' ' + ann_new() + ' ' + ann_unresolved('Format unresolved')),
        _fact('Course offering this project',
              f'<a href="#" class="u">{esc(P["course"])}</a>'),
        _fact('Supervisor(s)',
              '<span style="display:block">Ellison Institute of Technology: '
              f'{esc(P["sup_eit"])}</span>'
              '<span style="display:block;margin-top:8px">University of Oxford: '
              f'{esc(P["sup_ox"])}</span>'),
        _fact('Funding',
              tag(P['funding_status'])
              + f'<span style="display:block;margin-top:14px;font-size:{T["m"]}px;'
                'line-height:1.6">' + esc(P['funding_text']) + '</span>',
              ' ' + ann_new('New: status')),
        _fact('Application deadline', esc(P['deadline']), ' ' + ann_new()),
        _fact('Subject area', esc(P['subject']),
              ' ' + ann_new() + ' ' + ann_unresolved('Taxonomy not yet defined')),
        _fact('Project collection',
              f'<a href="#" class="u">{esc(P["collection"])}</a>', ' ' + ann_new()),
        _fact('Places available', esc(P['places'])),
        _fact('Mode of study and expected length', esc(P['mode'])),
    ])
    keyfacts = sec(
        'Key facts|numiko:key-facts (NEW)',
        panel('<div class="g">'
              '<div style="grid-column:1 / span 4">'
              f'<h2 style="font-size:{T["h"]}px;color:var(--heading)">Key facts</h2>'
              f'<p style="margin-top:22px;font-size:{T["s"]}px;line-height:1.6;'
              'color:var(--body)">On the live page every one of these sits inside '
              'a collapsed accordion. The call asked for supervisors and funding '
              'to be prominent near the top, so they are read out here instead. '
              'That is the one place this board departs from an existing '
              'component.</p></div>'
              '<dl style="grid-column:6 / span 7;margin:0">' + facts + '</dl>'
              '</div>',
              extra='border-left:11px solid var(--primary)'),
        pad='%dpx 0 33px' % PAD)

    body = sec(
        'Rich text|numiko:rich-text',
        panel(_h2('Project description')
              + _paras(P_DESC)
              + _h3('Skills required') + _ul(P_SKILLS_REQ)
              + _h3('Skills to be developed') + _ul(P_SKILLS_DEV)
              + '<div style="height:60px"></div>'
              + _h2('Relevant background reading', ann_new())
              + _ul(P_READING, size=T['s'])
              + '<div style="height:60px"></div>'
              + _h2('Additional entry requirements', ann_new())
              + _paras(P_ELIGIBILITY)
              + '<div style="height:60px"></div>'
              + _h2('How to apply')
              + ''.join(_h3(h) + _paras(ps) for h, ps in P_APPLY)),
        pad='0 0 33px')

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
