# -*- coding: utf-8 -*-
"""How much text sits at each size, weighted by how much of it there is.

Renders a board and, for every element with its own text, records the computed
font-size against the number of characters set at it. Comparing that profile
between the GAR boards and the current-state pages says whether the new pages
really do run smaller, rather than relying on an impression.
"""
import io, os, json, subprocess, sys, glob

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

JS = r"""
<script>
var rows=[];
var all=document.querySelectorAll('*');
for(var i=0;i<all.length;i++){
  var el=all[i], own='';
  for(var j=0;j<el.childNodes.length;j++){var n=el.childNodes[j];if(n.nodeType===3)own+=n.nodeValue;}
  own=own.replace(/\s+/g,' ').trim(); if(!own) continue;
  var cs=getComputedStyle(el);
  if(cs.display==='none'||cs.visibility==='hidden') continue;
  var tag=el.tagName.toLowerCase();
  var heading=/^h[1-6]$/.test(tag);
  rows.push({s:Math.round(parseFloat(cs.fontSize)*100)/100, n:own.length, h:heading,
             w:parseInt(cs.fontWeight,10)||400});
}
document.title='R'+JSON.stringify(rows);
</script>"""


def profile(path_or_html, is_file=True):
    if is_file:
        src = os.path.abspath(path_or_html)
        html = io.open(src, encoding='utf-8').read()
        # strip the dc script block so it renders as a plain page
        html = html.replace('<script src="./support.js"></script>', '')
        html = html.split('<script type="text/x-dc"')[0]
        html = ('<!doctype html><html><head><meta charset="utf-8">'
                '<base href="file://%s/oxford-canvas/project/">' % os.getcwd()
                + html.split('<head>', 1)[1] if '<head>' in html else html)
        html = html + JS + '</body></html>'
    else:
        html = path_or_html
    tmp = os.path.abspath('out/_type.html')
    io.open(tmp, 'w', encoding='utf-8').write(html)
    dom = subprocess.run(
        [CHROME, '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=9000', '--window-size=1920,1200',
         '--dump-dom', 'file://' + tmp], capture_output=True, text=True).stdout
    i = dom.find('>R['); j = dom.find('</title>', i)
    return json.loads(dom[i+2:j].replace('&quot;','"').replace('&amp;','&')
                      .replace('&lt;','<').replace('&gt;','>'))


def report(label, files):
    agg = {}
    for f in files:
        for r in profile(f):
            if r['h']:
                continue            # headings separately; body copy is the question
            agg[r['s']] = agg.get(r['s'], 0) + r['n']
    total = sum(agg.values()) or 1
    print('\n%s  (%d characters of non-heading text)' % (label, total))
    for s in sorted(agg, reverse=True):
        pct = 100.0 * agg[s] / total
        bar = '#' * int(pct / 2)
        print('   %6.2fpx  %6.1f%%  %-26s %d chars' % (s, pct, bar, agg[s]))


if __name__ == '__main__':
    P = 'oxford-canvas/project/'
    report('CURRENT STATE (two representative pages)',
           [P+'work-Applying.dc.html', P+'work-Applying-2.dc.html'])
    report('GAR research project page', [P+'gar-project.dc.html'])
    report('GAR finder listing', [P+'gar-finder.dc.html'])
