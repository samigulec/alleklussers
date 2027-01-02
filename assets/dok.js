/* AlleKlussers, on every page. Loaded before the other scripts.
   0. On the test site: a small label, and our own visits stay out of the statistics (read by track.js).
   1. The two round buttons (call, WhatsApp; class .hulp) are always visible and always in the same place: pure CSS.
      This script only tells the styles that the cookie message is open (heeft-consent, --consent-h).
   2. Language bar of site.js closed: gives its room back (heeft-taalbalk, set in the head).
   3. Menu and language list of the service, town and info pages (<details>): close after a tap on a link in them,
      on a tap beside them and on Escape, so the page can always scroll and only one of the two is open.
   4. Footer on the phone: open and close the lists of services and towns.
   5. Soft shadow under the header as soon as the page is scrolled. */
(function () {
  'use strict';
  var root = document.documentElement;

  if (!/(^|\.)alleklussers\.nl$/.test(location.hostname)) {
    try { localStorage.setItem('ak_internal', '1'); } catch (e) {}
    window['ga-disable-G-BS4BHXX0XL'] = true;
    var label = document.createElement('div');
    label.textContent = 'TESTVERSIE';
    label.setAttribute('style', 'position:fixed;top:0;left:50%;z-index:60;transform:translateX(-50%);padding:0 7px;border-radius:0 0 6px 6px;background:#B3261E;color:#fff;font:800 10px/14px sans-serif;pointer-events:none');
    document.body.appendChild(label);
  }

  function melding() {
    var m = document.querySelector('.consent');
    root.classList.toggle('heeft-consent', !!m);
    root.style.setProperty('--consent-h', m ? Math.ceil(m.getBoundingClientRect().height) + 'px' : '0px');
  }
  melding();
  window.addEventListener('resize', melding);
  if (window.MutationObserver) new MutationObserver(melding).observe(document.body, { childList: true });

  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang-offer__x')) root.classList.remove('heeft-taalbalk');
  });

  var lijsten = document.querySelectorAll('details.seo-nav, details.lang--details');
  function sluit(d) {
    if (!d.open) return false;
    d.open = false;
    if (d.classList.contains('seo-nav')) document.body.classList.remove('no-scroll');
    return true;
  }
  if (lijsten.length) {
    document.addEventListener('click', function (e) {
      var link = e.target.closest && e.target.closest('a');
      for (var i = 0; i < lijsten.length; i++) if (link || !lijsten[i].contains(e.target)) sluit(lijsten[i]);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      for (var i = 0; i < lijsten.length; i++) if (sluit(lijsten[i])) lijsten[i].querySelector('summary').focus();
    });
  }

  var kop = document.getElementById('header'), gescrold = false;
  if (kop) window.addEventListener('scroll', function () {
    var s = window.scrollY > 8;
    if (s !== gescrold) { gescrold = s; kop.classList.toggle('is-scrolled', s); }
  }, { passive: true });

  Array.prototype.forEach.call(document.querySelectorAll('.voet__knop'), function (b) {
    b.addEventListener('click', function () {
      var open = b.closest('nav').classList.toggle('is-open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
})();
