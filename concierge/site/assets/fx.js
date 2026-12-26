/* Felix Experiences: menus, contact form, reviews, planning form, restaurant filter */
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

  // opening film: starts by itself without sound; stays a still photo if the visitor asked for less motion or less data
  var v = $('.film video'), pb = $('.film-p');
  if (v && !matchMedia('(prefers-reduced-motion:reduce)').matches && !(navigator.connection && navigator.connection.saveData)) {
    var paused = false, show = function () { pb.hidden = false; pb.classList.toggle('off', v.paused); pb.setAttribute('aria-label', v.paused ? pb.dataset.play : pb.dataset.pause); };
    v.muted = true; v.src = matchMedia('(max-width:700px)').matches ? v.dataset.phone : v.dataset.wide;
    v.addEventListener('playing', function () { v.classList.add('on'); show(); }); v.addEventListener('pause', show);
    var go = function () { var p = v.play(); if (p) p.catch(function () { show(); }); };
    pb.addEventListener('click', function () { paused = !v.paused; if (paused) v.pause(); else go(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { if (!en[0].isIntersecting) v.pause(); else if (!paused) go(); }).observe(v); else go();
  }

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
  var sel = $('[data-hood-filter]');
  if (sel) sel.addEventListener('change', function () {
    var h = sel.value;
    $$('.dine-group').forEach(function (g) {
      var grid = $('.dine-grid', g), r = $('.dine-more-row', g), shown = 0;
      if (r && !grid.classList.contains('opened')) { grid.classList.toggle('clip', !h); r.hidden = !!h; }
      $$('.dine', g).forEach(function (d) { d.hidden = !!h && d.dataset.hood !== h; if (!d.hidden) shown++; });
      $('.dine-none', g).hidden = shown > 0;
    });
  });
})();
