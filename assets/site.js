// AlleKlussers — language, views, menu, gallery and quote form.
(function () {
  'use strict';

  var LANGS = window.AK_LANGS || ['nl'];
  var DICT = window.AK_I18N || {};
  var RTL = ['ar'];
  var VIEWS = ['home', 'services', 'references', 'about', 'contact'];
  var WHATSAPP = '31685484000';
  var EMAIL = 'alleklussers@gmail.com';
  var root = document.documentElement;
  var lang = 'nl';

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function t(key) {
    var row = DICT[key];
    if (!row) return '';
    return row[LANGS.indexOf(lang)] || row[0];
  }

  /* Analytics: loaded by assets/track.js, only after cookie consent. */

  /* ---------- Templates ---------- */
  function fill(selector, tplId, prefixAttr) {
    var tpl = document.getElementById(tplId);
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

  /* ---------- Language ---------- */
  function applyLang() {
    // Only touch what really changes. The Dutch text is already in the HTML,
    // so a Dutch visitor gets no DOM writes (and no full relayout) on load.
    var cache = applyLang.cache || (applyLang.cache = document.createElement('div'));
    $$('[data-i18n]').forEach(function (el) {
      var v = t(el.getAttribute('data-i18n'));
      if (!v) return;
      cache.innerHTML = v;
      if (el.innerHTML !== cache.innerHTML) el.innerHTML = v;
    });
    $$('[data-i18n-attr]').forEach(function (el) {
      el.getAttribute('data-i18n-attr').split(',').forEach(function (pair) {
        var p = pair.split(':');
        var v = t(p[1]);
        if (v && el.getAttribute(p[0]) !== v) el.setAttribute(p[0], v);
      });
    });
    renderChips();
  }

  // The Arabic font is only downloaded when a visitor actually picks Arabic.
  var arabicFont = false;
  function loadArabicFont() {
    if (arabicFont) return;
    arabicFont = true;
    var l = document.createElement('link');
    l.rel = 'stylesheet';
    l.href = 'https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;500;600;700&display=swap';
    document.head.appendChild(l);
  }

  function setLang(next) {
    lang = LANGS.indexOf(next) > -1 ? next : 'nl';
    if (lang === 'ar') loadArabicFont();
    root.setAttribute('lang', lang);
    root.setAttribute('dir', RTL.indexOf(lang) > -1 ? 'rtl' : 'ltr');
    var code = $('[data-lang-code]');
    if (code) code.textContent = lang.toUpperCase();
    $$('[data-set-lang]').forEach(function (b) {
      b.setAttribute('aria-checked', b.getAttribute('data-set-lang') === lang ? 'true' : 'false');
    });
    applyLang();
    try { localStorage.setItem('ak_lang', lang); } catch (e) {}
  }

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
    $$('[data-set-lang]').forEach(function (b) {
      b.addEventListener('click', function (e) {
        setLang(b.getAttribute('data-set-lang'));
        closeLang();
        if (e.detail === 0) langBtn.focus(); // keyboard: keep focus on the switcher
      });
    });
    document.addEventListener('click', function (e) { if (!langBox.contains(e.target)) closeLang(); });
  }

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
  }
  var scrolled = false;
  window.addEventListener('scroll', function () {
    var s = window.scrollY > 8;
    if (s !== scrolled) { scrolled = s; header.classList.toggle('is-scrolled', s); }
  }, { passive: true });

  /* ---------- Views (hash routing, keeps the old #services etc. links working) ---------- */
  var pendingScroll = null;
  function showView(id, focus) {
    if (VIEWS.indexOf(id) < 0) id = 'home';
    $$('.view').forEach(function (v) { v.classList.toggle('is-active', v.id === 'view-' + id); });
    $$('[data-nav]').forEach(function (a) {
      var on = a.getAttribute('data-nav') === id;
      a.classList.toggle('is-active', on);
      if (a.classList.contains('nav__link')) {
        if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
      }
    });
    closeMenu();
    var target = pendingScroll && document.getElementById(pendingScroll);
    pendingScroll = null;
    if (target) {
      setTimeout(function () { target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 30);
    } else {
      window.scrollTo(0, 0);
    }
    if (focus) {
      var h = $('#view-' + id + ' .view-title');
      if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    }
    if (focus && window.gtag) window.gtag('event', 'page_view', { page_title: id, page_location: location.href });
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-nav]');
    if (!a) return;
    e.preventDefault();
    var id = a.getAttribute('data-nav');
    pendingScroll = a.getAttribute('data-scroll');
    var svc = a.getAttribute('data-service');
    if (svc) preselect(svc);
    if (location.hash !== '#' + id) history.pushState(null, '', '#' + id);
    showView(id, true);
  });
  window.addEventListener('popstate', function () { showView(location.hash.slice(1)); });
  window.addEventListener('hashchange', function () { showView(location.hash.slice(1)); });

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

  /* ---------- Quote form → WhatsApp or e-mail ---------- */
  var SERVICES = ['svc.1', 'svc.2', 'svc.3', 'svc.4', 'svc.5', 'svc.6', 'svc.7', 'other'];
  var forms = $$('.qform');
  // No service is preselected: a service card or button sets it (data-service),
  // otherwise the visitor picks one. Unpicked requests say "Niet gekozen".
  forms.forEach(function (f) { f._service = null; });

  function chipLabel(key) {
    if (!key) return 'Niet gekozen';
    return key === 'other' ? t('form.other') : t(key);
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
        });
        box.appendChild(b);
        box.appendChild(document.createTextNode(' '));
      });
    });
  }
  function preselect(key) {
    forms.forEach(function (f) { f._service = SERVICES.indexOf(key) > -1 ? key : 'other'; });
    renderChips();
  }

  // Direct send: the request goes by FormSubmit to our mailbox, so the visitor
  // does not have to press send again in WhatsApp or a mail app.
  var FORM_ENDPOINT = 'https://formsubmit.co/ajax/' + EMAIL;

  forms.forEach(function (form) {
    var via = 'form';
    $$('[data-send]', form).forEach(function (b) {
      b.addEventListener('click', function () { via = b.getAttribute('data-send'); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.name;
      var contact = form.elements.contact;
      var desc = form.elements.desc;
      var err = $('[data-error]', form);
      var fail = $('[data-fail]', form);
      var done = $('[data-done]', form);
      if (fail) fail.hidden = true;
      var ok = true;
      var needed = via === 'form' ? [name, contact, desc] : [name, desc];
      [name, contact, desc].forEach(function (el) { el.setAttribute('aria-invalid', 'false'); });
      needed.forEach(function (el) {
        var bad = !el.value.trim();
        el.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) ok = false;
      });
      err.classList.toggle('is-shown', !ok);
      if (!ok) {
        for (var i = 0; i < needed.length; i++) { if (!needed[i].value.trim()) { needed[i].focus(); break; } }
        return;
      }

      var pc = form.elements.postcode.value.trim();
      var city = form.elements.city.value.trim();
      var lines = [
        t('msg.intro'),
        '',
        t('form.name') + ': ' + name.value.trim()
      ];
      if (contact.value.trim()) lines.push(t('form.contact') + ': ' + contact.value.trim());
      if (pc || city) lines.push(t('form.postcode') + ' / ' + t('form.city') + ': ' + [pc, city].filter(Boolean).join(' '));
      lines.push(t('form.type') + ': ' + chipLabel(form._service));
      lines.push('');
      lines.push(desc.value.trim());
      var text = lines.join('\n');

      if (via === 'wa') {
        if (window.gtag) window.gtag('event', 'generate_lead', { method: 'wa', service: form._service });
        window.open('https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
        return;
      }

      var btn = $('[data-send="form"]', form);
      var label = btn ? $('[data-label]', btn) : null;
      if (btn) btn.disabled = true;
      if (label) label.textContent = t('form.sending');
      var c = contact.value.trim();
      var payload = {
        _subject: 'Offerteaanvraag website: ' + chipLabel(form._service) + ' (' + name.value.trim() + ')',
        _template: 'table',
        _honey: form.elements._honey ? form.elements._honey.value : '',
        Naam: name.value.trim(),
        'Telefoon of e-mail': c,
        Postcode: pc,
        Plaats: city,
        'Soort werk': chipLabel(form._service),
        Omschrijving: desc.value.trim(),
        Taal: document.documentElement.lang || 'nl',
        Pagina: location.pathname + location.hash
      };
      if (c.indexOf('@') > 0) payload._replyto = c;

      function finish(success) {
        if (btn) btn.disabled = false;
        if (label) label.textContent = t('form.send');
        if (success) {
          if (window.gtag) window.gtag('event', 'generate_lead', { method: 'form', service: form._service });
          form.reset();
          form.classList.add('is-done');
          if (done) { done.hidden = false; done.setAttribute('tabindex', '-1'); done.focus(); }
        } else {
          if (window.gtag) window.gtag('event', 'form_error', { service: form._service });
          if (fail) fail.hidden = false;
        }
      }

      try {
        fetch(FORM_ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
          body: JSON.stringify(payload)
        }).then(function (r) { return r.json(); })
          .then(function (data) { finish(data && String(data.success) === 'true'); })
          .catch(function () { finish(false); });
      } catch (x) { finish(false); }
    });
  });

  /* ---------- Talking cast ---------- */
  $$('[data-cast]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      $$('[data-cast]').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
    });
  });

  /* ---------- Start ---------- */
  var year = $('[data-year]');
  if (year) year.textContent = new Date().getFullYear();

  var initial = 'nl';
  try {
    var saved = localStorage.getItem('ak_lang');
    if (LANGS.indexOf(saved) > -1) initial = saved;
    else if (navigator.language) {
      // Auto-switch only for tr/ar/pl/de browsers. English browsers (and
      // Googlebot, which renders as en-US) keep Dutch, so Google indexes the
      // Dutch homepage. Visitors can still pick English in the menu.
      var nav = navigator.language.slice(0, 2).toLowerCase();
      if (nav !== 'en' && LANGS.indexOf(nav) > -1) initial = nav;
    }
  } catch (e) {}
  setLang(initial);
  showView(location.hash.slice(1));
})();
