import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-prins-alexander",
    "slug": "elektryk-prins-alexander",
    "short": "Elektryk w Prins Alexander",
    "title": "Elektryk Prins Alexander, Ommoord, Zevenkamp | AlleKlussers",
    "desc": "Elektryk w Prins Alexander: Ommoord, Zevenkamp, Nesselande, Het Lage Land i Prinsenland. Rozdzielnica, awaria, indukcja. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Prins Alexander",
    "say": "„Ommoord, Zevenkamp albo Nesselande? Przyjedziemy.”",
    "eyebrow": "Elektryk w Prins Alexander",
    "h1": "Twój elektryk w <em>Prins Alexander.</em>",
    "lede": "Awarie, rozdzielnice, indukcja, oświetlenie i ładowarki w Ommoord, Zevenkamp, Nesselande, Het Lage Land, Prinsenland i Oosterflank.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Prins Alexander. Chodzi o: ",
    "body": """
<h2>Elektryka w Prins Alexander, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdamu. Prins Alexander leży we wschodniej części miasta; obwodnicą dojeżdżamy z Zuid szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Pracujemy we wszystkich dzielnicach Prins Alexander: Het Lage Land, Prinsenland i 's-Gravenland, Ommoord, Zevenkamp, Oosterflank, Kralingseveer i Nesselande. Tuż za granicą, w Capelle aan den IJssel i Krimpen aan den IJssel, też jesteśmy szybko.</p>
<p>Prins Alexander budowano po wojnie etapami i widać to w skrzynce. W mieszkaniach z lat 60. w Het Lage Land i Ommoord często trafiamy na rozdzielnicę, której nigdy nie dostosowano do indukcji, suszarki ani pompy ciepła, czasem bez różnicówki. W Zevenkamp, budowanym od 1979 roku, skrzynka jest często nieco młodsza, ale też pełna. W Nesselande, najmłodszej dzielnicy, chodzi raczej o ładowarkę, oświetlenie zewnętrzne albo dodatkowe obwody.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Prins Alexander.</em></h2>
<p>Prins Alexander ma prawie 100 000 mieszkańców. Dzielnice budowano jedna po drugiej, od początku lat 60. do po 2000 roku.</p>
<ul class="checks">
  <li>{check}<span><strong>Het Lage Land, Prinsenland i 's-Gravenland.</strong> Budowa Het Lage Land ruszyła w listopadzie 1961 roku; wkrótce potem przyszło Prinsenland, którego część powstała dopiero w latach 90. W starszych mieszkaniach przy nowej kuchni pierwszym krokiem jest często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>.</span></li>
  <li>{check}<span><strong>Ommoord.</strong> Budowany od 1965 roku, z wysoką i niską zabudową. W mieszkaniach sprzed 1975 roku często nie ma <a href="/aardlekschakelaar-rotterdam/">różnicówki</a>, chyba że skrzynkę później wymieniono. Do <a href="/inductiekookplaat-aansluiten-rotterdam/">płyty indukcyjnej</a> albo suszarki często potrzebny jest <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Zevenkamp.</strong> W marcu 1979 roku wbito pierwszy pal pod osiedle o powierzchni 220 hektarów. Chodzi tu często o pełną rozdzielnicę, dodatkowe gniazdka albo <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenie zewnętrzne i gniazdko ogrodowe</a> przy domu jednorodzinnym.</span></li>
  <li>{check}<span><strong>Nesselande.</strong> Dzielnica Vinex, której budowa ruszyła w 2000 roku, z ponad 4700 mieszkaniami. Instalacja jest tu nowsza; pytania dotyczą raczej <a href="/laadpaal-installeren-rotterdam/">ładowarki</a> na własnym terenie, oświetlenia albo <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobnego obwodu dla magazynu na wtyczkę</a>.</span></li>
  <li>{check}<span><strong>Oosterflank i Kralingseveer.</strong> W Oosterflank i w Kralingseveer nad Hollandse IJssel pracujemy w mieszkaniach i domach jednorodzinnych: awarie, oświetlenie i dodatkowe obwody.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Prins_Alexander_(stadsdeel)" target="_blank" rel="noopener noreferrer">Prins Alexander</a>, <a href="https://nl.wikipedia.org/wiki/Ommoord" target="_blank" rel="noopener noreferrer">Ommoord</a> i <a href="https://nl.wikipedia.org/wiki/Nesselande" target="_blank" rel="noopener noreferrer">Nesselande</a>.</p></div>

<h2>Ładowanie <em>w Rotterdamie.</em></h2>
<p>W Rotterdamie kabel do ładowania nie może biec przez chodnik ani nad nim, nawet przykryty. Jeśli masz podjazd, wiatę albo garaż, montujemy tam <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym obwodzie i najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę. Bez własnego terenu ładujesz przy publicznej ładowarce; na naszej stronie o ładowarkach przeczytasz, jak gmina je stawia.</p>

<h2>Najem, blok <em>czy VvE?</em></h2>
<p>Prace w twoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. O rozdzielnicy, okablowaniu albo częściach wspólnych, jak oświetlenie klatki czy ładowarki w garażu, decyduje właściciel albo wspólnota (VvE). Dla nich mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Prins Alexander.</em></h2>
""" + services("Prins Alexander") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Prins Alexander"),
        FAQ_PRICE,
        ("Czy przyjeżdżacie też do Nesselande i Zevenkamp?",
         "Tak. Pracujemy w całym Prins Alexander, od Het Lage Land i Ommoord po Zevenkamp i Nesselande, a także w Capelle aan den IJssel."),
        ("Moje mieszkanie w Ommoord ma jeszcze starą rozdzielnicę. Musi wyjść?",
         "Nie zawsze. Ommoord budowano od 1965 roku; w mieszkaniach sprzed 1975 często nie ma różnicówki, chyba że skrzynkę później wymieniono. Czasem wystarczy rozbudowa, czasem rozsądniejsza jest nowa rozdzielnica. Wyślij zdjęcie skrzynki na WhatsAppie, a dostaniesz radę i cenę."),
        ("Czy mogę gotować na indukcji w moim mieszkaniu w Zevenkamp?",
         "Zwykle tak. Większość płyt indukcyjnych potrzebuje obwodu kuchennego z perilex; często działa on spokojnie na przyłączu jednofazowym. Sprawdzamy, czy w rozdzielnicy jest miejsce, czy trzeba ją najpierw rozbudować."),
        ("Czy w Rotterdamie mogę ładować auto kablem przez chodnik?",
         "Nie. Gmina Rotterdam nie pozwala na kabel przez chodnik ani nad nim, nawet przykryty. Ładuj na własnym terenie albo przy publicznej ładowarce."),
        ("Mieszkam w budynku z VvE. Kto decyduje o ładowarce w garażu?",
         "VvE, bo garaż jest wspólny. Chętnie doradzimy w sprawie przyłącza i mocy instalacji, żeby później można było dołożyć więcej punktów ładowania."),
        FAQ_RENT,
    ],
}
