/* Brain graph: a force-directed map of the site's pages and notes.
 *
 * Reads the link graph Hugo writes to /graph/data.json (see
 * layouts/partials/wiki/graph.html) and draws every .brain-graph element
 * on the page. Modes, from the element's data-mode:
 *   full  — every page and note (the /graph/ page), with the controls in
 *           .graph-controls: search, "show where pages live" (tree edges),
 *           notes only, not-written-yet ghosts
 *   scope — pages under data-scope (e.g. /notes/) and what they link to
 *   local — data-center and everything within data-depth links of it
 * Drag empty space to pan, scroll to zoom, drag a dot to move it, click a
 * dot to open the page. No libraries.
 */
(function () {
  'use strict';

  var GROUP_COLORS = {
    'Make': '#FF2D8A',
    'Play': '#D4AF37',
    'Operations': '#4FC3F7',
    'Lab': '#CCFF00',
    'Work': '#B44FE8',
    'Other': '#9E9E9E',
    'Not written yet': '#777777'
  };
  var EXTRA = ['#FF8C00', '#00C864', '#FF6DB3', '#F5D674'];
  function colorFor(g) {
    if (GROUP_COLORS[g]) return GROUP_COLORS[g];
    var keys = Object.keys(GROUP_COLORS);
    GROUP_COLORS[g] = EXTRA[keys.length % EXTRA.length];
    return GROUP_COLORS[g];
  }
  function rgba(hex, a) {
    var r = parseInt(hex.slice(1, 3), 16), g = parseInt(hex.slice(3, 5), 16), b = parseInt(hex.slice(5, 7), 16);
    return 'rgba(' + r + ',' + g + ',' + b + ',' + a + ')';
  }

  var cache = {};
  function load(src) {
    if (!cache[src]) {
      cache[src] = fetch(src).then(function (r) {
        if (!r.ok) throw new Error('graph data ' + r.status);
        return r.json();
      });
    }
    return cache[src];
  }

  /* ---------- picking the nodes for a mode ---------- */

  function subgraph(data, el, opts) {
    var mode = el.getAttribute('data-mode') || 'full';
    var byId = {};
    data.nodes.forEach(function (n) { byId[n.id] = n; });
    var edges = data.edges.filter(function (e) { return byId[e.s] && byId[e.t]; });
    var keep = {};

    if (mode === 'local') {
      var center = el.getAttribute('data-center');
      var depth = parseInt(el.getAttribute('data-depth') || '1', 10);
      var adj = {};
      edges.forEach(function (e) {
        if (e.k !== 'link') return;
        (adj[e.s] = adj[e.s] || []).push(e.t);
        (adj[e.t] = adj[e.t] || []).push(e.s);
      });
      var frontier = [center];
      keep[center] = 0;
      for (var d = 1; d <= depth; d++) {
        var next = [];
        frontier.forEach(function (id) {
          (adj[id] || []).forEach(function (o) {
            if (keep[o] === undefined) { keep[o] = d; next.push(o); }
          });
        });
        frontier = next;
      }
      edges = edges.filter(function (e) { return e.k === 'link' && keep[e.s] !== undefined && keep[e.t] !== undefined; });
    } else if (mode === 'scope') {
      var scope = el.getAttribute('data-scope') || '/';
      data.nodes.forEach(function (n) { if (n.id.indexOf(scope) === 0) keep[n.id] = 0; });
      edges.forEach(function (e) {
        if (e.k !== 'link') return;
        if (keep[e.s] === 0 && keep[e.t] === undefined) keep[e.t] = 1;
      });
      edges = edges.filter(function (e) {
        return keep[e.s] !== undefined && keep[e.t] !== undefined && (e.k === 'link' || (keep[e.s] === 0 && keep[e.t] === 0));
      });
    } else {
      data.nodes.forEach(function (n) {
        if (n.k === 'ghost' && !opts.ghosts) return;
        if (opts.notesOnly && n.id.indexOf('/notes/') !== 0 && n.k !== 'ghost') return;
        keep[n.id] = 0;
      });
      edges = edges.filter(function (e) {
        if (e.k === 'tree' && !opts.tree) return false;
        return keep[e.s] !== undefined && keep[e.t] !== undefined;
      });
      if (opts.notesOnly || !opts.ghosts) {
        // drop ghosts no remaining note points at
        var linked = {};
        edges.forEach(function (e) { linked[e.s] = 1; linked[e.t] = 1; });
        Object.keys(keep).forEach(function (id) {
          if (byId[id].k === 'ghost' && !linked[id]) delete keep[id];
        });
      }
    }

    var nodes = Object.keys(keep).map(function (id) {
      var n = byId[id];
      return { id: id, t: n.t, g: n.g, k: n.k, d: n.d, ring: keep[id], deg: 0,
               x: 0, y: 0, vx: 0, vy: 0, fixed: false };
    });
    var idx = {};
    nodes.forEach(function (n, i) { idx[n.id] = i; });
    var links = edges.map(function (e) {
      return { s: nodes[idx[e.s]], t: nodes[idx[e.t]], k: e.k };
    });
    links.forEach(function (l) {
      if (l.k === 'link') { l.s.deg++; l.t.deg++; }
    });
    return { nodes: nodes, links: links, mode: mode, center: el.getAttribute('data-center') };
  }

  /* ---------- one graph widget ---------- */

  function Graph(el, data) {
    this.el = el;
    this.data = data;
    this.canvas = el.querySelector('canvas');
    this.ctx = this.canvas.getContext('2d');
    this.tip = el.querySelector('.brain-graph-tip');
    this.view = { x: 0, y: 0, k: 1 };
    this.hover = null;
    this.query = '';
    this.opts = { tree: true, notesOnly: false, ghosts: true };
    this.bind();
    this.resize();
    this.rebuild();
  }

  Graph.prototype.rebuild = function () {
    var old = {};
    (this.g ? this.g.nodes : []).forEach(function (n) { old[n.id] = n; });
    this.g = subgraph(this.data, this.el, this.opts);
    var W = this.W, H = this.H, n = this.g.nodes.length;
    var center = this.g.center;
    this.g.nodes.forEach(function (node, i) {
      var o = old[node.id];
      if (o) { node.x = o.x; node.y = o.y; return; }
      var a = i * 2.399963, r = 18 * Math.sqrt(i + 1);   // golden-angle spiral
      node.x = W / 2 + r * Math.cos(a);
      node.y = H / 2 + r * Math.sin(a);
      if (node.id === center) { node.x = W / 2; node.y = H / 2; }
    });
    this.radius = function (node) {
      if (node.k === 'ghost') return 4;
      return Math.min(16, 4 + 2.2 * Math.sqrt(node.deg)) + (node.k === 'moc' ? 3 : 0);
    };
    this.alpha = 1;
    this.legend();
    this.start();
  };

  Graph.prototype.resize = function () {
    var rect = this.el.getBoundingClientRect();
    var dpr = window.devicePixelRatio || 1;
    this.W = rect.width;
    this.H = rect.height || 400;
    this.canvas.width = this.W * dpr;
    this.canvas.height = this.H * dpr;
    this.canvas.style.width = this.W + 'px';
    this.canvas.style.height = this.H + 'px';
    this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    this.draw();
  };

  /* ---------- physics ---------- */

  Graph.prototype.step = function () {
    var nodes = this.g.nodes, links = this.g.links, a = this.alpha;
    var cx = this.W / 2, cy = this.H / 2, i, j, n, m, dx, dy, d2, d, f;
    var REP = this.g.mode === 'full' ? 900 : 1400;
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      for (j = i + 1; j < nodes.length; j++) {
        m = nodes[j];
        dx = n.x - m.x; dy = n.y - m.y;
        d2 = dx * dx + dy * dy + 0.01;
        if (d2 > 160000) continue;
        f = REP * a / d2;
        d = Math.sqrt(d2);
        dx /= d; dy /= d;
        n.vx += dx * f; n.vy += dy * f;
        m.vx -= dx * f; m.vy -= dy * f;
      }
      n.vx += (cx - n.x) * 0.006 * a;
      n.vy += (cy - n.y) * 0.006 * a;
    }
    for (i = 0; i < links.length; i++) {
      var l = links[i];
      var len = l.k === 'tree' ? 70 : 50, k = l.k === 'tree' ? 0.02 : 0.05;
      dx = l.t.x - l.s.x; dy = l.t.y - l.s.y;
      d = Math.sqrt(dx * dx + dy * dy) || 1;
      f = (d - len) * k * a;
      dx = dx / d * f; dy = dy / d * f;
      l.s.vx += dx; l.s.vy += dy;
      l.t.vx -= dx; l.t.vy -= dy;
    }
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      if (n.fixed) { n.vx = 0; n.vy = 0; continue; }
      n.vx *= 0.82; n.vy *= 0.82;
      var sp = Math.sqrt(n.vx * n.vx + n.vy * n.vy);
      if (sp > 10) { n.vx *= 10 / sp; n.vy *= 10 / sp; }
      n.x += n.vx; n.y += n.vy;
    }
    this.alpha = Math.max(0, this.alpha * 0.985);
  };

  Graph.prototype.start = function () {
    var self = this;
    if (this.running) return;
    this.running = true;
    (function loop() {
      self.step();
      self.draw();
      if (self.alpha > 0.02 || self.dragging) requestAnimationFrame(loop);
      else self.running = false;
    })();
  };

  Graph.prototype.heat = function (v) {
    this.alpha = Math.max(this.alpha, v || 0.3);
    this.start();
  };

  /* ---------- drawing ---------- */

  Graph.prototype.draw = function () {
    if (!this.g) return;
    var ctx = this.ctx, v = this.view, self = this;
    var hov = this.hover, q = this.query;
    var near = {};
    if (hov) {
      near[hov.id] = 1;
      this.g.links.forEach(function (l) {
        if (l.k !== 'link') return;
        if (l.s === hov) near[l.t.id] = 1;
        if (l.t === hov) near[l.s.id] = 1;
      });
    }
    function match(n) { return q && n.t.toLowerCase().indexOf(q) !== -1; }

    ctx.clearRect(0, 0, this.W, this.H);
    ctx.save();
    ctx.translate(v.x, v.y);
    ctx.scale(v.k, v.k);

    this.g.links.forEach(function (l) {
      var lit = hov && (l.s === hov || l.t === hov);
      ctx.strokeStyle = l.k === 'tree'
        ? 'rgba(245,240,235,' + (lit ? 0.25 : 0.06) + ')'
        : (lit ? rgba(colorFor(hov.g), 0.9) : 'rgba(245,240,235,' + (hov ? 0.07 : 0.22) + ')');
      ctx.lineWidth = (lit ? 1.6 : 0.8) / v.k;
      if (l.t.k === 'ghost') ctx.setLineDash([3 / v.k, 3 / v.k]); else ctx.setLineDash([]);
      ctx.beginPath();
      ctx.moveTo(l.s.x, l.s.y);
      ctx.lineTo(l.t.x, l.t.y);
      ctx.stroke();
    });
    ctx.setLineDash([]);

    var showAll = this.g.mode !== 'full' || v.k > 1.6;
    this.g.nodes.forEach(function (n) {
      var r = self.radius(n), c = colorFor(n.g);
      var dim = (hov && !near[n.id]) || (q && !match(n));
      ctx.globalAlpha = dim ? 0.18 : 1;
      ctx.beginPath();
      ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      if (n.k === 'ghost') {
        ctx.setLineDash([2, 2]);
        ctx.strokeStyle = c;
        ctx.lineWidth = 1.2;
        ctx.stroke();
        ctx.setLineDash([]);
      } else {
        ctx.fillStyle = c;
        ctx.fill();
        if (n.k === 'moc' || n.id === self.g.center || match(n)) {
          ctx.strokeStyle = '#F5F0EB';
          ctx.lineWidth = 1.5;
          ctx.stroke();
        }
      }
      var label = showAll || n.deg >= 6 || n.k === 'moc' || near[n.id] || match(n) || n.id === self.g.center;
      if (label && !(dim && !match(n))) {
        ctx.font = (n === hov || n.id === self.g.center ? 'bold ' : '') + (11 / Math.max(1, v.k * 0.8)) + 'px Courier New, monospace';
        ctx.fillStyle = n.k === 'ghost' ? 'rgba(245,240,235,0.5)' : 'rgba(245,240,235,0.85)';
        ctx.textAlign = 'center';
        ctx.fillText(n.t.length > 34 ? n.t.slice(0, 32) + '…' : n.t, n.x, n.y - r - 4);
      }
      ctx.globalAlpha = 1;
    });
    ctx.restore();
  };

  /* ---------- interaction ---------- */

  Graph.prototype.toWorld = function (px, py) {
    return { x: (px - this.view.x) / this.view.k, y: (py - this.view.y) / this.view.k };
  };

  Graph.prototype.pick = function (px, py) {
    var w = this.toWorld(px, py), best = null, bd = Infinity, self = this;
    this.g.nodes.forEach(function (n) {
      var dx = n.x - w.x, dy = n.y - w.y, d = dx * dx + dy * dy, r = self.radius(n) + 4 / self.view.k;
      if (d < r * r && d < bd) { bd = d; best = n; }
    });
    return best;
  };

  Graph.prototype.showTip = function (n, px, py) {
    if (!this.tip) return;
    if (!n) { this.tip.hidden = true; return; }
    this.tip.hidden = false;
    this.tip.innerHTML = '';
    var t = document.createElement('strong');
    t.textContent = n.t;
    var g = document.createElement('span');
    g.className = 'brain-graph-tip-group';
    g.textContent = n.k === 'ghost' ? 'Not written yet' : n.g + (n.k === 'moc' ? ' · map of content' : '') + ' · ' + n.deg + (n.deg === 1 ? ' link' : ' links');
    this.tip.appendChild(t);
    this.tip.appendChild(g);
    if (n.d && n.k !== 'ghost') {
      var d = document.createElement('span');
      d.className = 'brain-graph-tip-desc';
      d.textContent = n.d;
      this.tip.appendChild(d);
    }
    var x = Math.min(px + 14, this.W - 240), y = Math.min(py + 14, this.H - 80);
    this.tip.style.left = Math.max(4, x) + 'px';
    this.tip.style.top = Math.max(4, y) + 'px';
  };

  Graph.prototype.bind = function () {
    var self = this, c = this.canvas, down = null;

    function pos(e) {
      var r = c.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    }

    c.addEventListener('pointerdown', function (e) {
      var p = pos(e), n = self.pick(p.x, p.y);
      down = { p: p, n: n, vx: self.view.x, vy: self.view.y, moved: false };
      if (n) { n.fixed = true; self.dragging = true; self.heat(0.2); }
      c.setPointerCapture(e.pointerId);
    });
    c.addEventListener('pointermove', function (e) {
      var p = pos(e);
      if (down) {
        var dx = p.x - down.p.x, dy = p.y - down.p.y;
        if (Math.abs(dx) + Math.abs(dy) > 3) down.moved = true;
        if (down.n) {
          var w = self.toWorld(p.x, p.y);
          down.n.x = w.x; down.n.y = w.y;
        } else {
          self.view.x = down.vx + dx;
          self.view.y = down.vy + dy;
          self.draw();
        }
        return;
      }
      var n = self.pick(p.x, p.y);
      if (n !== self.hover) {
        self.hover = n;
        c.style.cursor = n ? (n.k === 'ghost' ? 'help' : 'pointer') : 'grab';
        self.draw();
      }
      self.showTip(n, p.x, p.y);
    });
    function up(e) {
      if (!down) return;
      var d = down;
      down = null;
      self.dragging = false;
      if (d.n) {
        d.n.fixed = false;
        if (!d.moved && d.n.k !== 'ghost') { window.location.href = d.n.id; return; }
        if (!d.moved && e.pointerType !== 'mouse') {
          self.hover = d.n; self.showTip(d.n, d.p.x, d.p.y); self.draw();
        }
      }
    }
    c.addEventListener('pointerup', up);
    c.addEventListener('pointercancel', up);
    c.addEventListener('pointerleave', function () {
      if (down) return;
      self.hover = null; self.showTip(null); self.draw();
    });
    c.addEventListener('wheel', function (e) {
      e.preventDefault();
      var p = pos(e), k0 = self.view.k;
      var k = Math.max(0.25, Math.min(4, k0 * Math.exp(-e.deltaY * 0.0015)));
      self.view.x = p.x - (p.x - self.view.x) * (k / k0);
      self.view.y = p.y - (p.y - self.view.y) * (k / k0);
      self.view.k = k;
      self.draw();
    }, { passive: false });

    var rt;
    window.addEventListener('resize', function () {
      clearTimeout(rt);
      rt = setTimeout(function () { self.resize(); }, 150);
    });

    // Controls on the /graph/ page.
    var controls = document.querySelector('.graph-controls');
    if (controls && this.el.getAttribute('data-mode') === 'full') {
      var search = controls.querySelector('.graph-search');
      if (search) {
        search.addEventListener('input', function () {
          self.query = search.value.trim().toLowerCase();
          self.draw();
        });
        search.addEventListener('keydown', function (e) {
          if (e.key !== 'Enter' || !self.query) return;
          var hit = self.g.nodes.filter(function (n) { return n.t.toLowerCase().indexOf(self.query) !== -1; })[0];
          if (hit) {
            self.view.k = 1.8;
            self.view.x = self.W / 2 - hit.x * self.view.k;
            self.view.y = self.H / 2 - hit.y * self.view.k;
            self.draw();
          }
        });
      }
      [['.graph-tree', 'tree'], ['.graph-notes-only', 'notesOnly'], ['.graph-ghosts', 'ghosts']].forEach(function (pair) {
        var box = controls.querySelector(pair[0]);
        if (!box) return;
        self.opts[pair[1]] = box.checked;
        box.addEventListener('change', function () {
          self.opts[pair[1]] = box.checked;
          self.rebuild();
        });
      });
    }
  };

  Graph.prototype.legend = function () {
    var box = document.querySelector('.graph-legend');
    if (!box || this.el.getAttribute('data-mode') !== 'full') return;
    var counts = {};
    this.g.nodes.forEach(function (n) { counts[n.g] = (counts[n.g] || 0) + 1; });
    box.innerHTML = '';
    Object.keys(counts).sort().forEach(function (g) {
      var item = document.createElement('span');
      item.className = 'graph-legend-item';
      var dot = document.createElement('i');
      dot.style.background = g === 'Not written yet' ? 'transparent' : colorFor(g);
      dot.style.borderColor = colorFor(g);
      item.appendChild(dot);
      item.appendChild(document.createTextNode(g + ' ' + counts[g]));
      box.appendChild(item);
    });
  };

  /* ---------- boot ---------- */

  function boot() {
    var els = document.querySelectorAll('.brain-graph[data-src]');
    Array.prototype.forEach.call(els, function (el) {
      load(el.getAttribute('data-src')).then(function (data) {
        var g = new Graph(el, data);
        if (g.g.nodes.length < 2 && el.getAttribute('data-mode') !== 'full') {
          el.classList.add('brain-graph-empty');
        }
      }).catch(function () {
        el.classList.add('brain-graph-error');
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
