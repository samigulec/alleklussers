import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-ridderkerk",
    "slug": "elektryk-ridderkerk",
    "short": "Elektryk w Ridderkerk",
    "title": "Elektryk Ridderkerk | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Ridderkerk: Bolnes, Slikkerveer, Rijsoord, centrum i Drievliet/Het Zand. Rozdzielnica, awaria, ładowarka. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Ridderkerk",
    "say": "„Ridderkerk? Przyniosę światło.”",
    "eyebrow": "Elektryk w Ridderkerk",
    "h1": "Twój elektryk w <em>Ridderkerk.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Ridderkerk. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Ridderkerk. Chodzi o: ",
    "body": """
<h2>Elektryka w Ridderkerk, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Ridderkerk jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>W Ridderkerk pracujemy we wszystkich częściach: Bolnes, Slikkerveer, Rijsoord, centrum, Oost, West i Drievliet/Het Zand, a także w parku biznesowym Donkersloot. Ridderkerk leży tuż obok Rotterdam-Zuid, więc przy awarii jesteśmy szybko.</p>
<p>Ridderkerk to stare wsie na groblach i nowsze dzielnice. W starszych ulicach Bolnes, Slikkerveer, Rijsoord i starego centrum częściej trafiamy na rozdzielnicę z kilkoma obwodami. W Drievliet/Het Zand, najmłodszej części, instalacja jest nowsza, a pytania dotyczą częściej ładowarki, dodatkowych obwodów albo oświetlenia zewnętrznego.</p>

<h2>Elektryka część po części <em>w Ridderkerk.</em></h2>
<p>Ridderkerk wyrósł z kilku wsi nad rzekami. Każda część ma swój charakter i często widać go też w skrzynce.</p>
<ul class="checks">
  <li>{check}<span><strong>Bolnes i Slikkerveer.</strong> Dwie części nad rzeką, gdzie dawniej były stocznie. W starszych domach najpierw sprawdzamy <a href="/bedrading-vervangen-rotterdam/">okablowanie</a> i czy w skrzynce jest <a href="/aardlekschakelaar-rotterdam/">różnicówka</a>, zanim cokolwiek dołożymy.</span></li>
  <li>{check}<span><strong>Rijsoord.</strong> Najmniejsza wieś gminy, z wiatrakiem De Kersenboom. Pracujemy tu często w domach wolnostojących i starszych, gdzie na porządku dnia jest <a href="/groepenkast-vervangen-rotterdam/">nowa rozdzielnica</a> albo obwód do szopy.</span></li>
  <li>{check}<span><strong>Centrum, Oost i West.</strong> Centrum ma stary rdzeń i od 2007 roku nowe centrum z ratuszem i sklepami. W okolicznych dzielnicach chodzi często o <a href="/groep-bijplaatsen-rotterdam/">dodatkowe obwody</a> pod nową kuchnię albo <a href="/inductiekookplaat-aansluiten-rotterdam/">indukcję</a>.</span></li>
  <li>{check}<span><strong>Drievliet/Het Zand.</strong> Najmłodsza część Ridderkerk, z ponad 11 000 mieszkańców. Pytania dotyczą tu częściej ładowarki na własnym terenie, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenia zewnętrznego i gniazdka ogrodowego</a> albo <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobnego obwodu dla magazynu na wtyczkę</a>.</span></li>
  <li>{check}<span><strong>Donkersloot i inne tereny przemysłowe.</strong> W lokalach firmowych usuwamy awarie, montujemy oświetlenie i kładziemy dodatkowe obwody.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Ridderkerk" target="_blank" rel="noopener noreferrer">Ridderkerk</a>.</p></div>

<h2>Ładowarka w Ridderkerk: <em>co wolno?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Ładowanie na własnym terenie.</strong> Jest dozwolone, a na ładowarkę na własnym podjeździe nie potrzebujesz pozwolenia. Jeśli wynajmujesz, najpierw poproś właściciela o zgodę. Montujemy <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym obwodzie i najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę.</span></li>
  <li>{check}<span><strong>Żadnego kabla przez chodnik.</strong> Ani z korytkiem, matą czy ramieniem nad chodnikiem. Pilotaż z przedłużonym przyłączem prywatnym (verlengd private aansluiting) się zakończył; gmina pracuje nad nowymi zasadami.</span></li>
  <li>{check}<span><strong>Publiczne ładowarki na podstawie danych.</strong> Od 2026 roku gmina sama wybiera lokalizacje. Wniosek możliwy jest już tylko z własnym miejscem dla niepełnosprawnych. Jeśli w promieniu 200 metrów jest ładowarka z wystarczającą mocą, nowej nie będzie.</span></li>
  <li>{check}<span><strong>Garaż VvE?</strong> Wtedy rozwiązanie ładowania organizuje wspólnota (VvE). Na niezależne doradztwo VvE może wnioskować o dotację w RVO.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (po niderlandzku):</strong> gmina Ridderkerk o <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/verkeer-en-vervoer/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">ładowarkach dla aut elektrycznych</a> i <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/duurzaamheid/duurzaam/verlengd-private-aansluiting/" target="_blank" rel="noopener noreferrer">przedłużonym przyłączu prywatnym</a>.</p></div>

<h2>Najem <em>czy VvE?</em></h2>
<p>Jeśli wynajmujesz, prace w swoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. W sprawie rozdzielnicy, okablowania albo nowego obwodu najpierw porozmawiaj z właścicielem. W budynku mieszkalnym o częściach wspólnych decyduje VvE. Dla wynajmujących i VvE mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Ridderkerk.</em></h2>
""" + services("Ridderkerk") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Czy przyjeżdżacie też do Ridderkerk?",
         "Tak. Pracujemy w całym Ridderkerk i w reszcie regionu Rotterdamu."),
        FAQ_SPEED("Ridderkerk"),
        FAQ_PRICE,
        ("Czy za Ridderkerk liczycie dodatkowo?",
         "Dostajesz z góry jedną jasną cenę za zlecenie, więc potem nie ma niespodzianek."),
        ("Czy mogę wnioskować w Ridderkerk o publiczną ładowarkę?",
         "Zwykle już nie. Od 2026 roku gmina stawia publiczne ładowarki tam, gdzie dane pokazują największą potrzebę. Wniosek jest możliwy tylko z własnym miejscem dla niepełnosprawnych. Gmina spodziewa się postawić nowe ładowarki w połowie 2027 roku."),
        ("Czy mogę ładować kablem przez chodnik?",
         "Nie. W Ridderkerk możesz ładować z mieszkania tylko, gdy auto stoi na twoim terenie. Kabel przez chodnik jest zabroniony, także z korytkiem, matą albo ramieniem. Pilotaż z przedłużonym przyłączem prywatnym się zakończył; gmina pracuje nad nowymi zasadami."),
        ("Czy potrzebuję pozwolenia na ładowarkę na moim podjeździe?",
         "Nie, według gminy na ładowarkę na własnym terenie nie trzeba pozwolenia. Jeśli wynajmujesz, potrzebujesz zgody właściciela. Podłączamy ładowarkę do własnego obwodu w twojej skrzynce."),
        ("Mam miejsce w garażu podziemnym. Jak mogę ładować?",
         "Porozmawiaj wtedy ze swoją VvE, bo garaż jest wspólny. VvE może dostać dotację na niezależne doradztwo w sprawie ładowania. Chętnie doradzimy w sprawie przyłącza i mocy instalacji."),
        ("Moja rozdzielnica w Bolnes albo Slikkerveer jest stara. Musi wyjść?",
         "Nie zawsze. Czasem wystarczy rozbudowa, na przykład o dodatkowy obwód albo różnicówkę. Jeśli są jeszcze bezpieczniki wkręcane albo nie ma różnicówki, wymiana jest często rozsądniejsza. Wyślij zdjęcie skrzynki, a dostaniesz radę i cenę."),
    ],
}
