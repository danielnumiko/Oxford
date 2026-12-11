# -*- coding: utf-8 -*-
"""Walk the prototype's links and prove you can always get home.

Daniel found he could reach the finder and the projects but had no route
back to the course page: the crumb trail was flat text on every page but
one. A link graph that is only ever walked forwards hides that, so this
checks reachability in the direction people actually get stuck in.
"""
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.join(os.path.dirname(HERE), 'proto')
HOME = 'gar-course.html'
PAGES = (HOME, 'gar-finder.html', 'gar-collection.html', 'gar-project.html',
         'gar-project-closed.html')


def links(page):
    s = io.open(os.path.join(PROTO, page), encoding='utf-8').read()
    out = set()
    for href in re.findall(r'href="([^"]+)"', s):
        if href in PAGES:
            out.add(href)
    return out


def hops_home(start, graph):
    """Shortest number of clicks from start to the course page."""
    seen, edge, n = {start}, [start], 0
    while edge:
        if HOME in edge:
            return n
        nxt = []
        for p in edge:
            for q in graph[p]:
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        edge, n = nxt, n + 1
    return None


def check(verbose=True):
    graph = dict((p, links(p)) for p in PAGES)
    stranded, dead = [], []
    for p in PAGES:
        n = hops_home(p, graph)
        if n is None:
            stranded.append(p)
        if not graph[p] - {p}:
            dead.append(p)
        if verbose:
            print('  %-24s %-18s %d links out' % (
                p, 'home in %d' % n if n is not None else 'NO WAY HOME',
                len(graph[p])))
    if stranded:
        raise AssertionError('no route back to the course page from: '
                             + ', '.join(stranded))
    if dead:
        raise AssertionError('dead end, nothing links out: ' + ', '.join(dead))
    if verbose:
        print('  every page can reach the course page')


if __name__ == '__main__':
    check()
