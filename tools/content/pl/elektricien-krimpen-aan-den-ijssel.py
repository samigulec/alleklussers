import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-krimpen-aan-den-ijssel",
    "slug": "elektryk-krimpen-aan-den-ijssel",
    "short": "Elektryk w Krimpen aan den IJssel",
    "title": "Elektryk Krimpen aan den IJssel | AlleKlussers Rotterdam",
    "desc": "Elektryk w Krimpen aan den IJssel: rozdzielnica, awaria, indukcja i ładowanie przez gminne płytki z korytkiem kablowym. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Krimpen aan den IJssel",
    "say": "„Krimpen? Wystarczy przejechać Algerabrug.”",
    "eyebrow": "Elektryk w Krimpen aan den IJssel",
    "h1": "Twój elektryk w <em>Krimpen aan den IJssel.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Krimpen aan den IJssel. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Krimpen aan den IJssel. Chodzi o: ",
    "body": """
<h2>Elektryka w Krimpen aan den IJssel, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Krimpen aan den IJssel jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>W Krimpen aan den IJssel pracujemy w całej gminie: w starszej zabudowie wzdłuż grobli, w dzielnicach jak Kortland i Langeland, budowanych od lat 60., i na terenie przemysłowym Stormpolder. Z Rotterdamu dojeżdżamy szybko przez most Algerabrug i Capelle aan den IJssel.</p>
<p>Krimpen urósł głównie po 1958 roku, gdy Algerabrug stał się pierwszym stałym połączeniem przez IJssel. Od połowy lat 60. Krimpen stał się sypialnią Rotterdamu i szybko się rozbudował. Większość mieszkań pochodzi więc z lat 60. i 70. Często trafiamy tam na rozdzielnicę, której nigdy nie dostosowano do indukcji, suszarki ani punktu ładowania.</p>

<h2>Ładowanie w Krimpen: <em>płytki z korytkiem kablowym.</em></h2>
<p>Krimpen aan den IJssel ma własne rozwiązanie dla osób bez podjazdu. Mieszkańcy z autem elektrycznym mogą wnioskować w gminie o płytki z korytkiem kablowym (kabelgoottegels): specjalne płyty chodnikowe z rowkiem na kabel do ładowania, zamykanym gumowym paskiem. Dzięki temu możesz ładować z własnego mieszkania, na przykład prądem z paneli, gdy auto stoi na publicznym miejscu parkingowym. Według gminy to jedyny sposób, w jaki kabel do ładowania może przejść przez drogę publiczną.</p>
<ul class="checks">
  <li>{check}<span><strong>Warunki gminy.</strong> Masz auto elektryczne i nie możesz parkować na własnym terenie w promieniu 100 metrów od mieszkania. Między mieszkaniem a miejscem parkingowym jest tylko chodnik. Korytko biegnie prosto i ma najwyżej 3,2 metra. Miejsce parkingowe pozostaje publiczne, a płytki należą do gminy.</span></li>
  <li>{check}<span><strong>Wniosek.</strong> Przez okienko internetowe gminy, ze zdjęciem sytuacji. Gmina kładzie płytki po kosztach i decyduje w ciągu sześciu tygodni.</span></li>
  <li>{check}<span><strong>Co robimy my.</strong> Punkt ładowania na elewacji albo na twoim terenie, na własnym <a href="/groep-bijplaatsen-rotterdam/">obwodzie</a> z właściwą ochroną różnicowoprądową. Najpierw sprawdzamy, czy twoja <a href="/groepenkast-vervangen-rotterdam/">rozdzielnica</a> i przyłącze dadzą radę i czy potrzebne jest <a href="/meterkast-verzwaren-rotterdam/">zwiększenie mocy</a>. Więcej o punktach ładowania na naszej <a href="/laadpaal-installeren-rotterdam/">stronie o ładowarkach</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (po niderlandzku):</strong> gmina Krimpen aan den IJssel, <a href="https://krimpenaandenijssel.nl/producten/kabelgoottegels/" target="_blank" rel="noopener noreferrer">Kabelgoottegels</a> (z linkiem do wiążących warunków).</p></div>

<h2>Elektryka <em>w Krimpen.</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Starsza zabudowa wzdłuż grobli.</strong> Tu najpierw sprawdzamy stan <a href="/bedrading-vervangen-rotterdam/">okablowania</a> i czy w skrzynce jest <a href="/aardlekschakelaar-rotterdam/">różnicówka</a>.</span></li>
  <li>{check}<span><strong>Dzielnice z lat 60. i 70.</strong> W Kortland, Langeland i innych nowych dzielnicach rozdzielnica jest często pełna. Do <a href="/inductiekookplaat-aansluiten-rotterdam/">indukcji</a>, suszarki albo punktu ładowania potrzebny jest wtedy dodatkowy obwód albo nowa skrzynka.</span></li>
  <li>{check}<span><strong>Stormpolder.</strong> W lokalach firmowych usuwamy awarie, montujemy oświetlenie i kładziemy dodatkowe obwody.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Krimpen_aan_den_IJssel" target="_blank" rel="noopener noreferrer">Krimpen aan den IJssel</a>.</p></div>

<h2>Najem, blok <em>czy VvE?</em></h2>
<p>Prace w twoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. W sprawie rozdzielnicy, okablowania albo punktu ładowania na elewacji najpierw porozmawiaj z właścicielem albo wspólnotą (VvE). Dla wynajmujących i VvE mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Krimpen aan den IJssel.</em></h2>
""" + services("Krimpen aan den IJssel") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Czy przyjeżdżacie też do Krimpen aan den IJssel?",
         "Tak. Pracujemy w całym Krimpen aan den IJssel i w reszcie regionu Rotterdamu."),
        FAQ_SPEED("Krimpen aan den IJssel"),
        FAQ_PRICE,
        ("Czy w Krimpen mogę ładować auto kablem przez chodnik?",
         "Tylko przez gminne płytki z korytkiem kablowym. To specjalne płytki z zakrytym rowkiem na kabel. Składasz wniosek w gminie; gmina ocenia, czy u ciebie to możliwe, i kładzie płytki po kosztach. Luźny kabel albo mata przez chodnik są zabronione."),
        ("Jakie są warunki dla płytek z korytkiem kablowym?",
         "Według gminy między innymi: masz auto elektryczne, nie możesz parkować na własnym terenie w promieniu 100 metrów od mieszkania, między mieszkaniem a miejscem parkingowym jest tylko chodnik, korytko biegnie prosto i ma najwyżej 3,2 metra, a miejsce parkingowe pozostaje publiczne. Dokładne warunki są na stronie gminy."),
        ("Co robicie, jeśli dostanę płytki z korytkiem?",
         "Zajmujemy się podłączeniem po twojej stronie: punktem ładowania na elewacji albo na twoim terenie, na własnym obwodzie z właściwym zabezpieczeniem w skrzynce. Najpierw sprawdzamy, czy rozdzielnica i przyłącze dadzą radę."),
        ("Moje mieszkanie jest z lat 70. Czy rozdzielnica jest jeszcze dobra?",
         "Często jeszcze działa, ale jest dostosowana do urządzeń z tamtego czasu. W mieszkaniach sprzed 1975 często nie ma różnicówki, chyba że skrzynkę później wymieniono. Jeśli chcesz dodać indukcję, suszarkę albo punkt ładowania, często potrzebny jest dodatkowy obwód albo nowa skrzynka. Wyślij zdjęcie skrzynki."),
        ("Czy pracujecie też dla firm w Stormpolder?",
         "Tak. W lokalach firmowych usuwamy awarie, montujemy oświetlenie i kładziemy dodatkowe obwody."),
    ],
}
