/* AlleKlussers, on every page.
   1. The two round buttons (call, WhatsApp; class .hulp) are always visible and always in the same place: pure CSS.
      This script only tells the styles that the cookie message is open (heeft-consent, --consent-h).
   2. Quote form sent with empty fields: brings the error message on screen. */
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

  document.addEventListener('submit', function (e) {
    var fout = e.target.querySelector && e.target.querySelector('.qform__error.is-shown');
    if (!fout) return;
    var kop = document.querySelector('#header');
    var boven = (kop ? kop.getBoundingClientRect().bottom : 0) + 16;
    var r = fout.getBoundingClientRect();
    if (r.top < boven || r.bottom > window.innerHeight - 160) window.scrollBy({ top: r.top - boven, behavior: 'auto' });
  });
})();
