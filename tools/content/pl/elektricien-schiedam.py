import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-schiedam",
    "slug": "elektryk-schiedam",
    "short": "Elektryk w Schiedam",
    "title": "Elektryk Schiedam | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Schiedam: centrum, Nieuwland, Groenoord, Kethel, Woudhoek i więcej. Rozdzielnica, awaria, indukcja, ładowarka. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Schiedam",
    "say": "„Schiedam? Będziemy w mig.”",
    "eyebrow": "Elektryk w Schiedam",
    "h1": "Twój elektryk w <em>Schiedam.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Schiedam. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Schiedam. Chodzi o: ",
    "body": """
<h2>Elektryka w Schiedam, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Schiedam jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Pracujemy w całym Schiedam: w zabytkowym centrum z portami i wiatrakami, w Oost, West i Zuid, w Nieuwland i w Schiedam-Noord z Groenoord, Kethel, Woudhoek i Spaland/Sveaparken. Z Rotterdam-Zuid dojeżdżamy szybko tunelem Beneluxtunnel albo Maastunnel.</p>
<p>W Schiedam są mieszkania z prawie każdego okresu i widać to w skrzynce. W centrum i starych dzielnicach trafiamy na stare okablowanie i rozdzielnice z kilkoma obwodami. W powojennych kamienicach w Nieuwland i blokach w Groenoord skrzynki często nigdy nie dostosowano do indukcji, suszarki ani pompy ciepła. W Woudhoek chodzi raczej o dodatkowe obwody, oświetlenie albo ładowarkę przy domu jednorodzinnym.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Schiedam.</em></h2>
<p>Schiedam to stare miasto z wieloma powojennymi dzielnicami dookoła. To, co jest w twojej skrzynce, zależy w dużej mierze od tego, kiedy zbudowano twoją dzielnicę.</p>
<ul class="checks">
  <li>{check}<span><strong>Centrum.</strong> Zabytkowe centrum z portami i najwyższymi wiatrakami świata. W starych budynkach i mieszkaniach na piętrze sprawdzamy stan <a href="/bedrading-vervangen-rotterdam/">okablowania</a> i czy wszystko jest uziemione, zanim cokolwiek dołożymy.</span></li>
  <li>{check}<span><strong>Nieuwland.</strong> Budowane etapami tuż po II wojnie światowej, z czteropiętrowymi kamienicami z klatkami i wyższymi blokami. Skrzynka jest tu często mała; przy nowej kuchni pierwszym krokiem jest często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana</a> rozdzielnicy.</span></li>
  <li>{check}<span><strong>Groenoord.</strong> Zbudowane w latach 60., głównie z blokami 6-, 8- albo 12-piętrowymi. <a href="/inductiekookplaat-aansluiten-rotterdam/">Płyta indukcyjna</a>, suszarka albo zmywarka często potrzebuje <a href="/groep-bijplaatsen-rotterdam/">dodatkowego obwodu</a>. Oświetlenie korytarza i klatki to sprawa wspólnoty albo właściciela.</span></li>
  <li>{check}<span><strong>Kethel.</strong> Stara wieś Kethel do 1941 roku należała do gminy Kethel en Spaland. Wzdłuż drogi obok starych domów stoją też nowe; dostosowujemy podejście do roku budowy.</span></li>
  <li>{check}<span><strong>Woudhoek.</strong> Powstało w latach 70. i 80., z blokami i domami jednorodzinnymi. Pytania dotyczą tu często ładowarki na własnym terenie, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenia zewnętrznego i gniazdka ogrodowego</a> albo dodatkowych obwodów.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Schiedam" target="_blank" rel="noopener noreferrer">Schiedam</a>, <a href="https://nl.wikipedia.org/wiki/Nieuwland_(Schiedam)" target="_blank" rel="noopener noreferrer">Nieuwland</a>, <a href="https://nl.wikipedia.org/wiki/Groenoord_(Schiedam)" target="_blank" rel="noopener noreferrer">Groenoord</a>, <a href="https://nl.wikipedia.org/wiki/Kethel" target="_blank" rel="noopener noreferrer">Kethel</a> i <a href="https://nl.wikipedia.org/wiki/Woudhoek" target="_blank" rel="noopener noreferrer">Woudhoek</a>.</p></div>

<h2>Ładowarka w Schiedam: <em>co wolno?</em></h2>
<p>Gmina Schiedam ma jasne zasady ładowania:</p>
<ul class="checks">
  <li>{check}<span><strong>Żadnego kabla przez chodnik.</strong> Prowadzenie kabla z mieszkania do publicznego miejsca parkingowego jest zabronione, nawet jeśli jest przykryty korytkiem, matą albo płytkami albo poprowadzony ramieniem obrotowym.</span></li>
  <li>{check}<span><strong>Koniec z wnioskami.</strong> Od 1 stycznia 2026 gmina stawia publiczne ładowarki na podstawie prognoz. Sam nie możesz już wnioskować o publiczną ładowarkę.</span></li>
  <li>{check}<span><strong>Masz własny podjazd albo garaż?</strong> Wtedy montujemy tam <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym obwodzie. Tylko wtedy możesz też ładować prądem z własnych paneli. Najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (po niderlandzku):</strong> gmina Schiedam, <a href="https://www.schiedam.nl/a-tot-z/veelgestelde-vragen-over-laadpalen" target="_blank" rel="noopener noreferrer">najczęstsze pytania o ładowarki</a>.</p></div>

<h2>Najem, blok <em>czy VvE?</em></h2>
<p>W Schiedam wiele osób wynajmuje mieszkanie albo mieszka w bloku ze wspólnotą (VvE). Prace w twoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. O rozdzielnicy, okablowaniu albo częściach wspólnych, jak oświetlenie klatki, decyduje właściciel albo VvE. Dla nich mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Schiedam.</em></h2>
""" + services("Schiedam") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Czy przyjeżdżacie też do Schiedam?",
         "Tak. Pracujemy w całym Schiedam i w reszcie regionu Rotterdamu."),
        FAQ_SPEED("Schiedam"),
        FAQ_PRICE,
        ("Czy pracujecie też w starych budynkach w centrum?",
         "Tak. W starszych budynkach najpierw sprawdzamy istniejącą instalację i omawiamy z tobą, co jest potrzebne, zanim zaczniemy. W zabytku wcześniej ustalamy, jak najstaranniej poprowadzić nowe przewody."),
        ("Czy mogę wnioskować w Schiedam o publiczną ładowarkę?",
         "Nie. Od 1 stycznia 2026 gmina Schiedam stawia publiczne ładowarki na podstawie prognoz i nie możesz już sam złożyć wniosku. Jeśli masz własny podjazd albo garaż, możemy tam zamontować ładowarkę."),
        ("Czy w Schiedam mogę ładować kablem przez chodnik?",
         "Nie. Gmina nie pozwala na kabel przez chodnik ani nad nim, nawet przykryty korytkiem, matą albo płytkami. Ładuj na własnym terenie albo przy publicznej ładowarce."),
        ("Mieszkam w bloku w Groenoord. Czy mogę gotować na indukcji?",
         "Zwykle tak. Większość płyt indukcyjnych potrzebuje obwodu kuchennego z perilex; często działa on spokojnie na przyłączu jednofazowym. Wyślij zdjęcie skrzynki na WhatsAppie, a powiemy, czy da się dołożyć obwód, czy skrzynkę trzeba najpierw rozbudować."),
        ("Moje mieszkanie w Nieuwland ma starą rozdzielnicę. Musi wyjść?",
         "Nie zawsze. Czasem wystarczy rozbudowa, na przykład o dodatkowy obwód albo różnicówkę. Jeśli są jeszcze bezpieczniki wkręcane albo nie ma różnicówki, wymiana jest często rozsądniejsza. Najpierw dostajesz radę i cenę."),
        FAQ_RENT,
    ],
}
