/* CTA click tracking for v3 landings: <a data-cta="hero|example|pricing|final">.
   Pushes cta_click to the dataLayer (GTM sends it on). Never blocks navigation. */
(function () {
  try {
    document.addEventListener('click', function (ev) {
      var a = ev.target && ev.target.closest ? ev.target.closest('a[data-cta]') : null;
      if (!a) return;
      try {
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({
          event: 'cta_click',
          page: location.pathname,
          cta_position: a.getAttribute('data-cta'),
          cta_text: (a.textContent || '').trim().slice(0, 60),
          cta_href: a.getAttribute('href')
        });
      } catch (e) { /* ignore */ }
    }, true);
  } catch (e) { /* never block the page */ }
})();
