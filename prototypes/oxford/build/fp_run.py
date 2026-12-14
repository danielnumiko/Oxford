"""Fingerprint one of our built pages, headlessly, to JSON on disk.

The live side has to be read through the browser pane, because ox.ac.uk
refuses headless Chrome. This is the other half: the same script, the same
measurements, run against our own build so the two can be diffed.
"""
import json, os, re, subprocess, sys

CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.join(os.path.dirname(HERE), 'proto')


def run(page, out_path, width=1920, height=1080):
    fp = open(os.path.join(HERE, 'fingerprint.js')).read()
    src = open(os.path.join(PROTO, page)).read()
    inject = ('<script>setTimeout(function(){'
              'var r = ' + fp + ';'
              'var p=document.createElement("pre");p.id="fp";'
              'p.textContent=JSON.stringify(r);'
              'document.body.appendChild(p);},2200);</script>')
    tmp = os.path.join(PROTO, '_fp.html')
    open(tmp, 'w').write(src.replace('</body>', inject + '</body>')
                         if '</body>' in src else src + inject)
    try:
        r = subprocess.run(
            [CH, '--headless', '--disable-gpu', '--no-first-run',
             '--allow-file-access-from-files', '--hide-scrollbars',
             '--virtual-time-budget=16000',
             '--window-size=%d,%d' % (width, height),
             '--dump-dom', 'file://' + tmp],
            capture_output=True, text=True)
        m = re.search(r'<pre id="fp">(.*?)</pre>', r.stdout, re.S)
        assert m, 'no fingerprint produced for ' + page
        raw = (m.group(1).replace('&quot;', '"').replace('&amp;', '&')
               .replace('&lt;', '<').replace('&gt;', '>'))
        data = json.loads(raw)
    finally:
        os.remove(tmp)
    json.dump(data, open(out_path, 'w'), indent=1)
    return data


if __name__ == '__main__':
    d = run(sys.argv[1], sys.argv[2])
    print('%s: %d text runs, %d bands, %d boxes'
          % (sys.argv[1], len(d['text']), len(d['bands']), len(d['boxes'])))
