# -*- coding: utf-8 -*-
"""Every spacing value on the boards, measured against live's own scale.

Live sizes space on a 5.5px step: --fl-3xs 5.5 through --fl-4xl 132, with
--sp-N for the handful of fixed values. Anything off that step is a number
somebody typed rather than a decision the scale made, so it is the first
place to look when spacing does not match live.
"""
import io, os, re, sys, collections

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'proto')
BOARDS = ['gar-course.html', 'gar-finder.html', 'gar-project.html',
          'gar-collection.html', 'gar-project-closed.html']

FL = {5.5: '--fl-3xs', 11: '--fl-2xs', 16.5: '--fl-xs', 22: '--fl-sm',
      33: '--fl-md', 44: '--fl-lg', 66: '--fl-xl', 88: '--fl-2xl',
      110: '--fl-3xl', 132: '--fl-4xl'}
STATIC = (2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36, 40)

PROPS = ('padding', 'padding-top', 'padding-right', 'padding-bottom',
         'padding-left', 'margin', 'margin-top', 'margin-right',
         'margin-bottom', 'margin-left', 'gap', 'row-gap', 'column-gap')
VAL = re.compile(r'(-?[0-9]+(?:\.[0-9]+)?)px')


def token_for(v):
    a = abs(v)
    if a == 0:
        return '0'
    if a in FL:
        return 'var(%s)' % FL[a]
    if a == int(a) and int(a) in STATIC:
        return 'var(--sp-%d)' % int(a)
    return None


def scan():
    here = collections.defaultdict(lambda: collections.Counter())
    for b in BOARDS:
        p = os.path.join(OUT, b)
        s = re.sub(r'<style>.*?</style>', '', io.open(p, encoding='utf-8').read(),
                   flags=re.S)
        for attr in re.findall(r'style="([^"]*)"', s):
            for decl in attr.split(';'):
                if ':' not in decl:
                    continue
                prop, val = decl.split(':', 1)
                prop = prop.strip()
                if prop not in PROPS:
                    continue
                for num in VAL.findall(val):
                    here[prop][float(num)] += 1
    return here


def main():
    here = scan()
    off, on = [], []
    for prop in sorted(here):
        for v, n in sorted(here[prop].items()):
            (on if token_for(v) else off).append((prop, v, n))
    print('spacing values in use: %d on live\'s scale, %d off it'
          % (len(on), len(off)))
    if off:
        print('\noff the scale (a typed number, not a step):')
        for prop, v, n in sorted(off, key=lambda r: -r[2]):
            near = min(FL, key=lambda k: abs(k - abs(v)))
            print('  %-14s %7gpx  x%-3d  nearest step %gpx (%s)'
                  % (prop, v, n, near, FL[near]))
    raw = sum(n for _, _, n in on)
    print('\n%d values already sit on the scale but are written as raw px'
          % raw)
    return 1 if off else 0


if __name__ == '__main__':
    sys.exit(main())
