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

BASE = "https://www.alleklussers.nl"
PHONE_DISPLAY = "+31 6 8548 4000"
# PHONE_DISPLAY is for schema and llms.txt; on the page people read the number the Dutch way.
PHONE_HTML = '<bdi dir="ltr">06&nbsp;8548&nbsp;4000</bdi>'  # <bdi> keeps digit order in RTL
PHONE_TEL = "+31685484000"
WA = "https://wa.me/31685484000"
EMAIL = "alleklussers@gmail.com"
ADDRESS_HTML = "2e Pioenstraat 5<br />3073 EM Rotterdam"


def av(name):
    """Cache-busting version for /assets/<name>: a hash of the file itself.

    /assets/* is served as immutable for a year (vercel.json), so the ?v= must
    change whenever the file changes. Hashing makes that automatic; main() also
    stamps the same hashes into index.html."""
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:10]

ICONS = ["i-wa", "i-arrow", "i-check", "i-tag", "i-chat", "i-shield", "i-clock", "i-pin", "i-mail", "i-phone", "i-bel", "i-globe", "i-caret", "i-star"]


def sprite():
    src = open(os.path.join(ROOT, "tools", "templates", "shell.html"), encoding="utf-8").read()
    out = []
    for m in re.finditer(r'<symbol id="([a-z0-9-]+)".*?</symbol>', src, re.S):
        sid = m.group(1)
        if sid in ICONS or sid.startswith("k-"):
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

# Service icon per page: the same drawings as on the homepage (symbols k-* in shell.html)
TILE_ICON = {"vonk": "storing", "kastje": "kast", "lampje": "licht", "dosie": "stopcontact",
             "stekkie": "bedrading", "schildje": "keuring", "laadie": "laadpaal"}


from seo_content import AREAS_REGION, AREAS_ROTTERDAM, CITY_PAGES, INFO_PAGES, PAGES, WA_TEXT  # noqa: E402
import doen  # noqa: E402

ALL_PAGES = PAGES + CITY_PAGES + INFO_PAGES
CITY_LINKS = {p["city"]: p["slug"] for p in CITY_PAGES}
LANGS = ["nl", "en", "tr", "ar", "pl", "de"]
RTL = {"ar"}
LANG_NAMES = {"nl": "Nederlands", "en": "English", "tr": "Türkçe", "ar": "العربية", "pl": "Polski", "de": "Deutsch"}
OG_LOCALE = {"nl": "nl_NL", "en": "en_GB", "tr": "tr_TR", "ar": "ar", "pl": "pl_PL", "de": "de_DE"}
# Fields a translation never changes: they are taken from the Dutch page.
INHERIT = ("char", "spoed", "hub", "city", "plain")


def _load_i18n():
    with open(os.path.join(ROOT, "tools", "i18n.json"), encoding="utf-8") as f:
        return json.load(f)


def load_translations():
    """{lang: {nl_slug: page}} from tools/content/<lang>/*.py (each defines PAGE with "nl_slug")."""
    out = {l: {} for l in LANGS[1:]}
    import importlib.util
    for lang in LANGS[1:]:
        d = os.path.join(ROOT, "tools", "content", lang)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".py") or fn.startswith("_"):
                continue
            # each language has its own _city.py: forget the one of the previous language first
            # (otherwise the town pages of every language get the English blocks)
            sys.modules.pop("_city", None)
            spec = importlib.util.spec_from_file_location(f"content_{lang}_{fn[:-3]}", os.path.join(d, fn))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            blok = sys.modules.get("_city")
            assert blok is None or os.path.dirname(os.path.abspath(blok.__file__)) == d, f"{lang}/{fn}: shared town texts of another language"
            p = mod.PAGE
            out[lang][p["nl_slug"]] = p
    return out


SITES = {}


class Site:
    """One language: its pages (Dutch where no translation exists yet), URLs and interface text."""

    def __init__(self, lang, T, translations):
        self.lang = lang
        self.T = T
        self.tr = translations.get(lang, {}) if lang != "nl" else {}
        self.all_tr = translations
        self.pages = [self.page(p) for p in PAGES]
        self.city_pages = [self.page(p) for p in CITY_PAGES]
        self.info_pages = [self.page(p) for p in INFO_PAGES]

    def t(self, key):
        return self.T[key][self.lang]

    def page(self, nl):
        """The page in this language: the Dutch dict with the translated fields on top."""
        if self.lang == "nl" or nl["slug"] not in self.tr:
            return dict(nl, nl_slug=nl["slug"], translated=self.lang == "nl")
        p = dict(self.tr[nl["slug"]])
        for k in INHERIT:
            if k in nl:
                p[k] = nl[k]
        p["translated"] = True
        return p

    def url(self, nl_slug, lang=None):
        lang = lang or self.lang
        if lang == "nl":
            return f"/{nl_slug}/"
        tr = self.all_tr.get(lang, {}).get(nl_slug)
        return f"/{lang}/{tr['slug']}/" if tr else f"/{nl_slug}/"

    def page_url(self, p):
        return self.url(p["nl_slug"])

    def core(self, pid, lang=None):
        import build_site
        return build_site.CORE[pid][lang or self.lang]

    def alternates(self, p):
        """{lang: url} for every language this page really exists in."""
        out = {"nl": f"/{p['nl_slug']}/"}
        for l in LANGS[1:]:
            if p["nl_slug"] in self.all_tr.get(l, {}):
                out[l] = self.url(p["nl_slug"], l)
        return out

    def resolve(self, s):
        """Links written with Dutch slugs (href="/groepenkast-vervangen-rotterdam/") -> this language."""
        if self.lang == "nl":
            return s
        known = {p["slug"] for p in ALL_PAGES}
        core_nl = {"/projecten/": "projecten", "/over-ons/": "over-ons", "/contact/": "contact"}

        def fix(m):
            path, rest = m.group(1), m.group(2) or ""
            if path == "/":
                return f'href="{self.core("home")}{rest}"'
            if path in core_nl:
                return f'href="{self.core(core_nl[path])}{rest}"'
            slug = path.strip("/")
            if slug in known:
                return f'href="{self.url(slug)}{rest}"'
            return m.group(0)
        return re.sub(r'href="(/[a-z0-9-]*/?)(#[^"]*)?"', fix, s)


# Photo beside the title (decorative, alt="", except our own projects): real project photos where they fit the subject
HERO_FOTO = {"kast": ("hero-v2-m", 960, 720), "werk": ("werk-v2-800", 800, 600), "man": ("overons-v2-800", 800, 600),
             "bad": ("projects/badkamer-1-800", 800, 600), "lamp": ("projects/eettafel-1-800", 800, 600)}
FOTO_PER_PAGINA = {
    "elektra-badkamer-rotterdam": "bad", "lampen-ophangen-rotterdam": "lamp", "elektricien-verhuurders-vve-rotterdam": "man",
    **{s: "werk" for s in ("stopcontact-plaatsen-rotterdam", "perilex-aansluiten-rotterdam", "inductiekookplaat-aansluiten-rotterdam",
                           "vrije-groep-stekkerbatterij-rotterdam", "bedrading-vervangen-rotterdam", "infraroodpanelen-aansluiten-rotterdam",
                           "warmtepomp-aansluiten-rotterdam", "laadpaal-installeren-rotterdam", "buitenverlichting-tuinstopcontact-rotterdam")},
}


HERO_ALT = {"bad": "alt.bath", "lamp": "alt.dine"}  # own projects: these get a description, the other photos are decoration


def hero_foto(p, t):
    if p.get("notfound") or p.get("nl_slug") == "privacy":
        return ""
    soort = FOTO_PER_PAGINA.get(p["nl_slug"], "man" if p.get("city") else "kast")
    naam, b, h = HERO_FOTO[soort]
    alt = html.escape(t(HERO_ALT[soort])) if soort in HERO_ALT else ""
    return (f'\n      <div class="kopfoto"><img src="/img/{naam}.webp" width="{b}" height="{h}" alt="{alt}" fetchpriority="high" /></div>')


def titel_klasse(h1):
    """One word of 16 letters or more (Aardlekschakelaar) does not fit a phone at full title size."""
    woorden = re.split(r"[\s-]+", html.unescape(strip_tags(h1)))
    return "h-page h-page--lang" if max(map(len, woorden)) >= 16 else "h-page"


def tiles(site, exclude=None):
    items = []
    for p in site.pages:
        if p.get("hub") or p.get("city") or p["nl_slug"] == exclude:
            continue
        items.append(
            f'<a class="tile" href="{site.page_url(p)}"><span class="tile__icon">'
            f'<svg width="32" height="32" aria-hidden="true"><use href="#k-{TILE_ICON[p["char"]]}"/></svg></span>'
            f'<span><strong>{p["short"]}</strong><span class="tile__sub">{p["sub"]}</span></span></a>')
    return '<div class="tiles">' + "".join(items) + "</div>"


def areas(site):
    lis = "".join(
        f'<li><a href="{site.url(CITY_LINKS[a])}">{a}</a></li>' if a in CITY_LINKS else f"<li>{a}</li>"
        for a in AREAS_ROTTERDAM + AREAS_REGION)
    return f'<ul class="areas">{lis}</ul>'


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


MAPS_URL = "https://maps.google.com/?cid=4191167344034971887"
SAME_AS = [
    MAPS_URL,
    "https://www.facebook.com/alleklussers",
    "https://www.instagram.com/alleklussers/",
    "https://www.tiktok.com/@alleklussersnl",
    "https://nl.nextdoor.com/page/alleklussers-rotterdam-zh/",
    "https://www.goudengids.nl/nl/bedrijf/Rotterdam/L530859875/AlleKlussers/",
    "https://www.cylex.nl/bedrijf/alleklussers-14017348.html",
    "https://gekeurdevakman.nl/klusserprofiel/alleklussers/",
]


def jsonld(p, site):
    url = f"{BASE}{site.page_url(p)}"
    business = {
        "@type": "Electrician",
        "@id": f"{BASE}/#business",
        "name": "AlleKlussers",
        "url": f"{BASE}/",
        "logo": f"{BASE}/logo.png",
        "image": f"{BASE}/img/hero.jpg",
        "telephone": PHONE_DISPLAY,
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "2e Pioenstraat 5", "postalCode": "3073 EM",
                    "addressLocality": "Rotterdam", "addressRegion": "Zuid-Holland", "addressCountry": "NL"},
        "areaServed": [{"@type": "City", "name": n} for n in ["Rotterdam"] + AREAS_REGION + LLMS_AREAS_EXTRA],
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
    if site.lang != "nl":
        graph[-1]["inLanguage"] = site.lang
    if p["faq"]:
        graph.append({
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
        })
    crumbs = [(site.t("nav.home"), f"{BASE}{site.core('home')}")]
    if not p.get("hub") and not p.get("city") and not p.get("plain"):
        hub = site.pages[0]
        crumbs.append((hub["short"], f"{BASE}{site.page_url(hub)}"))
    crumbs.append((p["short"], url))
    graph.append({
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                            for i, (n, u) in enumerate(crumbs)],
    })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def footer_services(site):
    return "".join(f'<li><a href="{site.page_url(p)}">{p["short"]}</a></li>' for p in site.pages)


def wa_link(p):
    text = p.get("wa") or WA_TEXT.get(p["slug"])
    if not text:
        return WA
    return WA + "?text=" + urllib.parse.quote(text)


def quote_section(p, site):
    """Quote request via WhatsApp on the page itself (owner, 28 Dec 2026).

    Shows the message that is ready in WhatsApp: the same one the other WhatsApp buttons of this page use."""
    t = site.t
    msg = (p.get("wa") or WA_TEXT.get(p["slug"]) or "").strip()
    link = wa_link(p)
    if not msg:  # a page without its own text gets the general one
        link = t("wa.href")
        msg = urllib.parse.unquote(link.split("text=")[1]).strip()
    if msg.endswith(":"):  # the visitor finishes this one
        msg += " …"
    return f"""
  <section class="section section--dark on-dark" id="offerte" aria-labelledby="offerte-title">
    <div class="wrap contact">
      <div>
        <p class="eyebrow">{t("cta.quote")}</p>
        <h2 class="h-section" id="offerte-title">{t("contact.title")}</h2>
        <p class="lede">{t("lp.formLede")}</p>
      </div>
      <div class="qform">
        <p class="qform__bericht">{html.escape(msg)}</p>
        <a class="btn btn--wa" href="{link}" data-cta="contact" target="_blank" rel="noopener noreferrer">{icon("i-wa", 22)}<span>{t("h.wa")}</span></a>
        <p class="qform__uitleg">{t("h.waUitleg")}</p>
        <div class="qform__bel">
          <p>{t("lp.liever")}</p>
          <a class="btn btn--line" href="tel:{PHONE_TEL}" data-cta="contact">{icon("i-bel", 20)}{PHONE_HTML}</a>
        </div>
        <p class="qform__zeker"><span>{t("h.sure1")}</span> <span>{t("h.sure2")}</span></p>
      </div>
    </div>
  </section>"""


# Sources stay on the page, but folded: a customer wants to know what we do, not where a figure comes from.
BRON = re.compile(r'<div class="note-box"><p><strong>((?:Bron|Bronnen|Sources?|Quellen?|Kaynak(?:lar)?|Źródł[oa]|المصدر|المصادر)(?![\w])[^<]*)</strong>(.*?)</p></div>', re.S)


def bronnen_dicht(body):
    return BRON.sub(lambda m: f'<details class="bronnen"><summary>{m[1].strip().rstrip(":")}</summary><p>{m[2].strip()}</p></details>', body)


WAARSCHUWING = re.compile(r'\s*(<div class="note-box">.*?</div>)\s*', re.S)


def intro(p, site, body):
    """(block, body): straight under the title what we do, then what you can count on, with one real review.

    Owner, 28 Dec 2026: people must see at once that we repair, replace and install; trust comes first;
    simple enough for older visitors. A page about faults keeps its danger note (112) as the very first thing."""
    rijen = doen.rijen(p)
    if not rijen:
        return "", body
    t, lang = site.t, site.lang
    let_op = ""
    if p.get("spoed"):
        m = WAARSCHUWING.match(body)
        if m:
            let_op, body = f"\n    {m[1]}", "\n" + body[m.end():]
    wat = "".join(f'<li><span class="doen__ic">{doen.ICOON[ic]}</span><div><strong>{x[lang][0]}</strong> <span>{x[lang][1]}</span></div></li>' for ic, x in rijen)
    k = doen.koop(p, lang)
    koop = f"""
      <p class="doen__koop">{doen.ICOON["tas"]}<span><strong>{k[0]}</strong> {k[1]}</span></p>""" if k else ""
    zeker = "".join(f'<li>{icon(ic, 24)}<div><strong>{kop}</strong> <span>{zin}</span></div></li>' for ic, kop, zin in (
        ("i-tag", t("lp.b1"), t("h.sure1")),
        ("i-clock", t("lp.z2"), t("lp.z2s")),
        ("i-shield", t("top.insured"), t("lp.z3s")),
        ("i-pin", t("lp.z4"), '<bdi dir="ltr">2e Pioenstraat 5, KvK 99149680</bdi>')))
    n = doen.REVIEW.get(p["nl_slug"], 1)
    ster = icon("i-star", 20) * 5
    return f"""
  <div class="intro">
    <div class="wrap">{let_op}
    <section class="doen" aria-labelledby="doen-title">
      <h2 id="doen-title">{t("lp.doen")}</h2>
      <ul>{wat}</ul>{koop}
    </section>
    <section class="zeker" aria-labelledby="zeker-title">
      <h2 id="zeker-title">{t("lp.zeker")}</h2>
      <ul>{zeker}</ul>
      <figure class="klant">
        <p class="klant__cijfer"><span class="klant__ster" aria-hidden="true">{ster}</span> <span><bdi dir="ltr"><b>{t("rev.num")} / 5</b></bdi> {t("h.google")}</span></p>
        <blockquote>{t(f"rev.{n}")}</blockquote>
        <figcaption>{REVIEW_NAMES[n - 1]} · {t("rev.src")}</figcaption>
        <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">{t("rev.google")}</a>
      </figure>
    </section>
    </div>
  </div>
""", body


REVIEW_PAGES = {"elektra-keuring-rotterdam", "groepenkast-vervangen-rotterdam", "groep-bijplaatsen-rotterdam"}
REVIEW_NAMES = ("Ruben", "Christian H.", "Brutus")


def reviews_section(p, site):
    """The three real Google reviews (same texts as the homepage, from i18n.json)."""
    if p["nl_slug"] not in REVIEW_PAGES:
        return ""
    t = site.t
    figs = "".join(
        f'<figure class="review{" review--dark" if n == 2 else ""}"><span class="review__tag">{t(f"rev.{n}.tag")}</span>'
        f'<blockquote>{t(f"rev.{n}")}</blockquote><figcaption>— {name} · {t("rev.src")}</figcaption></figure>'
        for n, name in enumerate(REVIEW_NAMES, 1))
    return f"""
  <section class="section" aria-labelledby="rev-title">
    <div class="wrap">
      <div class="section-head">
        <h2 class="h-section" id="rev-title">{t("rev.title")}</h2>
        <div class="rating"><strong><bdi dir="ltr">{t("rev.num")} / 5</bdi></strong> <a class="rating__link" href="https://maps.google.com/?cid=4191167344034971887" target="_blank" rel="noopener noreferrer">{t("rev.google")}</a></div>
      </div>
      <div class="reviews">{figs}</div>
    </div>
  </section>"""


def lang_menu(p, site):
    """No-JS language menu: the page in each language, else that language's homepage."""
    alts = site.alternates(p)
    rows = []
    for l in LANGS:
        href = alts.get(l) or site.core("home", l)
        cur = ' aria-current="true"' if l == site.lang else ""
        rows.append(f'<a href="{href}" hreflang="{l}" lang="{l}"{cur}><span>{l.upper()}</span>{LANG_NAMES[l]}</a>')
    return (f'<details class="lang lang--details"><summary class="lang__btn" aria-label="{site.lang.upper()}, {site.t("lp.lang")}">'
            f'{icon("i-globe", 16)}<span>{site.lang.upper()}</span>{icon("i-caret", 12)}</summary>'
            f'<div class="lang__menu">' + "".join(rows) + "</div></details>")


# Beeld op de dienstpagina. Gemaakt met AI, dus geen eigen klus: het bijschrift zegt dat erbij en noemt nooit een plaats of klant.
# Het woord AI moet zichtbaar bij het beeld blijven staan (AI-verordening art. 50 lid 4, geldt sinds 2 augustus 2026).
# Geen foto's uit het huis van een klant (eigenaar, 28 december 2026).
# (bestand zonder maat, breedte van de grote versie, kop van onderen geteld, na de eerste alinea van dat stuk of vóór de kop, {taal: (kop, zin, alt)})
VOORBEELD = {"nl": "Voorbeeld, gemaakt met AI", "en": "Example, made with AI", "de": "Beispiel, mit KI erstellt", "tr": "Örnek, yapay zekâ ile yapıldı", "pl": "Przykład, wykonany z pomocą AI", "ar": "مثال، صُنع بالذكاء الاصطناعي"}
BEELD = {
    "storing-elektra-rotterdam": ("voorbeeld-meterkast", 1320, 4, True, {
        "nl": ("Eén schakelaar staat omlaag", "Hier is groep 2 uitgevallen. De rest van het huis heeft nog stroom.",
               "Voorbeeld van een groepenkast: de schakelaar van groep 2 staat omlaag, de andere staan omhoog"),
        "en": ("One switch is down", "Here circuit 2 has tripped. The rest of the house still has power.",
               "Example of a fuse box: the switch of circuit 2 is down, the others are up"),
        "de": ("Ein Schalter steht unten", "Hier ist Stromkreis 2 ausgefallen. Der Rest des Hauses hat noch Strom.",
               "Beispiel für einen Sicherungskasten: Der Schalter von Stromkreis 2 steht unten, die anderen stehen oben"),
        "tr": ("Bir şalter aşağıda", "Burada 2 numaralı hat atmış. Evin geri kalanında elektrik var.",
               "Örnek sigorta panosu: 2 numaralı hattın şalteri aşağıda, diğerleri yukarıda"),
        "pl": ("Jeden wyłącznik jest w dole", "Tutaj wyłączył się obwód 2. Reszta domu nadal ma prąd.",
               "Przykładowa rozdzielnica: wyłącznik obwodu 2 jest w dole, pozostałe są w górze"),
        "ar": ("مفتاح واحد إلى الأسفل", "هنا انقطعت الدائرة 2، وما زالت الكهرباء تعمل في بقية المنزل.",
               "مثال على لوحة توزيع: مفتاح الدائرة 2 إلى الأسفل وبقية المفاتيح إلى الأعلى")}),
    "lampen-ophangen-rotterdam": ("voorbeeld-lamp", 1320, 4, False, {
        "nl": ("Strak tegen het plafond", "De kap sluit netjes aan en u ziet geen losse draden.",
               "Voorbeeld van een messing plafondlamp met drie matglazen bollen in een woonkamer"),
        "en": ("Flush against the ceiling", "The cover fits neatly and you see no loose wires.",
               "Example of a brass ceiling light with three frosted glass globes in a living room"),
        "de": ("Bündig an der Decke", "Die Abdeckung sitzt sauber an und Sie sehen keine losen Kabel.",
               "Beispiel für eine Deckenleuchte aus Messing mit drei Milchglaskugeln in einem Wohnzimmer"),
        "tr": ("Tavana tam oturmuş", "Kapak düzgün oturur, ortada kablo görünmez.",
               "Oturma odasında, üç buzlu cam küresi olan pirinç tavan lambası örneği"),
        "pl": ("Równo przy suficie", "Osłona dobrze przylega i nie widać luźnych przewodów.",
               "Przykładowa mosiężna lampa sufitowa z trzema kulami z mlecznego szkła w salonie"),
        "ar": ("ملاصق للسقف تماماً", "الغطاء مثبّت بإحكام ولا تظهر أي أسلاك.",
               "مثال على مصباح سقف نحاسي بثلاث كرات من الزجاج غير الشفاف في غرفة جلوس")}),
}


def beeld(p, lang, body):
    """Zet het beeld in alle talen op dezelfde plek: koppen worden van onderen geteld."""
    if p["nl_slug"] not in BEELD:
        return body
    naam, groot, plek, na_alinea, tekst = BEELD[p["nl_slug"]]
    kop, zin, alt = (html.escape(x) for x in tekst[lang])
    fig = (f'<figure class="werkfoto"><img src="/img/{naam}-660.webp" srcset="/img/{naam}-660.webp 660w, /img/{naam}-{groot}.webp {groot}w" '
           f'sizes="(max-width: 640px) 92vw, 440px" width="660" height="495" loading="lazy" alt="{alt}" />'
           f'<figcaption><span class="werkfoto__waar">{VOORBEELD[lang]}</span><strong class="werkfoto__kop">{kop}</strong><span class="werkfoto__zin">{zin}</span></figcaption></figure>\n\n')
    delen = re.split(r"(?=<h2)", body)
    if na_alinea:
        stuk = delen[-plek]; i = stuk.index("</p>") + 4
        delen[-plek] = stuk[:i] + "\n\n" + fig + stuk[i:].lstrip()
        return "".join(delen)
    return "".join(delen[:-plek]) + fig + "".join(delen[-plek:])


def page(p, sprite_svg, site=None):
    site = site or SITES["nl"]
    p = dict(p)
    p.setdefault("nl_slug", p["slug"])
    t = site.t
    lang = site.lang
    url = f"{BASE}{site.page_url(p)}"
    wa = html.escape(wa_link(p))
    body = site.resolve(p["body"].format(check=CHECK, tiles=tiles(site), areas=areas(site)))
    body = bronnen_dicht(beeld(p, lang, body))
    begin, body = intro(p, site, body)
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in p["faq"])

    home = site.core("home")
    crumbs = f'<a href="{home}">{t("nav.home")}</a> <span aria-hidden="true">/</span> '
    if not p.get("hub") and not p.get("city") and not p.get("plain"):
        hub = site.pages[0]
        crumbs += f'<a href="{site.page_url(hub)}">{hub["short"]}</a> <span aria-hidden="true">/</span> '
    crumbs += f'<span aria-current="page">{p["short"]}</span>'

    extra = ""
    if p.get("plain"):
        extra = ""
    elif p.get("city"):
        extra = f"""
  <section class="section">
    <div class="wrap prose">
      <h2>{t("lp.ourSvc")}</h2>
      {tiles(site)}
      <h2>{t("lp.nearby")}</h2>
      <p>{t("lp.areaText")}</p>
      {areas(site)}
    </div>
  </section>"""
    elif not p.get("hub"):
        extra = f"""
  <section class="section">
    <div class="wrap prose">
      <h2>{t("lp.other")}</h2>
      {tiles(site, exclude=p["nl_slug"])}
      <h2>{t("lp.area")}</h2>
      <p>{t("lp.areaText")}</p>
      {areas(site)}
    </div>
  </section>"""

    hint = "" if p.get("plain") else f'      <p class="seo-hint">{t("lp.hint")}</p>\n'
    foto = hero_foto(p, site.t)
    kaart_kop, kaart_tekst = ("lp.formSpoed", "lp.spoedText") if p.get("spoed") else ("lp.cardTitle", "lp.cardText")
    # Pages without the introduction (privacy, not found) keep the three promises in the side card
    plus_kaart = "" if begin else f"""        <ul>
          <li>{icon("i-tag", 24)}{t("lp.b1")}</li>
          <li>{icon("i-clock", 24)}{t("trust.reply24")}</li>
          <li>{icon("i-shield", 24)}{t("lp.b3")}</li>
        </ul>
"""
    faq_section = "" if not p["faq"] else f"""
  <section class="section section--sand">
    <div class="wrap prose vragenblok">
      <h2>{t("lp.faq")}</h2>
      <div class="faq">{faq}</div>
    </div>
  </section>"""
    title = html.escape(p["title"])
    desc = html.escape(p["desc"])
    notfound = p.get("notfound")
    has_form = p["nl_slug"] not in ("privacy",) and not notfound
    contact = site.core("contact")
    quote = "#offerte" if has_form else contact
    form_section = quote_section(p, site) if has_form else ""
    alt_links = ""
    if notfound:
        head_meta = '<meta name="robots" content="noindex" />'
        if lang == "nl":
            head_meta += NOT_FOUND_SWAP.replace("LANGS", "|".join(LANGS[1:]))
        ld = ""
    else:
        head_meta = f'<link rel="canonical" href="{url}" />'
        alts = site.alternates(p)
        if len(alts) > 1:
            alt_links = "".join(f'\n  <link rel="alternate" hreflang="{l}" href="{BASE}{u}" />' for l, u in alts.items())
            alt_links += f'\n  <link rel="alternate" hreflang="x-default" href="{BASE}{alts["nl"]}" />'
        ld = f'''  <script type="application/ld+json">
{jsonld(p, site)}
  </script>
'''
    call = f'{t("lp.call")}'
    bel = f'<span>{call}: {PHONE_HTML}</span>'
    # Calling first, WhatsApp next to it, like the homepage (owner, 22 Dec 2026)
    hero_actions = (f'<a class="btn btn--amber" href="tel:{PHONE_TEL}" data-cta="hero">{icon("i-bel")}{bel}</a>\n'
                    f'        <a class="btn btn--ghost" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="hero">{icon("i-wa")}WhatsApp</a>\n'
                    f'        <a class="btn btn--ghost" href="{quote}" data-cta="hero">{t("cta.quote")}</a>')
    dok = (f'<nav class="hulp" id="hulp" aria-label="{t("lp.quick")}">\n'
           f'  <a class="hulp__knop hulp__bel" href="tel:{PHONE_TEL}" data-cta="float" aria-label="{call}"><span class="hulp__ic">{icon("i-bel", 22)}</span></a>\n'
           f'  <a class="hulp__knop hulp__wa" href="{wa}" data-cta="fab" aria-label="WhatsApp" target="_blank" rel="noopener noreferrer"><span class="hulp__ic">{icon("i-wa", 24)}</span></a>\n'
           f'</nav>')
    scripts = (f'<script src="/assets/track.js?v={av("track.js")}" defer></script>\n'
               f'<script src="/assets/dok.js?v={av("dok.js")}" defer></script>')
    langmenu = "" if notfound else "\n      " + lang_menu(p, site)
    ar_font = (f'\n  <link rel="preload" as="style" href="/assets/fonts-ar.css?v={av("fonts-ar.css")}" '
               f'onload="this.onload=null;this.rel=\'stylesheet\'" />') if lang in RTL else ""
    out = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang in RTL else 'ltr'}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  {head_meta}{alt_links}
  <link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{BASE + "/" if notfound else url}" />
  <meta property="og:locale" content="{OG_LOCALE[lang]}" />
  <meta property="og:site_name" content="AlleKlussers" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{BASE}/img/hero.jpg" />
  <meta property="og:image:alt" content="{t("lp.ogAlt")}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="theme-color" content="#0c0c0d" />
{ld}  <script type="speculationrules">{{"prefetch":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"/"}}}},{{"not":{{"selector_matches":"[target=_blank]"}}}}]}},"eagerness":"moderate"}}]}}</script>
  <link rel="preload" as="style" href="/assets/fonts.css?v={av("fonts.css")}" onload="this.onload=null;this.rel='stylesheet'" />
  <noscript><link rel="stylesheet" href="/assets/fonts.css?v={av("fonts.css")}" /></noscript>{ar_font}
  <link rel="stylesheet" href="/assets/site.css?v={av("site.css")}" />
  <link rel="stylesheet" href="/assets/seo.css?v={av("seo.css")}" />
</head>
<body class="seo">

{sprite_svg}

<a class="skip" href="#main">{t("nav.skip")}</a>

<div class="topbar">
  <div class="wrap">
    <div class="topbar__group">
      <span class="topbar__item"><span class="dot dot--pulse" aria-hidden="true"></span><span>{t("top.247")}</span></span>
      <span class="topbar__item topbar__hide-md">{t("top.insured")}</span>
      <span class="topbar__item topbar__hide-md">{t("top.nen")}</span>
    </div>
    <div class="topbar__group">
      <a class="topbar__google" href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">{icon("i-star", 15)}<span><b>{t("rev.num")}</b> {t("h.google")}</span></a>
      <a class="topbar__tel topbar__hide-sm" href="tel:{PHONE_TEL}" data-cta="topbar">{icon("i-phone", 14)}<span>{t("h.call")} <bdi dir="ltr">06&nbsp;8548&nbsp;4000</bdi></span></a>
      <a class="topbar__wa topbar__hide-sm" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="topbar">{icon("i-wa", 15)}<span>WhatsApp</span></a>
    </div>
  </div>
</div>

<header class="header" id="header">
  <div class="wrap">
    <a class="brand" href="{home}" aria-label="{t("nav.brand")}">
      <img src="/img/logo-dark.png" alt="AlleKlussers" width="360" height="90" />
    </a>
    <nav class="nav" aria-label="{t("nav.main")}">
      <a class="nav__link" href="{home}">{t("nav.home")}</a>
      <a class="nav__link{' is-active' if not p.get('plain') and not notfound else ''}" href="{site.page_url(site.pages[0])}">{t("nav.services")}</a>
      <a class="nav__link" href="{site.core("projecten")}">{t("nav.projects")}</a>
      <a class="nav__link" href="{site.core("over-ons")}">{t("nav.about")}</a>
      <a class="nav__link" href="{site.core("contact")}">{t("nav.contact")}</a>
    </nav>
    <div class="header__actions">{langmenu}
      <a class="btn btn--ink btn--sm header__cta" href="{quote}">{t("cta.quote")}</a>
      <details class="seo-nav" ontoggle="var h=document.getElementById('header');if(h)document.documentElement.style.setProperty('--header-h',h.getBoundingClientRect().bottom+'px');document.body.classList.toggle('no-scroll',this.open)">
        <summary class="burger" aria-label="{t("nav.menu")}"><span></span></summary>
        <div class="mobile-menu">
          <nav aria-label="{t("nav.mobile")}">
            <a href="{home}"><span>{t("nav.home")}</span>{icon("i-arrow", 22)}</a>
            <a{' class="is-active"' if not p.get('plain') and not notfound else ''} href="{site.page_url(site.pages[0])}"><span>{t("nav.services")}</span>{icon("i-arrow", 22)}</a>
            <a href="{site.core("projecten")}"><span>{t("nav.projects")}</span>{icon("i-arrow", 22)}</a>
            <a href="{site.core("over-ons")}"><span>{t("nav.about")}</span>{icon("i-arrow", 22)}</a>
            <a href="{site.core("contact")}"><span>{t("nav.contact")}</span>{icon("i-arrow", 22)}</a>
          </nav>
          <div class="mobile-menu__foot">
            <a class="btn btn--ink btn--block" href="{quote}">{t("cta.quote")}</a>
            <a class="btn btn--line btn--block" href="{wa}" data-cta="mobile-menu" target="_blank" rel="noopener noreferrer">{icon("i-wa", 18)}<bdi dir="ltr">WhatsApp {PHONE_DISPLAY}</bdi></a>
            <a class="btn btn--line btn--block" href="mailto:{EMAIL}">{icon("i-mail", 18)}{EMAIL}</a>
          </div>
        </div>
      </details>
    </div>
  </div>
</header>

<main id="main" tabindex="-1">

  <div class="page-head on-dark{" page-head--foto" if foto else ""}">
    <div class="wrap">
      <nav class="crumbs" aria-label="{t("lp.crumbs")}">{crumbs}</nav>{foto}
      <div class="page-head__tekst">
      <p class="eyebrow eyebrow--dash">{p["eyebrow"]}</p>
      <h1 class="{titel_klasse(p["h1"])}">{p["h1"]}</h1>
      <p class="lede">{p["lede"]}</p>
      <div class="seo-actions">
        {hero_actions}
      </div>
{hint}      </div>
    </div>
  </div>
{begin}
  <section class="section">
    <div class="wrap seo-body">
      <div class="prose">
{body}
      </div>
      <aside class="seo-card" aria-label="{t("nav.contact")}">
        <h2>{t(kaart_kop)}</h2>
        <p>{t(kaart_tekst)}</p>
        <a class="btn btn--amber btn--block" href="tel:{PHONE_TEL}" data-cta="card">{icon("i-bel")}{bel}</a>
        <a class="btn btn--ghost btn--block" href="{wa}" data-cta="card" target="_blank" rel="noopener noreferrer">{icon("i-wa")}{t("lp.waUs")}</a>
        <a class="btn btn--ghost btn--block" href="mailto:{EMAIL}" data-cta="card">{icon("i-mail")}{EMAIL}</a>
{plus_kaart}      </aside>
    </div>
  </section>
{reviews_section(p, site)}{form_section}
{faq_section}
{extra}
  <section class="section section--dark on-dark">
    <div class="wrap seo-cta">
      <h2 class="h-section">{t("lp.cta")}</h2>
      <div class="seo-actions" style="margin-top: 0">
        <a class="btn btn--amber" href="tel:{PHONE_TEL}" data-cta="bottom">{icon("i-bel")}{bel}</a>
        <a class="btn btn--ghost" href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="bottom">{icon("i-wa")}{t("lp.waUs")}</a>
      </div>
    </div>
  </section>

</main>

<footer class="footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <img src="/img/logo-light.png" alt="AlleKlussers" width="360" height="90" loading="lazy" />
      <p>{t("hero.lede")}</p>
    </div>
    <nav aria-labelledby="f-svc">
      <h2 id="f-svc">{t("lp.footSvc")}</h2>
      <ul>{footer_services(site)}</ul>
    </nav>
    <nav aria-labelledby="f-co">
      <h2 id="f-co">{t("foot.company")}</h2>
      <ul>
        <li><a href="{home}">{t("nav.home")}</a></li>
        <li><a href="{site.core("projecten")}">{t("nav.projects")}</a></li>
        <li><a href="{site.core("over-ons")}">{t("nav.about")}</a></li>
        <li><a href="{contact}">{t("nav.contact")}</a></li>
        <li><a href="{site.url("privacy")}">{t("nav.privacy")}</a></li>
        <li><a href="#cookies" data-consent-open>{t("nav.cookies")}</a></li>
      </ul>
    </nav>
    <div>
      <h2>{t("nav.contact")}</h2>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{wa}" target="_blank" rel="noopener noreferrer" data-cta="footer"><bdi dir="ltr">WhatsApp</bdi> {PHONE_HTML}</a></li>
        <li><a href="tel:{PHONE_TEL}" data-cta="footer">{t("foot.spoed")} {PHONE_HTML}</a></li>
        <li><address class="address">{ADDRESS_HTML}</address></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <span>© {datetime.date.today().year} AlleKlussers · {t("foot.part")}</span>
    <span>KvK 99149680 · BTW NL868827885B01</span>
  </div>
</footer>

{dok}

{scripts}

</body>
</html>
"""
    return out


def differs_from_commit(url):
    """True if this page's HTML differs from the last commit. Needed when
    build_site.py already wrote the page before this script ran."""
    import subprocess
    rel = os.path.join(url[len(BASE):].strip("/"), "index.html")
    r = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", rel], cwd=ROOT, capture_output=True)
    return r.returncode == 1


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
    lastmod = {}
    T = _load_i18n()
    translations = load_translations()
    for lang in LANGS:
        SITES[lang] = Site(lang, T, translations)
    landing_urls = []
    for lang in LANGS:
        site = SITES[lang]
        for p in site.pages + site.city_pages + site.info_pages:
            if not p["translated"]:
                continue  # Dutch page not translated yet: links go to the Dutch page
            rel = site.page_url(p)
            d = os.path.join(ROOT, rel.strip("/"))
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "index.html")
            new = page(p, svg, site)
            old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            url = f"{BASE}{rel}"
            landing_urls.append(url)
            lastmod[url] = old_lastmod.get(url, today) if old == new else today
            if old != new:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
                print("wrote", rel)

    # Custom 404 (Vercel serves /404.html for every unknown URL). Not in the sitemap.
    # One file per language: /404.html (Dutch) and /<lang>/404.html. The Dutch file
    # carries a small script that swaps in the right language for /<lang>/... URLs.
    for lang in LANGS:
        nf_page = NOT_FOUND if lang == "nl" else dict(NOT_FOUND, **NOT_FOUND_TR[lang])
        nf = page(nf_page, svg, SITES[lang])
        rel = "404.html" if lang == "nl" else f"{lang}/404.html"
        nf_path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(nf_path), exist_ok=True)
        if not os.path.exists(nf_path) or open(nf_path, encoding="utf-8").read() != nf:
            open(nf_path, "w", encoding="utf-8").write(nf)
            print("wrote /" + rel)

    # Homepage, /projecten/, /over-ons/, /contact/ in every language (tools/build_site.py)
    import build_site
    core = build_site.build(av)
    for u, changed in core.items():
        lastmod[u] = today if changed or differs_from_commit(u) else old_lastmod.get(u, today)

    urls = list(core) + landing_urls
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


# Runs only on the Dutch /404.html: for /en/..., /de/... etc. it loads /<lang>/404.html
# and writes it into the page, so the visitor keeps the URL (and the 404 status).
NOT_FOUND_SWAP = """
  <script>(function(){var m=location.pathname.match(/^\\/(LANGS)\\//);if(!m)return;var d=document.documentElement,u=function(){d.style.visibility=""};d.style.visibility="hidden";setTimeout(u,3000);fetch("/"+m[1]+"/404.html").then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(h){document.open();document.write(h);document.close()}).catch(u)})();</script>"""

_NF_BODY = """
<h2>{q}</h2>
<p>{choose}</p>
{{tiles}}
<h2>{area}</h2>
<p>{area_text}</p>
{{areas}}
"""

NOT_FOUND_TR = {
    "en": {
        "short": "Page not found",
        "title": "Page not found | AlleKlussers",
        "desc": "This page does not exist (any more). See our services or send us a message directly.",
        "eyebrow": "Error 404",
        "h1": "This page <em>does not exist.</em>",
        "lede": "Maybe the link is out of date or has a typo in it. No problem: below you will find all our services. Or send us a WhatsApp and we will help you further.",
        "body": _NF_BODY.format(
            q="What are you <em>looking for?</em>",
            choose='Choose the type of work below, or go to the <a href="/">homepage</a> or the <a href="/elektricien-rotterdam/">overview of all services</a>.',
            area="Service area", area_text="We work throughout Rotterdam and the surrounding municipalities."),
    },
    "tr": {
        "short": "Sayfa bulunamadı",
        "title": "Sayfa bulunamadı | AlleKlussers",
        "desc": "Bu sayfa yok ya da artık yayında değil. Hizmetlerimize göz atın veya bize doğrudan mesaj gönderin.",
        "eyebrow": "Hata 404",
        "h1": "Bu sayfa <em>bulunamadı.</em>",
        "lede": "Bağlantı eskimiş ya da adreste bir yazım hatası olabilir. Sorun değil: aşağıda tüm hizmetlerimizi bulabilirsiniz. Ya da bize WhatsApp'tan yazın, size yardımcı olalım.",
        "body": _NF_BODY.format(
            q="Ne <em>arıyorsunuz?</em>",
            choose='Aşağıdan iş türünü seçin ya da <a href="/">ana sayfaya</a> veya <a href="/elektricien-rotterdam/">tüm hizmetlerin listesine</a> gidin.',
            area="Hizmet bölgesi", area_text="Rotterdam'ın tamamında ve çevre belediyelerde çalışıyoruz."),
    },
    "de": {
        "short": "Seite nicht gefunden",
        "title": "Seite nicht gefunden | AlleKlussers",
        "desc": "Diese Seite gibt es nicht (mehr). Sehen Sie sich unsere Leistungen an oder schreiben Sie uns direkt.",
        "eyebrow": "Fehler 404",
        "h1": "Diese Seite <em>gibt es nicht.</em>",
        "lede": "Vielleicht ist der Link veraltet oder enthält einen Tippfehler. Kein Problem: Unten finden Sie alle unsere Leistungen. Oder schreiben Sie uns per WhatsApp, dann helfen wir Ihnen weiter.",
        "body": _NF_BODY.format(
            q="Was <em>suchen Sie?</em>",
            choose='Wählen Sie unten die Art der Arbeit oder gehen Sie zur <a href="/">Startseite</a> oder zur <a href="/elektricien-rotterdam/">Übersicht aller Leistungen</a>.',
            area="Einsatzgebiet", area_text="Wir arbeiten in ganz Rotterdam und den umliegenden Gemeinden."),
    },
    "pl": {
        "short": "Nie znaleziono strony",
        "title": "Nie znaleziono strony | AlleKlussers",
        "desc": "Ta strona nie istnieje (już). Zobacz nasze usługi albo napisz do nas bezpośrednio.",
        "eyebrow": "Błąd 404",
        "h1": "Ta strona <em>nie istnieje.</em>",
        "lede": "Może link jest nieaktualny albo ma literówkę. Nic nie szkodzi: poniżej znajdziesz wszystkie nasze usługi. Możesz też napisać do nas na WhatsAppie, a pomożemy.",
        "body": _NF_BODY.format(
            q="Czego <em>szukasz?</em>",
            choose='Wybierz poniżej rodzaj pracy albo przejdź na <a href="/">stronę główną</a> lub do <a href="/elektricien-rotterdam/">przeglądu wszystkich usług</a>.',
            area="Obszar działania", area_text="Pracujemy w całym Rotterdamie i w okolicznych gminach."),
    },
    "ar": {
        "short": "الصفحة غير موجودة",
        "title": "الصفحة غير موجودة | AlleKlussers",
        "desc": "هذه الصفحة غير موجودة (أو لم تعد موجودة). اطّلعوا على خدماتنا أو راسلونا مباشرة.",
        "eyebrow": "خطأ 404",
        "h1": "هذه الصفحة <em>غير موجودة.</em>",
        "lede": "ربما الرابط قديم أو فيه خطأ في الكتابة. لا مشكلة: تجدون أدناه جميع خدماتنا. أو راسلونا عبر واتساب وسنساعدكم.",
        "body": _NF_BODY.format(
            q="عمّ <em>تبحثون؟</em>",
            choose='اختاروا نوع العمل أدناه، أو انتقلوا إلى <a href="/">الصفحة الرئيسية</a> أو إلى <a href="/elektricien-rotterdam/">قائمة جميع الخدمات</a>.',
            area="منطقة الخدمة", area_text="نعمل في كل أنحاء روتردام والبلديات المحيطة بها."),
    },
}


# Only for llms.txt (owner confirmed on 2026-12-24 that the team works there).
# Not in AREAS_REGION: that list also feeds the text of every page. Used in the schema and in llms.txt.
LLMS_AREAS_EXTRA = ["Delft", "Dordrecht", "Spijkenisse", "Maassluis", "Lansingerland", "Nieuwerkerk aan den IJssel"]
# Dutch slugs of the pages that llms.txt also lists per language, besides the homepage.
LLMS_LANG_PAGES = [
    "elektricien-rotterdam", "storing-elektra-rotterdam", "groepenkast-vervangen-rotterdam",
    "groep-bijplaatsen-rotterdam", "perilex-aansluiten-rotterdam", "inductiekookplaat-aansluiten-rotterdam",
    "elektra-keuring-rotterdam",
]


def llms_txt():
    """Plain overview for AI assistants (llmstxt.org format), built from the same page list.
    No rating and no claim about languages the team speaks: only the website is in six languages."""
    lines = [
        "# AlleKlussers",
        "",
        "> Elektricien in Rotterdam en omgeving (Boss Tech VOF, 2e Pioenstraat 5, 3073 EM Rotterdam). "
        "Alleen elektra: storingen, groepenkasten, verlichting, stopcontacten, bedrading, keuringen en laadpalen. "
        "Een lamp of kookplaat kunnen wij ook voor de klant kopen en meenemen. "
        "Werken volgens NEN 1010, verzekerde vakmensen, spoed 24/7 bereikbaar (bellen of WhatsApp), offerte binnen 24 uur en een duidelijke prijs vooraf.",
        "",
        f"Contact: WhatsApp {PHONE_DISPLAY}, {EMAIL}. Werkgebied: Rotterdam, " + ", ".join(AREAS_REGION + LLMS_AREAS_EXTRA) + ".",
        "",
        "De website is er in 6 talen: Nederlands, Engels, Turks, Arabisch, Pools en Duits. "
        "This website is available in 6 languages: Dutch, English, Turkish, Arabic, Polish and German.",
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
    for lang, pages in load_translations().items():
        lines += ["", f"## {LANG_NAMES[lang]}", "", f"- [AlleKlussers]({BASE}/{lang}/)"]
        for nl_slug in LLMS_LANG_PAGES:
            p = pages[nl_slug]
            sub = f": {p['sub']}" if p.get("sub") else ""
            lines.append(f"- [{p['short']}]({BASE}/{lang}/{p['slug']}/){sub}")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
