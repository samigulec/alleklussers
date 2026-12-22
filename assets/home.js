// AlleKlussers — homepage behaviour (new design): lights, films, steps, turnable
// models, service sheet. Menus, language and the quote form stay in site.js.
//
// Films are only fetched when they are needed: the hero film after the page has
// loaded, the others when they come near the screen. Phones get smaller files
// (data-tel). Without film (data saver, battery saver, slow line) every section
// falls back to its still picture with the lights on.
(function () {
  'use strict';

  var root = document.documentElement;
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function media(q) { return !!(window.matchMedia && matchMedia(q).matches); }
  function telefoon() { return media('(max-width:640px)'); }
  var rust = media('(prefers-reduced-motion: reduce)');
  var net = navigator.connection || {};
  var zuinig = !!net.saveData || /(^|-)2g$/.test(net.effectiveType || '');

  /* ---------- Test site: visible label, and our own visits stay out of the statistics ---------- */
  if (!/(^|\.)alleklussers\.nl$/.test(location.hostname)) {
    try { localStorage.setItem('ak_internal', '1'); } catch (e) {}
    window['ga-disable-G-BS4BHXX0XL'] = true;
    var strook = document.createElement('div');
    strook.className = 'proefstrook';
    strook.textContent = 'TESTVERSIE, niet de echte site';
    document.body.insertBefore(strook, document.body.firstChild);
  }

  /* ---------- Films ---------- */
  // Fetched as a whole and played from memory. The films are small, and iPhones
  // refuse a <video src> when the server does not answer "Range" requests,
  // which static files on Cloudflare Workers may not do.
  function haal(v) {
    if (v._klaar) return v._klaar;
    if (!window.fetch || !window.URL || !window.Promise) return { then: function (a, b) { if (b) b(); } };
    v.muted = true;
    v._klaar = fetch((telefoon() && v.getAttribute('data-tel')) || v.getAttribute('data-src'), { priority: 'low' }).then(function (r) {
      if (!r.ok) throw new Error('film');
      return r.blob();
    }).then(function (b) {
      v.src = URL.createObjectURL(b);
      v.preload = 'auto';
      v.load();
    });
    v._klaar.then(null, function () { v._klaar = null; }); // a later try may work
    return v._klaar;
  }
  // Play from second t (null = where it is), and tell whether it really started:
  // browsers refuse in battery saver mode.
  function speelAf(v, t, goed, fout) {
    haal(v).then(function () {
      if (t !== null) { try { v.currentTime = t; } catch (e) {} }
      return v.play();
    }).then(goed, function (e) { if (!e || e.name !== 'AbortError') fout(); });
  }
  function inBeeld(el, drempel, fn, marge) {
    if (!el) return;
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var io = new IntersectionObserver(function (r) {
      if (r.some(function (e) { return e.isIntersecting; })) { io.disconnect(); fn(); }
    }, { threshold: drempel, rootMargin: marge || '0px' });
    io.observe(el);
  }
  function straks(fn) {
    if (document.readyState === 'complete') setTimeout(fn, 60);
    else window.addEventListener('load', function () { setTimeout(fn, 60); });
  }

  /* ---------- Hero: the lights go on in the house ---------- */
  (function huis() {
    var hero = $('.hero'), huisEl = $('#huis');
    if (!huisEl) return;
    var film = $('.film', huisEl), knop = $('.js-huis'), tekst = $('.js-lichttekst');
    var KAMERS = ['keuken', 'bad', 'zolder', 'slaap', 'woon', 'laad'];
    var aan = {}, draait = false, gestart = false, tk, tt;

    function toon() {
      var licht = draait || KAMERS.some(function (k) { return aan[k]; });
      $$('.laag', huisEl).forEach(function (l) { l.classList.toggle('is-aan', !!aan[l.getAttribute('data-k')]); });
      $$('.plek', huisEl).forEach(function (p) { p.setAttribute('aria-pressed', aan[p.getAttribute('data-k')] ? 'true' : 'false'); });
      hero.classList.toggle('is-licht', licht && !(draait && film.currentTime < 5));
      knop.setAttribute('aria-checked', licht ? 'true' : 'false');
      tekst.textContent = tekst.getAttribute(licht ? 'data-uit' : 'data-aan');
    }
    function alles(v) { KAMERS.concat('kabel').forEach(function (k) { aan[k] = v; }); }
    function stopFilm() { draait = false; film.pause(); film.classList.remove('speelt'); clearTimeout(tk); }
    function klaar(namen) {
      stopFilm(); alles(true); toon();
      if (!namen) return;
      huisEl.classList.add('toon-namen');
      tt = setTimeout(function () { huisEl.classList.remove('toon-namen'); }, 2800);
    }
    function eenVoorEen() {
      aan.kabel = true;
      ['kabel'].concat(KAMERS).forEach(function (k, i) { setTimeout(function () { if (gestart) { aan[k] = true; toon(); } }, i * 130); });
    }
    function begin() {
      if (rust || zuinig) { gestart = true; klaar(false); return; }
      var opgegeven = false;
      // no film within 4 seconds: just switch the lights on
      var wacht = setTimeout(function () { opgegeven = true; gestart = true; eenVoorEen(); }, 4000);
      film.addEventListener('ended', function () { if (draait) klaar(true); });
      haal(film).then(function () {
        if (opgegeven || gestart) return;
        clearTimeout(wacht); gestart = true;
        speelAf(film, 0, function () { draait = true; film.classList.add('speelt'); toon(); tk = setTimeout(toon, 5300); }, eenVoorEen);
      }, function () {});
    }
    $$('.plek', huisEl).forEach(function (p) {
      p.addEventListener('click', function () {
        var k = p.getAttribute('data-k');
        clearTimeout(tt); huisEl.classList.remove('toon-namen');
        if (draait) { stopFilm(); alles(true); aan[k] = false; }
        else { aan[k] = !aan[k]; if (aan[k]) aan.kabel = true; }
        gestart = true; toon();
      });
    });
    knop.addEventListener('click', function () {
      clearTimeout(tt); huisEl.classList.remove('toon-namen');
      var was = draait || KAMERS.some(function (k) { return aan[k]; });
      if (was) { stopFilm(); gestart = false; alles(false); toon(); }
      else { gestart = true; eenVoorEen(); }
    });
    toon();
    straks(begin);
  })();

  /* ---------- Fuse box, stars and team: lights on when they come into view ---------- */
  function filmpje(vak) {
    var v = $('.film', vak);
    if (rust || zuinig) { vak.classList.add('is-aan'); return; }
    speelAf(v, 0, function () { v.classList.add('speelt'); vak.classList.add('is-aan'); }, function () { vak.classList.add('is-aan'); });
  }
  var kast = $('.spoed__beeld');
  if (kast) {
    if (!rust && !zuinig) straks(function () { inBeeld(kast, 0, function () { haal($('.film', kast)); }, '900px 0px'); });
    inBeeld(kast, 0.35, function () { filmpje(kast); });
  }
  inBeeld($('.reviews'), 0.2, function () { $('.reviews').classList.add('is-aan'); });
  var team = $('.team'), teamKnop = $('.js-team');
  function teamLicht(v) { team.classList.toggle('is-aan', v); teamKnop.setAttribute('aria-checked', v ? 'true' : 'false'); }
  if (team) {
    teamLicht(false);
    inBeeld(team, 0.35, function () { teamLicht(true); });
    teamKnop.addEventListener('click', function () { teamLicht(!team.classList.contains('is-aan')); });
  }

  /* ---------- Four steps: Vonk runs along the cable ---------- */
  (function stappen() {
    var sectie = $('.stappen');
    if (!sectie) return;
    var baan = $('.baan', sectie), strook = $('.baan__film', sectie), v = $('.film', strook);
    var li = $$('.staplijst li', sectie), balk = $$('.stapbalk button', sectie);
    var volgende = $('.volgende', sectie), vtekst = $('.js-volgende', sectie);
    var T = [1.45, 2.26, 2.97, 3.76];          // when Vonk lights each number
    var X = [0.225, 0.41, 0.595, 0.79];        // where the numbers stand in the picture
    var raf, nu = 0, hand = false, halt = 99, wacht = false, zichtbaar = false, timer, plek;

    function goot(el, vol) { el.classList.toggle('is-vol', vol); }
    function kies(i, loopt) {
      nu = i;
      li.forEach(function (l, n) { l.classList.toggle('is-nu', n === i); });
      balk.forEach(function (b, n) {
        var g = $('.goot', b);
        b.setAttribute('aria-pressed', n === i ? 'true' : 'false');
        goot(g, n <= i); g.classList.toggle('loopt', n === i && !!loopt);
      });
      vtekst.textContent = vtekst.getAttribute(i > 2 ? 'data-weer' : 'data-verder');
    }
    function vulLijst(n) { li.forEach(function (l, i) { goot($('.goot', l), i < n); }); }
    function schuif(x, meteen) {
      var fw = strook.offsetWidth, bw = baan.offsetWidth;
      if (fw <= bw + 4) { strook.style.transform = ''; return 0; }
      var doel = Math.min(Math.max(x * fw - bw / 2, 0), fw - bw);
      plek = meteen || plek === undefined ? doel : plek + (doel - plek) * 0.16;
      strook.style.transform = 'translateX(' + -plek + 'px)';
      return Math.abs(doel - plek);
    }
    function xOp(t) {
      var p = [[0, 0.1], [0.8, 0.12], [T[0], X[0]], [T[1], X[1]], [T[2], X[2]], [T[3], 0.78], [4.5, 0.9]];
      for (var i = 1; i < p.length; i++) {
        if (t < p[i][0]) return p[i - 1][1] + (p[i][1] - p[i - 1][1]) * (t - p[i - 1][0]) / (p[i][0] - p[i - 1][0]);
      }
      return 0.9;
    }
    function volg() {
      cancelAnimationFrame(raf);
      (function tik() {
        var t = v.currentTime;
        vulLijst(T.filter(function (x) { return t >= x - 0.05; }).length);
        if (telefoon() && !v.paused && t >= halt) { v.pause(); aangekomen(); }
        var rest = schuif(xOp(t));
        if ((!v.paused && !v.ended) || rest > 0.4) raf = requestAnimationFrame(tik);
      })();
    }
    function speel(t, stil) {
      if (rust || zuinig) { stil(); return; }
      speelAf(v, t, function () { v.classList.add('speelt'); strook.classList.add('is-aan'); volg(); }, stil);
    }
    // phone: one step at a time, on its own or with the button, the bars or a swipe
    function naar(i, zelf) {
      clearTimeout(timer);
      if (zelf) hand = true;
      var oud = nu;
      kies(i);
      halt = i < 3 ? T[i] + 0.3 : 99;
      var door = i === oud + 1 && v.currentTime > 0 && !v.ended && v.currentTime < T[i];
      speel(door ? null : i ? T[i] - 0.62 : 0, function () { v.classList.remove('speelt'); strook.classList.add('is-aan'); schuif(X[i], true); if (!rust) aangekomen(); });
    }
    function aangekomen() {
      if (hand || nu > 2) return;
      kies(nu, true);
      timer = setTimeout(function () { if (!zichtbaar) { wacht = true; return; } naar(nu + 1); }, 3600);
    }
    function alles() { v.classList.remove('speelt'); strook.classList.add('is-aan'); vulLijst(4); schuif(0.5, true); }

    kies(0); vulLijst(0);
    if (telefoon()) schuif(0.1, true);
    li.forEach(function (l, i) {
      $('.stap', l).addEventListener('click', function () { if (!telefoon()) speel(Math.max(T[i] - 0.55, 0), alles); });
    });
    balk.forEach(function (b, i) { b.addEventListener('click', function () { naar(i, true); }); });
    volgende.addEventListener('click', function () { naar(nu > 2 ? 0 : nu + 1, true); });
    var x0 = 0, y0 = 0, lijst = $('.staplijst', sectie);
    lijst.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    lijst.addEventListener('touchend', function (e) {
      if (!telefoon()) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) < 44 || Math.abs(dx) < Math.abs(dy) * 1.4) return;
      if (root.dir === 'rtl') dx = -dx;
      var n = nu + (dx < 0 ? 1 : -1);
      if (n >= 0 && n < 4) naar(n, true);
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (r) {
        zichtbaar = r[r.length - 1].isIntersecting;
        if (zichtbaar && wacht) { wacht = false; naar(Math.min(nu + 1, 3)); }
      }, { threshold: 0.2 }).observe(baan);
    } else zichtbaar = true;
    if (!rust && !zuinig) straks(function () { inBeeld(baan, 0, function () { haal(v); }, '900px 0px'); });
    inBeeld(baan, 0.35, function () { if (telefoon()) naar(0); else speel(0, alles); });
  })();

  /* ---------- Projects: models you can turn, with the real photos next to them ---------- */
  (function projecten() {
    var sectie = $('.proj');
    if (!sectie) return;
    var draai = $('.draai', sectie), sch = $('.schuif', sectie), doek = $('.doek', sectie), groot = $('.groot', sectie);
    var tabs = $$('.keus', sectie), info = $$('.proj__een', sectie), maq = $$('.maquette', sectie);
    var hoek = 36, p = 0, raf, zw, geenPak = false, pakken = {}, beelden = {}, volgorde = [], wil = null, tekent = false;

    // Phones: seeking in a film stutters there, so they get all 73 pictures in
    // one file (an animated webp) and draw the one that is needed.
    function metPak() { return telefoon() && !geenPak && typeof window.createImageBitmap === 'function' && !!window.fetch; }
    function pak(i) {
      if (pakken[i]) return pakken[i];
      return (pakken[i] = fetch($('.film', maq[i]).getAttribute('data-beelden'), { priority: 'low' }).then(function (r) {
        if (!r.ok) throw new Error('pak');
        return r.arrayBuffer();
      }).then(function (b) {
        var d = new DataView(b), uit = [], o = 12;
        while (o + 8 <= b.byteLength) {
          var n = d.getUint32(o + 4, true);
          if (d.getUint32(o) === 0x414E4D46) { // ANMF: one complete picture
            var kop = new Uint8Array([82, 73, 70, 70, 0, 0, 0, 0, 87, 69, 66, 80]);
            new DataView(kop.buffer).setUint32(4, n - 16 + 4, true);
            uit.push(new Blob([kop, new Uint8Array(b, o + 24, n - 16)], { type: 'image/webp' }));
          }
          o += 8 + n + (n & 1);
        }
        if (uit.length < 73) throw new Error('pak');
        return uit;
      }));
    }
    function mislukt() { geenPak = true; tekent = false; doek.classList.remove('is-klaar'); }
    function teken(n) {
      wil = [p, n];
      if (tekent) return;
      tekent = true;
      (function volgend() {
        if (!wil) { tekent = false; return; }
        var i = wil[0], k = wil[1], s = i + ':' + k;
        wil = null;
        function zet(b) {
          if (i === p) { doek.getContext('2d').drawImage(b, 0, 0); doek.classList.add('is-klaar'); }
          volgend();
        }
        if (beelden[s]) { zet(beelden[s]); return; }
        pak(i).then(function (l) { return createImageBitmap(l[k]); }).then(function (b) {
          beelden[s] = b; volgorde.push(s);
          if (volgorde.length > 16) { var oud = volgorde.shift(); beelden[oud].close(); delete beelden[oud]; }
          zet(b);
        }).catch(mislukt);
      })();
    }
    function zet(f) {
      hoek = Math.min(Math.max(f, 0), 72);
      sch.value = Math.round(hoek);
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        if (metPak()) { teken(Math.round(hoek)); return; }
        var v = $('.film', maq[p]);
        if (v.readyState > 0) { try { v.currentTime = (Math.round(hoek) + 0.5) / 30; } catch (e) {} }
      });
    }
    function zwaai(van, via, naar, ms) {
      cancelAnimationFrame(zw);
      function s(x) { return x * x * (3 - 2 * x); }
      var t0 = performance.now();
      zw = requestAnimationFrame(function stap(t) {
        var x = Math.min((t - t0) / ms, 1);
        zet(x < 0.62 ? van + (via - van) * s(x / 0.62) : via + (naar - via) * s((x - 0.62) / 0.38));
        if (x < 1) zw = requestAnimationFrame(stap);
      });
    }
    function begin() { if (rust) zet(36); else zwaai(4, 54, 36, 2600); }
    function toon() {
      var i = p;
      cancelAnimationFrame(zw);
      doek.classList.remove('is-klaar');
      if (zuinig) return; // the still picture stays; turning it fetches the rest
      haalMaquette(i, begin);
    }
    function haalMaquette(i, daarna) {
      if (metPak()) { pak(i).then(function () { if (i === p) daarna(); }).catch(function () { mislukt(); haalMaquette(i, daarna); }); return; }
      var v = $('.film', maq[i]);
      speelAf(v, null, function () { v.pause(); v.classList.add('speelt'); if (i === p) daarna(); }, function () { v.classList.remove('speelt'); });
    }
    function sluitGroot() { groot.hidden = true; }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        if (i === p) return;
        p = i; hoek = 36; sch.value = 36; sluitGroot();
        tabs.forEach(function (x, n) { x.setAttribute('aria-pressed', n === i ? 'true' : 'false'); info[n].hidden = n !== i; maq[n].classList.toggle('is-nu', n === i); });
        toon();
      });
    });
    var x0 = 0, h0 = 0, vast = false;
    function klaarzetten() { // first touch in data saver or battery saver mode
      var v = $('.film', maq[p]);
      if (doek.classList.contains('is-klaar') || v.classList.contains('speelt')) return;
      haalMaquette(p, function () { zet(hoek); });
    }
    draai.addEventListener('pointerdown', function (e) {
      if (e.button || e.target.closest('.groot')) return;
      vast = true; x0 = e.clientX; h0 = hoek; cancelAnimationFrame(zw); draai.classList.add('is-vast'); klaarzetten();
      try { draai.setPointerCapture(e.pointerId); } catch (x) {}
    });
    draai.addEventListener('pointermove', function (e) { if (vast) zet(h0 - (e.clientX - x0) / draai.offsetWidth * 92); });
    function los() { vast = false; draai.classList.remove('is-vast'); }
    draai.addEventListener('pointerup', los); draai.addEventListener('pointercancel', los);
    sch.addEventListener('input', function () { cancelAnimationFrame(zw); klaarzetten(); zet(+sch.value); });

    var terug = null;
    $$('.afdruk', sectie).forEach(function (a) {
      a.addEventListener('click', function () {
        var i = $('img', a), g = $('img', groot);
        g.src = a.getAttribute('data-groot'); g.alt = i.alt; $('p', groot).textContent = i.alt;
        groot.hidden = true; void groot.offsetWidth; groot.hidden = false; terug = a;
        var b = draai.getBoundingClientRect();
        if (b.top < 0 || b.top > window.innerHeight * 0.55) window.scrollBy({ top: b.top - 70, behavior: rust ? 'auto' : 'smooth' });
        $('.knop', groot).focus({ preventScroll: true });
      });
    });
    $('.knop', groot).addEventListener('click', function () { sluitGroot(); if (terug) terug.focus({ preventScroll: true }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !groot.hidden) { sluitGroot(); if (terug) terug.focus({ preventScroll: true }); } });

    if (!zuinig) straks(function () { inBeeld(draai, 0, function () { if (metPak()) pak(0).catch(mislukt); else haal($('.film', maq[0])); }, '900px 0px'); });
    inBeeld(draai, 0.35, toon);
  })();

  /* ---------- Services on phones: a sheet with the links of one service ---------- */
  (function dienstvel() {
    var vel = $('#vel');
    if (!vel) return;
    var blad = $('.vel__blad', vel), wa = $('.vel__knoppen .knop', vel), basis = wa.getAttribute('href'), terug = null, timer;
    function open(k) {
      var titel = $('h3', k).textContent.trim();
      terug = document.activeElement;
      blad.style.setProperty('--vlak', k.style.getPropertyValue('--vlak'));
      $('.vel__fig', vel).src = k.getAttribute('data-figuur');
      $('.vel__titel', vel).textContent = titel;
      $('.vel__tekst', vel).textContent = $('.kaart__in p', k).textContent;
      var lijst = $('.vel__lijst', vel);
      lijst.innerHTML = '';
      $$('.kaart__links a', k).forEach(function (a) {
        var n = document.createElement('a'), s = document.createElement('span');
        n.href = a.href; s.textContent = a.textContent; n.appendChild(s);
        n.insertAdjacentHTML('beforeend', '<svg class="ic" width="20" height="20" aria-hidden="true"><use href="#i-pijl"/></svg>');
        lijst.appendChild(n);
      });
      lijst.scrollTop = 0;
      wa.href = basis + encodeURIComponent(titel + '. ');
      clearTimeout(timer);
      vel.hidden = false; void vel.offsetWidth; vel.classList.add('is-open');
      document.body.classList.add('no-scroll');
      setTimeout(function () { $('.vel__dicht', vel).focus({ preventScroll: true }); }, 80);
    }
    function dicht() {
      if (!vel.classList.contains('is-open')) return;
      vel.classList.remove('is-open'); blad.style.transform = '';
      document.body.classList.remove('no-scroll');
      timer = setTimeout(function () { vel.hidden = true; }, 400);
      if (terug) terug.focus({ preventScroll: true });
    }
    $$('.kaart__knop').forEach(function (b) { b.addEventListener('click', function () { open(b.closest('.kaart')); }); });
    $('.vel__achter', vel).addEventListener('click', dicht);
    $('.vel__dicht', vel).addEventListener('click', dicht);
    document.addEventListener('keydown', function (e) {
      if (vel.hidden) return;
      if (e.key === 'Escape') dicht();
      if (e.key === 'Tab') {
        var f = $$('a,button', blad), eerste = f[0], laatste = f[f.length - 1];
        if (e.shiftKey && document.activeElement === eerste) { e.preventDefault(); laatste.focus(); }
        else if (!e.shiftKey && document.activeElement === laatste) { e.preventDefault(); eerste.focus(); }
      }
    });
    var y0 = null, d = 0;
    blad.addEventListener('touchstart', function (e) { var l = e.target.closest('.vel__lijst'); y0 = l && l.scrollTop > 0 ? null : e.touches[0].clientY; d = 0; }, { passive: true });
    blad.addEventListener('touchmove', function (e) {
      if (y0 === null) return;
      d = Math.max(e.touches[0].clientY - y0, 0);
      if (d > 6) { if (e.cancelable) e.preventDefault(); blad.style.transition = 'none'; blad.style.transform = 'translateY(' + d + 'px)'; }
    }, { passive: false });
    function los() { blad.style.transition = ''; if (d > 90) dicht(); else blad.style.transform = ''; y0 = null; d = 0; }
    blad.addEventListener('touchend', los); blad.addEventListener('touchcancel', los);
  })();

  /* ---------- Language bar of site.js closed: give its room back ---------- */
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang-offer__x')) root.classList.remove('heeft-taalbalk');
  });

  /* ---------- Footer: list of services folds open on phones ---------- */
  var vk = $('.voet__knop');
  if (vk) vk.addEventListener('click', function () { vk.setAttribute('aria-expanded', vk.getAttribute('aria-expanded') === 'true' ? 'false' : 'true'); });
})();
