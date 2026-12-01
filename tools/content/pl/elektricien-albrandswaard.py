import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-albrandswaard",
    "slug": "elektryk-albrandswaard",
    "short": "Elektryk w Albrandswaard",
    "title": "Elektryk Albrandswaard, Rhoon i Poortugaal | AlleKlussers",
    "desc": "Elektryk w Albrandswaard: Rhoon, Poortugaal i Portland. Rozdzielnica, awaria, indukcja, ładowarka i oświetlenie. Odpowiedź w 24 godziny, cena z góry.",
    "service": "Elektryk w Albrandswaard",
    "say": "„Rhoon, Poortugaal albo Portland? Przyjedziemy.”",
    "eyebrow": "Elektryk w Albrandswaard",
    "h1": "Twój elektryk w <em>Albrandswaard.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Rhoon, Poortugaal i Portland. Awarie, rozdzielnice, oświetlenie, ładowarki i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Albrandswaard. Chodzi o: ",
    "body": """
<h2>Elektryka w Albrandswaard, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Albrandswaard jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Albrandswaard składa się z trzech miejscowości: Rhoon, Poortugaal i Portland. Pracujemy we wszystkich trzech, od starej zabudowy przy groblach po nowe domy w Essendael i Portland. Z Rotterdam-Zuid dojeżdżamy szybko autostradą A15.</p>
<p>Rhoon i Poortugaal do połowy ubiegłego wieku były wsiami na groblach. Potem etapami dochodziły nowe dzielnice, od lat 50. do po 2000 roku. W starszych ulicach częściej trafiamy na rozdzielnicę z kilkoma obwodami; w Portland i Essendael instalacja jest nowsza, a pytania dotyczą częściej ładowania, oświetlenia i dodatkowych obwodów.</p>

<h2>Elektryka miejscowość po miejscowości <em>w Albrandswaard.</em></h2>
<p>Gmina Albrandswaard powstała w 1985 roku z Rhoon i Poortugaal. Od 2000 roku trzecią miejscowością jest Portland, część obszaru Vinex Midden-IJsselmonde, razem z Carnisselande w Barendrecht.</p>
<ul class="checks">
  <li>{check}<span><strong>Rhoon.</strong> Do połowy XX wieku długa wieś na grobli, potem mocno rozbudowana: w latach 50. okolice L.G. Molenaarstraat, w latach 50. i 60. Rhoon-Zuid, w latach 70. 't Ghijseland, w latach 80. Huyters i Rhoon-Noord, a na początku tego wieku Essendael. Im starsza dzielnica, tym częściej pod indukcję albo suszarkę potrzebna jest <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>.</span></li>
  <li>{check}<span><strong>Poortugaal.</strong> Stara wieś między portami Rotterdamu a Oude Maas, z dzielnicami jak Poortugaal-dorp, Valckestijn i Kasteeltuin. W starszych domach najpierw sprawdzamy <a href="/bedrading-vervangen-rotterdam/">okablowanie</a> i czy w skrzynce jest <a href="/aardlekschakelaar-rotterdam/">różnicówka</a>.</span></li>
  <li>{check}<span><strong>Portland.</strong> Najmłodsza miejscowość, budowana od 2000 roku. Chodzi tu często o <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym terenie, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenie zewnętrzne i gniazdko ogrodowe</a> albo <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobny obwód dla magazynu na wtyczkę</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Albrandswaard" target="_blank" rel="noopener noreferrer">Albrandswaard</a>, <a href="https://nl.wikipedia.org/wiki/Rhoon" target="_blank" rel="noopener noreferrer">Rhoon</a> i <a href="https://nl.wikipedia.org/wiki/Poortugaal" target="_blank" rel="noopener noreferrer">Poortugaal</a>.</p></div>

<h2>Ładowarka w Albrandswaard: <em>co wolno?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Własny teren.</strong> Z podjazdem, wiatą albo garażem możesz zamontować własną ładowarkę i podłączyć ją do skrzynki. Robimy to na własnym obwodzie i najpierw sprawdzamy, czy przyłącze da radę.</span></li>
  <li>{check}<span><strong>Żadnego korytka przez chodnik.</strong> Gmina nie pozwala ładować kablem przez korytko na chodniku.</span></li>
  <li>{check}<span><strong>Publiczne ładowarki.</strong> Samemu wnioskować już się nie da. Gmina stawia nowe ładowarki na podstawie prognoz i wykorzystania istniejących; według planu gminy nowa regionalna koncesja ma być wdrażana od października 2026.</span></li>
  <li>{check}<span><strong>Garaż VvE?</strong> Wtedy rozwiązanie ładowania organizuje wspólnota (VvE). Na niezależne doradztwo VvE może wnioskować o dotację w RVO.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (po niderlandzku):</strong> <a href="https://www.albrandswaard.nl/direct-regelen/wonen-leefomgeving-verbouwen/parkeren/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">Ładowarki dla aut elektrycznych</a>, gmina Albrandswaard.</p></div>

<h2>Najem <em>czy VvE?</em></h2>
<p>Jeśli wynajmujesz, prace w swoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. W sprawie rozdzielnicy, okablowania albo nowego obwodu najpierw porozmawiaj z właścicielem. W budynku mieszkalnym o częściach wspólnych decyduje VvE. Dla wynajmujących i VvE mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Albrandswaard.</em></h2>
""" + services("Albrandswaard") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Albrandswaard"),
        FAQ_PRICE,
        ("Czy przyjeżdżacie do Rhoon, Poortugaal i Portland?",
         "Tak. Pracujemy w całym Albrandswaard, a także w sąsiednim Barendrecht i Hoogvliet."),
        ("Czy mogę wnioskować w Albrandswaard o publiczną ładowarkę?",
         "Nie. Według gminy nie możesz już sam wnioskować o publiczną ładowarkę. Nowe ładowarki stawia się na podstawie prognoz i wykorzystania istniejących. Jeśli masz własny podjazd albo garaż, możemy tam zamontować ładowarkę."),
        ("Czy mogę ładować kablem przez chodnik albo przez korytko?",
         "Nie. Gmina Albrandswaard nie pozwala ładować przez korytko na chodniku. Ładuj na własnym terenie albo przy publicznej ładowarce."),
        ("Mój dom w 't Ghijseland jest z lat 70. Czy rozdzielnica jest jeszcze dobra?",
         "Często jeszcze działa, ale jest dostosowana do urządzeń z tamtego czasu. W mieszkaniach sprzed 1975 często nie ma różnicówki, chyba że skrzynkę później wymieniono. Jeśli chcesz dodać indukcję, suszarkę albo ładowarkę, często potrzebny jest dodatkowy obwód albo nowa skrzynka. Wyślij zdjęcie skrzynki."),
        ("Mieszkam w Portland albo Essendael. Co możecie dla mnie zrobić?",
         "W nowszych domach chodzi często o ładowarkę na własnym terenie, oświetlenie zewnętrzne, dodatkowe gniazdka albo osobny obwód dla magazynu na wtyczkę. Najpierw sprawdzamy, czy w rozdzielnicy jest miejsce."),
        ("Mam miejsce w garażu podziemnym. Jak mogę ładować?",
         "Porozmawiaj wtedy ze swoją VvE, bo garaż jest wspólny. VvE może dostać dotację na niezależne doradztwo w sprawie ładowania. Chętnie doradzimy w sprawie przyłącza i mocy instalacji."),
    ],
}
