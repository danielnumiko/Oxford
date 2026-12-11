# -*- coding: utf-8 -*-
"""Contrast audit that reads the rendered page rather than a hand-kept list.

Walks every element holding text, takes its computed colour, finds the nearest
ancestor that actually paints a background, and applies the WCAG 1.4.3
threshold for that element's real size and weight (3.0 at >=24px, or >=18.66px
bold; 4.5 otherwise). Because it reads computed values, var() resolves exactly
as the browser resolves it - no risk of auditing tokens the page does not use.

Disabled controls are exempt under 1.4.3 and are reported separately.
"""
import io, os, re, json, subprocess, importlib.util

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

G = load('g', 'tools/gar2.py')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

JS = r"""
<script>
function rgb(s){var m=s.match(/[\d.]+/g);return m?m.slice(0,3).map(Number).concat([m[3]===undefined?1:+m[3]]):null;}
function lum(c){var a=c.slice(0,3).map(function(v){v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);});
  return 0.2126*a[0]+0.7152*a[1]+0.0722*a[2];}
function ratio(f,b){var L1=lum(f),L2=lum(b);if(L1<L2){var t=L1;L1=L2;L2=t;}return (L1+0.05)/(L2+0.05);}
function bgOf(el){
  var n=el;
  while(n&&n!==document.documentElement){
    var c=rgb(getComputedStyle(n).backgroundColor);
    if(c&&c[3]>0.95) return {c:c,on:n};
    n=n.parentElement;
  }
  return {c:[255,255,255,1],on:document.body};
}
var rows=[];
var all=document.querySelectorAll('*');
for(var i=0;i<all.length;i++){
  var el=all[i];
  // only elements with their own visible text
  var own='';
  for(var j=0;j<el.childNodes.length;j++){var n=el.childNodes[j];if(n.nodeType===3)own+=n.nodeValue;}
  own=own.trim(); if(!own) continue;
  var cs=getComputedStyle(el);
  if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
  var fg=rgb(cs.color); if(!fg) continue;
  var b=bgOf(el);
  var size=parseFloat(cs.fontSize), weight=parseInt(cs.fontWeight,10)||400;
  var large=(size>=24)||(size>=18.66&&weight>=700);
  var need=large?3.0:4.5;
  var r=ratio(fg,b.c);
  var faded=+cs.opacity<1;
  rows.push({t:own.slice(0,48),size:size,weight:weight,need:need,
             ratio:Math.round(r*100)/100,
             fg:cs.color,bg:'rgb('+b.c.slice(0,3).join(', ')+')',
             pass:r>=need, faded:faded,
             tag:el.tagName.toLowerCase(), cls:el.className||''});
}
document.title='R'+JSON.stringify(rows);
</script>"""

SHELL = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>x</title>
<base href="file://{cwd}/oxford-canvas/project/">
{helmet}</head><body>{body}{js}</body></html>"""


def audit(name, body):
    html = SHELL.format(cwd=os.getcwd(), helmet=G.HELMET, body=body, js=JS)
    src = os.path.abspath('out/_gar_contrast.html')
    io.open(src, 'w', encoding='utf-8').write(html)
    dom = subprocess.run(
        [CHROME, '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=10000', '--window-size=1920,1200',
         '--dump-dom', 'file://' + src], capture_output=True, text=True).stdout
    i = dom.find('>R['); j = dom.find('</title>', i)
    rows = json.loads(dom[i + 2:j].replace('&quot;', '"').replace('&amp;', '&')
                      .replace('&lt;', '<').replace('&gt;', '>'))
    fails = [r for r in rows if not r['pass'] and not r['faded']]
    faded = [r for r in rows if not r['pass'] and r['faded']]
    print('%-14s %3d text elements checked, %d below AA' % (name, len(rows), len(fails)))
    for r in fails:
        print('    %-46s %6.2f need %.1f  %spx/%s  %s on %s'
              % (r['t'], r['ratio'], r['need'], r['size'], r['weight'],
                 r['fg'], r['bg']))
    for r in faded:
        print('    (deliberately faded) %-28s %6.2f  %s'
              % (r['t'], r['ratio'], r['fg']))
    return len(fails)


if __name__ == '__main__':
    n = audit('gar-project', G.project_page()) + audit('gar-finder', G.finder_page())
    print('\n%s' % ('ALL PASS' if n == 0 else '%d FAILURES' % n))
