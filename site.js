/* Felix Experiences v2 — interactions. No libraries. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(pointer: fine)').matches;
  var rtl = document.documentElement.dir === 'rtl';
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  // ---------- header + phone bar ----------
  var header = $('.site-header'), bar = $('.mbar');
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (bar) bar.classList.toggle('show', y > 420);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var menuBtn = $('.menu-btn'), mnav = $('#mnav');
  var setMenu = function (open) {
    mnav.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', open);
    $('.sr', menuBtn).textContent = open ? menuBtn.dataset.close : menuBtn.dataset.open;
  };
  if (menuBtn && mnav) {
    menuBtn.addEventListener('click', function () { setMenu(!mnav.classList.contains('open')); });
    // close the phone menu when a link in it is tapped (same-page links would otherwise leave it covering the page)
    mnav.addEventListener('click', function (ev) { if (ev.target.closest('a')) setMenu(false); });
    // Escape closes it and returns focus to the button
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && mnav.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
    });
  }


  // ---------- logo intro: tap or any key skips it; removed when it has faded ----------
  var intro = document.querySelector('.intro');
  if (intro && document.documentElement.classList.contains('intro-on')) {
    var skip = function () { if (intro.classList.contains('skip')) return; intro.classList.add('skip'); document.documentElement.classList.add('intro-skipped'); };
    intro.addEventListener('click', skip);
    window.addEventListener('keydown', skip, { once: true });
    intro.addEventListener('animationend', function (ev) { if (ev.target === intro) intro.remove(); });
  }

  // ---------- headline appears word by word ----------
  $$('[data-words]').forEach(function (h) {
    if (reduce) return;
    var words = h.textContent.trim().split(/\s+/);
    h.setAttribute('aria-label', h.textContent.trim());
    h.innerHTML = words.map(function (w, i) { return '<span class="w" aria-hidden="true" style="--i:' + i + '">' + w + '</span>'; }).join(' ');
  });

  // ---------- reveal on scroll ----------
  var reveals = $$('.reveal, .zoom');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else reveals.forEach(function (el) { el.classList.add('in'); });

  // ---------- gentle 3D tilt (mouse only) ----------
  if (finePointer && !reduce) $$('[data-tilt]').forEach(function (el) {
    el.addEventListener('pointermove', function (ev) {
      if (el.classList.contains('flipped')) return;
      var r = el.getBoundingClientRect();
      var px = (ev.clientX - r.left) / r.width - .5, py = (ev.clientY - r.top) / r.height - .5;
      el.style.transform = 'perspective(1000px) rotateY(' + (px * 7) + 'deg) rotateX(' + (-py * 7) + 'deg)';
    });
    el.addEventListener('pointerleave', function () { el.style.transform = ''; });
  });

  // ---------- flip cards ----------
  $$('.flip').forEach(function (card) {
    var front = $('.front', card), back = $('.back', card);
    function set(flipped) {
      card.classList.toggle('flipped', flipped);
      card.style.transform = '';
      front.setAttribute('aria-hidden', flipped); back.setAttribute('aria-hidden', !flipped);
      $$('a,button', back).forEach(function (b) { b.tabIndex = flipped ? 0 : -1; });
      $$('button', front).forEach(function (b) { b.tabIndex = flipped ? -1 : 0; b.setAttribute('aria-expanded', flipped); });
      (flipped ? $('.back-foot a', back) : $('.flip-btn', front)).focus({ preventScroll: true });
    }
    $('.flip-btn', front).addEventListener('click', function () { set(true); });
    $('.back-btn', back).addEventListener('click', function () { set(false); });
    // tapping the photo or text also flips (feels natural on phones)
    $('.photo', front).addEventListener('click', function () { set(true); });
  });

  // ---------- scroll progress + parallax ----------
  var progress = $('.progress'), par = $$('[data-parallax]');
  function frame() {
    var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight;
    if (progress) progress.style.setProperty('--p', h > 0 ? (y / h).toFixed(4) : 0);
    if (!reduce) par.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > window.innerHeight + 200) return;
      var k = parseFloat(el.dataset.parallax) || 0.2;
      var off = (r.top + r.height / 2 - window.innerHeight / 2) * k;
      var target = el.classList.contains('hero-bg') ? el : (el.querySelector('img') || el);
      target.style.transform = 'translate3d(0,' + (-off).toFixed(1) + 'px,0)';
    });
  }
  var queued = false;
  window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; frame(); }); } }, { passive: true });
  frame();

  // ---------- magnetic buttons (mouse only) ----------
  if (finePointer && !reduce) $$('.magnetic').forEach(function (b) {
    b.addEventListener('pointermove', function (ev) {
      var r = b.getBoundingClientRect();
      b.style.transform = 'translate(' + ((ev.clientX - r.left - r.width / 2) * 0.25) + 'px,' + ((ev.clientY - r.top - r.height / 2) * 0.35) + 'px)';
    });
    b.addEventListener('pointerleave', function () { b.style.transform = ''; });
  });

  // ---------- 3D mate: load only when it is about to be seen ----------
  var mates = $$('[data-mate3d]');
  mates.forEach(function (m) {
    var hint = $('.mate3d-hint', m);
    if (hint) hint.textContent = finePointer ? hint.dataset.mouse : hint.dataset.touch;
  });
  if (mates.length && 'IntersectionObserver' in window) {
    var started = false;
    var mo = new IntersectionObserver(function (en) {
      if (started || !en.some(function (x) { return x.isIntersecting; })) return;
      started = true; mo.disconnect();
      import(document.documentElement.dataset.assets.split('?')[0] + 'mate3d.js?' + (document.querySelector('script[src*="site.js"]').src.split('?')[1] || ''))
        .then(function (mod) { mates.forEach(function (m) { mod.start(m, { reduce: reduce, fine: finePointer }); }); })
        .catch(function () { /* the still picture stays */ });
    }, { rootMargin: '400px 0px' });
    mates.forEach(function (m) { mo.observe(m); });
  }

  // ---------- empanada folds as you scroll ----------
  $$('[data-fold]').forEach(function (fold) {
    var svg = $('svg', fold), items = $$('.fold-steps li', fold), hint = $('.fold-hint', fold);
    var glass = $('.f-glass', svg), dough = $('.f-dough', svg), fill = $('.f-filling', svg), upper = $('.f-upper', svg),
        braid = $('.f-braid', svg), steam = $('.f-steam', svg), lower = $('.f-lower', svg);
    var n = items.length;
    function mix(a, b, k) { return Math.round(a + (b - a) * k); }
    function rgb(c1, c2, k) { return 'rgb(' + mix(c1[0], c2[0], k) + ',' + mix(c1[1], c2[1], k) + ',' + mix(c1[2], c2[2], k) + ')'; }
    function draw(p) {
      var g = clamp(p / 0.08, 0, 1);
      glass.style.opacity = g; glass.style.transform = 'translate(268px,' + (70 + (1 - g) * 20) + 'px)';
      var d = clamp((p - 0.16) / 0.12, 0, 1);
      dough.style.opacity = d; dough.style.transform = 'scale(' + (0.6 + 0.4 * d) + ') rotate(' + ((1 - d) * -25) + 'deg)';
      var f = clamp((p - 0.36) / 0.1, 0, 1);
      fill.style.opacity = f; fill.style.transform = 'translateY(' + ((1 - f) * -30) + 'px)';
      var k = clamp((p - 0.55) / 0.14, 0, 1);                      // fold the top half over
      var s = Math.cos(k * Math.PI);                                // 1 → -1
      upper.style.transform = 'scaleY(' + s + ')';
      upper.style.filter = 'brightness(' + (s < 0 ? 0.9 : 1) + ')';
      braid.style.strokeDashoffset = 1 - clamp((p - 0.7) / 0.12, 0, 1);
      var b = clamp((p - 0.84) / 0.1, 0, 1);                       // into the oven: golden
      fold.style.setProperty('--d1', rgb([247, 231, 200], [236, 176, 98], b));
      fold.style.setProperty('--d2', rgb([235, 207, 159], [205, 128, 52], b));
      fold.style.setProperty('--d3', rgb([201, 160, 106], [150, 82, 28], b));
      steam.style.opacity = b; steam.style.transform = 'translateY(' + ((1 - b) * 10) + 'px)';
      var idx = Math.min(n - 1, Math.floor(p * n * 0.999 + (p > 0.02 ? 0 : 0)));
      items.forEach(function (li, i) { li.classList.toggle('on', i === idx); li.classList.toggle('done', i < idx); });
      if (hint) hint.style.opacity = p > 0.9 ? 0 : 1;
    }
    [glass, dough, fill, upper, steam].forEach(function (el) { el.style.transformBox = 'view-box'; });
    if (reduce) { fold.classList.add('static'); draw(1); items.forEach(function (li) { li.classList.remove('done'); li.classList.add('on'); }); return; }
    var ticking = false;
    function update() {
      ticking = false;
      var r = fold.getBoundingClientRect();
      var total = r.height - window.innerHeight * 0.85;
      draw(clamp(-r.top / total, 0, 1));
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  // ---------- prices in the visitor's currency (Hebrew pages: shekels) ----------
  var FX = null;
  try { FX = JSON.parse(document.documentElement.dataset.fx || 'null'); } catch (e) {}
  var fxRate = FX ? FX.fallback : 0;
  var DOLLARS = /(\$\s?(\d[\d,]*)|(\d[\d,]*)\s?(?:\$|דולר))/g;
  function addShekels(root) {
    if (!FX || !root) return;
    var walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
    while ((n = walk.nextNode())) {
      var p = n.parentNode;
      if (!p || p.closest('script,style,title,option,.fx,[data-nofx]')) continue;
      if (DOLLARS.test(n.nodeValue)) nodes.push(n);
      DOLLARS.lastIndex = 0;
    }
    nodes.forEach(function (node) {
      var frag = document.createDocumentFragment(), text = node.nodeValue, last = 0, m;
      DOLLARS.lastIndex = 0;
      while ((m = DOLLARS.exec(text))) {
        var usd = parseInt((m[2] || m[3]).replace(/,/g, ''), 10);
        frag.appendChild(document.createTextNode(text.slice(last, m.index + m[0].length)));
        var span = document.createElement('span');
        span.className = 'fx'; span.dataset.usd = usd;
        span.textContent = ' ' + FX.fmt.replace('{n}', Math.round(usd * fxRate).toLocaleString(FX.locale || 'he-IL'));
        frag.appendChild(span);
        last = m.index + m[0].length;
      }
      frag.appendChild(document.createTextNode(text.slice(last)));
      node.parentNode.replaceChild(frag, node);
    });
  }
  function refreshShekels() {
    $$('.fx').forEach(function (s) { s.textContent = ' ' + FX.fmt.replace('{n}', Math.round(s.dataset.usd * fxRate).toLocaleString(FX.locale || 'he-IL')); });
  }
  if (FX) {
    addShekels(document.body);
    var cacheKey = 'felix-fx-' + FX.to, cached = null;
    try { cached = JSON.parse(localStorage.getItem(cacheKey) || 'null'); } catch (e) {}
    if (cached && Date.now() - cached.t < 6 * 3600 * 1000) { fxRate = cached.r; refreshShekels(); }
    else fetch('https://api.frankfurter.dev/v1/latest?base=USD&symbols=' + FX.to)
      .then(function (r) { return r.json(); })
      .then(function (j) { return j.rates[FX.to]; })
      .catch(function () { return fetch('https://open.er-api.com/v6/latest/USD').then(function (r) { return r.json(); }).then(function (j) { return j.rates[FX.to]; }); })
      .then(function (rate) {
        if (!rate) return;
        fxRate = rate; refreshShekels();
        try { localStorage.setItem(cacheKey, JSON.stringify({ r: rate, t: Date.now() })); } catch (e) {}
      }).catch(function () { /* keep the fallback rate */ });
  }

  // ---------- Felix Concierge: 3D ring of services ----------
  (function () {
    var stage = $('[data-ring]');
    if (!stage) return;
    var ring = $('.ring', stage), cards = $$('.ring-card', stage), n = cards.length, step = 360 / n;
    var angle = 0, base = reduce ? 0 : (rtl ? -0.14 : 0.14), vel = base, drag = false, lastX = 0, moved = 0;
    var tilt = -10, tiltTarget = -10, visible = true, R = 0;
    function radius() { var w = stage.clientWidth, cw = Math.round(clamp(w * 0.27, 96, 168)); stage.style.setProperty('--cw', cw + 'px'); R = Math.round(cw * 1.52); }
    radius(); window.addEventListener('resize', radius);
    function render() {
      ring.style.transform = 'translateZ(' + (-R) + 'px) rotateX(' + tilt.toFixed(2) + 'deg) rotateY(' + angle.toFixed(2) + 'deg)';
      for (var i = 0; i < n; i++) {
        var a = (i * step + angle) * Math.PI / 180, facing = Math.cos(a);
        var c = cards[i];
        c.style.transform = 'rotateY(' + (i * step) + 'deg) translateZ(' + R + 'px)';
        c.style.opacity = (0.18 + 0.82 * clamp((facing + 0.35) / 1.35, 0, 1)).toFixed(3);
        c.classList.toggle('front', facing > 0.94);
      }
    }
    function frame() {
      if (visible) {
        if (!drag) { vel += (base - vel) * 0.03; angle += vel; }
        tilt += (tiltTarget - tilt) * 0.06;
        render();
      }
      requestAnimationFrame(frame);
    }
    render();
    if (reduce) return;
    stage.addEventListener('pointerdown', function (ev) { drag = true; moved = 0; lastX = ev.clientX; stage.setPointerCapture(ev.pointerId); stage.classList.add('dragging'); });
    stage.addEventListener('pointermove', function (ev) {
      var r = stage.getBoundingClientRect();
      tiltTarget = -10 + ((ev.clientY - r.top) / r.height - 0.5) * 14;
      if (!drag) return;
      var dx = ev.clientX - lastX; lastX = ev.clientX; moved += Math.abs(dx);
      vel = dx * 0.35; angle += vel;
    });
    function end() { if (!drag) return; drag = false; stage.classList.remove('dragging'); }
    stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
    stage.addEventListener('pointerleave', function () { tiltTarget = -10; });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(stage);
    requestAnimationFrame(frame);
  })();

  // light that follows the mouse over each service card
  if (finePointer) $$('.svc').forEach(function (el) {
    el.addEventListener('pointermove', function (ev) {
      var r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (ev.clientX - r.left) + 'px'); el.style.setProperty('--my', (ev.clientY - r.top) + 'px');
    });
  });

  // ---------- Felix Concierge: request form ----------
  (function () {
    var cf = $('#concierge-form');
    if (!cf) return;
    var CT = JSON.parse($('#concierge-text').textContent);
    var cst = $('#concierge-status'), cok = $('#concierge-success'), cbtn = $('button[type=submit]', cf);
    function pick(key) {
      var box = $('input[data-key="' + key + '"]', cf);
      if (box) { box.checked = true; box.closest('.svc-check').classList.add('pulse'); setTimeout(function () { box.closest('.svc-check').classList.remove('pulse'); }, 900); }
    }
    $$('[data-service]').forEach(function (a) { a.addEventListener('click', function () { pick(a.dataset.service); }); });
    var qs = new URLSearchParams(location.search).get('service'); if (qs) pick(qs);
    function bad(el, isBad) { el.closest('.field').classList.toggle('invalid', isBad); return isBad; }
    cf.addEventListener('submit', function (ev) {
      ev.preventDefault();
      cst.classList.remove('show');
      var first = null, det = $('#c-details', cf), nm = $('#c-name', cf), em = $('#c-email', cf), ph = $('#c-phone', cf);
      if (bad(det, det.value.trim().length < 5)) first = first || det;
      if (bad(nm, !nm.value.trim())) first = first || nm;
      var noContact = !em.value.trim() && !ph.value.trim();
      $('#c-contact-err').style.display = noContact ? 'block' : '';
      if (noContact) first = first || em;
      if (first) { first.focus(); return; }
      cbtn.disabled = true; var label = cbtn.textContent; cbtn.textContent = CT.sending;
      var data = new URLSearchParams(new FormData(cf));
      var send = window.FELIX_PREVIEW
        ? new Promise(function (r) { setTimeout(function () { r({ ok: true }); }, 700); })
        : fetch(cf.getAttribute('action') || '/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data.toString() });
      send.then(function (res) {
        if (!res.ok) throw new Error(res.status);
        $('[data-ok]', cok).textContent = CT.ok_text.replace('{name}', nm.value.trim().split(' ')[0]);
        cf.style.display = 'none'; cok.classList.add('show');
        cok.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      }).catch(function () {
        cst.textContent = CT.err_send; cst.classList.add('show');
      }).then(function () { cbtn.disabled = false; cbtn.textContent = label; });
    });
  })();

  // ---------- review form ----------
  (function () {
    var rf = $('#review-form');
    if (!rf) return;
    var RT = JSON.parse($('#review-text').textContent);
    var rst = $('#review-status'), rok = $('#review-success'), rbtn = $('button[type=submit]', rf);
    function bad(el, isBad) { var f = el.closest('.field'); f.classList.toggle('invalid', isBad); return isBad; }
    rf.addEventListener('submit', function (ev) {
      ev.preventDefault();
      rst.classList.remove('show');
      var first = null;
      if (bad($('.stars', rf), !$('[name=rating]:checked', rf))) first = first || $('#star5', rf);
      var txt = $('#review-text-in', rf), nm = $('#r-name', rf);
      if (bad(txt, txt.value.trim().length < 10)) first = first || txt;
      if (bad(nm, !nm.value.trim())) first = first || nm;
      if (first) { first.focus(); return; }
      rbtn.disabled = true; var label = rbtn.textContent; rbtn.textContent = RT.sending;
      if (!$('[name=may_publish]', rf).checked) rf.appendChild(Object.assign(document.createElement('input'), { type: 'hidden', name: 'may_publish', value: 'no' }));
      var data = new URLSearchParams(new FormData(rf));
      var send = window.FELIX_PREVIEW
        ? new Promise(function (r) { setTimeout(function () { r({ ok: true }); }, 700); })
        : fetch(rf.getAttribute('action') || '/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data.toString() });
      send.then(function (res) {
        if (!res.ok) throw new Error(res.status);
        $('[data-ok]', rok).textContent = RT.ok_text.replace('{name}', nm.value.trim().split(' ')[0]);
        rf.style.display = 'none'; rok.classList.add('show');
        rok.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      }).catch(function () {
        rst.textContent = RT.err_send; rst.classList.add('show');
      }).then(function () { rbtn.disabled = false; rbtn.textContent = label; });
    });
  })();

  // ---------- booking form ----------
  var form = $('#booking-form');
  if (!form) return;
  var T = JSON.parse($('#form-text').textContent);
  var WHATSAPP = form.dataset.whatsapp;
  var guests = $('#guests', form), hint = $('#guests-hint', form), est = $('#estimate', form), dateIn = $('#date', form);
  var status = $('#form-status'), ok = $('#form-success'), btn = $('button[type=submit]', form);
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); };

  function baToday() {
    try { return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Argentina/Buenos_Aires' }).format(new Date()); }
    catch (e) { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  }
  dateIn.min = baToday();
  var q = new URLSearchParams(location.search);
  if (q.get('experience') === 'mate') $('#exp-mate', form).checked = true;
  if (q.get('experience') === 'night') $('#exp-night', form).checked = true;
  if (q.get('format') === 'private') $('#fmt-private', form).checked = true;

  function checked(name) { return $('[name="' + name + '"]:checked', form); }
  function isPrivate() { return checked('format').value === 'private'; }
  function anyDay() { return !!checked('experience').dataset.anyday; }
  function guestWord(n) {
    n = parseInt(n, 10);
    if (T.guest_forms && window.Intl && Intl.PluralRules) {
      var form = new Intl.PluralRules(T.lang).select(n);
      return n + ' ' + (T.guest_forms[form] || T.guest_forms.other);
    }
    return n == 1 ? (T.guest_one || '1 ' + T.guest) : n + ' ' + T.guests_word;
  }

  function fillGuests() {
    var min = isPrivate() ? 2 : 1, max = isPrivate() ? 20 : 12;
    var cur = parseInt(guests.value, 10) || 2;
    guests.innerHTML = '';
    for (var i = min; i <= max; i++) { var o = document.createElement('option'); o.value = i; o.textContent = guestWord(i); guests.appendChild(o); }
    guests.value = clamp(cur, min, max);
    hint.textContent = isPrivate() ? T.guests_hint_private : T.guests_hint_shared;
    var dh = $('#date-hint', form); if (dh) dh.textContent = anyDay() ? (T.date_hint_night || T.date_hint) : T.date_hint;
    estimate();
  }
  function estimate() {
    var strong, note;
    if (isPrivate()) { strong = T.estimate_private; note = T.estimate_private_note; }
    else { strong = (T.estimate_fmt || '${n} USD').replace('{n}', parseInt(checked('experience').dataset.price, 10) * parseInt(guests.value, 10)); note = T.estimate_note; }
    est.innerHTML = '<span class="label">' + esc(T.estimate_label) + '</span><strong>' + esc(strong) + '</strong><p>' + esc(note) + '</p>';
    addShekels(est);
    var s = $('strong', est); s.classList.add('bump'); setTimeout(function () { s.classList.remove('bump'); }, 250);
  }
  $$('[name=experience],[name=format]', form).forEach(function (r) { r.addEventListener('change', fillGuests); });
  guests.addEventListener('change', estimate);
  fillGuests();

  function flag(id, bad, msg) {
    var f = $('#' + id, form).closest('.field');
    f.classList.toggle('invalid', bad);
    if (msg) $('.err', f).textContent = msg;
    return bad;
  }
  function validate() {
    var first = null, d = dateIn.value, msg = T.err_date, bad = !d;
    if (d) {
      if (d < dateIn.min) { bad = true; msg = T.err_date_past; }
    }
    if (flag('date', bad, msg)) first = dateIn;
    var name = $('#name', form), email = $('#email', form);
    if (flag('name', !name.value.trim())) first = first || name;
    if (flag('email', !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim()))) first = first || email;
    if (first) first.focus();
    return !first;
  }
  function pretty(d) {
    try { return new Date(d + 'T12:00:00').toLocaleDateString(T.lang, { weekday: 'long', day: 'numeric', month: 'long' }); } catch (e) { return d; }
  }
  function waLink() {
    var diet = $$('.checks input:checked', form).map(function (c) { return c.value; });
    var lines = [T.wa_intro, '• ' + checked('experience').value + ' (' + $('span', checked('format').parentNode).firstChild.textContent.trim() + ')',
      '• ' + T.wa_date + ': ' + (dateIn.value ? pretty(dateIn.value) : '-'), '• ' + T.wa_guests + ': ' + guests.value,
      '• ' + T.wa_name + ': ' + $('#name', form).value.trim()];
    if (diet.length) lines.push('• ' + T.wa_prepare + ': ' + diet.join(', '));
    var m = $('#message', form).value.trim(); if (m) lines.push('• ' + m);
    return 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(lines.join('\n'));
  }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    status.classList.remove('show');
    if (!validate()) return;
    btn.disabled = true; var label = btn.textContent; btn.textContent = T.sending;
    var data = new URLSearchParams(new FormData(form));
    data.set('date_readable', pretty(dateIn.value));
    var send = window.FELIX_PREVIEW
      ? new Promise(function (r) { setTimeout(function () { r({ ok: true }); }, 700); })
      : fetch(form.getAttribute('action') || '/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data.toString() });
    send.then(function (res) {
      if (!res.ok) throw new Error(res.status);
      var first = $('#name', form).value.trim().split(' ')[0];
      $('[data-ok]', ok).textContent = T.ok_text.replace('{name}', first);
      $('[data-summary]', ok).textContent = checked('experience').value + ' · ' + pretty(dateIn.value) + ' · ' + guestWord(guests.value);
      $('[data-wa]', ok).href = waLink();
      form.style.display = 'none'; ok.classList.add('show');
      ok.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    }).catch(function () {
      status.innerHTML = esc(T.err_send) + ' <a class="text-link" target="_blank" rel="noopener" href="' + waLink() + '">' + esc(T.err_send_link) + '</a>';
      status.classList.add('show');
    }).then(function () { btn.disabled = false; btn.textContent = label; });
  });
})();
