/* v3 pages: keep campaign attribution on the way to sign-up and the app stores.
   - Links to /start carry the visitor's incoming utm_* / gclid / fbclid parameters.
   - Google Play links get an install referrer (utm_source=revoapp_web, utm_medium=website,
     utm_campaign = incoming campaign or the page path), which Play Console reports per install.
   Nothing is sent anywhere; only link URLs change. */
(function () {
  try {
    var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'];
    var q = new URLSearchParams(location.search), keep = [];
    KEYS.forEach(function (k) { var v = q.get(k); if (v) keep.push([k, v]); });
    var page = location.pathname.replace(/^\/+|\/+$/g, '').replace(/\//g, '_') || 'home';
    document.querySelectorAll('a[href]').forEach(function (a) {
      var u;
      try { u = new URL(a.getAttribute('href'), location.href); } catch (e) { return; }
      if (u.origin === location.origin && u.pathname === '/start' && keep.length) {
        keep.forEach(function (kv) { if (!u.searchParams.has(kv[0])) u.searchParams.set(kv[0], kv[1]); });
        a.setAttribute('href', u.pathname + u.search + u.hash);
      } else if (u.hostname === 'play.google.com' && !u.searchParams.has('referrer')) {
        var camp = q.get('utm_campaign') || page;
        u.searchParams.set('referrer', 'utm_source=revoapp_web&utm_medium=website&utm_campaign=' + camp);
        a.setAttribute('href', u.toString());
      }
    });
  } catch (e) { /* never block the page */ }
})();
