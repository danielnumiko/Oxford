"""Diff one of our pages against the same page on live.

The boards lift their copy verbatim, so the text is the join key: wherever
the same words appear on both sides, the type, weight, colour and font can be
compared directly. Anything that differs is either a bug or a decision, and
the point of the audit is to make sure every one of them is the second.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(os.path.dirname(HERE), 'audit')
FIELDS = ('size', 'weight', 'lh', 'colour', 'font')

# Text is the join key, so the same words in a different role on each side
# look like a difference when they are not. Each entry says which role each
# side is playing, so a real regression is never lost in the noise.
ROLE_MISMATCH = {
    'finder': {
        'accepting applications':
            'live: a filter button. ours: a filter control, our own design',
        'biology':
            'live: the applied-filter chip. ours: the search field term',
        'dphil in biology':
            'live: a result heading. ours: the breadcrumb',
        'dphil in biochemistry':
            'live: a result heading. ours: a result meta value',
    },
}


def index(rows):
    out = {}
    for r in rows:
        out.setdefault(r['t'][:38].lower().strip(), r)
    return out


def diff(live_path, ours_path):
    live = index(json.load(open(live_path))['text'])
    ours = index(json.load(open(ours_path))['text'])
    matched, issues, missing = 0, [], []
    for k, lv in sorted(live.items()):
        ov = ours.get(k)
        if ov is None:
            missing.append(k)
            continue
        matched += 1
        bad = [(f, lv[f], ov[f]) for f in FIELDS if lv[f] != ov[f]]
        if bad:
            issues.append((k, bad))
    return matched, issues, missing


if __name__ == '__main__':
    name = sys.argv[1]
    m, issues, missing = diff(os.path.join(AUDIT, 'live-%s.json' % name),
                              os.path.join(AUDIT, 'ours-%s.json' % name))
    known = ROLE_MISMATCH.get(name, {})
    noted = [(k, b) for k, b in issues if k in known]
    issues = [(k, b) for k, b in issues if k not in known]
    print('compared %d text runs that appear on both\n' % m)
    if not issues:
        print('  no differences in type, weight, line height, colour or font')
    for k, bad in issues:
        print('  %s' % k)
        for f, l, o in bad:
            print('      %-7s live %-22s ours %s' % (f, l, o))
    if noted:
        print('\nsame words, different job on each side (not differences):')
        for k, _ in noted:
            print('  %-24s %s' % (k, known[k]))
    if missing:
        print('\nin live, not found in ours (%d):' % len(missing))
        for k in missing:
            print('   ', k)
