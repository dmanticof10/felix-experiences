/* Felix Experiences: Israeli site only. Live clocks, counters, guide chapter nav, copy buttons, spotlight. */
(function () {
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;

  // ---------- live clocks: Israel / Buenos Aires ----------
  var clocks = $$('[data-tz]');
  function offset(tz, d) {            // minutes ahead of UTC for a time zone
    var s = d.toLocaleString('en-US', { timeZone: tz, hour12: false });
    return Math.round((new Date(s) - new Date(d.toLocaleString('en-US', { timeZone: 'UTC', hour12: false }))) / 60000);
  }
  function tick() {
    var now = new Date();
    clocks.forEach(function (el) {
      try { el.textContent = now.toLocaleTimeString('he-IL', { timeZone: el.dataset.tz, hour: '2-digit', minute: '2-digit', hour12: false }); } catch (e) {}
    });
    $$('[data-tzdiff]').forEach(function (el) {
      try { el.textContent = Math.round((offset('Asia/Jerusalem', now) - offset('America/Argentina/Buenos_Aires', now)) / 60); } catch (e) {}
    });
  }
  if (clocks.length) { tick(); setInterval(tick, 15000); }

  // ---------- counters ----------
  var counters = $$('[data-count]');
  function run(el) {
    var end = parseInt(el.dataset.count, 10), t0 = null, dur = 1600;
    if (reduce) { el.textContent = end.toLocaleString('en-US'); return; }
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('en-US');
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (counters.length && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.isIntersecting) { run(x.target); co.unobserve(x.target); } }); }, { threshold: .6 });
    counters.forEach(function (c) { co.observe(c); });
  }

  // ---------- stop the plane when motion is reduced ----------
  if (reduce) $$('.il-flight').forEach(function (s) { try { s.pauseAnimations(); } catch (e) {} });

  // ---------- guide: chapter nav follows the page ----------
  var chips = $$('.gd-chip'), nav = document.querySelector('.gd-nav-in');
  var hdr = document.querySelector('.site-header');
  if (hdr) document.documentElement.style.setProperty('--hdr', hdr.offsetHeight + 'px');
  if (chips.length && 'IntersectionObserver' in window) {
    var map = {};
    chips.forEach(function (c) { map[c.dataset.target] = c; });
    var so = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (!x.isIntersecting) return;
        chips.forEach(function (c) { c.classList.remove('on'); });
        var c = map[x.target.id];
        if (c) {
          c.classList.add('on');
          if (nav) nav.scrollTo({ left: c.offsetLeft - nav.clientWidth / 2 + c.clientWidth / 2, behavior: reduce ? 'auto' : 'smooth' });
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    $$('.gd-ch').forEach(function (s) { so.observe(s); });
  }

  // ---------- copy buttons ----------
  $$('.gd-copy').forEach(function (b) {
    var label = b.querySelector('span'), orig = label ? label.textContent : '';
    b.addEventListener('click', function () {
      var v = b.dataset.copy;
      var done = function () {
        b.classList.add('done'); if (label) label.textContent = b.dataset.done;
        setTimeout(function () { b.classList.remove('done'); if (label) label.textContent = orig; }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(v).then(done, function () {});
      else { var t = document.createElement('textarea'); t.value = v; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); done(); } catch (e) {} t.remove(); }
    });
  });

  // ---------- spotlight that follows the mouse ----------
  if (fine && !reduce) $$('[data-spot]').forEach(function (el) {
    el.addEventListener('pointermove', function (ev) {
      var r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (ev.clientX - r.left) + 'px');
      el.style.setProperty('--my', (ev.clientY - r.top) + 'px');
    });
  });
})();

/* ---------- where to eat: filters, search, neighbourhood ---------- */
(function () {
  var grid = document.querySelector('.pl-grid');
  if (!grid) return;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var cards = $$('.pl-card', grid), chips = $$('.pl-chip'), subs = $$('.pl-sub');
  var subRow = document.querySelector('.pl-subs'), search = document.querySelector('.pl-search input');
  var hood = document.querySelector('.pl-hood'), count = document.querySelector('.pl-count'), none = document.querySelector('.pl-none');
  var notes = $$('.pl-note');
  var more = document.querySelector('.pl-more'), step = more ? (window.innerWidth < 700 ? 12 : +more.dataset.step) : 0, limit = step;
  if (more) more.addEventListener('click', function () { limit += step; draw(); });
  var state = { cat: 'all', sub: 'all', hood: 'all', q: '' };
  var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  cards.forEach(function (c) { c._q = norm(c.dataset.q); });
  function apply() { limit = step; draw(); }
  function draw() {
    var q = norm(state.q).trim(), n = 0;
    cards.forEach(function (c) {
      var ok = (state.cat === 'all' || (' ' + c.dataset.cats + ' ').indexOf(' ' + state.cat + ' ') > -1) &&
               (state.cat !== 'kosher' || state.sub === 'all' || c.dataset.sub === state.sub) &&
               (state.hood === 'all' || c.dataset.hood === state.hood) &&
               (!q || q.split(/\s+/).every(function (w) { return c._q.indexOf(w) > -1; }));
      if (ok && c.hidden) { c.hidden = false; c.style.animation = 'none'; void c.offsetWidth; c.style.animation = ''; }
      else if (!ok) c.hidden = true;
      if (ok) n++;
    });
    if (more) {                          // show the list in steps, so the page isn't endless on a phone
      var seen = 0; cards.forEach(function (c) { if (c.hidden) return; seen++; c.classList.toggle('later', seen > limit); });
      more.parentNode.hidden = seen <= limit;
    }
    count.textContent = count.dataset.fmt.replace('{n}', n);
    none.hidden = n > 0;
    subRow.hidden = state.cat !== 'kosher';
    notes.forEach(function (p) { p.hidden = p.dataset.for !== state.cat; });
    chips.forEach(function (b) { b.classList.toggle('on', b.dataset.cat === state.cat); b.setAttribute('aria-pressed', b.dataset.cat === state.cat); });
    subs.forEach(function (b) { b.classList.toggle('on', b.dataset.sub === state.sub); b.setAttribute('aria-pressed', b.dataset.sub === state.sub); });
  }
  chips.forEach(function (b) { b.addEventListener('click', function () {
    state.cat = b.dataset.cat; state.sub = 'all'; apply();
    try { history.replaceState(null, '', state.cat === 'all' ? location.pathname : '#' + state.cat); } catch (e) {}
  }); });
  subs.forEach(function (b) { b.addEventListener('click', function () { state.sub = b.dataset.sub; apply(); }); });
  hood.addEventListener('change', function () { state.hood = hood.value; apply(); });
  var t; search.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { state.q = search.value; apply(); }, 120); });
  function fromHash(scroll) {
    var h = (location.hash || '').slice(1);
    if (h && chips.some(function (b) { return b.dataset.cat === h; })) {
      state.cat = h; state.sub = 'all'; state.hood = 'all'; state.q = ''; hood.value = 'all'; search.value = '';
      if (scroll) setTimeout(function () { var s = document.getElementById('list'); if (s) s.scrollIntoView({ behavior: 'auto' }); }, 60);
      return true;
    }
    return false;
  }
  if (!fromHash(true)) { state.hood = hood.value || 'all'; state.q = search.value || ''; }   // keep what the browser restored
  window.addEventListener('hashchange', function () { if (fromHash(true)) apply(); });
  apply();
})();

/* What's open every night: weekly board and the home teaser. "Tonight" follows Buenos Aires time; before 07:00 it's still last night. */
(function () {
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var KEYS = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];
  function tonight() {
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Argentina/Buenos_Aires', weekday: 'short', hour: 'numeric', hour12: false }).formatToParts(new Date());
      var wd = '', h = 12;
      p.forEach(function (x) { if (x.type === 'weekday') wd = x.value.toLowerCase().slice(0, 3); if (x.type === 'hour') h = parseInt(x.value, 10) % 24; });
      var i = KEYS.indexOf(wd);
      if (i < 0) return null;
      if (h < 7) i = (i + 6) % 7;
      return KEYS[i];
    } catch (e) { return null; }
  }
  var today = tonight();

  // home teaser: show tonight's picks
  var groups = $$('.ni-tease-day');
  if (groups.length) {
    var g = groups.filter(function (el) { return el.dataset.day === today; })[0] || groups[0];
    g.hidden = false;
  }

  var board = document.querySelector('.ni-board');
  if (!board) return;
  var cols = $$('.ni-col', board), tabs = $$('.ni-tab'), chips = $$('.ni-filters .pl-chip');
  var rtl = document.documentElement.dir === 'rtl';
  cols.forEach(function (c) { if (c.dataset.day === today) { c.classList.add('is-tonight'); var b = c.querySelector('.ni-tonight'); if (b) b.hidden = false; } });
  tabs.forEach(function (t) { if (t.dataset.day === today) t.classList.add('is-tonight'); });

  function edgePad() { var cs = getComputedStyle(board); return parseFloat(rtl ? cs.paddingRight : cs.paddingLeft) || 0; }
  var lockUntil = 0;
  var oneDay = document.body.classList.contains('theme-il');      // Israeli site: one day at a time, no sideways board
  if (oneDay) board.classList.add('one-day');
  function show(day, smooth) {
    lockUntil = Date.now() + 900;
    var col = cols.filter(function (c) { return c.dataset.day === day; })[0];
    if (!col) return;
    tabs.forEach(function (t) { t.classList.toggle('on', t.dataset.day === day); t.setAttribute('aria-pressed', t.dataset.day === day ? 'true' : 'false'); });
    if (oneDay) { cols.forEach(function (c) { c.classList.toggle('sel', c === col); }); return; }
    var br = board.getBoundingClientRect(), cr = col.getBoundingClientRect(), pad = edgePad();
    var delta = rtl ? (cr.right - (br.right - pad)) : (cr.left - (br.left + pad));
    board.scrollBy({ left: delta, behavior: smooth ? 'smooth' : 'auto' });
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.dataset.day, true); }); });

  // Israeli site: nine venues first, then a button for the rest of the day
  function trim(col, all) {
    var b = col.querySelector('.ni-more'); if (!b) return;
    var n = 0; $$('.ni-card', col).forEach(function (c) { if (c.hidden) return; n++; c.classList.toggle('later', !all && n > 9); });
    b.hidden = all || n <= 9;
  }
  cols.forEach(function (c) { var b = c.querySelector('.ni-more'); if (b) b.addEventListener('click', function () { trim(c, true); }); trim(c, false); });

  // which column is in view -> highlight its tab
  var raf;
  board.addEventListener('scroll', function () {
    if (oneDay) return;
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(function () {
      if (Date.now() < lockUntil) return;
      var br = board.getBoundingClientRect(), best = null, bd = 1e9, pad = edgePad();
      cols.forEach(function (c) { var r = c.getBoundingClientRect(); var d = Math.abs(rtl ? (br.right - pad) - r.right : r.left - (br.left + pad)); if (d < bd) { bd = d; best = c; } });
      if (best) tabs.forEach(function (t) { t.classList.toggle('on', t.dataset.day === best.dataset.day); });
    });
  }, { passive: true });

  // arrows: one column at a time
  function step(dir) {
    var w = cols[0].getBoundingClientRect().width + 16;
    board.scrollBy({ left: (rtl ? -1 : 1) * dir * w, behavior: 'smooth' });
  }
  var prev = document.querySelector('.ni-prev'), next = document.querySelector('.ni-next');
  if (prev) prev.addEventListener('click', function () { step(-1); });
  if (next) next.addEventListener('click', function () { step(1); });

  // filters
  function filter(kind) {
    chips.forEach(function (c) { c.classList.toggle('on', c.dataset.kind === kind); });
    cols.forEach(function (col) {
      var n = 0;
      $$('.ni-card', col).forEach(function (card) { var ok = kind === 'all' || card.dataset.kind === kind; card.hidden = !ok; if (ok && !card.classList.contains('ni-shabbat')) n++; });
      var em = col.querySelector('.ni-empty'); if (em) em.hidden = n > 0 || (kind === 'all');
      var cnt = col.querySelector('.ni-n'); if (cnt) cnt.textContent = n;
      trim(col, false);
    });
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { filter(c.dataset.kind); }); });
  var h = (location.hash || '').slice(1);
  var start = KEYS.indexOf(h) >= 0 ? h : today;
  requestAnimationFrame(function () { show(start || cols[0].dataset.day, false); });
})();

/* Old links to the guide's health chapter (/guide/#health) now open the Emergency & health page. */
(function () {
  if (location.hash !== '#health') return;
  var a = document.querySelector('.gd-sos-link');
  if (a) location.replace(a.href);
})();

/* Israeli site: the bar route and the evening offers moved from the workshops and guide pages to the nightlife page. */
(function () {
  var h = location.hash;
  if (!document.body.classList.contains('theme-il') || document.querySelector(h && h.length > 1 && /^#[\w-]+$/.test(h) ? h : 'x-none')) return;
  var to = { '#crawl-route': 'nights/#crawl-route', '#nights': 'nights/#with-daniel', '#shabbat': 'services/#shabbat' }[h];
  if (to) location.replace(location.pathname.replace(/^(\/\w\w\/).*/, '$1') + to);
})();
