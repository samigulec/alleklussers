#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the SEO landing pages, sitemap.xml and robots.txt.

    python3 tools/seo_pages.py

Content lives in tools/seo_content.py. Each page is written to
/<slug>/index.html so it is served at https://www.alleklussers.nl/<slug>/.
Icons and characters are copied from the sprite in index.html, so the
pages always use the same artwork as the homepage.
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from seo_content import AREAS_REGION, AREAS_ROTTERDAM, CITY_PAGES, INFO_PAGES, PAGES, WA_TEXT  # noqa: E402

ALL_PAGES = PAGES + CITY_PAGES + INFO_PAGES
CITY_LINKS = {p["city"]: p["slug"] for p in CITY_PAGES}

BASE = "https://www.alleklussers.nl"
PHONE_DISPLAY = "+31 6 8548 4000"
PHONE_TEL = "+31685484000"
WA = "https://wa.me/31685484000"
EMAIL = "alleklussers@gmail.com"
ADDRESS_HTML = "Walravenstraat 17<br />3074 NL Rotterdam"


def av(name):
    """Cache-busting version for /assets/<name>: a hash of the file itself.

    /assets/* is served as immutable for a year (vercel.json), so the ?v= must
    change whenever the file changes. Hashing makes that automatic; main() also
    stamps the same hashes into index.html."""
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:10]

ICONS = ["i-wa", "i-arrow", "i-check", "i-tag", "i-chat", "i-shield", "i-clock", "i-pin", "i-mail", "i-phone"]


def sprite():
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    out = []
    for m in re.finditer(r'<symbol id="([a-z0-9-]+)".*?</symbol>', src, re.S):
        sid = m.group(1)
        if sid in ICONS or sid.startswith("ch-"):
            out.append(m.group(0))
    have = " ".join(out)
    if 'id="i-phone"' not in have:
        out.append('<symbol id="i-phone" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" '
                   'stroke-linejoin="round" d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></symbol>')
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>\n'
            + "\n".join(out) + "\n</defs></svg>")


def icon(name, size=18):
    return f'<svg width="{size}" height="{size}" aria-hidden="true"><use href="#{name}"/></svg>'


CHECK = icon("i-check", 18)


def tiles(exclude=None):
    items = []
    for p in PAGES:
        if p.get("hub") or p.get("city") or p["slug"] == exclude:
            continue
        items.append(
            f'<a class="tile" href="/{p["slug"]}/"><span class="ch-tile ch-tile--{p["char"]}">'
            f'<svg class="ch" aria-hidden="true"><use href="#ch-{p["char"]}"/></svg></span>'
            f'<span><strong>{p["short"]}</strong><span class="tile__sub">{p["sub"]}</span></span></a>')
    return '<div class="tiles">' + "".join(items) + "</div>"


def areas():
    lis = "".join(
        f'<li><a href="/{CITY_LINKS[a]}/">{a}</a></li>' if a in CITY_LINKS else f"<li>{a}</li>"
        for a in AREAS_ROTTERDAM + AREAS_REGION)
    return f'<ul class="areas">{lis}</ul>'


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


MAPS_URL = "https://maps.google.com/?cid=4191167344034971887"
SAME_AS = [
    MAPS_URL,
    "https://www.facebook.com/alleklussers",
    "https://nl.nextdoor.com/page/alleklussers-rotterdam-zh/",
]


def jsonld(p):
    url = f"{BASE}/{p['slug']}/"
    business = {
        "@type": "Electrician",
        "@id": f"{BASE}/#business",
        "name": "AlleKlussers",
        "url": f"{BASE}/",
        "logo": f"{BASE}/logo.png",
        "image": f"{BASE}/img/hero.jpg",
        "telephone": PHONE_DISPLAY,
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Walravenstraat 17", "postalCode": "3074 NL",
                    "addressLocality": "Rotterdam", "addressRegion": "Zuid-Holland", "addressCountry": "NL"},
        "areaServed": [{"@type": "City", "name": n} for n in ["Rotterdam"] + AREAS_REGION],
        # Same profiles as the homepage JSON-LD; hours match the Google Business Profile (open 24 hours, 7 days).
        "hasMap": MAPS_URL,
        "sameAs": SAME_AS,
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00",
            "closes": "23:59",
        }],
    }
    graph = []
    if p.get("plain"):
        graph.append(business)
        graph.append({"@type": "WebPage", "name": p["short"], "url": url, "description": p["desc"],
                      "publisher": {"@id": f"{BASE}/#business"}})
    elif p.get("hub"):
        graph.append(dict(business, description=p["desc"]))
    else:
        graph.append(business)
        graph.append({
            "@type": "Service",
            "name": p["service"],
            "serviceType": p["service"],
            "url": url,
            "description": p["desc"],
            "provider": {"@id": f"{BASE}/#business"},
            "areaServed": {"@type": "City", "name": p.get("city", "Rotterdam")},
        })
    if p["faq"]:
        graph.append({
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
        })
    crumbs = [("Home", f"{BASE}/")]
    if not p.get("hub") and not p.get("city") and not p.get("plain"):
        crumbs.append(("Elektricien Rotterdam", f"{BASE}/elektricien-rotterdam/"))
    crumbs.append((p["short"], url))
    graph.append({
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                            for i, (n, u) in enumerate(crumbs)],
    })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def footer_services():
    return "".join(f'<li><a href="/{p["slug"]}/">{p["short"]}</a></li>' for p in PAGES)


def wa_link(p):
    text = p.get("wa") or WA_TEXT.get(p["slug"])
    if not text:
        return WA
    return WA + "?text=" + urllib.parse.quote(text)


def service_options():
    return [q["short"] for q in PAGES if not q.get("hub")] + ["Iets anders"]


def quote_section(p):
    """Quote form on the page itself, with this page's service preselected."""
    own = p["short"] if p in PAGES and not p.get("hub") else ""
    opts = '<option value=""' + ("" if own else " selected") + '>Kies het soort werk</option>'
    for o in service_options():
        sel = " selected" if o == own else ""
        opts += f'<option value="{html.escape(o)}"{sel}>{html.escape(o)}</option>'
    spoed = (f'<p class="seo-spoed">{icon("i-phone", 18)}<span>Spoed of stroom uitgevallen? '
             f'<a href="tel:{PHONE_TEL}" data-cta="form">Bel direct {PHONE_DISPLAY}</a></span></p>')
    return f"""
  <section class="section section--dark on-dark" id="offerte" aria-labelledby="offerte-title">
    <div class="wrap contact">
      <div>
        <p class="eyebrow">Offerte aanvragen</p>
        <h2 class="h-section" id="offerte-title">Vraag een <em>offerte</em> aan.</h2>
        <p class="lede">Vertel kort wat er moet gebeuren, eventueel met een foto via WhatsApp. U krijgt binnen 24 uur een duidelijke prijs.</p>
        {spoed}
      </div>
      <form class="qform" data-lform novalidate>
        <div class="qform__row">
          <div><label for="lf-name">Naam</label><input type="text" class="field" id="lf-name" name="name" autocomplete="name" required /></div>
          <div><label for="lf-contact">Telefoon of e-mail</label><input type="text" class="field" id="lf-contact" name="contact" autocomplete="tel" required /></div>
        </div>
        <div class="qform__row">
          <div><label for="lf-postcode">Postcode</label><input type="text" class="field" id="lf-postcode" name="postcode" autocomplete="postal-code" placeholder="3011 AD" /></div>
          <div><label for="lf-city">Plaats</label><input type="text" class="field" id="lf-city" name="city" autocomplete="address-level2" /></div>
        </div>
        <div class="qform__hp" aria-hidden="true"><label for="lf-hp">Laat dit veld leeg</label><input type="text" id="lf-hp" name="_honey" tabindex="-1" autocomplete="off" /></div>
        <div><label for="lf-service">Soort werk</label><select class="field" id="lf-service" name="service">{opts}</select></div>
        <div><label for="lf-desc">Omschrijving</label><textarea class="field" id="lf-desc" name="desc" required placeholder="Beschrijf kort wat er moet gebeuren"></textarea></div>
        <p class="qform__error" role="alert" data-error>Vul uw naam, telefoon of e-mail en een korte omschrijving in.</p>
        <div class="qform__send">
          <button type="submit" class="btn btn--amber" data-send="form"><span data-label>Verstuur aanvraag</span>{icon("i-arrow", 18)}</button>
          <button type="submit" class="btn btn--ghost" data-send="wa">{icon("i-wa", 18)}<span>Verstuur via WhatsApp</span></button>
        </div>
        <p class="qform__fail" role="alert" data-fail hidden>Versturen is niet gelukt. Stuur uw bericht via WhatsApp of mail naar {EMAIL}.</p>
        <p class="qform__note">Uw aanvraag komt direct bij ons binnen. U krijgt binnen 24 uur een offerte.</p>
        <div class="qform__done" role="status" data-done hidden>
          <p class="qform__done-title">Bedankt, uw aanvraag is verstuurd.</p>
          <p>Wij nemen binnen 24 uur contact met u op. Spoed? Bel {PHONE_DISPLAY}.</p>
        </div>
      </form>
    </div>
  </section>"""


def page(p, sprite_svg):
    url = f"{BASE}/{p['slug']}/"
    wa = html.escape(wa_link(p))
    body = p["body"].format(check=CHECK, tiles=tiles(), areas=areas())
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in p["faq"])

    crumbs = '<a href="/">Home</a> <span aria-hidden="true">/</span> '
    if not p.get("hub") and not p.get("city") and not p.get("plain"):
        crumbs += '<a href="/elektricien-rotterdam/">Elektricien Rotterdam</a> <span aria-hidden="true">/</span> '
    crumbs += f'<span aria-current="page">{p["short"]}</span>'

    extra = ""
    if p.get("plain"):
        extra = ""
    elif p.get("city"):
        extra = f"""
  <section class="section" style="padding-top: 0">
    <div class="wrap prose">
      <h2>Onze <em>diensten.</em></h2>
      {tiles()}
      <h2>Ook in <em>de buurt.</em></h2>
      <p>We werken in heel Rotterdam en de gemeenten eromheen.</p>
      {areas()}
    </div>
  </section>"""
    elif not p.get("hub"):
        extra = f"""
  <section class="section" style="padding-top: 0">
    <div class="wrap prose">
      <h2>Andere diensten <em>in Rotterdam.</em></h2>
      {tiles(exclude=p["slug"])}
      <h2>Werkgebied</h2>
      <p>We werken in heel Rotterdam en de gemeenten eromheen.</p>
      {areas()}
    </div>
  </section>"""

    hint_buddy = "" if p.get("plain") else (
        '      <p class="seo-hint">Stuur gerust een foto van uw meterkast of de klus mee. Dan krijgt u sneller een duidelijke prijs.</p>\n'
        f'      <div class="speaker page-head__buddy"><p class="say">{p["say"]}</p><svg class="ch ch-float speaker__ch ch-badge ch-badge--{p["char"]}" aria-hidden="true"><use href="#ch-{p["char"]}"/></svg></div>')
    faq_section = "" if not p["faq"] else f"""
  <section class="section section--sand">
    <div class="wrap prose">
      <h2>Veelgestelde <em>vragen.</em></h2>
      <div class="faq">{faq}</div>
    </div>
  </section>"""
    title = html.escape(p["title"])
    desc = html.escape(p["desc"])
    notfound = p.get("notfound")
    spoed = p.get("spoed")
    has_form = p["slug"] not in ("privacy",) and not notfound
    quote = "#offerte" if has_form else "/#contact"
    form_section = quote_section(p) if has_form else ""
    if notfound:
        head_meta = '<meta name="robots" content="noindex" />'
        ld = ""
    else:
        head_meta = f'<link rel="canonical" href="{url}" />'
        ld = f'''  <script type="application/ld+json">
{jsonld(p)}
  </script>
'''
    if spoed:
        hero_actions = (f'<a class="btn btn--amber" href="tel:{PHONE_TEL}" data-cta="hero">{icon("i-phone")}Bel direct {PHONE_DISPLAY}</a>\n'
                        f'        <a class="btn btn--ghost" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="hero">{icon("i-wa")}WhatsApp ons</a>')
        mbar = (f'<nav class="mbar mbar--two" aria-label="Snel contact">\n'
                f'  <a class="mbar__btn mbar__btn--call" href="tel:{PHONE_TEL}" data-cta="mbar">{icon("i-phone")}Bel direct</a>\n'
                f'  <a class="mbar__btn mbar__btn--wa" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="mbar">{icon("i-wa")}WhatsApp</a>\n'
                f'</nav>')
    else:
        hero_actions = (f'<a class="btn btn--amber" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="hero">{icon("i-wa")}WhatsApp ons</a>\n'
                        f'        <a class="btn btn--ghost" href="{quote}" data-cta="hero">Offerte aanvragen {icon("i-arrow", 16)}</a>')
        mbar = (f'<nav class="mbar" aria-label="Snel contact">\n'
                f'  <a class="mbar__btn mbar__btn--wa" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="mbar">{icon("i-wa")}Stuur ons een WhatsApp</a>\n'
                f'</nav>')
    scripts = f'<script src="/assets/track.js?v={av("track.js")}" defer></script>'
    if has_form:
        scripts += f'\n<script src="/assets/qform.js?v={av("qform.js")}" defer></script>'
    return f"""<!DOCTYPE html>
<html lang="nl" dir="ltr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  {head_meta}
  <link rel="icon" href="/icon.png" type="image/png" sizes="any" />
  <link rel="apple-touch-icon" href="/icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{BASE + "/" if notfound else url}" />
  <meta property="og:locale" content="nl_NL" />
  <meta property="og:site_name" content="AlleKlussers" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{BASE}/img/hero.jpg" />
  <meta property="og:image:alt" content="Elektricien van AlleKlussers aan het werk" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="theme-color" content="#0c0c0d" />
{ld}  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300;1,9..144,400&family=Manrope:wght@400;500;600;700;800&display=swap" onload="this.onload=null;this.rel='stylesheet'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300;1,9..144,400&family=Manrope:wght@400;500;600;700;800&display=swap" /></noscript>
  <link rel="stylesheet" href="/assets/site.css?v={av("site.css")}" />
  <link rel="stylesheet" href="/assets/seo.css?v={av("seo.css")}" />
</head>
<body class="seo">

{sprite_svg}

<a class="skip" href="#main">Naar de inhoud</a>

<div class="topbar">
  <div class="wrap">
    <div class="topbar__group">
      <span class="topbar__item"><span class="dot dot--pulse" aria-hidden="true"></span><span>Spoed 24/7 bereikbaar</span></span>
      <span class="topbar__item topbar__hide-sm">Verzekerde vakmensen</span>
      <span class="topbar__item topbar__hide-sm">Werken volgens NEN 1010</span>
    </div>
    <div class="topbar__group">
      <a href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="topbar">WhatsApp {PHONE_DISPLAY}</a>
      <a class="topbar__hide-sm" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </div>
</div>

<header class="header" id="header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="AlleKlussers — Home">
      <img src="/img/logo-dark.png" alt="AlleKlussers" width="360" height="90" />
    </a>
    <nav class="nav" aria-label="Hoofdmenu">
      <a class="nav__link" href="/">Home</a>
      <a class="nav__link" href="/elektricien-rotterdam/">Diensten</a>
      <a class="nav__link" href="/#references">Projecten</a>
      <a class="nav__link" href="/#about">Over ons</a>
      <a class="nav__link" href="{quote}">Contact</a>
    </nav>
    <div class="header__actions">
      <a class="btn btn--ink btn--sm header__cta" href="{quote}">Offerte aanvragen</a>
      <a class="btn btn--ink btn--sm header__wa" href="{wa}" data-cta="header" target="_blank" rel="noopener noreferrer">{icon("i-wa", 16)}WhatsApp</a>
    </div>
  </div>
</header>

<main id="main" tabindex="-1">

  <div class="page-head on-dark">
    <div class="wrap">
      <nav class="crumbs" aria-label="Kruimelpad">{crumbs}</nav>
      <p class="eyebrow eyebrow--dash" style="margin-top: 28px">{p["eyebrow"]}</p>
      <h1 class="h-page">{p["h1"]}</h1>
      <p class="lede">{p["lede"]}</p>
      <div class="seo-actions">
        {hero_actions}
      </div>
{hint_buddy}
    </div>
  </div>

  <section class="section">
    <div class="wrap seo-body">
      <div class="prose">
{body}
      </div>
      <aside class="seo-card" aria-label="Contact">
        <h2>Offerte of advies <em>nodig?</em></h2>
        <p>Stuur een berichtje met wat er moet gebeuren, eventueel met een foto. U krijgt binnen 24 uur een prijs.</p>
        <p class="seo-card__spoed">Spoed? <a href="tel:{PHONE_TEL}" data-cta="card">Bel direct {PHONE_DISPLAY}</a></p>
        <a class="btn btn--amber btn--block" href="{wa}" data-cta="card" target="_blank" rel="noopener noreferrer">{icon("i-wa")}WhatsApp ons</a>
        <a class="btn btn--ghost btn--block" href="mailto:{EMAIL}" data-cta="card">{icon("i-mail")}{EMAIL}</a>
        <ul>
          <li>{icon("i-tag")}Duidelijke prijs vooraf</li>
          <li>{icon("i-clock")}Offerte binnen 24 uur</li>
          <li>{icon("i-shield")}Verzekerd, volgens NEN 1010</li>
        </ul>
      </aside>
    </div>
  </section>
{form_section}
{faq_section}
{extra}
  <section class="section section--dark on-dark">
    <div class="wrap seo-cta">
      <h2 class="h-section">Elektra geregeld, <em>zonder gedoe.</em></h2>
      <div class="seo-actions" style="margin-top: 0">
        <a class="btn btn--amber" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="bottom">{icon("i-wa")}WhatsApp ons</a>
        <a class="btn btn--ghost" href="{quote}">Offerte aanvragen {icon("i-arrow", 16)}</a>
      </div>
    </div>
  </section>

</main>

<footer class="footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <img src="/img/logo-light.png" alt="AlleKlussers" width="360" height="90" loading="lazy" />
      <p>Storingen, groepenkasten, verlichting, bedrading en veilige installaties — snel, veilig en netjes afgewerkt.</p>
    </div>
    <nav aria-labelledby="f-svc">
      <h2 id="f-svc">Diensten in Rotterdam</h2>
      <ul>{footer_services()}</ul>
    </nav>
    <nav aria-labelledby="f-co">
      <h2 id="f-co">Bedrijf</h2>
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/#references">Projecten</a></li>
        <li><a href="/#about">Over ons</a></li>
        <li><a href="/#contact">Contact</a></li>
        <li><a href="/privacy/">Privacyverklaring</a></li>
        <li><a href="#cookies" data-consent-open>Cookie-instellingen</a></li>
      </ul>
    </nav>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="footer">WhatsApp {PHONE_DISPLAY}</a></li>
        <li><a href="tel:{PHONE_TEL}" data-cta="footer">Spoed, bel: {PHONE_DISPLAY}</a></li>
        <li><address class="address">{ADDRESS_HTML}</address></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <span>© {datetime.date.today().year} AlleKlussers · Onderdeel van Boss Tech VOF</span>
    <span>KvK 99149680 · BTW NL868827885B01</span>
  </div>
</footer>

<a class="fab" href="{wa}" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp" data-cta="fab">{icon("i-wa", 28)}</a>

{mbar}

{scripts}

</body>
</html>
"""


def main():
    svg = sprite()
    today = datetime.date.today().isoformat()
    # Keep each page's previous <lastmod> unless its HTML really changed, so
    # Google can trust the dates instead of seeing every page "new" each run.
    old_lastmod = {}
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(sm_path):
        for loc, mod in re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", open(sm_path).read()):
            old_lastmod[loc] = mod
    lastmod = {f"{BASE}/": old_lastmod.get(f"{BASE}/", today)}
    for p in ALL_PAGES:
        d = os.path.join(ROOT, p["slug"])
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "index.html")
        new = page(p, svg)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        url = f"{BASE}/{p['slug']}/"
        lastmod[url] = old_lastmod.get(url, today) if old == new else today
        if old != new:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            print("wrote", f"/{p['slug']}/")

    # Custom 404 (Vercel serves /404.html for unknown URLs). Not in the sitemap.
    nf = page(NOT_FOUND, svg)
    nf_path = os.path.join(ROOT, "404.html")
    if not os.path.exists(nf_path) or open(nf_path, encoding="utf-8").read() != nf:
        open(nf_path, "w", encoding="utf-8").write(nf)
        print("wrote /404.html")

    stamp_index()

    urls = [f"{BASE}/"] + [f"{BASE}/{p['slug']}/" for p in ALL_PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{lastmod[u]}</lastmod></url>")
    sm.append("</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm))
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    print("wrote /sitemap.xml and /robots.txt")
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(llms_txt())
    print("wrote /llms.txt")


NOT_FOUND = {
    "slug": "404",
    "notfound": True,
    "plain": True,
    "short": "Pagina niet gevonden",
    "title": "Pagina niet gevonden | AlleKlussers",
    "desc": "Deze pagina bestaat niet (meer). Bekijk onze diensten of stuur ons direct een bericht.",
    "eyebrow": "Foutmelding 404",
    "h1": "Deze pagina <em>bestaat niet.</em>",
    "lede": "Misschien is de link verouderd of zit er een typfout in. Geen probleem: hieronder vindt u al onze diensten. Of stuur ons direct een WhatsApp, dan helpen we u verder.",
    "body": """
<h2>Waar bent u <em>naar op zoek?</em></h2>
<p>Kies hieronder het soort werk, of ga naar de <a href="/">homepage</a> of het <a href="/elektricien-rotterdam/">overzicht van alle diensten</a>.</p>
{tiles}
<h2>Werkgebied</h2>
<p>We werken in heel Rotterdam en de gemeenten eromheen.</p>
{areas}
""",
    "faq": [],
}


def stamp_index():
    """Put the current asset hashes in index.html's ?v= query strings."""
    path = os.path.join(ROOT, "index.html")
    src = open(path, encoding="utf-8").read()
    new = re.sub(r'(assets/([A-Za-z0-9_.-]+\.(?:js|css)))\?v=[^"\']*',
                 lambda m: f"{m.group(1)}?v={av(m.group(2))}", src)
    if new != src:
        open(path, "w", encoding="utf-8").write(new)
        print("stamped asset versions in /index.html")


def llms_txt():
    """Plain overview for AI assistants (llmstxt.org format), built from the same page list."""
    lines = [
        "# AlleKlussers",
        "",
        "> Elektricien in Rotterdam en omgeving (Boss Tech VOF, Walravenstraat 17, 3074 NL Rotterdam). "
        "Alleen elektra: storingen, groepenkasten, verlichting, stopcontacten, bedrading, keuringen en laadpalen. "
        "Werken volgens NEN 1010, verzekerde vakmensen, spoed 24/7 bereikbaar (bellen of WhatsApp), offerte binnen 24 uur en een duidelijke prijs vooraf.",
        "",
        f"Contact: WhatsApp {PHONE_DISPLAY}, {EMAIL}. Werkgebied: Rotterdam, " + ", ".join(AREAS_REGION) + ".",
        "",
        "## Diensten",
        "",
    ]
    for p in PAGES:
        if p.get("hub"):
            lines.append(f"- [{p['short']}]({BASE}/{p['slug']}/): overzicht van alle diensten en het werkgebied.")
        else:
            lines.append(f"- [{p['short']}]({BASE}/{p['slug']}/): {p['sub']}")
    lines += ["", "## Werkgebied", ""]
    for p in CITY_PAGES:
        lines.append(f"- [{p['short']}]({BASE}/{p['slug']}/): elektricien in {p['city']} en omgeving.")
    lines += ["", "## Overig", "", f"- [Homepage]({BASE}/): offerte aanvragen, projecten en over ons."]
    for p in INFO_PAGES:
        lines.append(f"- [{p['short']}]({BASE}/{p['slug']}/): {p['desc']}")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
