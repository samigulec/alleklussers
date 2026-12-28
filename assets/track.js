// AlleKlussers: cookie consent, Google Analytics, Google Tag Manager and
// contact-click tracking.
// - Google Analytics (gtag.js) and the GTM container (Google Ads) are only loaded after the visitor accepts in the
//   cookie banner (AVG / Telecommunicatiewet). The choice is kept in
//   localStorage under "ak_consent" ("granted" or "denied").
// - Until then window.gtag is a stub that only queues events locally, so the
//   rest of the site can call gtag() without checking for consent.
// - Clicks on WhatsApp, phone and e-mail links send a GA4 "contact_click"
//   event with method (whatsapp/phone/email), cta (where on the page) and page.
// - Any element with [data-consent-open] reopens the banner.
// - ?internal=1 marks the browser as internal traffic (see below).
(function () {
  'use strict';
  var GOOGLE_TAG_ID = 'G-BS4BHXX0XL';
  var GTM_ID = 'GTM-PJVJTBFN';
  var ADS_ID = 'AW-18606555166'; // Google Ads (remarketing, enhanced conversions)
  var KEY = 'ak_consent';
  var loaded = false;

  // Internal traffic (owner and team): open any page once with ?internal=1 to
  // mark this browser, ?internal=0 to undo. Marked browsers send GA4 events
  // with traffic_type=internal (dropped by GA4's "Internal Traffic" data
  // filter) and do not load the Google Ads tag, so our own visits stay out
  // of remarketing lists and conversions.
  var INTERNAL_KEY = 'ak_internal';
  var internal = false;
  try {
    var m = /[?&]internal=([01])\b/.exec(location.search);
    if (m) {
      if (m[1] === '1') localStorage.setItem(INTERNAL_KEY, '1');
      else localStorage.removeItem(INTERNAL_KEY);
    }
    internal = localStorage.getItem(INTERNAL_KEY) === '1';
  } catch (e) {}

  window.dataLayer = window.dataLayer || [];
  if (!window.gtag) window.gtag = function () { window.dataLayer.push(arguments); };
  // Google Consent Mode v2: everything denied until the visitor accepts.
  // Nothing Google is loaded before that anyway; this gives Google Ads and
  // GA4 the consent signals they need in the EU.
  var CONSENT_TYPES = ['ad_storage', 'ad_user_data', 'ad_personalization', 'analytics_storage'];
  function consentState(v) {
    var o = {};
    for (var i = 0; i < CONSENT_TYPES.length; i++) o[CONSENT_TYPES[i]] = v;
    return o;
  }
  window.gtag('consent', 'default', consentState('denied'));

  function getChoice() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setChoice(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  function loadScript(src) {
    var s = document.createElement('script');
    s.async = true;
    s.src = src;
    document.head.appendChild(s);
  }

  function loadAnalytics() {
    if (loaded) return;
    loaded = true;
    window.gtag('consent', 'update', consentState('granted'));
    window.gtag('js', new Date());
    if (internal) {
      window.gtag('set', { traffic_type: 'internal' });
      window.gtag('config', GOOGLE_TAG_ID, { traffic_type: 'internal' });
    } else {
      window.gtag('config', GOOGLE_TAG_ID);
      window.gtag('config', ADS_ID);
    }
    // Lets GTM triggers skip internal visits (Data Layer Variable "internal").
    window.dataLayer.push({ internal: internal });
    loadScript('https://www.googletagmanager.com/gtag/js?id=' + GOOGLE_TAG_ID);
    // Google Tag Manager, also only after consent. Standard GTM start event so
    // the container's "All Pages" / Initialization triggers fire.
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    loadScript('https://www.googletagmanager.com/gtm.js?id=' + GTM_ID);
  }

  /* ---------- Banner ---------- */
  // Text per language of the page (<html lang>); the homepage switches language
  // with JS, so the banner follows changes of the lang attribute.
  var TEXT = {
    nl: ['Wij gebruiken cookies van Google Analytics en Google Ads om de website te verbeteren en te meten welke advertenties werken, alleen met uw toestemming.', 'Privacyverklaring', 'Weigeren', 'Accepteren'],
    en: ['We use cookies from Google Analytics and Google Ads to improve the website and to measure which ads work, only with your consent.', 'Privacy statement', 'Decline', 'Accept'],
    tr: ['Web sitesini geliştirmek ve hangi reklamların işe yaradığını ölçmek için Google Analytics ve Google Ads çerezlerini kullanıyoruz, yalnızca izninizle.', 'Gizlilik bildirimi', 'Reddet', 'Kabul et'],
    ar: ['نستخدم ملفات تعريف الارتباط من Google Analytics وGoogle Ads لتحسين الموقع وقياس الإعلانات التي تحقق نتيجة، وذلك بموافقتكم فقط.', 'بيان الخصوصية', 'رفض', 'قبول'],
    pl: ['Używamy plików cookie Google Analytics i Google Ads, aby ulepszać stronę i mierzyć, które reklamy działają, wyłącznie za Twoją zgodą.', 'Polityka prywatności', 'Odrzuć', 'Akceptuję'],
    de: ['Wir verwenden Cookies von Google Analytics und Google Ads, um die Website zu verbessern und zu messen, welche Anzeigen wirken, nur mit Ihrer Zustimmung.', 'Datenschutzerklärung', 'Ablehnen', 'Akzeptieren']
  };
  var PRIVACY = { en: '/en/privacy/', tr: '/tr/gizlilik/', ar: '/ar/privacy/', pl: '/pl/prywatnosc/', de: '/de/datenschutz/' };
  function render() {
    if (!banner) return;
    var tx = TEXT[(document.documentElement.lang || 'nl').slice(0, 2)] || TEXT.nl;
    banner.innerHTML =
      '<p>' + tx[0] + ' <a href="' + (PRIVACY[document.documentElement.lang] || '/privacy/') + '">' + tx[1] + '</a></p>' +
      '<div class="consent__btns">' +
      '<button type="button" class="btn btn--ghost btn--sm" data-consent="denied">' + tx[2] + '</button>' +
      '<button type="button" class="btn btn--amber btn--sm" data-consent="granted">' + tx[3] + '</button>' +
      '</div>';
  }
  if (window.MutationObserver) {
    new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  }
  var banner = null;
  function closeBanner() { if (banner) { banner.remove(); banner = null; } }
  function decide(v) {
    setChoice(v);
    closeBanner();
    if (v === 'granted') loadAnalytics();
    else if (loaded) location.reload(); // stop a running tag after a withdrawal
  }
  function openBanner() {
    if (banner) return;
    banner = document.createElement('div');
    banner.className = 'consent';
    banner.setAttribute('role', 'region');
    banner.setAttribute('aria-label', 'Cookies');
    render();
    banner.addEventListener('click', function (e) {
      var b = e.target.closest('[data-consent]');
      if (b) decide(b.getAttribute('data-consent'));
    });
    document.body.appendChild(banner);
  }

  document.addEventListener('click', function (e) {
    var o = e.target && e.target.closest ? e.target.closest('[data-consent-open]') : null;
    if (o) { e.preventDefault(); openBanner(); }
  });

  var choice = getChoice();
  if (choice === 'granted') loadAnalytics();
  else if (choice !== 'denied') {
    if (document.body) openBanner();
    else document.addEventListener('DOMContentLoaded', openBanner);
  }

  /* ---------- Contact clicks ---------- */
  function methodOf(href) {
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(href)) return 'whatsapp';
    if (href.indexOf('tel:') === 0) return 'phone';
    if (href.indexOf('mailto:') === 0) return 'email';
    return null;
  }

  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var method = methodOf(a.getAttribute('href') || '');
    if (!method) return;
    var cta = a.getAttribute('data-cta') || (a.closest('[data-cta]') && a.closest('[data-cta]').getAttribute('data-cta')) || 'other';
    try {
      window.gtag('event', 'contact_click', {
        method: method,
        cta: cta,
        page_path: location.pathname + location.hash,
        transport_type: 'beacon'
      });
      // Same click as a dataLayer event, so GTM triggers (e.g. an Ads
      // conversion on WhatsApp clicks) can use it.
      window.dataLayer.push({ event: 'contact_click', contact_method: method, contact_cta: cta });
    } catch (err) { /* never block the click */ }
  }, true);
})();
