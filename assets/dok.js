/* AlleKlussers: the two round buttons (call, WhatsApp) on every page, class .hulp.
   Laptop and larger: always there, in the free margin beside the page.
   Phone and small tablet: only when nothing else on screen already offers the same,
   so they never cover a form field, a menu or the call buttons of the page itself.
   Classes on <html>: balk-aan (show), typt (typing in a form), heeft-consent (cookie message open). */
(function () {
  'use strict';
  var root = document.documentElement;
  var dok = document.querySelector('.hulp');
  if (!dok) return;
  var bezig = false;

  function inBeeld(el) {
    if (!el) return false;
    var r = el.getBoundingClientRect();
    return r.height > 0 && r.top < window.innerHeight - 60 && r.bottom > 80;
  }
  function belKnopInBeeld() {
    var links = document.querySelectorAll('main a[href^="tel:"]');
    for (var i = 0; i < links.length; i++) {
      var r = links[i].getBoundingClientRect();
      // the first one counts as visible until it has been scrolled past: no buttons popping up on the first screen
      if (r.height > 0 && r.bottom > 80 && (r.top < window.innerHeight || (i === 0 && r.top + window.pageYOffset < 1100))) return true;
    }
    return false;
  }
  function kijk() {
    bezig = false;
    var melding = document.querySelector('.consent');
    root.classList.toggle('heeft-consent', !!melding);
    root.style.setProperty('--consent-h', melding ? Math.ceil(melding.getBoundingClientRect().height) + 'px' : '0px');
    root.classList.toggle('balk-aan', !belKnopInBeeld() && !inBeeld(document.querySelector('.qform')) && !inBeeld(document.querySelector('footer')));
  }
  function straks() { if (!bezig) { bezig = true; requestAnimationFrame(kijk); } }

  window.addEventListener('scroll', straks, { passive: true });
  window.addEventListener('resize', straks);
  window.addEventListener('load', straks);
  if (window.MutationObserver) new MutationObserver(straks).observe(document.body, { childList: true });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(straks);
  document.addEventListener('focusin', function (e) { root.classList.toggle('typt', /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)); });
  document.addEventListener('focusout', function () { root.classList.remove('typt'); });

  // Quote form sent with empty fields: site.js / qform.js show the message, here it is brought on screen.
  document.addEventListener('submit', function (e) {
    var fout = e.target.querySelector && e.target.querySelector('.qform__error.is-shown');
    if (!fout) return;
    var kop = document.querySelector('#header');
    var boven = (kop ? kop.getBoundingClientRect().bottom : 0) + 16;
    var r = fout.getBoundingClientRect();
    if (r.top < boven || r.bottom > window.innerHeight - 160) window.scrollBy({ top: r.top - boven, behavior: 'auto' });
  });
  kijk();
})();
