/* Light / dark switch (Israeli site). The first choice follows the visitor's device; a tap is remembered. */
(function () {
  'use strict';
  var root = document.documentElement, b = document.querySelector('[data-mode-switch]'), m = document.querySelector('meta[name=theme-color]');
  if (!b) return;
  function label() { var d = root.getAttribute('data-theme') === 'dark'; b.setAttribute('aria-label', d ? b.dataset.light : b.dataset.dark); b.title = b.getAttribute('aria-label'); if (m) m.content = d ? '#10161F' : '#FFFFFF'; }
  b.addEventListener('click', function () { var t = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'; root.setAttribute('data-theme', t); try { localStorage.setItem('felix-theme', t); } catch (e) {} label(); });
  if (window.matchMedia) { var q = matchMedia('(prefers-color-scheme: dark)'); if (q.addEventListener) q.addEventListener('change', function () { var s = null; try { s = localStorage.getItem('felix-theme'); } catch (e) {} if (!s) { root.setAttribute('data-theme', q.matches ? 'dark' : 'light'); label(); } }); }
  label();
})();

/* USD / ILS / ARS converter for the Israeli site. Rates are fetched live; nothing is hard-coded. */
(function () {
  'use strict';
  var boxes = [].slice.call(document.querySelectorAll('[data-conv]'));
  if (!boxes.length) return;
  var T = JSON.parse(document.getElementById('conv-text').textContent), KEY = 'felix-conv-1';
  var he = document.documentElement.lang === 'he', loc = he ? 'he-IL' : 'en-US';
  var R = null, mode = 'cash', last = { k: 'usd', v: 100 }, state = 'loading';
  function get(u) { return fetch(u, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function ok(n, lo, hi) { return typeof n === 'number' && isFinite(n) && n > lo && n < hi; }
  function ils() {
    return get('https://open.er-api.com/v6/latest/USD').then(function (j) { return j.rates.ILS; })
      .catch(function () { return get('https://api.frankfurter.dev/v1/latest?base=USD&symbols=ILS').then(function (j) { return j.rates.ILS; }); });
  }
  function load() {
    state = 'loading'; paint();
    Promise.all([get('https://dolarapi.com/v1/dolares'), ils()]).then(function (a) {
      var o = {}; a[0].forEach(function (d) { o[d.casa] = d; });
      var of = o.oficial, mep = o.bolsa;
      if (!of || !ok(of.compra, 1, 1e7) || !ok(a[1], 0.5, 20)) throw 0;
      /* On holidays the card (MEP) quote can break. Use it only if buy and sell are close and it sits near the official rate. */
      var good = mep && ok(mep.compra, 1, 1e7) && ok(mep.venta, 1, 1e7) && mep.venta >= mep.compra && mep.venta / mep.compra < 1.06 && Math.abs(mep.compra / of.compra - 1) < 0.35;
      R = { cash: of.compra, card: good ? mep.compra : null, ils: a[1], t: Date.parse(of.fechaActualizacion), tc: good ? Date.parse(mep.fechaActualizacion) : null };
      state = 'live';
      try { localStorage.setItem(KEY, JSON.stringify(R)); } catch (e) {}
      paint();
    }).catch(function () {
      if (!R) { try { R = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {} }
      state = R ? 'saved' : 'error'; paint();
    });
  }
  function peso() { return mode === 'card' && R.card ? R.card : R.cash; }
  function num(s) { s = String(s).replace(/[^\d.,]/g, '').replace(/,/g, ''); var n = parseFloat(s); return isFinite(n) ? Math.min(n, 1e12) : null; }
  function f(n, k) { var d = k === 'ars' ? (n < 10 ? 2 : 0) : (n >= 1000 ? 0 : 2); return n.toLocaleString('en-US', { maximumFractionDigits: d }); }
  function when(t) { return new Date(t).toLocaleString(loc, { timeZone: 'America/Argentina/Buenos_Aires', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit', hour12: false }); }
  function paint(skip) {
    var usd = null;
    if (R && last.v !== null) usd = last.k === 'usd' ? last.v : last.k === 'ils' ? last.v / R.ils : last.v / peso();
    boxes.forEach(function (b) {
      ['usd', 'ils', 'ars'].forEach(function (k) {
        var i = b.querySelector('[data-cur=' + k + ']');
        if (i === skip) return;
        if (k === last.k) { i.value = last.v === null ? '' : f(last.v, k); return; }
        i.value = usd === null ? '' : f(k === 'usd' ? usd : k === 'ils' ? usd * R.ils : usd * peso(), k);
      });
      [].forEach.call(b.querySelectorAll('[data-mode]'), function (m) { m.setAttribute('aria-pressed', m.dataset.mode === mode ? 'true' : 'false'); });
      var st = b.querySelector('[data-status]'), t = R && (mode === 'card' && R.card ? R.tc : R.t);
      st.textContent = state === 'loading' ? T.loading : state === 'error' ? T.error : T[state === 'live' ? 'updated' : 'saved'].replace('{t}', when(t));
      st.className = 'cv-status ' + state;
      b.querySelector('[data-nocard]').hidden = !(R && mode === 'card' && !R.card);
      b.querySelector('[data-quick]').hidden = !R;
      if (R) {
        b.querySelector('[data-q=usd]').textContent = f(peso(), 'ars') + ' ARS';
        b.querySelector('[data-q=ils]').textContent = f(peso() / R.ils, 'ars') + ' ARS';
        b.querySelector('[data-q=ars]').textContent = '₪' + f(10000 / peso() * R.ils, 'ils') + ' · $' + f(10000 / peso(), 'usd');
      }
    });
  }
  boxes.forEach(function (b) {
    b.addEventListener('input', function (e) { var k = e.target.dataset.cur; if (!k) return; last = { k: k, v: num(e.target.value) }; paint(e.target); });
    b.addEventListener('focusin', function (e) { if (e.target.dataset.cur) e.target.select(); });
    b.addEventListener('focusout', function (e) { if (e.target.dataset.cur) paint(); });
    b.addEventListener('click', function (e) {
      var m = e.target.closest('[data-mode]'); if (m) { mode = m.dataset.mode; paint(); }
      if (e.target.closest('[data-refresh]')) load();
    });
  });
  var dlg = document.getElementById('conv-dialog'), fabs = [].slice.call(document.querySelectorAll('[data-conv-open]'));
  if (dlg && fabs.length) {
    var at = 0;
    fabs.forEach(function (fab) { fab.addEventListener('click', function () { if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', ''); if (Date.now() - at > 6e5) { at = Date.now(); load(); } }); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.closest('[data-conv-close]')) dlg.close(); });
  }
  if (document.querySelector('[data-conv-auto]')) load();
})();

/* the street scene rests while it is off screen */
(function () {
  if (!('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) { es.forEach(function (x) { x.target.classList.toggle('bz-off', !x.isIntersecting); }); }, { rootMargin: '80px' });
  [].forEach.call(document.querySelectorAll('.bz,.bz-stick,.bz-lights'), function (n) { io.observe(n); });
})();

/* booking form: the estimate follows the price per group size (il_prices.py). Runs after site.js, whose own estimate it replaces. */
document.addEventListener('DOMContentLoaded', function () {
  var form = document.getElementById('booking-form'), est = document.getElementById('estimate'), txt = document.getElementById('form-text');
  if (!form || !est || !txt) return;
  var T = JSON.parse(txt.textContent); if (!T.tiers) return;
  function per(rows, n) { for (var i = 0; i < rows.length; i++) if (n <= rows[i][1]) return rows[i][2]; return rows[rows.length - 1][2]; }
  function show() {
    var key = form.querySelector('[name=experience]:checked').id === 'exp-mate' ? 'mate' : 'empanada', rows = T.tiers[key];
    var n = parseInt(form.querySelector('#guests').value, 10), own = per(rows, n) * n, full = rows[rows.length - 1][2] * n, f = function (v) { return v.toLocaleString('en-US'); };
    var shared = form.querySelector('[name=format]:checked').value === 'shared' && full < own;      // more people may join, and then it costs less each
    est.querySelector('strong').textContent = shared ? T.sum_range.replace('{a}', f(full)).replace('{b}', f(own)) : T.estimate_fmt.replace('{n}', f(own));
    est.querySelector('p').textContent = shared ? T.note_shared : T.estimate_note;
  }
  function menu() {      // the meat or dairy choice belongs to the empanada workshop only
    var box = document.getElementById('menu-field'), off = form.querySelector('[name=experience]:checked').id === 'exp-mate';
    if (!box) return; box.hidden = off; [].forEach.call(box.querySelectorAll('input'), function (i) { i.disabled = off; });
  }
  form.addEventListener('change', function () { menu(); show(); }); menu(); show();
});
