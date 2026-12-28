// AlleKlussers — menus, gallery, quote form, language offer.
// Every language has its own pages (built by tools/build_site.py), so there is
// no language switching here. window.AK (inlined per page) holds the page's
// language, the strings the form needs and the other language versions.
(function () {
  'use strict';

  var AK = window.AK || { lang: 'nl', t: {}, alt: {} };
  var EMAIL = 'alleklussers@gmail.com';
  var root = document.documentElement;
  var lang = AK.lang;

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function t(key) { return AK.t[key] || ''; }

  /* Analytics: loaded by assets/track.js, only after cookie consent. */

  /* ---------- Old one-page links (/#about, /#contact ...) -> their own pages ---------- */
  if (AK.hash) {
    var h = location.hash.slice(1);
    if (AK.hash[h]) { location.replace(AK.hash[h]); return; }
  }

  /* ---------- Templates ---------- */
  function fill(selector, tplId, prefixAttr) {
    var tpl = document.getElementById(tplId);
    if (!tpl) return;
    $$(selector).forEach(function (host) {
      var html = tpl.innerHTML;
      if (prefixAttr) html = html.replace(/\{p\}/g, 'q-' + host.getAttribute(prefixAttr));
      host.innerHTML = html;
    });
  }
  fill('[data-contact-links]', 'tpl-contact-links');
  fill('[data-strip]', 'tpl-strip');
  fill('[data-reviews]', 'tpl-reviews');
  fill('[data-qform]', 'tpl-qform', 'data-qform');

  /* ---------- Language menu (links to the other language pages) ---------- */
  var langBox = $('[data-lang]');
  var langBtn = langBox && $('.lang__btn', langBox);
  function closeLang() {
    if (!langBox) return;
    langBox.classList.remove('is-open');
    langBtn.setAttribute('aria-expanded', 'false');
  }
  if (langBox) {
    langBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = langBox.classList.toggle('is-open');
      langBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('.lang__menu a', langBox).forEach(function (a) {
      a.addEventListener('click', function () {
        try { localStorage.setItem('ak_lang', a.getAttribute('hreflang')); } catch (e) {}
      });
    });
    document.addEventListener('click', function (e) { if (!langBox.contains(e.target)) closeLang(); });
  }

  /* ---------- Offer the visitor's own language (never redirect) ---------- */
  (function offerLanguage() {
    var want = null;
    try { want = localStorage.getItem('ak_lang'); } catch (e) {}
    var dismissed = false;
    try { dismissed = sessionStorage.getItem('ak_offer') === '1'; } catch (e) {}
    if (!want) want = (navigator.language || '').slice(0, 2).toLowerCase();
    if (dismissed || !want || want === lang || !AK.alt[want]) return;
    var o = AK.alt[want];
    var bar = document.createElement('div');
    bar.className = 'lang-offer';
    bar.setAttribute('lang', want);
    bar.setAttribute('dir', want === 'ar' ? 'rtl' : 'ltr');
    bar.innerHTML = '<p></p><a class="btn btn--amber btn--sm"></a><button type="button" class="lang-offer__x" aria-label="×">×</button>';
    $('p', bar).textContent = o.text;
    var a = $('a', bar);
    a.textContent = o.btn;
    a.href = o.url + location.hash;
    a.setAttribute('hreflang', want);
    a.addEventListener('click', function () { try { localStorage.setItem('ak_lang', want); } catch (e) {} });
    $('button', bar).addEventListener('click', function () {
      bar.remove();
      try { sessionStorage.setItem('ak_offer', '1'); localStorage.setItem('ak_lang', lang); } catch (e) {}
    });
    document.body.insertBefore(bar, document.body.firstChild);
  })();

  /* ---------- Mobile menu ---------- */
  var header = $('#header');
  var burger = $('#burger');
  var menu = $('#mobile-menu');
  function setHeaderHeight() {
    root.style.setProperty('--header-h', header.getBoundingClientRect().bottom + 'px');
  }
  function closeMenu() {
    if (!menu) return;
    menu.classList.remove('is-open');
    burger.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('no-scroll');
  }
  if (burger && menu) {
    burger.addEventListener('click', function () {
      setHeaderHeight();
      var open = menu.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('no-scroll', open);
    });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', closeMenu); });
  }
  var scrolled = false;
  window.addEventListener('scroll', function () {
    var s = window.scrollY > 8;
    if (s !== scrolled) { scrolled = s; header.classList.toggle('is-scrolled', s); }
  }, { passive: true });

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    closeLang();
    closeMenu();
    closeLightbox();
  });

  /* ---------- Reveal on scroll ---------- */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    $$('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    $$('.reveal').forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- Lightbox ---------- */
  var lb = $('#lightbox');
  var lbImg = $('#lightbox-img');
  var lbCount = $('#lightbox-count');
  var photos = [];
  var index = 0;
  var lastFocus = null;
  function showPhoto(i) {
    index = (i + photos.length) % photos.length;
    var img = photos[index];
    lbImg.src = img.getAttribute('data-full') || img.src;
    lbImg.alt = img.alt;
    lbCount.textContent = (index + 1) + ' / ' + photos.length;
  }
  function openLightbox(name, start) {
    var g = $('[data-gallery="' + name + '"]');
    if (!g) return;
    photos = $$('img', g);
    lastFocus = document.activeElement;
    showPhoto(start || 0);
    lb.hidden = false;
    lb.classList.add('is-open');
    document.body.classList.add('no-scroll');
    $('[data-lb="close"]', lb).focus();
  }
  function closeLightbox() {
    if (!lb || lb.hidden) return;
    lb.classList.remove('is-open');
    lb.hidden = true;
    document.body.classList.remove('no-scroll');
    if (lastFocus) lastFocus.focus();
  }
  $$('[data-gallery]').forEach(function (g) {
    $$('[data-index]', g).forEach(function (btn) {
      btn.addEventListener('click', function () {
        openLightbox(g.getAttribute('data-gallery'), parseInt(btn.getAttribute('data-index'), 10));
      });
    });
  });
  $$('[data-open-gallery]').forEach(function (btn) {
    btn.addEventListener('click', function () { openLightbox(btn.getAttribute('data-open-gallery'), 0); });
  });
  if (lb) {
    lb.addEventListener('click', function (e) {
      var act = e.target.closest('[data-lb]');
      if (act) {
        var a = act.getAttribute('data-lb');
        if (a === 'close') closeLightbox();
        if (a === 'prev') showPhoto(index - (root.dir === 'rtl' ? -1 : 1));
        if (a === 'next') showPhoto(index + (root.dir === 'rtl' ? -1 : 1));
      } else if (e.target === lb) {
        closeLightbox();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'ArrowLeft') showPhoto(index - 1);
      if (e.key === 'ArrowRight') showPhoto(index + 1);
      if (e.key === 'Tab') {
        var f = $$('button', lb);
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------- Quote request via WhatsApp: the chosen subject is put in the message ---------- */
  var SERVICES = ['svc.1', 'svc.2', 'svc.3', 'svc.4', 'svc.5', 'svc.6', 'svc.7', 'other'];
  var forms = $$('.qform');
  // No service is preselected unless a card, a button (data-service) or the
  // link (?dienst=svc.3) says so.
  var preset = (location.search.match(/[?&]dienst=([a-z0-9.]+)/) || [])[1];
  forms.forEach(function (f) { f._service = SERVICES.indexOf(preset) > -1 ? preset : null; });

  function chipLabel(key) {
    return key === 'other' ? t('form.other') : t(key);
  }

  // Each WhatsApp button keeps its own message; the subject comes behind it.
  forms.forEach(function (f) {
    f._wa = $('.js-wa-offerte', f);
    if (f._wa) f._basis = f._wa.getAttribute('href');
  });
  function setMessage(form) {
    if (form._wa) form._wa.href = form._basis + (form._service ? encodeURIComponent(chipLabel(form._service) + '. ') : '');
  }

  function renderChips() {
    forms.forEach(function (form) {
      var box = $('[data-chips]', form);
      box.innerHTML = '';
      SERVICES.forEach(function (key) {
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'chip';
        b.textContent = chipLabel(key);
        b.setAttribute('aria-pressed', form._service === key ? 'true' : 'false');
        b.addEventListener('click', function () {
          form._service = key;
          $$('.chip', box).forEach(function (c) { c.setAttribute('aria-pressed', c === b ? 'true' : 'false'); });
          setMessage(form);
        });
        box.appendChild(b);
        box.appendChild(document.createTextNode(' '));
      });
      setMessage(form);
    });
  }
  function preselect(key) {
    forms.forEach(function (f) { f._service = SERVICES.indexOf(key) > -1 ? key : 'other'; });
    renderChips();
  }
  renderChips();
  // A card or button on the same page (href="#offerte" data-service="...")
  $$('[data-service]').forEach(function (a) {
    a.addEventListener('click', function () { preselect(a.getAttribute('data-service')); });
  });

  /* ---------- Start ---------- */
  var year = $('[data-year]');
  if (year) year.textContent = new Date().getFullYear();
})();
