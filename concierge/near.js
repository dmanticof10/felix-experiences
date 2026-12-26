/* Near you: finds the guest's address, then builds a day around it from the places on this site. Nothing is stored. */
(function () {
  'use strict';
  var form = document.getElementById('near'); if (!form) return;
  var T = JSON.parse(document.getElementById('near-text').textContent);
  var $ = function (s) { return form.querySelector(s); }, q = $('#nr-q'), hood = $('#nr-h'), daySel = $('#nr-d'), err = $('.err'), which = $('.nr-which'), go = $('button[type=submit]');
  var out = document.querySelector('.nr-out'), box = out.firstElementChild, places = null, at = null, picks = [], shown = null;
  var FIND = 'https://servicios.usig.buenosaires.gob.ar/normalizar/?geocodificar=true&maxOptions=6&direccion=';
  var DAYS = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];
  var WALK_MAX = 1700;                                   // metres in a straight line, about 28 minutes on foot

  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function link(text, href, cls) { var a = el('a', cls, text); a.href = href; a.target = '_blank'; a.rel = 'noopener'; return a; }
  function say(m) { err.textContent = m || ''; err.hidden = !m; }

  // the next seven days, by the clock in Buenos Aires (UTC-3 all year)
  function ba() { return new Date(Date.now() - 3 * 36e5); }
  for (var i = 0; i < 7; i++) {
    var d = new Date(ba().getTime() + i * 864e5), o = el('option', '', new Intl.DateTimeFormat(T.lang, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(d));
    o.value = i; o.dataset.day = DAYS[d.getUTCDay()]; o.dataset.md = (d.getUTCMonth() + 1) + '-' + d.getUTCDate(); daySel.appendChild(o);
  }

  // ---------- distances and hours ----------
  function dist(a, b) { var x = (a[1] - b[1]) * 91500, y = (a[0] - b[0]) * 111000; return Math.sqrt(x * x + y * y); }
  function walkMin(m) { return Math.max(1, Math.round(m * 1.3 / 78)); }        // streets add about 30% to the straight line
  function carMin(m) { return Math.round(5 + m * 1.35 / 330); }                // 20 km/h plus waiting for the car
  function mins(s) { var p = s.split(':'); return +p[0] * 60 + +p[1]; }
  function clock(m) { m = m % 1440; return ('0' + Math.floor(m / 60)).slice(-2) + ':' + ('0' + m % 60).slice(-2); }
  function spans(p, day) {                                                     // [[opens, closes]], past midnight counts on (25:00 = 1 am)
    if (!p.h || !p.h[day]) return [];
    return p.h[day].split(',').map(function (s) {
      var x = s.trim().split('–'), a = mins(x[0]), b = x[1] ? mins(x[1]) : a + 240;
      if (p.t === 'n' && a < 480) { a += 1440; if (x[1]) b += 1440; else b = a + 240; }
      if (b <= a) b += 1440; return [a, b];
    });
  }
  function hoursText(p, day) { var h = p.h && p.h[day]; if (!h) return ''; if (p.f.indexOf('o') > -1) return ''; return (h.indexOf('–') > -1 ? T.open : T.froms).replace('{h}', h); }

  // ---------- the day ----------
  // key, start, opens no later than, must stay open until, types
  var SLOTS = [['b', 570, 600, 630, 'c'], ['s1', 660, 690, 735, 's'], ['l', 780, 810, 870, 'e'], ['s2', 930, 960, 1005, 's'], ['d', 1140, 1200, 1230, 'b'], ['n', 1260, 1260, 1350, 'e'], ['x', 1410, 1500, 1530, 'n']];
  function fits(p, s, day) {
    var ok = p.t === s[4] || (s[0] === 'b' && p.f.indexOf('m') > -1) || (s[0] === 'd' && p.f.indexOf('v') > -1); if (!ok || p.f.indexOf('x') > -1) return null;
    var hit = spans(p, day).filter(function (r) { return r[0] <= s[2] && r[1] >= s[3]; })[0];
    return hit ? Math.max(s[1], hit[0]) : null;
  }
  function onFoot() { return form.elements.how.value === 'w'; }
  function leg(from, p, time) {                                                // how you get from one stop to the next
    var m = dist(from, p.p), w = walkMin(m), short = time >= 1200 ? 12 : onFoot() ? 28 : 10;
    return p.f.indexOf('t') < 0 && w <= short ? { w: true, n: w } : { w: false, n: carMin(m) };
  }
  function rank(s, day, from, used, kinds) {
    return places.map(function (p) {
      var t = fits(p, s, day); if (t === null || used.indexOf(p.n) > -1) return null;
      var a = dist(from, p.p), b = dist(at.p, p.p), near = b <= WALK_MAX && p.f.indexOf('t') < 0;
      var cost = onFoot() ? walkMin(a) + .5 * walkMin(b) + (near ? 0 : 40) : carMin(a) * 1.2 + carMin(b) * .4;
      if (kinds.indexOf(p.k) > -1 && p.t === 'e') cost += 9;
      return { p: p, time: t, cost: cost - p.q * (onFoot() ? 2.5 : 2) };
    }).filter(Boolean).sort(function (a, b) { return a.cost - b.cost; });
  }
  function build() {
    var opt = daySel.selectedOptions[0], day = opt.dataset.day, late = false, now = ba().getUTCHours() * 60 + ba().getUTCMinutes();
    var slots = SLOTS.filter(function (s) { return +opt.value > 0 || s[1] > now - 20; });
    if (!slots.length) { daySel.value = '1'; opt = daySel.selectedOptions[0]; day = opt.dataset.day; slots = SLOTS; late = true; }
    var from = at.p, used = [], kinds = [];
    picks = slots.map(function (s) {
      var r = rank(s, day, from, used, kinds).slice(0, 8); if (!r.length) return null;
      used.push(r[0].p.n); if (r[0].p.k) kinds.push(r[0].p.k); from = r[0].p.p;
      return { s: s, list: r, i: 0 };
    }).filter(Boolean);
    shown = { day: day, label: opt.textContent, md: opt.dataset.md, late: late };
    draw(); out.hidden = false; out.focus({ preventScroll: true }); out.scrollIntoView({ block: 'start' });
  }
  var ZH = /^zh/.test(document.documentElement.lang), SEP = ZH ? '，' : ', ';
  function maps(from, p, walk) { return 'https://www.google.com/maps/dir/?api=1&origin=' + from.join(',') + '&destination=' + encodeURIComponent(p.m) + '&travelmode=' + (walk ? 'walking' : 'driving'); }

  function draw(keep) {
    box.textContent = '';
    box.appendChild(el('h2', '', T.from.replace('{place}', at.n))); box.appendChild(el('p', 'nr-day', shown.label));
    if (shown.late) box.appendChild(el('p', 'wk-hol', T.late));
    if (at.far) box.appendChild(el('p', 'wk-hol', T.e_far));
    if (['12-24', '12-25', '12-31', '1-1'].indexOf(shown.md) > -1) box.appendChild(el('p', 'wk-hol', T.hol));
    var ol = el('ol', 'nr-plan'), from = at.p, lines = [];
    picks.forEach(function (k, n) {
      var x = k.list[k.i], p = x.p, g = leg(from, p, x.time), li = el('li'), start = from;
      li.appendChild(el('time', '', clock(x.time)));
      var b = el('div', 'nr-stop'); b.appendChild(el('span', 'nr-slot', T.slots[k.s[0]])); b.appendChild(el('h3', '', p.n));
      b.appendChild(el('p', 'nr-meta', [p.k, p.a].filter(Boolean).join(SEP))); if (p.d) b.appendChild(el('p', '', p.d));
      var facts = [hoursText(p, shown.day), p.f.indexOf('r') > -1 ? T.book : ''].filter(Boolean).join(ZH ? '。' : '. '); if (facts) b.appendChild(el('p', 'nr-meta', facts));
      li.appendChild(b);
      var act = el('div', 'nr-go'); act.appendChild(el('b', '', (g.w ? T.w : T.c).replace('{n}', g.n))); act.appendChild(link(T.dir, maps(start, p, g.w), 'link'));
      if (k.list.length > 1) { var sw = el('button', 'link', T.other); sw.type = 'button'; sw.dataset.n = n; sw.setAttribute('aria-label', T.other + ': ' + T.slots[k.s[0]]); sw.addEventListener('click', function () { next(n); }); act.appendChild(sw); }
      li.appendChild(act); ol.appendChild(li); lines.push(clock(x.time) + ' ' + p.n); from = p.p;
    });
    box.appendChild(ol);
    var acts = el('p', 'acts'); acts.appendChild(link(T.send, T.wa + encodeURIComponent(T.msg.replace('{day}', shown.label).replace('{place}', at.n) + '\n\n' + lines.join('\n') + '\n\n' + T.msg2), 'btn'));
    if (picks.length > 1) {
      var stops = picks.map(function (k) { return k.list[k.i].p.m; }), last = stops.pop();
      acts.appendChild(link(T.route, 'https://www.google.com/maps/dir/?api=1&origin=' + at.p.join(',') + '&destination=' + encodeURIComponent(last) + '&waypoints=' + encodeURIComponent(stops.join('|')) + '&travelmode=' + (onFoot() && !at.far ? 'walking' : 'driving'), 'btn line'));
    }
    box.appendChild(acts); around(); box.appendChild(el('p', 'note', T.note));
    if (keep != null) { var btn = box.querySelector('button[data-n="' + keep + '"]'); if (btn) btn.focus({ preventScroll: true }); }
  }
  function next(n) {                                                           // another idea for one stop, never a place already in the day
    var k = picks[n], used = picks.map(function (o, j) { return j === n ? '' : o.list[o.i].p.n; });
    for (var j = 1; j <= k.list.length; j++) { var c = (k.i + j) % k.list.length; if (used.indexOf(k.list[c].p.n) < 0) { k.i = c; break; } }
    draw(n);
  }
  function around() {
    var h = el('h2', 'nr-h', T.near), grid = el('div', 'wk-g'); box.appendChild(h);
    ['s', 'e', 'c', 'b'].forEach(function (t) {
      var L = places.filter(function (p) { return p.t === t; }).map(function (p) { return { p: p, m: dist(at.p, p.p) }; }).sort(function (a, b) { return a.m - b.m; });
      if (onFoot() && !at.far) L = L.filter(function (x) { return x.m <= WALK_MAX && x.p.f.indexOf('t') < 0; }); else L = L.slice(0, 24);
      var col = el('div', 'wk-c'); col.appendChild(el('h3', '', T.g[t]));
      if (!L.length) { col.appendChild(el('p', 'nr-meta', T.none)); grid.appendChild(col); return; }
      var ul = el('ul');
      L.forEach(function (x, i) {
        var w = walkMin(x.m), walk = x.p.f.indexOf('t') < 0 && w <= (onFoot() ? 28 : 10), li = el('li');
        li.appendChild(link(x.p.n, maps(at.p, x.p, walk))); li.appendChild(el('span', '', [x.p.k, x.p.h || t !== 's' ? '' : T.check].filter(Boolean).join(SEP) || x.p.a));
        li.appendChild(el('time', '', (walk ? T.w : T.c).replace('{n}', walk ? w : carMin(x.m)))); li.hidden = i > 5; ul.appendChild(li);
      });
      col.appendChild(ul);
      if (L.length > 6) { var b = el('button', 'link', T.more); b.type = 'button'; b.addEventListener('click', function () { [].forEach.call(ul.children, function (li) { li.hidden = false; }); b.remove(); }); col.appendChild(b); }
      grid.appendChild(col);
    });
    box.appendChild(grid);
  }

  // ---------- where the guest is ----------
  function start(name, p) {
    var far = dist(p, [-34.6037, -58.4300]) > 14000; at = { n: name, p: p, far: far }; if (far) form.elements.how.value = 'c';
    say(''); which.hidden = true;
    return (places ? Promise.resolve() : fetch(T.data).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { places = d; })).then(build);
  }
  function closest(p) { return [].slice.call(hood.options, 1).map(function (o) { return [dist(p, o.value.split(',').map(Number)), o.textContent]; }).sort(function (a, b) { return a[0] - b[0]; })[0][1]; }
  function nice(s) { return s.replace(/, CABA$/, '').toLowerCase().replace(/(^|[\s.,(-])([^\s.,(-])/g, function (m, a, b) { return a + b.toUpperCase(); }).replace(/ (De|Del|La|Las|Los|Y) /g, function (m) { return m.toLowerCase(); }); }
  function tidy(s) {                                                           // drop the flat, postcode and city; a house number such as 1891 stays
    return s.replace(/[,\s]+(piso|depto|dpto|departamento|apto?|apt|apartment|apartamento|floor|unit|suite|timbre)\b.*$/i, '').replace(/,\s*\d{1,2}\s*(º|°|er|do|ro|to|st|nd|rd|th)?\s*("?[a-z]"?)?\s*(,.*)?$/i, '')
      .replace(/,\s*(c?1\d{3}[a-z]{0,3}|palermo|recoleta|san telmo|belgrano|ciudad aut.*|cdad.*)\b.*$/i, '').replace(/\s+c1\d{3}[a-z]{0,3}\b.*$/i, '').replace(/[,\s]+(caba|capital federal|buenos aires|argentina)\b.*$/i, '').trim();
  }
  function find(text) {
    var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 12000);
    var clean = tidy(text);
    return fetch(FIND + encodeURIComponent((clean || text) + ', caba'), ctl ? { signal: ctl.signal, referrerPolicy: 'no-referrer' } : {}).then(function (r) { return r.json(); }).then(function (j) {
      clearTimeout(timer);
      return (j.direccionesNormalizadas || []).filter(function (a) { return a.coordenadas && +a.coordenadas.x; }).map(function (a) { return { n: nice(a.direccion), p: [+a.coordenadas.y, +a.coordenadas.x] }; });
    });
  }
  function busy(on) { go.disabled = on; go.textContent = on ? T.wait : T.find; }
  function fail(m) { return function () { say(m); }; }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault(); say(''); which.hidden = true; which.textContent = '';
    var text = q.value.trim();
    if (!text && !hood.value) { say(T.e_empty); q.focus(); return; }
    busy(true);
    var done = function () { busy(false); };
    if (!text) { start(hood.selectedOptions[0].textContent, hood.value.split(',').map(Number)).catch(fail(T.e_net)).then(done); return; }
    find(text).then(function (L) {
      if (!L.length) { say(T.e_none); return; }
      if (L.length === 1) return start(L[0].n, L[0].p);
      which.appendChild(el('p', '', T.which));
      L.forEach(function (a) { var b = el('button', 'btn line small', a.n); b.type = 'button'; b.addEventListener('click', function () { q.value = a.n; start(a.n, a.p).catch(fail(T.e_net)); }); which.appendChild(b); });
      which.hidden = false; which.querySelector('button').focus();
    }).catch(fail(T.e_net)).then(done);
  });
  hood.addEventListener('change', function () { if (hood.value) q.value = ''; });
  q.addEventListener('input', function () { if (q.value) hood.value = ''; });
  $('.nr-gps').addEventListener('click', function () {
    if (!navigator.geolocation) { say(T.e_gps); return; }
    say(''); busy(true);
    navigator.geolocation.getCurrentPosition(function (g) { q.value = ''; hood.value = ''; start(closest([+g.coords.latitude.toFixed(5), +g.coords.longitude.toFixed(5)]), [+g.coords.latitude.toFixed(5), +g.coords.longitude.toFixed(5)]).catch(fail(T.e_net)).then(function () { busy(false); }); },
      function () { busy(false); say(T.e_gps); }, { timeout: 12000, maximumAge: 6e5 });
  });
  [].forEach.call(form.elements.how, function (r) { r.addEventListener('change', function () { if (at && !out.hidden) build(); }); });
  daySel.addEventListener('change', function () { if (at && !out.hidden) build(); });
  form.hidden = false;
})();
