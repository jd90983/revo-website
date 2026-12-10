/* v3 pages: mobile menu and the pricing "See all features" toggle (mobile only). */
(function () {
  var btn = document.querySelector('.v3-menu-btn'), menu = document.getElementById('v3-menu');
  if (btn && menu) {
    var set = function (open) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      menu.hidden = !open;
    };
    btn.addEventListener('click', function () { set(menu.hidden); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
  }
  document.querySelectorAll('.v3-feats-toggle').forEach(function (t) {
    t.addEventListener('click', function () {
      var plan = t.closest('.v3-plan'), open = !plan.classList.contains('is-open');
      plan.classList.toggle('is-open', open);
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
      t.textContent = open ? 'Hide features' : 'See all features';
    });
  });
})();
