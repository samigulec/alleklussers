import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-hoogvliet",
    "slug": "elektryk-hoogvliet",
    "short": "Elektryk w Hoogvliet",
    "title": "Elektryk Hoogvliet | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Hoogvliet: Oudeland, Zalmplaat, Meeuwenplaat, Boomgaardshoek i Tussenwater. Rozdzielnica, awaria, indukcja, ładowarka. Odpowiedź w 24 h.",
    "service": "Elektryk w Hoogvliet",
    "say": "„Hoogvliet? Autostradą A15 jesteśmy w mig.”",
    "eyebrow": "Elektryk w Hoogvliet",
    "h1": "Twój elektryk w <em>Hoogvliet.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Hoogvliet. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Hoogvliet. Chodzi o: ",
    "body": """
<h2>Elektryka w Hoogvliet, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Hoogvliet jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Pracujemy w całym Hoogvliet: w centrum przy Binnenban i starym Dorpskerk, w Oudeland, Nieuw Engeland, Zalmplaat, Meeuwenplaat, Westpunt, Boomgaardshoek i Tussenwater oraz na terenie przemysłowym Gadering. Z Rotterdam-Zuid dojeżdżamy szybko autostradą A15, chętnie przyjedziemy też do Pernis, Poortugaal i Rhoon.</p>
<p>Hoogvliet przez długi czas był małą wsią na grobli. W latach 50. i 60. bardzo się rozrósł, gdy zamieszkało tu wielu pracowników przemysłu petrochemicznego. Duża część mieszkań pochodzi z tego okresu; często jest w nich rozdzielnica, której nigdy nie dostosowano do indukcji, suszarki ani pompy ciepła. W Boomgaardshoek z lat 80., odnowionym Nieuw Engeland i najmłodszej dzielnicy Tussenwater instalacja jest nowsza.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Hoogvliet.</em></h2>
<p>Hoogvliet należy do Rotterdamu od 1934 roku i ma ponad 36 000 mieszkańców. Ze starej wsi po wzroście w latach 50. i 60. zostało niewiele; tylko wokół Dorpskerk stoi jeszcze kilka oryginalnych budynków.</p>
<ul class="checks">
  <li>{check}<span><strong>Centrum i Oudeland.</strong> Wokół centrum handlowego Binnenban, stacji metra Hoogvliet i Wilhelm Tellplaats stoi wiele mieszkań z lat wzrostu. Przy nowej kuchni albo remoncie pierwszym krokiem jest często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>.</span></li>
  <li>{check}<span><strong>Zalmplaat i Meeuwenplaat.</strong> Dzielnice z wysoką i niską zabudową; Meeuwenplaat gruntownie zmodernizowano. W blokach skrzynka jest często mała. Do <a href="/inductiekookplaat-aansluiten-rotterdam/">płyty indukcyjnej</a>, suszarki albo zmywarki potrzebny jest wtedy <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Nieuw Engeland.</strong> Pierwsza nowa dzielnica, z lat 30. i tuż po 1945 roku, pod koniec lat 80. w większości zastąpiona nowymi domami. Pytania dotyczą tu raczej dodatkowych gniazdek, oświetlenia albo obwodu dla suszarki.</span></li>
  <li>{check}<span><strong>Boomgaardshoek.</strong> Typowa dzielnica z lat 80. z uliczkami osiedlowymi i dużą ilością zieleni. Chodzi tu często o <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenie zewnętrzne i gniazdko ogrodowe</a>, ładowarkę na własnym terenie albo <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobny obwód dla magazynu na wtyczkę</a>.</span></li>
  <li>{check}<span><strong>Tussenwater i Westpunt.</strong> Tussenwater to najmłodsza dzielnica Hoogvliet; Westpunt leży nad Oude Maas przy lesie Ruigeplaatbos. W nowszych mieszkaniach instalacja jest nowoczesna; pomagamy z <a href="/lampen-ophangen-rotterdam/">oświetleniem</a>, dodatkowymi gniazdkami i awariami.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Hoogvliet_(stadsdeel)" target="_blank" rel="noopener noreferrer">Hoogvliet</a>.</p></div>

<h2>Ładowanie <em>w Hoogvliet.</em></h2>
<p>Hoogvliet należy do Rotterdamu, więc obowiązują zasady rotterdamskie: kabel do ładowania nie może biec przez chodnik ani nad nim, nawet przykryty. Jeśli masz podjazd, wiatę albo garaż, montujemy tam <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym obwodzie i najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę. Bez własnego terenu ładujesz przy publicznej ładowarce.</p>

<h2>Najem, blok <em>czy VvE?</em></h2>
<p>Prace w twoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. O rozdzielnicy, okablowaniu albo częściach wspólnych, jak oświetlenie klatki, decyduje właściciel albo wspólnota (VvE). Dla nich mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Hoogvliet.</em></h2>
""" + services("Hoogvliet") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Hoogvliet"),
        FAQ_PRICE,
        ("Czy przyjeżdżacie do całego Hoogvliet?",
         "Tak. Od Oudeland i Nieuw Engeland po Zalmplaat, Meeuwenplaat, Boomgaardshoek i Tussenwater, a także do Pernis i Poortugaal."),
        ("Moje mieszkanie w Zalmplaat ma starą rozdzielnicę. Musi wyjść?",
         "Nie zawsze. W mieszkaniach sprzed 1975 często nie ma różnicówki, chyba że skrzynkę później wymieniono. Czasem wystarczy rozbudowa, czasem rozsądniejsza jest wymiana. Wyślij zdjęcie skrzynki na WhatsAppie, a dostaniesz radę i cenę."),
        ("Czy mogę gotować na indukcji w moim mieszkaniu w Hoogvliet?",
         "Zwykle tak. Większość płyt indukcyjnych potrzebuje obwodu kuchennego z perilex; często działa on spokojnie na przyłączu jednofazowym. Najpierw sprawdzamy, czy w rozdzielnicy jest miejsce."),
        ("Czy w Hoogvliet mogę ładować auto kablem przez chodnik?",
         "Nie. Hoogvliet należy do gminy Rotterdam, a Rotterdam nie pozwala na kabel przez chodnik ani nad nim, nawet przykryty. Ładuj na własnym terenie albo przy publicznej ładowarce."),
        FAQ_RENT,
        ("Czy pracujecie też dla firm na Gadering?",
         "Tak. W lokalach firmowych usuwamy awarie, montujemy oświetlenie i kładziemy dodatkowe obwody."),
    ],
}
