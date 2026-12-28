/* International site: dark mode switch and language menu. */
(function () {
  var root = document.documentElement, btn = document.querySelector('.xmode'), menu = document.querySelector('.xl');
  function paint() {
    var dark = root.dataset.theme === 'dark', meta = document.querySelector('[name=theme-color]');
    if (btn) btn.setAttribute('aria-checked', dark);
    if (meta) meta.content = dark ? '#1A1410' : '#FBF8F3';
  }
  if (btn) btn.addEventListener('click', function () {
    var dark = root.dataset.theme !== 'dark';
    if (dark) root.dataset.theme = 'dark'; else delete root.dataset.theme;
    try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (e) {}
    paint();
  });
  paint();
  // the same choice in every open tab, and when the browser brings a page back from its cache
  function sync() { try { if (localStorage.getItem('theme') === 'dark') root.dataset.theme = 'dark'; else delete root.dataset.theme; } catch (e) {} paint(); }
  window.addEventListener('storage', function (ev) { if (ev.key === 'theme') sync(); });
  window.addEventListener('pageshow', function (ev) { if (ev.persisted) { sync(); if (menu) menu.open = false; } });

  if (!menu) return;
  document.addEventListener('click', function (ev) { if (menu.open && !menu.contains(ev.target)) menu.open = false; });
  menu.addEventListener('focusout', function (ev) { if (ev.relatedTarget && !menu.contains(ev.relatedTarget)) menu.open = false; });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
  });
})();
