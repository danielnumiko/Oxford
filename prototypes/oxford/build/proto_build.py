# -*- coding: utf-8 -*-
"""Write the GAR pages as a standalone clickable prototype.

The canvas boards are tall static frames. This writes the same pages as
ordinary HTML documents and puts them behind a 1920x1080 viewport, so the
journey is walked at the size it was designed for rather than scrolled as
one long image. Same source, same sheet: nothing is drawn twice.
"""
import io
import os
import re
import shutil
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'oxford-canvas', 'project')
OUT = os.path.join(ROOT, 'proto')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = load('g', os.path.join(HERE, 'gar2.py'))

PAGES = [
    ('gar-course', 'DPhil in Biology', G.course_page),
    ('gar-finder', 'Find a research project', G.finder_page),
    ('gar-collection', 'Ellison Institute of Technology', G.collection_page),
    ('gar-project', 'Virome metagenomics from clinical samples', G.project_page),
    ('gar-project-closed', 'Virome metagenomics from clinical samples',
     G.project_closed),
]

DOC = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1920">
<title>{title} | Oxford University</title>
{head}
</head>
<body style="margin:0">
{body}
</body>
</html>
"""


def _slice(path):
    """Lift the sheet and the page out of a built board.

    The prototype is cut from the boards, not rebuilt from gar2, because the
    boards have been through the binding passes: spacing snapped, colours and
    radii bound to tokens. Building from source again would hand the
    prototype untokenised markup and let the two drift apart silently.
    """
    s = io.open(path, encoding='utf-8').read()
    h0 = s.index('<helmet>') + len('<helmet>')
    h1 = s.index('</helmet>')
    head = s[h0:h1].strip()
    b0 = s.index('<div data-theme="graduate">')
    b1 = s.rindex('</div>') + len('</div>')
    return head, s[b0:b1]


def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'img'))

    for slug, title, _ in PAGES:
        board = os.path.join(SRC, slug + '.dc.html')
        assert os.path.exists(board), 'build the boards first: ' + board
        head, body = _slice(board)
        # the boards link to one another as .dc.html; the prototype drops it
        body = re.sub(r'(gar-[a-z-]+)\.dc\.html', r'\1.html', body)
        io.open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8').write(
            DOC.format(title=title, head=head, body=body))

    for asset in ('img/oxford-logo.svg', 'logo-overlay.svg',
                  'img/387a8873-jpg-avif.jpg'):
        shutil.copyfile(os.path.join(SRC, asset), os.path.join(OUT, asset))

    io.open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(SHELL)
    for f in sorted(os.listdir(OUT)):
        q = os.path.join(OUT, f)
        if os.path.isfile(q):
            print('  %-28s %d' % (f, os.path.getsize(q)))


SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Oxford research projects prototype</title>
<meta name="claude:search" content="A clickable prototype of the Oxford
University graduate research project pages, shown in a 1920 by 1080 desktop
viewport that scales to fit the window. You walk the journey from a course
page to the project finder, a project collection, and a research project page
in both its open and closed states. It looks like the live ox.ac.uk graduate
admissions site, in teal and gold.">
<style>
  *{box-sizing:border-box}
  html,body{margin:0;height:100%;background:#1b1b1a;
    font-family:"DM Sans",Helvetica,Arial,sans-serif;color:#e7e7e6}
  /* A scaled element still takes up its unscaled box, so centring it with
     grid or flex puts it in the wrong place once it is wider than the
     window. Pin it to the middle and translate it back by half itself. */
  #wrap{position:fixed;inset:0 0 44px 0;overflow:hidden}
  #stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;
    transform-origin:center center;background:#fff;
    box-shadow:0 10px 60px rgba(0,0,0,.55)}
  /* The page is rendered into a shadow root rather than an iframe. An
     iframe here gets an opaque origin, so the shell cannot see which page
     is showing and Back can never light up. The shadow root keeps the
     page's own CSS off this bar while leaving it all in one document. */
  #view{width:1920px;height:1080px;overflow-y:auto;overflow-x:hidden}
  #bar{position:fixed;left:0;right:0;bottom:0;height:44px;display:flex;
    align-items:center;gap:14px;padding:0 18px;background:#262626;
    border-top:1px solid #3d3d3c;font-size:13px}
  #bar span.sep{opacity:.35}
  #bar .lbl{opacity:.6;flex:none}
  /* The row scrolls rather than clipping: below about 660px the five
     buttons no longer fit, and a button you cannot see is a page you
     cannot reach. */
  #bar .dim{opacity:.6;margin-left:auto;flex:none}
  #pages{display:flex;gap:6px;overflow-x:auto;min-width:0;
    scrollbar-width:none;padding:6px 0}
  #pages::-webkit-scrollbar{display:none}
  @media (max-width:720px){ #bar .dim{display:none} }
  button{font:inherit;color:#e7e7e6;background:#3d3d3c;border:1px solid #4f504e;
    border-radius:5px;padding:5px 11px;cursor:pointer;white-space:nowrap}
  button:hover{background:#4f504e}
  button[disabled]{opacity:.4;cursor:default}
  /* the page you are on, so the row doubles as a contents list */
  button.on,button.on:hover{background:#15616D;border-color:#15616D;color:#FEFAEC}
  #oops{padding:66px;color:#262626;font-size:16px;line-height:1.7}
  #oops a{color:#15616D}
</style>
</head>
<body>
<div id="wrap"><div id="stage"><div id="view"></div></div></div>
<div id="bar">
  <button id="back" disabled>Back</button>
  <span class="sep">|</span>
  <span class="lbl">Pages</span>
  <div id="pages"></div>
  <span class="dim" id="hint">1920 &times; 1080</span>
</div>
<script>
  var stage = document.getElementById('stage');
  var wrap = document.getElementById('wrap');
  var view = document.getElementById('view');
  var back = document.getElementById('back');
  var root = view.attachShadow({mode: 'open'});
  var trail = [];   // not "history": window.history is read-only, and
                    // assigning over it makes every push throw
  var sheet = null;

  // Every page, in journey order, so the bar is also the contents list and
  // nobody has to walk the journey to reach the page they want.
  var PAGES = [
    ['gar-course.html', 'Course page'],
    ['gar-finder.html', 'Find a project'],
    ['gar-collection.html', 'Collection'],
    ['gar-project.html', 'Project'],
    ['gar-project-closed.html', 'Project, closed']
  ];
  var row = document.getElementById('pages');
  PAGES.forEach(function (p) {
    var b = document.createElement('button');
    b.textContent = p[1];
    b.setAttribute('data-to', p[0]);
    b.addEventListener('click', function () { go(p[0]); });
    row.appendChild(b);
  });

  function fit() {
    var s = Math.min(wrap.clientWidth / 1920, wrap.clientHeight / 1080, 1);
    stage.style.transform = 'translate(-50%, -50%) scale(' + s + ')';
    document.getElementById('hint').textContent =
      '1920 \u00d7 1080 \u2014 ' + Math.round(s * 100) + '%';
  }
  window.addEventListener('resize', fit);
  fit();

  function mark(name) {
    [].forEach.call(row.children, function (b) {
      b.classList.toggle('on', b.getAttribute('data-to') === name);
    });
    back.disabled = trail.length < 2;
  }

  function render(name, html) {
    var doc = new DOMParser().parseFromString(html, 'text/html');
    if (sheet === null) {
      sheet = '';
      [].forEach.call(doc.head.querySelectorAll('style'), function (s) {
        sheet += s.textContent;
      });
      // Custom properties are declared on :root, which matches nothing
      // inside a shadow root. :host is the same element from in here.
      sheet = sheet.split(':root').join(':host');
      [].forEach.call(doc.head.querySelectorAll('link[rel="stylesheet"]'),
        function (l) { document.head.appendChild(l.cloneNode(true)); });
    }
    root.innerHTML = '<style>' + sheet + '</style>' + doc.body.innerHTML;
    view.scrollTop = 0;
    document.title = (doc.title || '').split(' | ')[0]
      + ' \u2014 Oxford prototype';
    mark(name);
  }

  function go(name, replacing) {
    if (!replacing) {
      if (trail[trail.length - 1] === name) return;
      trail.push(name);
    }
    fetch(name).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (html) {
      render(name, html);
    }).catch(function () {
      root.innerHTML = '<div id="oops">This page could not be loaded here. '
        + 'Open it on its own instead: '
        + PAGES.map(function (p) {
            return '<a href="' + p[0] + '">' + p[1] + '</a>';
          }).join(' &middot; ') + '</div>';
      mark(name);
    });
  }

  root.addEventListener('click', function (e) {
    var a = null, path = e.composedPath ? e.composedPath() : [];
    for (var i = 0; i < path.length; i++) {
      if (path[i].tagName === 'A') { a = path[i]; break; }
    }
    if (!a) return;
    var href = a.getAttribute('href');
    if (!href || href.slice(-5) !== '.html') return;
    e.preventDefault();
    go(href);
  });

  back.addEventListener('click', function () {
    if (trail.length < 2) return;
    trail.pop();
    go(trail[trail.length - 1], true);
    mark(trail[trail.length - 1]);
  });

  go('gar-course.html');
</script>
</body>
</html>
"""


if __name__ == '__main__':
    build()
