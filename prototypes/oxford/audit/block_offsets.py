# -*- coding: utf-8 -*-
"""Where each annotated block sits down a board, so a note can sit beside it.

The current-state page puts one note per block at board_x + 1990, aligned to
that block's own top. These boards now carry data-block on every section, so
the same convention can be applied here: measure each section's offsetTop at
1920 wide and hand back the list.
"""
import io, os, json, subprocess, importlib.util

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

G = load('g', 'tools/gar2.py')
B = load('b', 'tools/gar_build.py')

JS = """
<script>
var out=[];
var ss=document.querySelectorAll('section[data-block]');
for(var i=0;i<ss.length;i++){
  var r=ss[i].getBoundingClientRect();
  out.push({block:ss[i].getAttribute('data-block'),
            top:Math.round(r.top+window.scrollY),
            h:Math.round(r.height)});
}
var pre=document.createElement('pre');pre.id='blk';
pre.textContent=JSON.stringify(out);document.body.appendChild(pre);
</script>"""


def offsets(body):
    html = B.SHELL.format(title='o', cwd=os.getcwd(), helmet=G.HELMET, body=body)
    html = html.replace('</body>', JS + '</body>')
    src = os.path.abspath('out/_offsets.html')
    io.open(src, 'w', encoding='utf-8').write(html)
    dom = subprocess.run(
        ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
         '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=10000', '--window-size=1920,1200',
         '--dump-dom', 'file://' + src], capture_output=True, text=True).stdout
    import re as _re
    m = _re.search(r'<pre id="blk">(.*?)</pre>', dom, _re.S)
    assert m, 'no block data came back'
    return json.loads(m.group(1).replace('&quot;','"').replace('&amp;','&')
                      .replace('&lt;','<').replace('&gt;','>'))


if __name__ == '__main__':
    out = {}
    for stem, _t, fn in B.BOARDS:
        out[stem] = offsets(fn())
        print('%s: %d blocks' % (stem, len(out[stem])))
        for b in out[stem]:
            print('    y=%-5d h=%-5d %s' % (b['top'], b['h'], b['block']))
    json.dump(out, io.open('measure/gar_blocks.json','w',encoding='utf-8'), indent=1)
