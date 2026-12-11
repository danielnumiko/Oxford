# -*- coding: utf-8 -*-
"""Prove the canvas boards and the prototype carry the same pages.

Two artifacts, one source. This compares what each actually holds, so a
page can never be updated in one place and not the other.
"""
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOARDS = os.path.join(ROOT, 'oxford-canvas', 'project')
PROTO = os.path.join(ROOT, 'proto')
SLUGS = ('gar-course', 'gar-finder', 'gar-collection', 'gar-project',
         'gar-project-closed')


def page(path):
    s = io.open(path, encoding='utf-8').read()
    i = s.index('<div data-theme="graduate">')
    j = s.rindex('</div>') + len('</div>')
    return s[i:j]


def check(verbose=True):
    bad = []
    for slug in SLUGS:
        a = page(os.path.join(BOARDS, slug + '.dc.html'))
        b = page(os.path.join(PROTO, slug + '.html'))
        a = re.sub(r'(gar-[a-z-]+)\.dc\.html', r'\1.html', a)
        same = a == b
        if not same:
            bad.append(slug)
        if verbose:
            print('  %-24s %s' % (slug, 'same' if same else
                                  'DIFFERENT (%d vs %d)' % (len(a), len(b))))
    if bad:
        raise AssertionError('canvas and prototype differ: ' + ', '.join(bad))
    if verbose:
        print('  canvas and prototype carry the same five pages')


if __name__ == '__main__':
    check()
