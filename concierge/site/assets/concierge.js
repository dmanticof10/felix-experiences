/* Felix Concierge: extra interactions on top of the shared site.js */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;

  // ---------- gold spotlight + depth in the hero ----------
  var hero = $('.lux-hero'), spot = $('.lux-spot'), stage = $('.ring-stage'), text = $('.lux-hero-text');
  if (hero && fine && !reduce) {
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = 0;
    hero.addEventListener('pointermove', function (ev) {
      var r = hero.getBoundingClientRect();
      tx = (ev.clientX - r.left) / r.width - 0.5; ty = (ev.clientY - r.top) / r.height - 0.5;
      if (spot) { spot.style.setProperty('--x', (ev.clientX - r.left) + 'px'); spot.style.setProperty('--y', (ev.clientY - r.top) + 'px'); spot.classList.add('on'); }
      if (!raf) raf = requestAnimationFrame(move);
    });
    hero.addEventListener('pointerleave', function () { tx = ty = 0; if (spot) spot.classList.remove('on'); if (!raf) raf = requestAnimationFrame(move); });
    function move() {
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      if (stage) stage.style.translate = (cx * -26).toFixed(1) + 'px ' + (cy * -18).toFixed(1) + 'px';
      if (text) text.style.translate = (cx * 10).toFixed(1) + 'px ' + (cy * 8).toFixed(1) + 'px';
      raf = (Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001) ? requestAnimationFrame(move) : 0;
    }
  }

  // ---------- signature plans: 3D cards that flip ----------
  $$('.plan').forEach(function (card) {
    function toggle(force) { card.classList.toggle('flipped', force === undefined ? !card.classList.contains('flipped') : force); }
    card.addEventListener('click', function (ev) { if (ev.target.closest('.plan-ask')) return; toggle(); });
    card.addEventListener('keydown', function (ev) { if ((ev.key === 'Enter' || ev.key === ' ') && !ev.target.closest('.plan-ask')) { ev.preventDefault(); toggle(); } });
    if (fine && !reduce) {
      card.addEventListener('pointermove', function (ev) {
        if (card.classList.contains('flipped')) return;
        var r = card.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width - 0.5, y = (ev.clientY - r.top) / r.height - 0.5;
        card.style.setProperty('--rx', (y * -10).toFixed(2) + 'deg'); card.style.setProperty('--ry', (x * 12).toFixed(2) + 'deg');
        card.style.setProperty('--gx', ((x + 0.5) * 100).toFixed(1) + '%'); card.style.setProperty('--gy', ((y + 0.5) * 100).toFixed(1) + '%');
      });
      card.addEventListener('pointerleave', function () { card.style.setProperty('--rx', '0deg'); card.style.setProperty('--ry', '0deg'); });
    }
  });
  // "Ask for this plan": tick its services and write the plan into the request
  $$('.plan-ask').forEach(function (a) {
    a.addEventListener('click', function () {
      var form = $('#concierge-form'); if (!form) return;
      (a.dataset.services || '').split(' ').forEach(function (k) {
        var box = $('input[data-key="' + k + '"]', form);
        if (box) { box.checked = true; var lab = box.closest('.svc-check'); lab.classList.add('pulse'); setTimeout(function () { lab.classList.remove('pulse'); }, 900); }
      });
      var det = $('#c-details', form);
      if (det && a.dataset.prefill && det.value.indexOf(a.dataset.prefill) === -1) det.value = (a.dataset.prefill + (det.value ? '\n' + det.value : ''));
    });
  });


  // ---------- reviews: open the form, stars, send ----------
  var openBtn = $('[data-open-review]'), box = $('#review-box');
  if (openBtn && box) openBtn.addEventListener('click', function () {
    var show = box.hidden; box.hidden = !show; openBtn.setAttribute('aria-expanded', show);
    if (show) { box.classList.add('opening'); setTimeout(function () { box.classList.remove('opening'); }, 700); box.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  });
  var rf = $('#creview-form');
  if (rf) {
    var RT = JSON.parse($('#creview-text').textContent), st = $('#creview-status'), ok = $('#creview-success'), btn = $('button[type=submit]', rf);
    var bad = function (el, isBad) { el.closest('.field').classList.toggle('invalid', isBad); return isBad; };
    rf.addEventListener('submit', function (ev) {
      ev.preventDefault(); st.classList.remove('show');
      var first = null, txt = $('#r-text', rf), nm = $('#r-name', rf);
      if (bad($('.stars', rf), !$('[name=rating]:checked', rf))) first = first || $('#rstar5', rf);
      if (bad(txt, txt.value.trim().length < 10)) first = first || txt;
      if (bad(nm, !nm.value.trim())) first = first || nm;
      if (first) { first.focus(); return; }
      btn.disabled = true; var label = btn.textContent; btn.textContent = RT.sending;
      if (!$('[name=may_publish]', rf).checked) rf.appendChild(Object.assign(document.createElement('input'), { type: 'hidden', name: 'may_publish', value: 'no' }));
      fetch(rf.getAttribute('action'), { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(rf)).toString() })
        .then(function (res) {
          if (!res.ok) throw new Error(res.status);
          $('[data-ok]', ok).textContent = RT.ok_text.replace('{name}', nm.value.trim().split(' ')[0]);
          rf.style.display = 'none'; ok.classList.add('show');
        })
        .catch(function () { st.textContent = RT.err_send; st.classList.add('show'); })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  }

  // ---------- floating WhatsApp: appears once you scroll past the hero ----------
  var wf = $('.wa-float');
  if (wf && hero && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { wf.classList.toggle('show', !es[0].isIntersecting); }, { threshold: 0.15 }).observe(hero);
  } else if (wf) wf.classList.add('show');
})();

/* ---------- Dining Book: filter by neighbourhood ---------- */
(function () {
  'use strict';
  // long groups: "Show all" opens the rest
  Array.prototype.forEach.call(document.querySelectorAll('[data-more]'), function (b) {
    b.addEventListener('click', function () {
      var grid = b.closest('.dine-group').querySelector('.dine-grid');
      grid.classList.remove('clip'); grid.classList.add('opened'); b.parentNode.hidden = true;
    });
  });
  var sel = document.querySelector('[data-hood-filter]');
  if (!sel) return;
  sel.addEventListener('change', function () {
    var h = sel.value;
    // a neighbourhood shows all its places; back to "all" folds the long groups again
    Array.prototype.forEach.call(document.querySelectorAll('.dine-group'), function (g) {
      var grid = g.querySelector('.dine-grid'), row = g.querySelector('.dine-more-row');
      if (!row || grid.classList.contains('opened')) return;
      grid.classList.toggle('clip', !h); row.hidden = !!h;
    });
    Array.prototype.forEach.call(document.querySelectorAll('.dine-group'), function (g) {
      var shown = 0;
      Array.prototype.forEach.call(g.querySelectorAll('.dine[data-hood]'), function (card) {
        var ok = !h || card.dataset.hood === h;
        card.hidden = !ok; if (ok) shown++;
      });
      var none = g.querySelector('.dine-none'); if (none) none.hidden = shown > 0;
    });
  });
})();

/* ---------- Plan your experience: name + one way to reply before sending ---------- */
(function () {
  'use strict';
  var form = document.getElementById('plan-form');
  if (!form) return;
  form.addEventListener('submit', function (ev) {
    var name = form.querySelector('#p-name'), email = form.querySelector('#p-email'), wa = form.querySelector('#p-wa');
    var badName = !name.value.trim();
    var emailOk = email.value.trim() && email.checkValidity();
    var badContact = !(emailOk || wa.value.trim().replace(/\D/g, '').length >= 7);
    name.closest('.field').classList.toggle('invalid', badName);
    document.getElementById('p-contact').classList.toggle('invalid', badContact);
    document.getElementById('p-contact-err').classList.toggle('show', badContact);
    if (badName || badContact) {
      ev.preventDefault();
      (badName ? name : email).focus();
    }
  });
})();

/* ---------- home film: wide screens only, never with reduced motion or data saver; can be paused ---------- */
(function () {
  'use strict';
  var v = document.querySelector('.film-video'), b = document.querySelector('.film-pause');
  if (!v || !b) return;
  var save = navigator.connection && navigator.connection.saveData;
  if (save || !window.matchMedia('(min-width: 801px)').matches || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  v.addEventListener('playing', function () { v.classList.add('on'); b.hidden = false; }, { once: true });
  v.src = v.dataset.src; v.muted = true;
  var p = v.play(); if (p && p.catch) p.catch(function () {});
  b.addEventListener('click', function () {
    var stop = !v.paused; if (stop) v.pause(); else v.play();
    b.classList.toggle('paused', stop); b.setAttribute('aria-label', stop ? b.dataset.play : b.dataset.pause);
  });
})();

/* ---------- language menu: closes on Escape, on a tap outside, and when the page menu opens ---------- */
(function () {
  'use strict';
  var m = document.querySelector('.lang-menu');
  if (!m) return;
  m.addEventListener('toggle', function () {
    var cur = m.querySelector('[aria-current]'), ul = m.querySelector('ul');
    if (m.open && cur) ul.scrollTop = cur.offsetTop - ul.clientHeight / 2 + cur.offsetHeight / 2;
  });
  document.addEventListener('click', function (ev) { if (m.open && !m.contains(ev.target)) m.open = false; });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && m.open) { m.open = false; m.querySelector('summary').focus(); } });
  m.addEventListener('focusout', function (ev) { if (ev.relatedTarget && !m.contains(ev.relatedTarget)) m.open = false; });
})();
