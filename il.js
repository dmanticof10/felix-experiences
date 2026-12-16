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
