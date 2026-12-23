// AlleKlussers — homepage: quick picker, services list, project photos, form in
// two steps, call bar and interactive WhatsApp/Call conversation widget. Loaded
// before assets/site.js, which does the menus, language offer and sending the form.
(function () {
  'use strict';

  var root = document.documentElement;
  var rustig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function icoon(naam) {
    return '<svg class="ic" width="26" height="26" aria-hidden="true"><use href="#u-' + naam + '"/></svg>';
  }

  /* ---------- Test site: small label, and our own visits stay out of the statistics ---------- */
  if (!/(^|\.)alleklussers\.nl$/.test(location.hostname)) {
    try { localStorage.setItem('ak_internal', '1'); } catch (e) {}
    window['ga-disable-G-BS4BHXX0XL'] = true;
    var label = document.createElement('div');
    label.textContent = 'TESTVERSIE';
    label.setAttribute('style', 'position:fixed;top:0;left:50%;z-index:60;transform:translateX(-50%);padding:0 7px;border-radius:0 0 6px 6px;background:#B3261E;color:#fff;font:800 10px/14px sans-serif;pointer-events:none');
    document.body.appendChild(label);
  }

  /* ---------- Quick picker ----------
     The buttons carry data-service, so site.js also picks that kind of work in the form. */
  var keuzes = $$('.keus');
  var kiesWa = $('.kiezer .js-wa');
  keuzes.forEach(function (k) {
    k.addEventListener('click', function () {
      keuzes.forEach(function (x) { x.setAttribute('aria-pressed', x === k ? 'true' : 'false'); });
      $('.js-kop').textContent = k.getAttribute('data-kop');
      $('.js-tekst').textContent = k.getAttribute('data-tekst');
      $('.js-knop').textContent = k.getAttribute('data-knop');
      whatsapp(k);
    });
  });
  function whatsapp(k) {
    if (!kiesWa) return;
    if (!kiesWa._basis) kiesWa._basis = kiesWa.href;
    var key = k.getAttribute('data-service');
    var t = (window.AK || {}).t || {};
    var werk = key === 'other' ? t['form.other'] : t[key];
    kiesWa.href = kiesWa._basis + (werk ? encodeURIComponent(werk + '. ') : '');
  }
  if (keuzes[0]) whatsapp(keuzes[0]);

  /* ---------- Open and close lists (services and footer on the phone) ---------- */
  $$('.dienst__knop, .voet__knop').forEach(function (b) {
    b.addEventListener('click', function () {
      var open = b.closest('.dienst, nav').classList.toggle('is-open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  /* ---------- Projects ---------- */
  (function () {
    var vak = $('.projecten');
    var tabs = $('.tabs');
    if (!vak || !tabs) return;
    var projecten = $$('.project', vak);
    var teller = vak.getAttribute('data-teller');

    projecten.forEach(function (p, i) {
      var knop = document.createElement('button');
      knop.type = 'button';
      knop.className = 'knop';
      knop.textContent = p.getAttribute('data-tab');
      knop.addEventListener('click', function () { toon(i); });
      tabs.appendChild(knop);

      var groot = $('.project__foto img', p);
      var tekst = $('figcaption', p);
      var minis = $$('.project__minis button', p);
      var nu = 0;
      tekst.setAttribute('aria-live', 'polite');

      function foto(n) {
        nu = (n + minis.length) % minis.length;
        var bron = minis[nu].getAttribute('data-foto');
        var alt = $('img', minis[nu]).alt;
        groot.srcset = bron + '-800.webp 800w, ' + bron + '.webp 1400w';
        groot.src = bron + '-800.webp';
        groot.alt = alt;
        minis.forEach(function (m, j) {
          if (j === nu) m.setAttribute('aria-current', 'true'); else m.removeAttribute('aria-current');
        });
        bijschrift();
      }
      function bijschrift() {
        tekst.textContent = teller.replace('{n}', nu + 1).replace('{m}', minis.length) + ' ' + $('img', minis[nu]).alt;
      }
      bijschrift();
      minis.forEach(function (m, j) { m.addEventListener('click', function () { foto(j); }); });

      if (minis.length > 1) {
        var pijlen = document.createElement('div');
        pijlen.className = 'pijlen';
        [['vorige', 'terug', -1], ['volgende', 'pijl', 1]].forEach(function (r) {
          var b = document.createElement('button');
          b.type = 'button';
          b.setAttribute('aria-label', vak.getAttribute('data-' + r[0]));
          b.innerHTML = icoon(r[1]);
          b.addEventListener('click', function () { foto(nu + r[2]); });
          pijlen.appendChild(b);
        });
        groot.parentNode.appendChild(pijlen);

        var x0 = null, y0 = 0;
        groot.parentNode.addEventListener('touchstart', function (e) {
          x0 = e.touches.length === 1 ? e.touches[0].clientX : null;
          y0 = e.touches[0].clientY;
        }, { passive: true });
        groot.parentNode.addEventListener('touchend', function (e) {
          if (x0 === null) return;
          var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
          x0 = null;
          if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy) * 1.4) return;
          foto(nu + ((dx < 0) === (root.dir !== 'rtl') ? 1 : -1));
        }, { passive: true });
      }
    });

    function toon(i) {
      projecten.forEach(function (p, j) { p.hidden = j !== i; });
      $$('button', tabs).forEach(function (b, j) { b.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });
    }
    toon(0);
  })();

  /* ---------- Region: point at a town, see it on the map ---------- */
  (function () {
    var links = $$('#regio .plaatsen a[data-pin]'), stippen = $$('#regio .plaats[data-pin]');
    if (!links.length || !stippen.length) return;
    function wijs(pin, bron) {
      links.forEach(function (a) { a.classList.toggle('is-nu', bron ? a === bron : a.getAttribute('data-pin') === pin); });
      stippen.forEach(function (s) { s.classList.toggle('is-nu', s.getAttribute('data-pin') === pin); });
    }
    links.forEach(function (a) {
      var pin = a.getAttribute('data-pin');
      a.addEventListener('mouseenter', function () { wijs(pin, a); });
      a.addEventListener('focus', function () { wijs(pin, a); });
    });
    wijs('rotterdam', links[0]);
  })();

  /* ---------- Quote form in two steps ---------- */
  var form = $('.qform');
  if (form) {
    $$('[data-naar]', form).forEach(function (b) {
      b.addEventListener('click', function () {
        form.setAttribute('data-stap', b.getAttribute('data-naar'));
        var kop = $$('.qform__kop', form).filter(function (k) { return k.offsetParent; })[0];
        if (kop) kop.focus({ preventScroll: true });
        var y = form.getBoundingClientRect().top - 100;
        if (y < 0 || y > window.innerHeight * 0.5) window.scrollBy({ top: y, behavior: rustig ? 'auto' : 'smooth' });
      });
    });
    form.addEventListener('focusin', function (e) { root.classList.toggle('typt', /^(INPUT|TEXTAREA)$/.test(e.target.tagName)); });
    form.addEventListener('focusout', function () { root.classList.remove('typt'); });
  }

  /* ---------- Separate Call + WhatsApp dock & interactive composer (#hulp) ---------- */
  (function () {
    var hulp = $('#hulp');
    if (!hulp) return;
    var knop = $('.hulp__knop', hulp);
    var kaart = $('.hulp__kaart', hulp);
    var dicht = $('.hulp__dicht', hulp);
    var teaser = $('.hulp__teaser', hulp);
    var teaserX = $('.hulp__teaser-x', hulp);
    var chips = $$('.hulp__chip', hulp);
    var veld = $('.hulp__veld', hulp);
    var stuur = $('.hulp__stuur', hulp);
    var triggers = $$('[data-open-hulp]');
    var laatste = knop;

    function verbergTeaser(onthoud) {
      hulp.classList.add('heeft-gezien');
      root.classList.add('heeft-gezien');
      if (teaser) teaser.classList.remove('is-show');
      if (onthoud) { try { sessionStorage.setItem('ak_teaser', '0'); } catch (e) {} }
    }
    function zet(open) {
      kaart.hidden = !open;
      hulp.classList.toggle('is-open', open);
      knop.setAttribute('aria-expanded', open ? 'true' : 'false');
      triggers.forEach(function (t) { t.setAttribute('aria-expanded', open ? 'true' : 'false'); });
      if (open) verbergTeaser(true);
    }
    function syncWa() {
      if (!stuur || !veld) return;
      var tekst = veld.value.trim() || stuur.getAttribute('data-default') || '';
      stuur.href = 'https://wa.me/31685484000?text=' + encodeURIComponent(tekst);
    }

    // Gently surface the closed-state WhatsApp preview bubble unless already dismissed this session
    if (teaser) {
      var gedempt = false;
      try { gedempt = sessionStorage.getItem('ak_teaser') === '0'; } catch (e) {}
      if (gedempt) {
        hulp.classList.add('heeft-gezien');
        root.classList.add('heeft-gezien');
      } else {
        setTimeout(function () {
          if (kaart.hidden && !hulp.classList.contains('heeft-gezien')) teaser.classList.add('is-show');
        }, rustig ? 0 : 600);
      }
    }
    if (teaserX) {
      teaserX.addEventListener('click', function (e) {
        e.stopPropagation();
        verbergTeaser(true);
      });
    }
    // Keep teaser out of the way when the visitor reaches the quote form or footer
    var stil = [$('#offerte'), $('footer.voet')].filter(Boolean);
    if (stil.length && 'IntersectionObserver' in window) {
      var zicht = new WeakMap();
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { zicht.set(e.target, e.isIntersecting); });
        root.classList.toggle('bij-offerte', stil.some(function (el) { return !!zicht.get(el); }));
      }, { threshold: 0.12 });
      stil.forEach(function (el) { io.observe(el); });
    }

    knop.addEventListener('click', function (e) {
      e.stopPropagation();
      laatste = knop;
      var open = kaart.hidden;
      zet(open);
      if (open && dicht) dicht.focus();
    });
    triggers.forEach(function (t) {
      t.addEventListener('click', function (e) {
        e.preventDefault();
        e.stopPropagation();
        laatste = t.closest('.hulp__teaser') ? knop : t;
        var open = kaart.hidden;
        zet(open);
        if (open && dicht) dicht.focus();
      });
    });
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
        if (veld) {
          veld.value = c.getAttribute('data-msg') || '';
          syncWa();
          veld.focus();
          try { veld.setSelectionRange(veld.value.length, veld.value.length); } catch (e) {}
        }
      });
    });
    if (veld) {
      veld.addEventListener('input', syncWa);
      syncWa();
    }
    if (dicht) dicht.addEventListener('click', function () { zet(false); if (laatste) laatste.focus(); });
    $$('a[href^="#"]', kaart).forEach(function (a) { a.addEventListener('click', function () { zet(false); }); });
    document.addEventListener('click', function (e) {
      if (kaart.hidden) return;
      if (hulp.contains(e.target)) return;
      if (e.target.closest && e.target.closest('[data-open-hulp]')) return;
      zet(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !kaart.hidden) { zet(false); if (laatste) laatste.focus(); }
    });
  })();

  /* ---------- Language bar of site.js closed: give its room back ---------- */
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang-offer__x')) root.classList.remove('heeft-taalbalk');
  });

  /* ---------- Call bar (phone), phone number in header & consent spacing ---------- */
  (function () {
    var bel = $('.held__knoppen a');
    var kop = $('#header');
    if (!bel || !kop) return;
    var bezig = false;
    function kijk() {
      bezig = false;
      var r = bel.getBoundingClientRect();
      var melding = $('.consent');
      root.classList.toggle('heeft-consent', !!melding);
      root.classList.toggle('is-gescrold', window.scrollY > 100);
      root.style.setProperty('--consent-h', melding ? Math.ceil(melding.getBoundingClientRect().height) + 'px' : '0px');
      var onder = melding ? melding.getBoundingClientRect().top : window.innerHeight;
      root.classList.toggle('balk-aan', r.top < kop.getBoundingClientRect().bottom || r.bottom > onder);
    }
    function straks() { if (!bezig) { bezig = true; requestAnimationFrame(kijk); } }
    window.addEventListener('scroll', straks, { passive: true });
    window.addEventListener('resize', straks);
    if (window.MutationObserver) new MutationObserver(straks).observe(document.body, { childList: true });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(straks);
    kijk();
  })();
})();
