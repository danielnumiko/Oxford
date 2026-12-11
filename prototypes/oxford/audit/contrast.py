# -*- coding: utf-8 -*-
"""Walk every pattern board in a real browser and report text that fails WCAG AA.

Done in Chrome rather than by parsing the markup because the thing that
matters is the *effective* colour: inherited colour, an opacity on some
ancestor, and whatever ground is actually behind it after transparent
parents are walked through. None of that is readable off a style attribute.

Text sitting over a photograph is reported separately - a photograph has no
single luminance, so it is a judgement call, not a number.
"""
import io, json, os, re, subprocess, sys, importlib.util

def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

B = load('b', 'tools/patterns_build.py')
P, R, M = B.P, B.R, B.M

PROBE = r"""
function lum(c){var f=c.map(function(v){v/=255;
  return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);});
  return 0.2126*f[0]+0.7152*f[1]+0.0722*f[2];}
function parse(s){var m=s.match(/rgba?\(([^)]+)\)/);if(!m)return null;
  var p=m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);
  return {c:[p[0],p[1],p[2]],a:p.length>3?p[3]:1};}
function over(fg,bg,a){return fg.map(function(v,i){return v*a+bg[i]*(1-a);});}

function ground(el){
  // Walk up for the first opaque background, flagging any image on the way.
  // An <img> painted behind the text counts: the first version of this only
  // looked at background-image, so the duotone pair - white and navy text
  // straight over a photograph - passed silently.
  var img=false,node=el;
  while(node&&node!==document.documentElement){
    var cs=getComputedStyle(node);
    if(cs.backgroundImage&&cs.backgroundImage!=='none')img=true;
    if(!img){
      var kids=node.children;
      for(var k=0;k<kids.length;k++){
        if(kids[k].tagName==='IMG'||kids[k].tagName==='PICTURE'||kids[k].tagName==='SVG'){
          var ks=getComputedStyle(kids[k]);
          // only one that is painted behind, not an inline icon in the text
          if(ks.position==='absolute'||ks.position==='fixed'){img=true;break;}
        }
      }
    }
    var b=parse(cs.backgroundColor);
    if(b&&b.a>=0.999)return {c:b.c,img:img};
    if(b&&b.a>0){var up=ground(node.parentElement||document.body);
      return {c:over(b.c,up.c,b.a),img:img||up.img};}
    node=node.parentElement;
  }
  return {c:[255,255,255],img:img};
}
function alpha(el){var a=1,n=el;
  while(n&&n!==document.documentElement){a*=parseFloat(getComputedStyle(n).opacity||1);
    n=n.parentElement;}
  return a;}

var out=[];
document.querySelectorAll('[data-pat]').forEach(function(root){
  var pat=root.getAttribute('data-pat');
  root.querySelectorAll('*').forEach(function(el){
    var txt='';
    for(var i=0;i<el.childNodes.length;i++){
      var n=el.childNodes[i];
      if(n.nodeType===3)txt+=n.nodeValue;
    }
    txt=txt.replace(/\s+/g,' ').trim();
    if(!txt)return;
    var cs=getComputedStyle(el);
    var fg=parse(cs.color); if(!fg)return;
    var g=ground(el);
    var a=alpha(el)*fg.a;
    var eff=over(fg.c,g.c,a);
    var L1=lum(eff),L2=lum(g.c);
    var r=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    var size=parseFloat(cs.fontSize);
    var w=parseInt(cs.fontWeight,10)||400;
    var large=size>=24||(size>=18.66&&w>=700);
    var need=large?3:4.5;
    if(r<need+0.001){
      out.push({pat:pat,txt:txt.slice(0,58),size:Math.round(size*10)/10,
                weight:w,ratio:Math.round(r*100)/100,need:need,
                fg:cs.color,over:g.img?'image':('rgb('+g.c.map(Math.round).join(',')+')')});
    }
  });
});
var pre=document.createElement('pre'); pre.id='out';
pre.textContent=JSON.stringify(out); document.body.appendChild(pre);
"""

SHELL = """<!doctype html><html lang="en"><head><meta charset="utf-8">
%(helmet)s
</head><body style="margin:0;width:1920px">%(body)s
<script>
function go(){%(probe)s}
if(document.fonts&&document.fonts.ready){document.fonts.ready.then(function(){setTimeout(go,80);});}
else{setTimeout(go,500);}
</script></body></html>"""

if __name__ == '__main__':
    pairs = json.load(io.open('zips/json/pairs_l2.json', encoding='utf-8'))
    R.IMG = {R.norm(h): f for h, f in pairs
             if os.path.exists('oxford-canvas/project/img/' + f)}
    parts = []
    for stem, name, _k, fn in B.ALL if hasattr(B, 'ALL') else (B.LADDER + B.RANGE):
        for j, alt in enumerate(B.STANDIN.get(stem, [fn])):
            label = name if j == 0 else '%s (state %d)' % (name, j)
            parts.append('<div data-pat="%s">%s</div>' % (label, alt()))
    html = SHELL % dict(helmet=R.HELMET.replace('<helmet>', '').replace('</helmet>', ''),
                        body=''.join(parts), probe=PROBE)
    path = os.path.abspath('measure/_contrast.html')
    io.open(path, 'w', encoding='utf-8').write(html)
    out = subprocess.run(
        [M.CHROME, '--headless', '--disable-gpu', '--no-first-run',
         '--virtual-time-budget=20000', '--window-size=1920,1200',
         '--dump-dom', 'file://' + path],
        capture_output=True, text=True, timeout=300).stdout
    m = re.search(r'<pre id="out">(.*?)</pre>', out, re.S)
    if not m:
        sys.exit('probe did not report; chrome returned %d bytes' % len(out))
    rows = json.loads(m.group(1).replace('&quot;', '"').replace('&amp;', '&')
                      .replace('&lt;', '<').replace('&gt;', '>'))
    onimg = [r for r in rows if r['over'] == 'image']
    hard = [r for r in rows if r['over'] != 'image']
    print('%d text runs fail AA on a flat ground; %d more sit over a photograph\n'
          % (len(hard), len(onimg)))
    for r in sorted(hard, key=lambda r: r['ratio']):
        print('  %-34s %4.2f (needs %.1f)  %gpx/%d  %s on %s\n      "%s"'
              % (r['pat'], r['ratio'], r['need'], r['size'], r['weight'],
                 r['fg'], r['over'], r['txt']))
    if onimg:
        print('\n  over a photograph, judge by eye:')
        for r in sorted(onimg, key=lambda r: r['ratio']):
            print('  %-34s %4.2f  %gpx  "%s"' % (r['pat'], r['ratio'], r['size'], r['txt']))
