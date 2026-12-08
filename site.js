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
  if (menuBtn && mnav) menuBtn.addEventListener('click', function () {
    var open = mnav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open);
    $('.sr', menuBtn).textContent = open ? menuBtn.dataset.close : menuBtn.dataset.open;
  });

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

  // ---------- paint the mate ----------
  $$('.mate-toy').forEach(function (toy) {
    var uid = toy.dataset.uid, svg = $('svg', toy), turn = $('.mate-turn', toy);
    var bands = $$('.band', svg), patRect = $('.band-pat', svg), shade = $('#sh' + uid, svg);
    var defaults = bands.map(function (b) { return b.getAttribute('fill'); });
    var colour = $('.sw.on', toy).dataset.colour;
    var NS = 'http://www.w3.org/2000/svg';

    $$('.sw', toy).forEach(function (sw) {
      sw.addEventListener('click', function () {
        $$('.sw', toy).forEach(function (s) { s.classList.remove('on'); s.setAttribute('aria-pressed', 'false'); });
        sw.classList.add('on'); sw.setAttribute('aria-pressed', 'true'); colour = sw.dataset.colour;
      });
    });
    function paint(band, x, y) {
      band.setAttribute('fill', colour);
      if (reduce) return;
      var c = document.createElementNS(NS, 'circle');
      c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 14);
      c.setAttribute('fill', colour); c.setAttribute('class', 'splash'); c.setAttribute('pointer-events', 'none');
      band.parentNode.insertBefore(c, patRect.nextSibling);
      setTimeout(function () { c.remove(); }, 650);
    }
    svg.addEventListener('click', function (ev) {
      var pt = svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY;
      var p = pt.matrixTransform(svg.getScreenCTM().inverse());
      var band = ev.target.classList && ev.target.classList.contains('band') ? ev.target
        : bands[p.y < 98 ? 0 : p.y < 190 ? 1 : 2];
      paint(band, p.x, p.y);
    });
    // keyboard: Enter/Space paints the middle band
    svg.setAttribute('tabindex', '0');
    svg.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); paint(bands[1], 100, 140); }
    });
    $$('.chip[data-pattern]', toy).forEach(function (chip) {
      chip.addEventListener('click', function () {
        $$('.chip[data-pattern]', toy).forEach(function (c) { c.classList.remove('on'); c.setAttribute('aria-pressed', 'false'); });
        chip.classList.add('on'); chip.setAttribute('aria-pressed', 'true');
        var k = chip.dataset.pattern;
        patRect.setAttribute('fill', k === 'none' ? 'none' : 'url(#' + k + uid + ')');
      });
    });
    $('.reset', toy).addEventListener('click', function () {
      bands.forEach(function (b, i) { b.setAttribute('fill', defaults[i]); });
      patRect.setAttribute('fill', 'none');
      $('.chip[data-pattern="none"]', toy).click();
    });

    // the cup turns: sway + the pattern and the light slide, so it looks round
    if (reduce) return;
    turn.style.animation = 'none';
    var visible = false;
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) requestAnimationFrame(loop); }).observe(toy);
    var pats = $$('pattern.pat', svg);
    function loop(t) {
      if (!visible) return;
      var a = Math.sin(t / 1100) * 16;
      turn.style.transform = 'rotateY(' + a + 'deg) rotateZ(' + (a / 10) + 'deg)';
      pats.forEach(function (p) {
        var base = p.id.indexOf('stripes') === 0 ? ' rotate(-20)' : '';
        p.setAttribute('patternTransform', 'translate(' + (-a * 1.6) + ' 0)' + base);
      });
      if (shade) shade.setAttribute('cx', (38 - a * 0.9) + '%');
      requestAnimationFrame(loop);
    }
  });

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
  if (q.get('format') === 'private') $('#fmt-private', form).checked = true;

  function checked(name) { return $('[name="' + name + '"]:checked', form); }
  function isPrivate() { return checked('format').value === 'private'; }
  function guestWord(n) { return n + ' ' + (n == 1 ? T.guest : T.guests_word); }

  function fillGuests() {
    var min = isPrivate() ? 2 : 1, max = isPrivate() ? 20 : 12;
    var cur = parseInt(guests.value, 10) || 2;
    guests.innerHTML = '';
    for (var i = min; i <= max; i++) { var o = document.createElement('option'); o.value = i; o.textContent = guestWord(i); guests.appendChild(o); }
    guests.value = clamp(cur, min, max);
    hint.textContent = isPrivate() ? T.guests_hint_private : T.guests_hint_shared;
    estimate();
  }
  function estimate() {
    var strong, note;
    if (isPrivate()) { strong = T.estimate_private; note = T.estimate_private_note; }
    else { strong = '$' + (parseInt(checked('experience').dataset.price, 10) * parseInt(guests.value, 10)) + ' USD'; note = T.estimate_note; }
    est.innerHTML = '<span class="label">' + esc(T.estimate_label) + '</span><strong>' + esc(strong) + '</strong><p>' + esc(note) + '</p>';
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
      else if (new Date(d + 'T12:00:00').getDay() === 1) { bad = true; msg = T.err_monday; }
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
      : fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data.toString() });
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
