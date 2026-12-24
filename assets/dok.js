/* AlleKlussers, on every page.
   1. The two round buttons (call, WhatsApp; class .hulp) are always visible and always in the same place: pure CSS.
      This script only tells the styles that the cookie message is open (heeft-consent, --consent-h).
   2. Quote form: the error, the thank-you and the "not sent" message always end up on screen, below the header.
   3. Language bar of site.js closed: gives its room back (heeft-taalbalk, set in the head). */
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

  function inBeeld(el) {
    plaats(el);
    // focus() scrolls smoothly by itself: check once more when that is done
    setTimeout(function () { plaats(el); }, 450);
  }
  function plaats(el) {
    var kop = document.querySelector('#header') || document.querySelector('header');
    var boven = (kop ? Math.max(0, kop.getBoundingClientRect().bottom) : 0) + 16;
    var r = el.getBoundingClientRect();
    if (r.height && (r.top < boven - 1 || r.bottom > window.innerHeight - 24)) window.scrollBy({ top: r.top - boven, behavior: 'instant' });
  }
  document.addEventListener('submit', function (e) {
    var fout = e.target.querySelector && e.target.querySelector('.qform__error.is-shown');
    if (fout) inBeeld(fout);
  });
  if (window.MutationObserver) {
    var kijk = new MutationObserver(function (l) {
      l.forEach(function (x) { if (!x.target.hidden) inBeeld(x.target); });
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-done],[data-fail]'), function (el) {
      kijk.observe(el, { attributes: true, attributeFilter: ['hidden'] });
    });
  }

  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang-offer__x')) root.classList.remove('heeft-taalbalk');
  });
})();
