/* AlleKlussers, on every page.
   1. The two round buttons (call, WhatsApp; class .hulp) are always visible and always in the same place: pure CSS.
      This script only tells the styles that the cookie message is open (heeft-consent, --consent-h).
   2. Language bar of site.js closed: gives its room back (heeft-taalbalk, set in the head). */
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
})();
