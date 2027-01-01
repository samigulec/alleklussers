/* AlleKlussers, on every page.
   1. The two round buttons (call, WhatsApp; class .hulp) are always visible and always in the same place: pure CSS.
      This script only tells the styles that the cookie message is open (heeft-consent, --consent-h).
   2. Language bar of site.js closed: gives its room back (heeft-taalbalk, set in the head).
   3. Menu and language list of the service, town and info pages (<details>): close after a tap on a link in them,
      on a tap beside them and on Escape, so the page can always scroll and only one of the two is open. */
(function () {
  'use strict';
  var root = document.documentElement;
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
})();
