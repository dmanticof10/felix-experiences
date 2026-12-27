/* Felix Concierge: menus, contact form, reviews, planning form, restaurant filter */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  // language list and phone menu: close on Escape, outside tap or when the other opens
  var menus = $$('.lang, .burger');
  menus.forEach(function (m) {
    m.addEventListener('toggle', function () {
      if (!m.open) return;
      menus.forEach(function (o) { if (o !== m) o.open = false; });
      var ul = $('ul', m), cur = ul && $('[aria-current]', ul);
      if (cur) ul.scrollTop = cur.offsetTop - ul.clientHeight / 2 + cur.offsetHeight / 2;
    });
  });
  document.addEventListener('click', function (ev) { menus.forEach(function (m) { if (m.open && !m.contains(ev.target)) m.open = false; }); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') menus.forEach(function (m) { if (m.open) { m.open = false; $('summary', m).focus(); } }); });

  // light and dark: light unless the visitor switches; the choice is kept in their own browser
  var root = document.documentElement, modes = $$('.mode');
  var show = function () { var d = root.dataset.theme === 'dark'; modes.forEach(function (m) { m.setAttribute('aria-checked', d); }); $('[name=theme-color]').content = d ? '#101714' : '#ffffff'; };
  modes.forEach(function (m) {
    m.addEventListener('click', function () {
      root.classList.add('turn'); setTimeout(function () { root.classList.remove('turn'); }, 350);
      if (root.dataset.theme === 'dark') delete root.dataset.theme; else root.dataset.theme = 'dark';
      try { localStorage.setItem('theme', root.dataset.theme || 'light'); } catch (e) {}
      show();
    });
  });
  show();

  // home: the header sits on the film and turns white once the page has moved
  var bar = document.body.classList.contains('over') && $('.top');
  if (bar) { var tone = function () { bar.classList.toggle('solid', scrollY > 40); }; addEventListener('scroll', tone, { passive: true }); tone(); }

  // opening film: starts by itself without sound and repeats for ever; stays a still photo if the visitor's device asks for less motion or less data
  var v = $('.film video');
  if (v && !matchMedia('(prefers-reduced-motion:reduce)').matches && !(navigator.connection && navigator.connection.saveData)) {
    v.muted = v.loop = true; v.src = matchMedia('(max-width:700px)').matches ? v.dataset.phone : v.dataset.wide;
    v.addEventListener('playing', function () { v.classList.add('on'); });
    var seen = true, go = function () { if (!seen || document.hidden) return; var p = v.play(); if (p) p.catch(function () {}); };
    document.addEventListener('visibilitychange', go);
    ['pointerdown', 'keydown'].forEach(function (n) { document.addEventListener(n, function () { if (v.paused) go(); }, { passive: true }); });   // phones on low battery wait for a first touch
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { seen = en[en.length - 1].isIntersecting; if (seen) go(); else v.pause(); }).observe(v); else go();
  }

  // open today: the day follows the clock in Buenos Aires, and before 06:00 it is still last night
  var wk = $('[data-week]'), td = $('[data-today]');
  if (wk || td) {
    var ba = new Date(Date.now() - 9 * 36e5), D = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'][ba.getUTCDay()];   // UTC-3 all year, minus six hours
    var md = (ba.getUTCMonth() + 1) + '-' + ba.getUTCDate(), hol = ['12-24', '12-25', '12-31', '1-1'].indexOf(md) > -1;
    $$('.wk-hol').forEach(function (p) { p.hidden = !hol; });
    if (td) { var day = $('[data-day=' + D + ']', td); if (day) { day.hidden = false; $('.wk-now', td).textContent = day.dataset.name; } }
    if (wk) {
      var tabs = $$('.wk-tabs button', wk), secs = $$('.wk-d', wk);
      var pick = function (d) { tabs.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.day === d); }); secs.forEach(function (s) { s.hidden = s.dataset.day !== d; }); };
      tabs.forEach(function (b) { if (b.dataset.day === D) b.classList.add('now'); b.addEventListener('click', function () { pick(b.dataset.day); }); });
      wk.classList.add('on'); pick(D);
      var act = $('.now', wk); if (act) act.parentNode.scrollLeft = act.offsetLeft - 20;
    }
  }

  // emergency page: one answer open at a time
  $$('.sos-g details').forEach(function (d) { d.addEventListener('toggle', function () { if (d.open) $$('.sos-g details[open]').forEach(function (o) { if (o !== d) o.open = false; }); }); });

  // every form is sent to its own thank-you page ("/" is forwarded, and Netlify loses forms sent to a forwarded address)
  function send(form) {
    return fetch(form.getAttribute('action'), { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
      .then(function (r) { if (!r.ok) throw new Error(r.status); });
  }

  var f = $('#ask');
  if (f) {
    var T = JSON.parse($('#ask-text').textContent), err = $('#ask-err'), ok = $('#ask-ok'), b = $('button[type=submit]', f);
    f.noValidate = true;
    var topic = new URLSearchParams(location.search).get('m');
    if (topic) {
      var box = $$('[data-n]', f).filter(function (i) { return i.dataset.n === topic; })[0];
      if (box) box.checked = true; else f.elements.details.value = topic.slice(0, 200) + '\n';
    }
    f.addEventListener('submit', function (ev) {
      ev.preventDefault(); err.hidden = true;
      var n = f.elements.name, m = f.elements.email, w = f.elements.whatsapp;
      var mail = m.value.trim() && m.checkValidity(), phone = w.value.replace(/\D/g, '').length >= 7;
      [[n, !n.value.trim()], [m, !mail && !phone], [w, !mail && !phone]].forEach(function (x) { x[0].setAttribute('aria-invalid', x[1]); });
      if (!n.value.trim() || !(mail || phone)) { err.textContent = T.err; err.hidden = false; (n.value.trim() ? m : n).focus(); return; }
      var label = b.textContent; b.disabled = true; b.textContent = T.sending;
      send(f).then(function () {
        $('p', ok).textContent = T.ok.replace('{name}', n.value.trim().split(' ')[0]); f.hidden = true; ok.hidden = false; ok.focus(); ok.scrollIntoView({ block: 'center' });
      }).catch(function () { err.textContent = T.err_send; err.hidden = false; }).then(function () { b.disabled = false; b.textContent = label; });
    });
  }

  // reviews
  var open = $('[data-open-review]'), rbox = $('#review-box');
  if (open && rbox) open.addEventListener('click', function () { rbox.hidden = !rbox.hidden; open.setAttribute('aria-expanded', !rbox.hidden); });
  var rf = $('#creview-form');
  if (rf) {
    var R = JSON.parse($('#creview-text').textContent), st = $('#creview-status'), done = $('#creview-success'), rb = $('button[type=submit]', rf);
    var bad = function (el, is) { el.closest('.field').classList.toggle('invalid', is); return is; };
    rf.addEventListener('submit', function (ev) {
      ev.preventDefault(); st.textContent = '';
      var first = null, txt = $('#r-text'), nm = $('#r-name');
      if (bad($('.stars', rf), !$('[name=rating]:checked', rf))) first = $('#rstar5');
      if (bad(txt, txt.value.trim().length < 10)) first = first || txt;
      if (bad(nm, !nm.value.trim())) first = first || nm;
      if (first) { first.focus(); return; }
      if (!$('[name=may_publish]', rf).checked) rf.appendChild(Object.assign(document.createElement('input'), { type: 'hidden', name: 'may_publish', value: 'no' }));
      rb.disabled = true;
      send(rf).then(function () { $('[data-ok]', done).textContent = R.ok_text.replace('{name}', nm.value.trim().split(' ')[0]); rf.hidden = true; done.classList.add('show'); })
        .catch(function () { st.textContent = R.err_send; }).then(function () { rb.disabled = false; });
    });
  }

  // long planning form: a name and one way to reply
  var pf = $('#plan-form');
  if (pf) pf.addEventListener('submit', function (ev) {
    var n = $('#p-name'), m = $('#p-email'), w = $('#p-wa');
    var noName = !n.value.trim(), noWay = !((m.value.trim() && m.checkValidity()) || w.value.replace(/\D/g, '').length >= 7);
    n.closest('.field').classList.toggle('invalid', noName); $('#p-contact-err').classList.toggle('show', noWay);
    if (noName || noWay) { ev.preventDefault(); (noName ? n : m).focus(); }
  });

  // restaurants: show all, and filter by neighbourhood
  $$('[data-more]').forEach(function (x) { x.addEventListener('click', function () { var g = $('.dine-grid', x.closest('.dine-group')); g.classList.remove('clip'); g.classList.add('opened'); x.parentNode.hidden = true; }); });
  var sel = $('[data-hood-filter]'), knd = $('[data-kind-filter]');
  function sift() {
    var h = sel.value, k = knd.value, any = !!(h || k);
    $$('.dine-group').forEach(function (g) {
      var grid = $('.dine-grid', g), r = $('.dine-more-row', g), shown = 0;
      if (r && !grid.classList.contains('opened')) { grid.classList.toggle('clip', !any); r.hidden = any; }
      $$('.dine', g).forEach(function (d) { d.hidden = (!!h && d.dataset.hood !== h) || (!!k && d.dataset.kind !== k); if (!d.hidden) shown++; });
      $('.dine-none', g).hidden = true; g.hidden = any && !shown;
    });
    var none = $('[data-none]'); if (none) none.hidden = !any || $$('.dine-group').some(function (g) { return !g.hidden; });
  }
  if (sel) { sel.addEventListener('change', sift); knd.addEventListener('change', sift); }
})();
