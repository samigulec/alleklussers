import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-rotterdam-zuid",
    "slug": "elektryk-rotterdam-zuid",
    "short": "Elektryk w Rotterdam-Zuid",
    "title": "Elektryk Rotterdam-Zuid | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Rotterdam-Zuid: Feijenoord, Charlois i IJsselmonde, od Tarwewijk po Kop van Zuid. Awaria, rozdzielnica, indukcja. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Rotterdam-Zuid",
    "say": "„Zuid? Tu mamy siedzibę.”",
    "eyebrow": "Elektryk w Rotterdam-Zuid",
    "h1": "Twój elektryk w <em>Rotterdam-Zuid.</em>",
    "lede": "Sami mamy siedzibę w Zuid, przy Walravenstraat. Awarie, rozdzielnice, indukcja, oświetlenie i wszystko, co dotyczy elektryki, w Feijenoord, Charlois i IJsselmonde.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Rotterdam-Zuid. Chodzi o: ",
    "body": """
<h2>Elektryka w Rotterdam-Zuid, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid; nasz adres to Walravenstraat 17. W Zuid jesteśmy więc u ciebie szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Pracujemy we wszystkich dzielnicach Zuid: w Feijenoord (Afrikaanderwijk, Bloemhof, Hillesluis, Feijenoord, Katendrecht, Noordereiland, Kop van Zuid i Vreewijk), w Charlois (Tarwewijk, Carnisse, Oud-Charlois, Zuidwijk, Pendrecht, Wielewaal i Heijplaat) i w IJsselmonde (Oud-IJsselmonde, Lombardijen, Groot-IJsselmonde, Beverwaard i De Veranda).</p>
<p>W Zuid stoją mieszkania z prawie każdego okresu ubiegłego wieku. W przedwojennych dzielnicach nad Mozą, jak Tarwewijk i Bloemhof, często są jeszcze stare rozdzielnice i okablowanie. W powojennych dzielnicach, jak Zuidwijk, Pendrecht i Lombardijen, skrzynka jest często mała i nigdy nie dostosowana do indukcji, suszarki ani pompy ciepła. Na Kop van Zuid i w De Veranda instalacja jest nowa, a pytania dotyczą raczej oświetlenia, dodatkowych gniazdek albo ładowania w garażu.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Zuid.</em></h2>
<p>Rotterdam-Zuid składa się z trzech obszarów: Feijenoord, Charlois i IJsselmonde. To, co jest w twojej skrzynce, zależy głównie od tego, kiedy zbudowano twoją dzielnicę.</p>
<ul class="checks">
  <li>{check}<span><strong>Tarwewijk, Bloemhof i inne dzielnice nad Mozą.</strong> Tarwewijk powstała w latach 1900–1930 dla robotników portowych, głównie z kamienicami z klatkami i małymi domami jednorodzinnymi. Bloemhof zbudowano na początku lat 20. Trafiamy tu jeszcze na rozdzielnice z bezpiecznikami wkręcanymi, mało obwodów, brak <a href="/aardlekschakelaar-rotterdam/">różnicówki</a> i czasem pomieszczenia bez uziemienia. Zanim cokolwiek dołożymy, najpierw patrzymy na <a href="/bedrading-vervangen-rotterdam/">okablowanie</a>.</span></li>
  <li>{check}<span><strong>Vreewijk.</strong> Miasto-ogród, w którym pierwsze domy oddano w 1919 roku. Vreewijk to chroniony krajobraz miejski z prawie 300 zabytkami. Pracujemy tu szczególnie starannie i wcześniej ustalamy, którędy pójdą nowe przewody.</span></li>
  <li>{check}<span><strong>Zuidwijk i Pendrecht.</strong> Zbudowane w latach 50. W Pendrecht mieszkania były celowo małe, średnio nie większe niż 53 metry kwadratowe. Skrzynka w tych blokach jest często ciasna. Do <a href="/inductiekookplaat-aansluiten-rotterdam/">płyty indukcyjnej</a>, suszarki albo zmywarki często potrzebny jest <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Lombardijen i Groot-IJsselmonde.</strong> Lombardijen zbudowano na początku lat 60., z szeregowcami i blokami. Przy nowej kuchni albo remoncie pierwszym krokiem jest tu często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>.</span></li>
  <li>{check}<span><strong>Kop van Zuid, Katendrecht i De Veranda.</strong> Kop van Zuid buduje się od 1994 roku na dawnych terenach portowych. W tych mieszkaniach instalacja jest nowoczesna; pytania dotyczą raczej <a href="/lampen-ophangen-rotterdam/">oświetlenia</a>, <a href="/stopcontact-plaatsen-rotterdam/">dodatkowych gniazdek</a> albo ładowania w garażu VvE.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (niderlandzka Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Rotterdam-Zuid" target="_blank" rel="noopener noreferrer">Rotterdam-Zuid</a>, <a href="https://nl.wikipedia.org/wiki/Tarwewijk" target="_blank" rel="noopener noreferrer">Tarwewijk</a>, <a href="https://nl.wikipedia.org/wiki/Bloemhof_(Rotterdam)" target="_blank" rel="noopener noreferrer">Bloemhof</a>, <a href="https://nl.wikipedia.org/wiki/Vreewijk_(Rotterdam)" target="_blank" rel="noopener noreferrer">Vreewijk</a>, <a href="https://nl.wikipedia.org/wiki/Zuidwijk_(Rotterdam)" target="_blank" rel="noopener noreferrer">Zuidwijk</a>, <a href="https://nl.wikipedia.org/wiki/Pendrecht" target="_blank" rel="noopener noreferrer">Pendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Lombardijen" target="_blank" rel="noopener noreferrer">Lombardijen</a> i <a href="https://nl.wikipedia.org/wiki/Kop_van_Zuid" target="_blank" rel="noopener noreferrer">Kop van Zuid</a>.</p></div>

<h2>Awaria w Zuid? <em>Jesteśmy tuż za rogiem.</em></h2>
<p>Zgasł prąd albo różnicówka ciągle wybija? Najpierw sprawdź, czy to tylko u ciebie, czy na całej ulicy. Jeśli tylko u ciebie, wyłącz wszystkie obwody i włączaj je po kolei; tak zobaczysz, który obwód sprawia problem. Jeśli to nie pomoże, napisz do nas. Jesteśmy dostępni 24/7 i sami mamy siedzibę w Zuid. Więcej wskazówek na naszej stronie o <a href="/storing-elektra-rotterdam/">awariach</a>.</p>

<h2>Najem, spółdzielnia <em>czy VvE?</em></h2>
<p>W Zuid wiele osób wynajmuje mieszkanie, często od spółdzielni mieszkaniowej. Drobne rzeczy w mieszkaniu, jak lampę albo dodatkowe gniazdko, zwykle możesz zlecić sam. Rozdzielnica, okablowanie i skrzynka należą do właściciela: problemy z nimi zgłoś najpierw spółdzielni albo właścicielowi. W budynkach mieszkalnych o częściach wspólnych, jak oświetlenie klatki albo ładowarki w garażu, decyduje wspólnota (VvE). Dla wynajmujących i VvE mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>Ładowanie <em>w Rotterdamie.</em></h2>
<p>W Rotterdamie kabel do ładowania nie może biec przez chodnik ani nad nim, nawet przykryty. Jeśli masz własny podjazd albo garaż, montujemy tam <a href="/laadpaal-installeren-rotterdam/">ładowarkę</a> na własnym obwodzie. Bez własnego terenu ładujesz przy publicznej ładowarce; na naszej stronie o ładowarkach przeczytasz, jak gmina je stawia.</p>

<h2>W czym pomagamy <em>w Rotterdam-Zuid.</em></h2>
""" + services("Rotterdam-Zuid") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Rotterdam-Zuid"),
        FAQ_PRICE,
        ("Czy przyjeżdżacie do całego Rotterdam-Zuid?",
         "Tak. Sami mamy siedzibę przy Walravenstraat i pracujemy we wszystkich dzielnicach Feijenoord, Charlois i IJsselmonde, a także tuż za granicą w Barendrecht, Ridderkerk i Albrandswaard."),
        ("Moje mieszkanie w Tarwewijk ma jeszcze bezpieczniki wkręcane. Czy to niebezpieczne?",
         "Same bezpieczniki wkręcane nie są od razu niebezpieczne, ale taka skrzynka zwykle nie ma różnicówek albo ma ich za mało. One wyłączają prąd, gdy gdzieś ucieka, na przykład przez zepsute urządzenie. Wyślij zdjęcie skrzynki na WhatsAppie, a powiemy, czy wystarczy rozbudowa, czy rozsądniejsza jest nowa rozdzielnica."),
        ("Czy pracujecie też w Vreewijk, z tymi wszystkimi zabytkami?",
         "Tak. Vreewijk to chroniony krajobraz miejski z prawie 300 zabytkami. Wcześniej ustalamy, jak poprowadzić nowe przewody jak najstaranniej i najmniej widocznie. Jeśli mieszkasz w zabytku państwowym, niektóre zmiany mogą wymagać pozwolenia; sprawdzamy to z tobą, zanim zaczniemy."),
        ("Wynajmuję od spółdzielni. Mogę was wezwać?",
         "Przy drobnych rzeczach w mieszkaniu, jak lampa albo dodatkowe gniazdko, zwykle tak. Rozdzielnica, okablowanie i skrzynka należą do właściciela; w ich sprawie zgłoś się najpierw do spółdzielni albo właściciela. Wynajmujący i VvE mogą też zlecić nam pracę bezpośrednio."),
        ("Czy mogę gotować na indukcji w moim mieszkaniu w Zuidwijk albo Pendrecht?",
         "Zwykle tak. Większość płyt indukcyjnych potrzebuje obwodu kuchennego z perilex; często działa on na zwykłym przyłączu jednofazowym. W blokach z lat 50. skrzynka jest często mała, z kilkoma obwodami, więc czasem trzeba ją najpierw rozbudować. Na pierwszą odpowiedź wystarczy zdjęcie skrzynki."),
        ("Mieszkam na Kop van Zuid. Czy mogę mieć ładowarkę w garażu?",
         "Decyduje o tym VvE, bo garaż jest wspólny. Często VvE wybiera jeden plan dla całego garażu, żeby przyłącze nie było przeciążone. Chętnie doradzimy zarządowi albo zarządcy."),
        ("Czy w Rotterdamie mogę ładować auto kablem przez chodnik?",
         "Nie. Gmina Rotterdam nie pozwala na kabel przez chodnik ani nad nim, nawet przykryty. Ładuj na własnym terenie albo przy publicznej ładowarce. Więcej na naszej stronie o ładowarkach."),
    ],
}
