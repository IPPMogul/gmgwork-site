/* Consent banner + advertising tags. Nothing loads until the visitor accepts.
   Fill in the IDs below once the ad accounts exist; an empty ID is skipped. */
(function () {
  var IDS = { meta: '', linkedin: '', tiktok: '' };
  var KEY = 'gmg_consent_v1';
  var fr = (document.documentElement.lang || '').indexOf('fr') === 0;
  var T = fr ? {
    msg: "Nous aimerions utiliser les balises publicitaires de plateformes tierces (médias sociaux) pour mesurer nos publicités. Elles restent désactivées si vous refusez.",
    yes: 'Accepter', no: 'Refuser', more: 'Politique de confidentialité', url: '/fr/legal/confidentialite.html#11-témoins-cookies-et-technologies-similaires'
  } : {
    msg: 'We would like to use advertising tags from third-party platforms (social media) to measure our ads. They stay off if you refuse.',
    yes: 'Accept', no: 'Refuse', more: 'Privacy Policy', url: '/legal/privacy.html#11-cookies-and-similar-technologies'
  };
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function s(src) { var e = document.createElement('script'); e.async = true; e.src = src; document.head.appendChild(e); }

  var loaded = false;
  function load() {
    if (loaded) return; loaded = true;
    if (IDS.meta) {
      !function (f, b, e, v, n) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; }(window, document);
      s('https://connect.facebook.net/en_US/fbevents.js'); fbq('init', IDS.meta); fbq('track', 'PageView');
    }
    if (IDS.linkedin) {
      window._linkedin_partner_id = IDS.linkedin;
      window._linkedin_data_partner_ids = (window._linkedin_data_partner_ids || []).concat(IDS.linkedin);
      s('https://snap.licdn.com/li.lms-analytics/insight.min.js');
    }
    if (IDS.tiktok) {
      !function (w, t) { w.TiktokAnalyticsObject = t; var q = w[t] = w[t] || []; q.methods = ['page', 'track', 'identify', 'instances', 'debug', 'on', 'off', 'once', 'ready', 'alias', 'group', 'enableCookie', 'disableCookie'];
        q.setAndDefer = function (o, m) { o[m] = function () { o.push([m].concat([].slice.call(arguments, 0))); }; };
        for (var i = 0; i < q.methods.length; i++) q.setAndDefer(q, q.methods[i]); }(window, 'ttq');
      s('https://analytics.tiktok.com/i18n/pixel/events.js?sdkid=' + encodeURIComponent(IDS.tiktok) + '&lib=ttq'); ttq.page();
    }
  }
  function track() {
    if (!loaded) return;
    try { if (window.fbq) fbq('track', 'InitiateCheckout'); if (window.ttq) ttq.track('InitiateCheckout'); } catch (e) {}
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href*="creem.io"]'); if (a) track();
  });

  function banner() {
    var old = document.getElementById('consent'); if (old) old.remove();
    var d = document.createElement('div'); d.id = 'consent'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-live', 'polite');
    d.innerHTML = '<p>' + T.msg + ' <a href="' + T.url + '">' + T.more + '</a></p>' +
      '<p><button type="button" data-v="yes">' + T.yes + '</button> <button type="button" data-v="no">' + T.no + '</button></p>';
    d.addEventListener('click', function (e) {
      var v = e.target.getAttribute && e.target.getAttribute('data-v'); if (!v) return;
      set(v); d.remove(); if (v === 'yes') load(); else if (loaded) location.reload();
    });
    document.body.appendChild(d);
  }
  window.gmgCookieSettings = function (e) { if (e) e.preventDefault(); banner(); };

  if (!(IDS.meta || IDS.linkedin || IDS.tiktok)) return;  // no tags configured yet: no banner
  var c = get();
  if (c === 'yes') load(); else if (c !== 'no') banner();
})();
