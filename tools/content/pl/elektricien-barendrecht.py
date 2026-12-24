import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-barendrecht",
    "slug": "elektryk-barendrecht",
    "short": "Elektryk w Barendrecht",
    "title": "Elektryk Barendrecht | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Barendrecht: Carnisselande, Smitshoek, stara wieś i centrum. Ładowarka, rozdzielnica, dodatkowy obwód, awaria. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Barendrecht",
    "say": "„Barendrecht? To ładujemy.”",
    "eyebrow": "Elektryk w Barendrecht",
    "h1": "Twój elektryk w <em>Barendrecht.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Barendrecht. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Barendrecht. Chodzi o: ",
    "body": """
<h2>Elektryka w Barendrecht, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Barendrecht jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>Barendrecht jest kilka minut od nas w Rotterdam-Zuid. Pracujemy w całej miejscowości: w starej wsi przy wieży ciśnień i Dorpsstraat, w centrum przy Middenbaan, w okolicznych dzielnicach oraz w Carnisselande i Smitshoek po drugiej stronie autostrady A29. Smitshoek jest nawet w zasięgu spaceru od rotterdamskiej dzielnicy Zuidwijk.</p>
<p>Barendrecht mocno urósł: z około 2200 mieszkań w 1961 roku do ponad 18 000 w 2011. Dlatego obok starych wiejskich domów są głównie mieszkania z okresu po 1960 roku. W starszych ulicach częściej trafiamy na rozdzielnicę z kilkoma obwodami. W Carnisselande i Smitshoek instalacja jest młodsza, ale też dostosowana do urządzeń z około 2000 roku: indukcja, pompa ciepła albo ładowarka wymagają wtedy często dodatkowych obwodów.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Barendrecht.</em></h2>
<p>W 1930 roku w Barendrecht mieszkało niecałe 5000 osób, około 2010 prawie 50 000. Ten wzrost to głównie dzielnice powojenne i dzielnica Vinex Carnisselande. To, co jest w skrzynce, mocno zależy od okolicy.</p>
<ul class="checks">
  <li>{check}<span><strong>Stara wieś i centrum.</strong> Przy wieży ciśnień, Dorpsstraat i Middenbaan stoją najstarsze domy Barendrecht, obok sklepów i mieszkań na piętrze. Tu najpierw sprawdzamy stan <a href="/bedrading-vervangen-rotterdam/">okablowania</a> i czy w skrzynce jest <a href="/aardlekschakelaar-rotterdam/">różnicówka</a>, zanim cokolwiek dołożymy.</span></li>
  <li>{check}<span><strong>Dzielnice z lat wzrostu.</strong> Wokół centrum jest wiele domów jednorodzinnych i bloków z okresu szybkiego wzrostu po 1960 roku. Przy nowej kuchni albo remoncie pierwszym krokiem jest często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>, zwłaszcza jeśli są w niej jeszcze bezpieczniki wkręcane.</span></li>
  <li>{check}<span><strong>Carnisselande.</strong> Dzielnica Vinex między starym Barendrecht a Smitshoek, budowana od 1997 roku, z około 7500 mieszkaniami i ponad 14 000 mieszkańców. Meerwede to część Barendrecht z największą liczbą mieszkańców. Instalacja jest tu zwykle w porządku, ale często ma mało wolnych miejsc. Do <a href="/inductiekookplaat-aansluiten-rotterdam/">indukcji</a>, suszarki albo pompy ciepła potrzebny jest wtedy <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Smitshoek, Riederhoek i Vrijheidsakker.</strong> „Wiejski trójkąt” Carnisselande, ze starą zabudową Smitshoek wzdłuż grobli. Chodzi tu często o ładowarkę na własnym terenie, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenie zewnętrzne i gniazdko ogrodowe</a> albo <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobny obwód dla magazynu na wtyczkę</a>.</span></li>
  <li>{check}<span><strong>Tereny przemysłowe.</strong> W lokalach firmowych i sklepach usuwamy awarie, montujemy oświetlenie i kładziemy dodatkowe obwody.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (Wikipedia):</strong> <a href="https://en.wikipedia.org/wiki/Barendrecht" target="_blank" rel="noopener noreferrer">Barendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Carnisselande" target="_blank" rel="noopener noreferrer">Carnisselande</a> i <a href="https://nl.wikipedia.org/wiki/Smitshoek" target="_blank" rel="noopener noreferrer">Smitshoek</a> (dwa ostatnie po niderlandzku).</p></div>

<h2>Ładowarka w Barendrecht: <em>co wolno?</em></h2>
<p>Gmina Barendrecht stosuje „drabinę ładowania”: najpierw ładowanie na własnym terenie, dopiero potem w przestrzeni publicznej. Trzy rzeczy, które warto wiedzieć:</p>
<ul class="checks">
  <li>{check}<span><strong>Żadnego kabla przez chodnik.</strong> Gmina nie pozwala ładować z mieszkania na publicznym miejscu parkingowym kablem przez chodnik. W tym Barendrecht idzie za zasadami Rotterdamu.</span></li>
  <li>{check}<span><strong>Publiczna ładowarka: ładowarka idzie za autem.</strong> Jeśli jesteś zdany na publiczne miejsce parkingowe, możesz wnioskować o publiczny punkt ładowania, gdy tylko masz albo zamówiłeś auto elektryczne. Gmina dąży do tego, żeby taki punkt był w promieniu 200 metrów od wnioskującego.</span></li>
  <li>{check}<span><strong>Masz własny podjazd albo garaż?</strong> Wtedy publicznej ładowarki nie będzie. Montujemy <a href="/laadpaal-installeren-rotterdam/">ładowarkę na twoim terenie</a> na własnym obwodzie i najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę. Jeśli jest za ciasno, liczymy, czy potrzebne jest <a href="/meterkast-verzwaren-rotterdam/">zwiększenie mocy do trzech faz</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Źródło (po niderlandzku):</strong> <a href="https://lokaleregelgeving.overheid.nl/CVDR663334" target="_blank" rel="noopener noreferrer">Plan wdrożenia ładowarek Barendrecht 2021</a> (gmina Barendrecht, obowiązuje od 27 października 2021).</p></div>

<h2>Panele słoneczne <em>bez salderowania.</em></h2>
<p>Masz panele słoneczne? 1 stycznia 2027 skończyło się holenderskie salderowanie: tego, co oddajesz, nie rozliczysz już z tym, co pobierasz. Bardziej liczy się teraz zużywanie prądu samemu, gdy świeci słońce, na przykład przez inteligentne ładowanie auta albo magazyn na wtyczkę. Do magazynu na wtyczkę kładziemy <a href="/vrije-groep-stekkerbatterij-rotterdam/">osobny obwód</a>, żeby nie wisiał na obwodzie pełnym innych urządzeń. Przeczytaj też, co <a href="/salderen-stopt-2027/">koniec salderowania</a> oznacza dla twojej skrzynki.</p>

<h2>Najem <em>czy VvE?</em></h2>
<p>Jeśli wynajmujesz, prace w swoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. W sprawie rozdzielnicy, okablowania albo nowego obwodu najpierw porozmawiaj z właścicielem. W budynku mieszkalnym o częściach wspólnych, jak oświetlenie korytarza czy ładowarki w garażu, decyduje wspólnota (VvE). Dla wynajmujących i VvE mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Barendrecht.</em></h2>
""" + services("Barendrecht") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Czy przyjeżdżacie też do Barendrecht?",
         "Tak. Pracujemy w całym Barendrecht i w reszcie regionu Rotterdamu."),
        FAQ_SPEED("Barendrecht"),
        FAQ_PRICE,
        ("Czy w Barendrecht mogę ładować auto kablem przez chodnik?",
         "Nie. Gmina Barendrecht nie pozwala ładować z mieszkania na publicznym miejscu parkingowym kablem przez chodnik, zgodnie z zasadami Rotterdamu. Ładuj na własnym terenie albo wnioskuj o publiczną ładowarkę, jeśli jesteś zdany na publiczne miejsce."),
        ("Kiedy mogę wnioskować o publiczną ładowarkę?",
         "Według planu gminy możesz, jeśli nie masz własnego miejsca parkingowego i masz albo zamówiłeś auto elektryczne („ładowarka idzie za autem”). Gmina dąży do punktu ładowania w promieniu 200 metrów od wnioskującego. Jeśli masz podjazd albo garaż, publicznej ładowarki nie będzie, a my chętnie zamontujemy ładowarkę na twoim terenie."),
        ("Mój dom w Carnisselande jest z około 2000 roku. Czy rozdzielnica jest jeszcze dobra?",
         "Często tak, ale jest dostosowana do urządzeń z tamtego czasu. Jeśli chcesz dodać indukcję, suszarkę, pompę ciepła albo ładowarkę, często potrzebny jest dodatkowy obwód albo większa skrzynka, gdy nie ma już miejsca. Wyślij zdjęcie skrzynki na WhatsAppie, a powiemy, co jest potrzebne."),
        ("Czy możecie położyć naraz ładowarkę i obwód dla magazynu na wtyczkę?",
         "Tak. Najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę, i dajemy ładowarce i magazynowi osobne obwody."),
        ("Co się zmieniło, odkąd skończyło się salderowanie?",
         "Od 1 stycznia 2027 nie możesz już rozliczać prądu z paneli z tym, co pobierasz. Bardziej opłaca się teraz zużywać go samemu, na przykład ładując auto w dzień albo włączając urządzenia, gdy świeci słońce. Do magazynu na wtyczkę kładziemy osobny obwód."),
        ("Mieszkam w starej wsi. Na co zwracacie uwagę?",
         "W starszych domach najpierw patrzymy na okablowanie i rozdzielnicę: ile mają lat, czy wszystko jest uziemione i czy są różnicówki. Potem omawiamy, co jest potrzebne do twoich planów. Cenę dostajesz z góry."),
        ("Czy pracujecie też w Smitshoek i Rhoon?",
         "Tak. Smitshoek należy do naszego obszaru, także część z kodem pocztowym Rhoon. Możesz nas też wezwać do Rhoon i Poortugaal."),
    ],
}
