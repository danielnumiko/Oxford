/* One comparable fingerprint of a rendered page.
 *
 * The boards lift their copy verbatim from live, so text is a reliable join
 * key: find the same words on both sides and the styling can be diffed
 * directly. Everything here is read from the rendered page, never from the
 * source, so it reflects what a reader actually gets.
 */
(function () {
  function norm(s) { return (s || '').replace(/\s+/g, ' ').trim(); }
  function px(v) { return Math.round(parseFloat(v) * 100) / 100; }

  // a leaf-ish element: carries text of its own, not just wrapping children
  function ownText(e) {
    var t = '';
    for (var i = 0; i < e.childNodes.length; i++) {
      if (e.childNodes[i].nodeType === 3) t += e.childNodes[i].nodeValue;
    }
    return norm(t);
  }

  var out = { text: [], bands: [], boxes: [] };
  var seenText = {};

  document.querySelectorAll('*').forEach(function (e) {
    var s = getComputedStyle(e), b = e.getBoundingClientRect();
    if (s.display === 'none' || s.visibility === 'hidden') return;

    // --- text runs -------------------------------------------------------
    var t = ownText(e);
    if (t.length > 3 && b.height > 0) {
      var key = t.slice(0, 70).toLowerCase();
      if (!seenText[key]) {
        seenText[key] = 1;
        out.text.push({
          t: t.slice(0, 70),
          tag: e.tagName,
          size: px(s.fontSize),
          weight: s.fontWeight,
          lh: px(s.lineHeight),
          colour: s.color,
          font: (s.fontFamily || '').split(',')[0].replace(/"/g, '').trim()
        });
      }
    }

    // --- full-width grounds, in document order ---------------------------
    if (b.width > 1700 && b.height > 40 &&
        s.backgroundColor !== 'rgba(0, 0, 0, 0)') {
      out.bands.push({
        bg: s.backgroundColor,
        top: Math.round(b.top + window.scrollY),
        h: Math.round(b.height),
        w: Math.round(b.width),
        radius: s.borderRadius
      });
    }

    // --- anything that paints a box: radius, padding, ground -------------
    if (b.width > 50 && b.height > 20 &&
        (s.borderRadius !== '0px' ||
         (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && b.width < 1700))) {
      out.boxes.push({
        t: norm(e.textContent).slice(0, 40),
        w: Math.round(b.width),
        h: Math.round(b.height),
        bg: s.backgroundColor,
        radius: s.borderRadius,
        pad: s.padding
      });
    }
  });
  return out;
})()
