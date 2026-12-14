"""Rebuild the two GAR boards from source and put them through the same
token pipeline every other board goes through.

  gar2.py (content + structure)
     -> gar_build.py        writes raw boards into the canvas folder
     -> snap_spacing        spacing onto Oxford's two live scales
     -> align_rest          colour, type and radius onto live names
     -> the shared sheet

Run this instead of gar_build.py directly: gar_build.py writes boards with
raw literals in them, which would undo the binding.
"""
import io, os, re, sys, shutil, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'oxford-canvas', 'project')
BOARDS = ('gar-project.dc.html', 'gar-finder.dc.html',
          'gar-project-closed.dc.html', 'gar-collection.dc.html',
          'gar-course.dc.html')


def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    sys.modules[n] = m
    s.loader.exec_module(m)
    return m


def main():
    keep = {}
    for b in BOARDS:                      # gar_build writes straight into OUT
        p = os.path.join(OUT, b)
        if os.path.exists(p):
            keep[b] = io.open(p, encoding='utf-8').read()

    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'gar_build.py')],
                       cwd=ROOT, capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        for b, s in keep.items():         # put the good ones back
            io.open(os.path.join(OUT, b), 'w', encoding='utf-8').write(s)
        raise SystemExit('gar_build failed; boards restored')

    os.chdir(ROOT)
    snap = load('snap_spacing', os.path.join(HERE, 'snap_spacing.py'))
    align = load('align_rest', os.path.join(HERE, 'align_rest.py'))
    sheet_mod = load('ox_sheet', os.path.join(HERE, 'ox_sheet.py'))
    sheet = sheet_mod.token_layer() + '\n' + sheet_mod.BODY

    RAD = re.compile(r'(border[a-z-]*radius):\s*([0-9.]+)px')

    def bind_radius(attr):
        def rep(m):
            v = int(float(m.group(2)))
            return '%s:var(%s)' % (m.group(1),
                                   '--radius-pill' if v > 20 else '--radius-%d' % v)
        return RAD.sub(rep, attr)

    for b in BOARDS:
        p = os.path.join(OUT, b)
        html = io.open(p, encoding='utf-8').read()
        html = snap.process(html)
        html = align.process(html)
        # radius binding, skipping style/script
        spans = [(m.start(), m.end()) for m in
                 re.finditer(r'<(style|script)\b.*?</\1>', html, re.S)]
        out, pos = [], 0
        for m in re.finditer(r'style="([^"]*)"', html):
            if any(a <= m.start() < c for a, c in spans):
                continue
            new = bind_radius(m.group(1))
            if new != m.group(1):
                out.append(html[pos:m.start(1)]); out.append(new); pos = m.end(1)
        out.append(html[pos:])
        html = ''.join(out)
        html, n = re.subn(r'(<style>)(.*?)(</style>)',
                          lambda mm: mm.group(1) + '\n' + sheet + mm.group(3),
                          html, count=1, flags=re.S)
        assert n == 1, b
        io.open(p, 'w', encoding='utf-8').write(html)
        print('  bound  %-22s %d chars' % (b, len(html)))

    lit = 0
    for b in BOARDS:
        s = re.sub(r'<style>.*?</style>', '', io.open(os.path.join(OUT, b), encoding='utf-8').read(), flags=re.S)
        for attr in re.findall(r'style="([^"]*)"', s):
            lit += len(re.findall(r'#[0-9a-fA-F]{3,6}\b', attr))
            lit += len(re.findall(r'font-size:\s*[0-9.]+px', attr))
    print('literals remaining across both boards: %d' % lit)

    # The canvas and the prototype are two artifacts off one source, so they
    # are rebuilt together and never separately. Daniel asked for both to be
    # updated on every change; doing it here means it cannot be forgotten.
    print('prototype:')
    proto = load('proto', os.path.join(HERE, 'proto_build.py'))
    proto.build()

    print('sync:')
    load('sync', os.path.join(HERE, 'sync_check.py')).check()

    print('journey:')
    load('journey', os.path.join(HERE, 'journey_check.py')).check()

    # Spacing is the one thing the colour and type checks never saw: a
    # number typed by hand sits on the page looking plausible and quietly
    # misses live's step. This reports anything off it.
    print('spacing:')
    load('space', os.path.join(HERE, 'space_audit.py')).main()


if __name__ == '__main__':
    main()
