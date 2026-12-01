// AlleKlussers: quote form on the landing pages.
// Same flow as the homepage form (assets/site.js): "Verstuur aanvraag" posts
// to FormSubmit, which mails us; "Verstuur via WhatsApp" opens WhatsApp with
// the message ready. The service is preselected per page by tools/seo_pages.py.
(function () {
  'use strict';
  var EMAIL = 'alleklussers@gmail.com';
  var WHATSAPP = '31685484000';
  var ENDPOINT = 'https://formsubmit.co/ajax/' + EMAIL;
  // Translated pages inline window.AKF with their strings; Dutch is the default.
  var S = window.AKF || {};
  function s(key, nl) { return S[key] || nl; }

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function track(name, params) { try { if (window.gtag) window.gtag('event', name, params); } catch (e) {} }

  $$('form[data-lform]').forEach(function (form) {
    var via = 'form';
    $$('[data-send]', form).forEach(function (b) {
      b.addEventListener('click', function () { via = b.getAttribute('data-send'); });
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var el = form.elements;
      var err = $('[data-error]', form);
      var fail = $('[data-fail]', form);
      var done = $('[data-done]', form);
      if (fail) fail.hidden = true;

      var needed = via === 'form' ? [el.name, el.contact, el.desc] : [el.name, el.desc];
      var ok = true;
      [el.name, el.contact, el.desc].forEach(function (f) { f.setAttribute('aria-invalid', 'false'); });
      needed.forEach(function (f) {
        var bad = !f.value.trim();
        f.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) ok = false;
      });
      err.classList.toggle('is-shown', !ok);
      if (!ok) {
        for (var i = 0; i < needed.length; i++) { if (!needed[i].value.trim()) { needed[i].focus(); break; } }
        return;
      }

      var name = el.name.value.trim();
      var contact = el.contact.value.trim();
      var pc = el.postcode.value.trim();
      var city = el.city.value.trim();
      var service = el.service.value || 'Niet gekozen';
      var desc = el.desc.value.trim();

      if (via === 'wa') {
        var opt = el.service.options[el.service.selectedIndex];
        var shown = el.service.value ? opt.text : service;
        var lines = [s('msg.intro', 'Hallo AlleKlussers, ik wil graag een offerte aanvragen.'), '', s('form.name', 'Naam') + ': ' + name];
        if (contact) lines.push(s('form.contact', 'Telefoon of e-mail') + ': ' + contact);
        if (pc || city) lines.push(s('form.postcode', 'Postcode') + ' / ' + s('form.city', 'Plaats') + ': ' + [pc, city].filter(Boolean).join(' '));
        lines.push(s('form.type', 'Soort werk') + ': ' + shown, '', desc);
        track('generate_lead', { method: 'wa', service: service, page_path: location.pathname });
        window.open('https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
        return;
      }

      var btn = $('[data-send="form"]', form);
      var label = btn ? $('[data-label]', btn) : null;
      if (btn) btn.disabled = true;
      if (label) label.textContent = s('form.sending', 'Bezig met versturen…');
      var payload = {
        _subject: 'Offerteaanvraag website: ' + service + ' (' + name + ')',
        _template: 'table',
        _honey: el._honey ? el._honey.value : '',
        Naam: name,
        'Telefoon of e-mail': contact,
        Postcode: pc,
        Plaats: city,
        'Soort werk': service,
        Omschrijving: desc,
        Taal: document.documentElement.lang || 'nl',
        Pagina: location.pathname
      };
      if (contact.indexOf('@') > 0) payload._replyto = contact;

      function finish(success) {
        if (btn) btn.disabled = false;
        if (label) label.textContent = s('form.send', 'Verstuur aanvraag');
        if (success) {
          track('generate_lead', { method: 'form', service: service, page_path: location.pathname });
          form.reset();
          form.classList.add('is-done');
          if (done) { done.hidden = false; done.setAttribute('tabindex', '-1'); done.focus(); }
        } else {
          track('form_error', { service: service, page_path: location.pathname });
          if (fail) fail.hidden = false;
        }
      }

      try {
        fetch(ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
          body: JSON.stringify(payload)
        }).then(function (r) { return r.json(); })
          .then(function (data) { finish(data && String(data.success) === 'true'); })
          .catch(function () { finish(false); });
      } catch (x) { finish(false); }
    });
  });
})();
