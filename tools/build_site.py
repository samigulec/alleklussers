#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the homepage, /projecten/, /over-ons/ and /contact/ in every language.

    python3 tools/seo_pages.py      (runs this too)

Sources:
  tools/templates/shell.html   header, footer, menus, form templates (shared)
  tools/templates/<page>.html  the page body
  tools/i18n.json              all interface text, {key: {nl, en, tr, ar, pl, de}}

Every element with data-i18n="key" gets the text of that key in the page's
language; data-i18n-attr="attr:key,..." does the same for attributes. Links
are written as {{url:<page>}} or {{url:svc:<landing slug>}} (plain href="/<slug>/"
to a landing page works too) and resolve to that page in the same language,
or to the Dutch page while a translation does not exist yet.

Each language has its own URL (/, /en/, /tr/, ...) with hreflang links, so
Google indexes every language separately. There is no language switching in
the browser any more: the language menu links to the other language's page.
"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.alleklussers.nl"
LANGS = ["nl", "en", "tr", "ar", "pl", "de"]
RTL = {"ar"}
LANG_NAMES = {"nl": "Nederlands", "en": "English", "tr": "Türkçe", "ar": "العربية", "pl": "Polski", "de": "Deutsch"}
OG_LOCALE = {"nl": "nl_NL", "en": "en_GB", "tr": "tr_TR", "ar": "ar", "pl": "pl_PL", "de": "de_DE"}

# Page id -> path per language
CORE = {
    "home":      {"nl": "/", "en": "/en/", "tr": "/tr/", "ar": "/ar/", "pl": "/pl/", "de": "/de/"},
    "projecten": {"nl": "/projecten/", "en": "/en/projects/", "tr": "/tr/projeler/", "ar": "/ar/projects/",
                  "pl": "/pl/projekty/", "de": "/de/projekte/"},
    "over-ons":  {"nl": "/over-ons/", "en": "/en/about/", "tr": "/tr/hakkimizda/", "ar": "/ar/about/",
                  "pl": "/pl/o-nas/", "de": "/de/ueber-uns/"},
    "contact":   {"nl": "/contact/", "en": "/en/contact/", "tr": "/tr/iletisim/", "ar": "/ar/contact/",
                  "pl": "/pl/kontakt/", "de": "/de/kontakt/"},
}
META = {"home": "meta.home", "projecten": "meta.proj", "over-ons": "meta.about", "contact": "meta.contact"}
SCHEMA_TYPE = {"projecten": "CollectionPage", "over-ons": "AboutPage", "contact": "ContactPage"}
CRUMB = {"projecten": "nav.projects", "over-ons": "nav.about", "contact": "nav.contact"}

# Keys site.js needs at run time (subject chips of the WhatsApp card)
JS_KEYS = ["svc.1", "svc.2", "svc.3", "svc.4", "svc.5", "svc.6", "svc.7", "form.other"]


def load_i18n():
    with open(os.path.join(ROOT, "tools", "i18n.json"), encoding="utf-8") as f:
        return json.load(f)


def landing_paths():
    """{dutch slug: {lang: path}} for landing pages; translations add their language."""
    import sys
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from seo_content import CITY_PAGES, INFO_PAGES, PAGES
    out = {p["slug"]: {"nl": f"/{p['slug']}/"} for p in PAGES + CITY_PAGES + INFO_PAGES}
    from seo_pages import load_translations
    for lang, pages in load_translations().items():
        for nl_slug, p in pages.items():
            out[nl_slug][lang] = f"/{lang}/{p['slug']}/"
    return out


# ---------------------------------------------------------------- i18n in HTML
TAG_RE = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)\b([^>]*?)\sdata-i18n="([^"]+)"([^>]*)>')


def _close_of(s, name, start):
    """Index of the closing tag that matches the element opened just before `start`."""
    depth = 1
    pat = re.compile(r'<(/?)%s\b[^>]*?(/?)>' % name)
    for m in pat.finditer(s, start):
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.start()
        elif not m.group(2):
            depth += 1
    raise ValueError("unclosed <%s>" % name)


def apply_i18n(s, T, lang):
    def val(k):
        if k not in T:
            raise KeyError("i18n key missing: " + k)
        return T[k][lang]
    # innerHTML, last element first so earlier offsets stay valid
    for m in reversed(list(TAG_RE.finditer(s))):
        name, key = m.group(1), m.group(3)
        end = _close_of(s, name, m.end())
        s = s[:m.end()] + val(key) + s[end:]

    def attrs(m):
        tag = m.group(0)
        for pair in m.group(1).split(","):
            a, k = pair.split(":")
            v = html.escape(val(k), quote=True)
            if re.search(r'\s%s="[^"]*"' % re.escape(a), tag):
                tag = re.sub(r'(\s%s=)"[^"]*"' % re.escape(a), lambda mm: mm.group(1) + '"' + v + '"', tag, count=1)
            else:
                tag = tag[:-1].rstrip("/").rstrip() + ' %s="%s"' % (a, v) + (" />" if tag.endswith("/>") else ">")
        return tag
    s = re.sub(r'<[^<>]*\sdata-i18n-attr="([^"]+)"[^<>]*>', attrs, s)
    return s


# ---------------------------------------------------------------- blocks of the homepage on every page
# Header, phone menu, reviews, quote block, footer, round buttons and icons have ONE source: tools/templates/home-nieuw.html.
# Every other page takes them from there, so the pages cannot grow apart again (owner, 2 January 2027: all pages must look
# like the same site). Change such a block only in home-nieuw.html.
BLOKKEN = {
    "kop": r'<div class="boven donker">.*?</header>',
    "menu": r'<div class="mobile-menu" id="mobile-menu">.*?</div></div>',
    "feiten": r'<ul class="held__feiten">.*?</ul>',
    "stempel": r'<p class="held__stempel">.*?</p>',
    "reviews": r'<section class="zand" id="reviews".*?</section>',
    "offerte": r'<section class="donker" id="offerte".*?</section>',
    "voet": r'<footer class="voet donker">.*?</footer>',
    "hulp": r'<nav class="hulp" id="hulp".*?</nav>',
}


def home_bron():
    return open(os.path.join(ROOT, "tools", "templates", "home-nieuw.html"), encoding="utf-8").read()


def blok(naam):
    """A block of the homepage, still with its data-i18n keys."""
    gevonden = re.findall(BLOKKEN[naam], home_bron(), re.S)
    if len(gevonden) != 1:
        raise ValueError(f"homepage block {naam}: found {len(gevonden)} times")
    return gevonden[0]


def home_iconen():
    """The small icons (u-*) and the stars of the homepage."""
    return "\n".join(m.group(0) for m in re.finditer(r'<linearGradient id="g80".*?</linearGradient>|<symbol id="(?:u-[a-z]+|sterren)".*?</symbol>', home_bron(), re.S))


def snoei(s):
    """Keep only the icons that this page uses."""
    gebruikt = set(re.findall(r'href="#([a-z0-9-]+)"', s))
    s = re.sub(r'\s*<symbol id="([a-z0-9-]+)".*?</symbol>', lambda m: m.group(0) if m.group(1) in gebruikt else "", s, flags=re.S)
    return s if "url(#g80)" in s else re.sub(r'<linearGradient id="g80".*?</linearGradient>\n?', "", s, flags=re.S)


_AF = {}


def blok_af(naam, lang, T, landing):
    """The same block ready for a service page: texts and links in this language, without the keys."""
    if (naam, lang) not in _AF:
        s = resolve_links(apply_i18n(blok(naam), T, lang), lang, landing)
        s = re.sub(r'\sdata-i18n(?:-attr)?="[^"]*"', "", s)
        s = re.sub(r"(<span data-year>)\d{4}", lambda m: m.group(1) + str(datetime.date.today().year), s)
        _AF[naam, lang] = s
    return _AF[naam, lang]


# ---------------------------------------------------------------- pages
def page_url(pid, lang):
    return CORE[pid][lang]


def build_head(pid, lang, T, av):
    m = META[pid]
    title = html.escape(T[m + ".title"][lang])
    desc = html.escape(T[m + ".desc"][lang])
    url = BASE + page_url(pid, lang)
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{BASE}{page_url(pid, l)}" />' for l in LANGS)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{BASE}{page_url(pid, "nl")}" />'
    og_alt = "\n".join(f'  <meta property="og:locale:alternate" content="{OG_LOCALE[l]}" />' for l in LANGS if l != lang)
    return f"""  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
{alts}
  <script>document.documentElement.classList.add('js');</script>

  <link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />

  <meta property="og:type" content="website" />
  <meta property="og:url" content="{url}" />
  <meta property="og:locale" content="{OG_LOCALE[lang]}" />
{og_alt}
  <meta property="og:site_name" content="AlleKlussers" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{BASE}/img/hero.jpg" />
  <meta name="twitter:card" content="summary_large_image" />

  <script type="application/ld+json">
{json_ld(pid, lang, T)}
  </script>""" + (f"""
  <link rel="preload" as="style" href="/assets/fonts-ar.css?v={av('fonts-ar.css')}" onload="this.onload=null;this.rel='stylesheet'" />""" if lang in RTL else "")


def home_faq(lang):
    """FAQ section of the homepage; Dutch only for now."""
    if lang != "nl":
        return ""
    return open(os.path.join(ROOT, "tools", "templates", "home-faq-nl.html"), encoding="utf-8").read()


def home_faq_items(lang, T):
    """Return list of (question, answer_html) pairs for the homepage in any language."""
    if lang == "nl":
        return re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", home_faq("nl"), re.S)
    return [(T[f"h.faq.q{i}"][lang], T[f"h.faq.a{i}"][lang])
            for i in range(1, 7) if f"h.faq.q{i}" in T and f"h.faq.a{i}" in T]


def home_faq_nieuw(lang, T):
    """Styled FAQ section for home-nieuw.html across all 6 languages."""
    qa = home_faq_items(lang, T)
    if not qa:
        return ""
    items = "\n".join(
        f'      <details><summary>{q}<svg class="ic" width="26" height="26" aria-hidden="true"><use href="#u-plus"/></svg></summary><p>{a}</p></details>'
        for q, a in qa
    )
    return f"""
  <!-- Vragen (NL: tools/templates/home-faq-nl.html, overige talen: tools/i18n.json h.faq.*) -->
  <section class="w deel deel--vragen" id="faq" aria-labelledby="home-faq">
    <div class="vragen__kop"><h2 class="kop2" id="home-faq" data-i18n="h.faq.title">Veelgestelde <em>vragen.</em></h2><p class="niet-tel" data-i18n="h.faq.sub">Staat uw vraag er niet bij? Bel gerust.</p><a class="knop knop--zwart breed" href="tel:+31685484000" data-cta="faq"><svg class="ic" width="22" height="22" aria-hidden="true"><use href="#u-bel"/></svg><bdi dir="ltr">06&nbsp;8548&nbsp;4000</bdi></a><div class="volg breed"><span data-i18n="h.volgTips">Handige tips over elektra? Volg ons.</span><ul><li><a href="https://www.instagram.com/alleklussers/" target="_blank" rel="noopener noreferrer"><svg class="ic" width="20" height="20" aria-hidden="true"><use href="#u-ig"/></svg>Instagram</a></li><li><a href="https://www.facebook.com/alleklussers" target="_blank" rel="noopener noreferrer"><svg class="ic" width="20" height="20" aria-hidden="true"><use href="#u-fb"/></svg>Facebook</a></li><li><a href="https://www.tiktok.com/@alleklussersnl" target="_blank" rel="noopener noreferrer"><svg class="ic" width="20" height="20" aria-hidden="true"><use href="#u-tt"/></svg>TikTok</a></li></ul></div></div>
    <div class="vragen">
{items}
    </div>
  </section>
"""


def home_fonts(lang):
    if lang in RTL:
        return ""
    return (
        '  <link rel="preload" as="font" type="font/woff2" href="/fonts/manrope-normal-latin.woff2" crossorigin />'
    )


def home_faq_schema(lang, T):
    """FAQPage schema on the Dutch homepage only, as on the live site. The other languages show the questions without schema."""
    if lang != "nl":
        return []
    qa = home_faq_items(lang, T)
    return [{"@type": "FAQPage", "@id": f"{BASE}{page_url('home', lang)}#faq", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q),
         "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in qa]}] if qa else []


def json_ld(pid, lang, T):
    business = {
        "@type": "Electrician",
        "@id": f"{BASE}/#business",
        "name": "AlleKlussers",
        "url": f"{BASE}/",
        "logo": f"{BASE}/logo.png",
        "image": f"{BASE}/img/hero.jpg",
        "description": T["meta.home.desc"][lang],
        "hasMap": "https://maps.google.com/?cid=4191167344034971887",
        "sameAs": ["https://maps.google.com/?cid=4191167344034971887", "https://www.facebook.com/alleklussers",
                   "https://www.instagram.com/alleklussers/", "https://www.tiktok.com/@alleklussersnl",
                   "https://nl.nextdoor.com/page/alleklussers-rotterdam-zh/",
                   "https://www.goudengids.nl/nl/bedrijf/Rotterdam/L530859875/AlleKlussers/",
                   "https://www.cylex.nl/bedrijf/alleklussers-14017348.html",
                   "https://gekeurdevakman.nl/klusserprofiel/alleklussers/"],
        "telephone": "+31 6 8548 4000",
        "email": "alleklussers@gmail.com",
        "knowsLanguage": LANGS,
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                       "opens": "00:00", "closes": "23:59"}],
        "areaServed": ["Rotterdam", "Schiedam", "Vlaardingen", "Capelle aan den IJssel", "Barendrecht", "Ridderkerk",
                       "Krimpen aan den IJssel", "Albrandswaard", "Delft", "Dordrecht", "Spijkenisse", "Maassluis",
                       "Lansingerland", "Nieuwerkerk aan den IJssel"],
        "address": {"@type": "PostalAddress", "streetAddress": "2e Pioenstraat 5", "postalCode": "3073 EM",
                    "addressLocality": "Rotterdam", "addressRegion": "Zuid-Holland", "addressCountry": "NL"},
        "parentOrganization": {"@type": "Organization", "name": "Boss Tech VOF", "identifier": "KvK 99149680",
                               "vatID": "NL868827885B01"},
    }
    url = BASE + page_url(pid, lang)
    if pid == "home":
        graph = [business, {"@type": "WebSite", "url": url, "name": "AlleKlussers", "inLanguage": lang,
                            "publisher": {"@id": f"{BASE}/#business"}}] + home_faq_schema(lang, T)
    else:
        graph = [business,
                 {"@type": SCHEMA_TYPE[pid], "url": url, "name": T[META[pid] + ".title"][lang],
                  "description": T[META[pid] + ".desc"][lang], "inLanguage": lang,
                  "publisher": {"@id": f"{BASE}/#business"}},
                 {"@type": "BreadcrumbList", "itemListElement": [
                     {"@type": "ListItem", "position": 1, "name": T["nav.home"][lang], "item": BASE + page_url("home", lang)},
                     {"@type": "ListItem", "position": 2, "name": T[CRUMB[pid]][lang], "item": url}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def lang_menu(pid, lang):
    rows = []
    for l in LANGS:
        cur = ' aria-current="true"' if l == lang else ""
        rows.append(f'          <a role="menuitem" href="{page_url(pid, l)}" hreflang="{l}" lang="{l}"{cur}>'
                    f'<span>{l.upper()}</span>{LANG_NAMES[l]}</a>')
    return "\n".join(rows)


def runtime(pid, lang, T, landing):
    """Inline script: strings for the form, other-language pages, legacy hash links."""
    data = {
        "lang": lang,
        "t": {k: T[k][lang] for k in JS_KEYS},
        # other language versions of this page, offered to visitors whose browser uses that language
        "alt": {l: {"url": page_url(pid, l), "text": T["lang.offer"][l], "btn": T["lang.offerBtn"][l]} for l in LANGS},
    }
    if pid == "home":
        # old one-page links (/#about etc.) -> the new pages
        data["hash"] = {"services": resolve_svc("elektricien-rotterdam", lang, landing),
                        "references": page_url("projecten", lang), "about": page_url("over-ons", lang),
                        "contact": page_url("contact", lang)}
    return "<script>window.AK=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";</script>"


def resolve_svc(slug, lang, landing):
    paths = landing.get(slug)
    if not paths:
        return f"/{slug}/"
    return paths.get(lang, paths["nl"])


def resolve_links(s, lang, landing):
    s = re.sub(r"\{\{url:svc:([a-z0-9-]+)\}\}", lambda m: resolve_svc(m.group(1), lang, landing), s)
    s = re.sub(r"\{\{url:([a-z-]+)\}\}", lambda m: page_url(m.group(1), lang), s)
    # plain links to landing pages -> same page in this language when it exists
    s = re.sub(r'href="/([a-z0-9-]+)/(#[^"]*)?"',
               lambda m: f'href="{resolve_svc(m.group(1), lang, landing)}{m.group(2) or ""}"' if m.group(1) in landing else m.group(0), s)
    return s


def render(pid, lang, T, landing, av):
    if pid == "home":
        s = open(os.path.join(ROOT, "tools", "templates", "home-nieuw.html"), encoding="utf-8").read()
        s = s.replace("{{HOMEFAQ}}", home_faq_nieuw(lang, T))
        s = s.replace("{{HOMEFONTS}}", home_fonts(lang))
    else:
        shell = open(os.path.join(ROOT, "tools", "templates", "shell.html"), encoding="utf-8").read()
        body = open(os.path.join(ROOT, "tools", "templates", f"{pid}.html"), encoding="utf-8").read()
        s = shell.replace("{{BODY}}", body.rstrip("\n"))
        for naam in BLOKKEN:
            s = s.replace("{{BLOK:%s}}" % naam, blok(naam))
        # large photos: only the projects page opens them
        lichtbak = open(os.path.join(ROOT, "tools", "templates", "lichtbak.html"), encoding="utf-8").read() if "data-gallery" in body else ""
        s = s.replace("{{LICHTBAK}}\n", lichtbak + "\n" if lichtbak else "")
        s = s.replace("{{HOMEICONEN}}", home_iconen()).replace("{{HOMEFONTS}}", home_fonts(lang))
    s = apply_i18n(s, T, lang)
    s = s.replace("{{HEAD}}", build_head(pid, lang, T, av))
    s = s.replace("{{LANG}}", lang).replace("{{DIR}}", "rtl" if lang in RTL else "ltr")
    s = s.replace("{{LANGCODE}}", lang.upper()).replace("{{LANGMENU}}", lang_menu(pid, lang))
    s = s.replace("{{I18N}}", runtime(pid, lang, T, landing))
    s = re.sub(r"(<span data-year>)\d{4}", lambda m: m.group(1) + str(datetime.date.today().year), s)
    s = resolve_links(s, lang, landing)
    # mark the current page in the main menu and the mobile menu
    here = page_url(pid, lang)
    s = s.replace(f'<a class="nav__link" href="{here}"', f'<a class="nav__link is-active" aria-current="page" href="{here}"', 1)
    mm = s.index('<div class="mobile-menu"')
    s = s[:mm] + s[mm:].replace(f'<a href="{here}">', f'<a class="is-active" aria-current="page" href="{here}">', 1)
    # cache-busting hashes on /assets/*
    s = re.sub(r'(/assets/([A-Za-z0-9_.-]+\.(?:js|css)))\?v=[^"\']*', lambda m: f"{m.group(1)}?v={av(m.group(2))}", s)
    left = re.findall(r"\{\{[^}]*\}\}", s)
    if left:
        raise ValueError(f"unresolved placeholders in {pid}/{lang}: {left[:5]}")
    return s if pid == "home" else snoei(s)


def out_path(pid, lang):
    p = page_url(pid, lang).strip("/")
    return os.path.join(ROOT, p, "index.html") if p else os.path.join(ROOT, "index.html")


def build(av):
    """Write every core page in every language. Returns {url: changed}."""
    T = load_i18n()
    # A translated landing page's own short name wins over pg.<slug>, so links to it read the same everywhere.
    from seo_pages import load_translations
    for lang, pages in load_translations().items():
        for nl_slug, p in pages.items():
            if "pg." + nl_slug in T:
                T["pg." + nl_slug][lang] = p["short"]
    landing = landing_paths()
    urls = {}
    for pid in CORE:
        for lang in LANGS:
            s = render(pid, lang, T, landing, av)
            path = out_path(pid, lang)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            if old != s:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(s)
                print("wrote", page_url(pid, lang))
            urls[BASE + page_url(pid, lang)] = old != s
    return urls


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from seo_pages import av as _av
    build(_av)
