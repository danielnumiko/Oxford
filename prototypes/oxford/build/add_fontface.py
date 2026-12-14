# -*- coding: utf-8 -*-
"""Give every saved Oxford board the Tiempos Headline @font-face.

Every board already names Tiempos Headline first in its heading stack, but
nothing loaded it, so the boards rendered Source Serif 4 for anyone without
the font installed on their own machine. Live serves it itself: one face at
weight 400 pointing at the Light cut.

The saved current-state boards are hand-aligned, so this inserts the single
rule at the top of each sheet and changes nothing else. The GAR boards get
it from ox_sheet.py when they are rebuilt, and are skipped here.
"""
import io
import os
import sys

RULE = ('@font-face{font-family:"Tiempos Headline";font-weight:400;'
        'font-style:normal;font-display:swap;'
        'src:url("fonts/TiemposHeadline-Light.otf") format("opentype")}\n')


def run(folder):
    done, skipped = [], []
    for name in sorted(os.listdir(folder)):
        if not name.endswith('.dc.html'):
            continue
        p = os.path.join(folder, name)
        s = io.open(p, encoding='utf-8').read()
        if '@font-face' in s:
            skipped.append(name)
            continue
        i = s.find('<style>')
        assert i != -1, 'no <style> in ' + name
        i += len('<style>')
        out = s[:i] + '\n' + RULE + s[i:]
        assert len(out) == len(s) + len(RULE) + 1, name
        io.open(p, 'w', encoding='utf-8').write(out)
        done.append(name)
    print('  added to %d boards, %d already had it' % (len(done), len(skipped)))
    return done


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     'oxford-canvas', 'project'))
