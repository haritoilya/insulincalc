/* Интерактивная карта «Вселенная СД1» / "Type 1 Diabetes Universe".
   Геометрия: /assets/data/t1d-map.json, тексты: t1d-ru.json | t1d-en.json (определяются атрибутами #t1d-map). */
(function () {
  'use strict';
  var host = document.getElementById('t1d-map');
  if (!host) return;
  var ns = 'http://www.w3.org/2000/svg';
  var panel = document.getElementById('t1d-popup'), note = document.getElementById('t1d-note');
  var wrap = document.getElementById('t1d-scroll');
  var cells, byId, map, active = null, anchor = null, pinned = false, hideTimer, zoom = 1, baseW = 0;

  function svg(tag, attrs, parent) {
    var n = document.createElementNS(ns, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    (parent || map).appendChild(n);
    return n;
  }
  function closeNote() { clearTimeout(hideTimer); panel.hidden = true; active = null; pinned = false; }
  function place() {
    if (!active) return;
    if (matchMedia('(max-width:700px)').matches) { panel.style.left = panel.style.top = ''; panel.style.maxHeight = ''; return; }
    var r = active.node.getBoundingClientRect();
    var x = anchor && anchor.x != null ? anchor.x : r.left;
    var top = (anchor && anchor.y != null ? anchor.y : r.bottom) + 12;
    var left = x + (anchor && anchor.vertical ? 14 : 0);
    if (anchor && anchor.vertical && left + panel.offsetWidth > innerWidth - 12) left = x - panel.offsetWidth - 14;
    panel.style.left = Math.max(12, Math.min(innerWidth - panel.offsetWidth - 12, left)) + 'px';
    panel.style.top = top + 'px';
    panel.style.maxHeight = Math.max(80, Math.min(innerHeight * 0.42, innerHeight - top - 12)) + 'px';
  }
  function show(c, node, point) {
    clearTimeout(hideTimer);
    active = { c: c, node: node }; anchor = point || null;
    note.textContent = c.note; panel.hidden = false; place();
  }
  function plain(s) { return String(s || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); }
  function attach(c, node, pt) {
    if (!c.note) return;
    node.setAttribute('data-note', ''); node.setAttribute('tabindex', '0'); node.setAttribute('role', 'button');
    node.setAttribute('aria-label', plain(c.label));
    node.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse' && !pinned) show(c, node, pt && pt(e)); });
    node.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse' && !pinned) hideTimer = setTimeout(closeNote, 220); });
    node.addEventListener('focus', function () { if (!pinned) show(c, node); });
    node.addEventListener('blur', function () { if (!pinned) closeNote(); });
    node.addEventListener('click', function (e) { e.stopPropagation(); show(c, node, pt && pt(e)); pinned = true; });
    node.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(c, node); pinned = true; } });
  }
  function labelContent(node, label) {
    var parts = label.split(/(<\/?(?:b|i)>|<br\s*\/?>)/gi);
    parts.forEach(function (part) {
      var tag = part.toLowerCase();
      if (/^<br/.test(tag)) { node.appendChild(document.createElement('br')); return; }
      if (tag === '<b>' || tag === '<i>') { var ch = document.createElement(tag[1]); node.appendChild(ch); node = ch; return; }
      if (tag === '</b>' || tag === '</i>') { node = node.parentElement || node; return; }
      node.appendChild(document.createTextNode(part));
    });
  }
  function vertex(c) {
    var x = c.x, y = c.y, w = c.w, h = c.h, s = c.style || {};
    var g = svg('g', {});
    var paint = { fill: s.fillColor || 'none', stroke: s.strokeColor || 'none', 'stroke-width': s.strokeWidth || 1 };
    if (c.ellipse) svg('ellipse', Object.assign({ cx: x + w / 2, cy: y + h / 2, rx: w / 2, ry: h / 2 }, paint), g);
    else if (s.shape === 'hexagon') svg('polygon', Object.assign({ points: [[x + 24, y], [x + w - 24, y], [x + w, y + h / 2], [x + w - 24, y + h], [x + 24, y + h], [x, y + h / 2]].join(' ') }, paint), g);
    else svg('rect', Object.assign({ x: x, y: y, width: w, height: h, rx: s.rounded === '1' ? 12 : 0 }, paint), g);
    if (c.label) {
      var box = svg('foreignObject', { x: x, y: y, width: w, height: h }, g);
      var div = document.createElement('div'), content = document.createElement('div');
      div.className = 't1d-label'; div.style.color = s.fontColor || '#F3F7FF'; div.style.fontSize = (s.fontSize || 15) + 'px';
      if (s.fontStyle === '1') div.style.fontWeight = 'bold';
      if (s.align === 'left') { div.style.justifyContent = 'flex-start'; div.style.textAlign = 'left'; div.style.paddingLeft = '14px'; }
      labelContent(content, c.label); div.appendChild(content); box.appendChild(div);
    }
    attach(c, g);
  }
  var defs, markers = {}, mcount = 0;
  function arrow(color, bar) {
    var key = color + bar;
    if (!markers[key]) {
      var id = 't1d-arrow-' + (mcount++);
      var m = svg('marker', { id: id, markerWidth: 13, markerHeight: 12, refX: 11, refY: 6, orient: 'auto', markerUnits: 'userSpaceOnUse' }, defs);
      if (bar) svg('path', { d: 'M11 0 V12', stroke: color, 'stroke-width': 3 }, m);
      else svg('path', { d: 'M0 0 L12 6 L0 12 Z', fill: color }, m);
      markers[key] = id;
    }
    return 'url(#' + markers[key] + ')';
  }
  function edge(c) {
    var s = c.style || {};
    function end(id, ex, ey) { var n = byId[id]; return [n.x + n.w * Number(ex), n.y + n.h * Number(ey)]; }
    var pts0 = c.points || [];
    var bends = pts0.filter(function (p) { return !p.type; }).map(function (p) { return [p.x, p.y]; });
    var points = c.source ? [end(c.source, s.exitX, s.exitY)].concat(bends, [end(c.target, s.entryX, s.entryY)]) : pts0.map(function (p) { return [p.x, p.y]; });
    if (points.length < 2) return;
    var g = svg('g', {});
    var path = 'M' + points.map(function (p) { return p.join(','); }).join(' L');
    var paint = { d: path, fill: 'none', stroke: s.strokeColor, 'stroke-width': s.strokeWidth || 2 };
    if (s.dashed === '1') paint['stroke-dasharray'] = s.dashPattern || '6 4';
    if (c.source) paint['marker-end'] = arrow(s.strokeColor, s.dashed === '1');
    svg('path', paint, g);
    if (c.note) svg('path', { d: path, fill: 'none', stroke: 'transparent', 'stroke-width': 28 }, g);
    var lengths = points.slice(1).map(function (p, i) { return Math.hypot(p[0] - points[i][0], p[1] - points[i][1]); });
    var offset = pts0.filter(function (p) { return p.type === 'offset'; })[0];
    if (c.label) {
      var rest = lengths.reduce(function (a, b) { return a + b; }, 0) * (1 + c.x) / 2, i = 0;
      while (i < lengths.length - 1 && rest > lengths[i]) rest -= lengths[i++];
      var f = lengths[i] ? rest / lengths[i] : 0;
      var tx = points[i][0] + f * (points[i + 1][0] - points[i][0]) + ((offset && offset.x) || 0);
      var ty = points[i][1] + f * (points[i + 1][1] - points[i][1]) + ((offset && offset.y) || 0);
      var t = svg('text', { x: tx, y: ty, 'text-anchor': 'middle', 'dominant-baseline': 'central', fill: s.fontColor || s.strokeColor, 'font-size': s.fontSize || 13, 'paint-order': 'stroke', stroke: '#0A1526', 'stroke-width': 6, 'stroke-linejoin': 'round' }, g);
      t.textContent = c.label;
    }
    attach(c, g, function (e) {
      var tr = map.getScreenCTM(), near = Infinity, vertical = false;
      for (var k = 1; k < points.length; k++) {
        var a = new DOMPoint(points[k - 1][0], points[k - 1][1]).matrixTransform(tr);
        var b = new DOMPoint(points[k][0], points[k][1]).matrixTransform(tr);
        var d = Math.hypot(e.clientX - Math.max(Math.min(a.x, b.x), Math.min(e.clientX, Math.max(a.x, b.x))), e.clientY - Math.max(Math.min(a.y, b.y), Math.min(e.clientY, Math.max(a.y, b.y))));
        if (d < near) { near = d; vertical = Math.abs(a.y - b.y) > Math.abs(a.x - b.x); }
      }
      return { x: e.clientX, y: e.clientY, vertical: vertical };
    });
  }
  function setWidth() {
    var avail = wrap.clientWidth;
    baseW = avail < 700 ? Math.max(avail * 2.6, 900) : Math.min(avail, 1600);
    map.style.width = Math.round(baseW * zoom) + 'px';
  }
  function build(geo, txt) {
    cells = geo.map(function (c) {
      var t = txt[c.id] || {};
      return Object.assign({}, c, { label: t.l || '', note: t.n || '' });
    });
    byId = {}; cells.forEach(function (c) { byId[c.id] = c; });
    map = svg('svg', { id: 't1d-svg', viewBox: '0 0 3600 4100', role: 'group', 'aria-label': host.getAttribute('data-aria') || '' }, host);
    map.style.display = 'block'; map.style.height = 'auto';
    defs = svg('defs', {});
    cells.filter(function (c) { return /^orbit_/.test(c.id); }).forEach(vertex);
    cells.filter(function (c) { return c.edge === '1'; }).forEach(edge);
    cells.filter(function (c) { return c.edge !== '1' && !/^orbit_/.test(c.id); }).forEach(vertex);
    setWidth();
    var ld = document.getElementById('t1d-loading'); if (ld) ld.remove();
  }
  function changeZoom(f) {
    closeNote();
    var cx = wrap.scrollLeft + wrap.clientWidth / 2, cy = wrap.scrollTop + wrap.clientHeight / 2, old = zoom;
    zoom = Math.max(0.5, Math.min(4, zoom * f));
    setWidth();
    var k = zoom / old; wrap.scrollLeft = cx * k - wrap.clientWidth / 2; wrap.scrollTop = cy * k - wrap.clientHeight / 2;
  }
  Promise.all([
    fetch(host.getAttribute('data-geo')).then(function (r) { return r.json(); }),
    fetch(host.getAttribute('data-text')).then(function (r) { return r.json(); })
  ]).then(function (a) { build(a[0], a[1]); }).catch(function () {
    var ld = document.getElementById('t1d-loading'); if (ld) ld.textContent = host.getAttribute('data-error') || 'Error';
  });
  document.getElementById('t1d-plus').onclick = function () { changeZoom(1.25); };
  document.getElementById('t1d-minus').onclick = function () { changeZoom(0.8); };
  document.getElementById('t1d-close').onclick = closeNote;
  panel.addEventListener('pointerenter', function () { clearTimeout(hideTimer); });
  panel.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse' && !pinned) closeNote(); });
  document.addEventListener('click', function (e) { if (!panel.contains(e.target) && !e.target.closest('[data-note]')) closeNote(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNote(); });
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { closeNote(); if (map) setWidth(); }, 120); });
  wrap.addEventListener('scroll', function () { if (active && !pinned) closeNote(); else place(); }, { passive: true });
})();
