import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-vlaardingen",
    "slug": "elektryk-vlaardingen",
    "short": "Elektryk w Vlaardingen",
    "title": "Elektryk Vlaardingen | AlleKlussers, szybko na miejscu",
    "desc": "Elektryk w Vlaardingen: Westwijk, Holy, Ambacht, Babberspolder, Oostwijk i centrum. Wymiana rozdzielnicy, awaria, indukcja. Odpowiedź w 24 godziny.",
    "service": "Elektryk w Vlaardingen",
    "say": "„Vlaardingen? Już jadę.”",
    "eyebrow": "Elektryk w Vlaardingen",
    "h1": "Twój elektryk w <em>Vlaardingen.</em>",
    "lede": "Z Rotterdam-Zuid szybko dojeżdżamy do Vlaardingen. Awarie, rozdzielnice, oświetlenie i wszystko, co dotyczy elektryki.",
    "wa": "Cześć AlleKlussers, szukam elektryka w Vlaardingen. Chodzi o: ",
    "body": """
<h2>Elektryka w Vlaardingen, <em>szybko załatwiona.</em></h2>
<p>AlleKlussers to firma elektryczna z Rotterdam-Zuid. Vlaardingen jest blisko, więc jesteśmy szybko. Odpowiedź dostajesz w ciągu 24 godzin, zawsze z jasną ceną z góry, a przy awarii jesteśmy dostępni 24/7.</p>
<p>W Vlaardingen pracujemy we wszystkich dzielnicach: w centrum przy Oude Haven, w Oostwijk, Vlaardinger Ambacht i Babberspolders, w Westwijk, Holy-Zuid i Holy-Noord oraz w nowej zabudowie Rivierzone. Z Rotterdam-Zuid dojeżdżamy szybko, a Schiedam jest tuż obok.</p>
<p>Vlaardingen ma mieszkania z prawie każdego okresu budowy i widać to w skrzynce. W przedwojennym Oostwijk i domach z lat 30. w Ambacht często trafiamy na stare okablowanie i rozdzielnicę z kilkoma obwodami. W powojennym Westwijk, Babberspolders i Holy chodzi często o skrzynkę, której nigdy nie dostosowano do indukcji, suszarki ani pompy ciepła.</p>

<h2>Elektryka dzielnica po dzielnicy <em>w Vlaardingen.</em></h2>
<p>Vlaardingen szybko rósł po wojnie. Najpierw powstały Westwijk i Babberspolders, potem Holy, które zajmuje dziś około jednej trzeciej zabudowanej powierzchni miasta. Każda dzielnica ma więc swój okres budowy, a każdy okres swoją skrzynkę.</p>
<ul class="checks">
  <li>{check}<span><strong>Centrum i Oude Haven.</strong> Zabytkowe budynki przy Oost- i Westhavenkade i w uliczkach za nimi, często z mieszkaniami na piętrze. Zanim cokolwiek podłączymy, sprawdzamy stan <a href="/bedrading-vervangen-rotterdam/">okablowania</a>. W zabytkowym budynku wcześniej ustalamy, jak najstaranniej i najmniej widocznie poprowadzić nowe przewody.</span></li>
  <li>{check}<span><strong>Oostwijk.</strong> W większości zbudowany przed II wojną światową; ponad 40 procent mieszkań to mieszkania na piętrze albo w blokach. Trafiamy tu jeszcze na rozdzielnice z kilkoma obwodami albo bez <a href="/aardlekschakelaar-rotterdam/">różnicówki</a>, a czasem na pomieszczenia, gdzie nie wszystko jest uziemione.</span></li>
  <li>{check}<span><strong>Vlaardinger Ambacht i Babberspolders.</strong> Od starej wsi Ambacht i wielu domów z lat 30. po domy z lat 50. w Babberspolders i odnowiony Babberspolder-Oost. Przy nowej kuchni albo remoncie pierwszym krokiem jest często <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a> albo <a href="/groepenkast-vervangen-rotterdam/">wymiana rozdzielnicy</a>.</span></li>
  <li>{check}<span><strong>Westwijk.</strong> Budowa ruszyła w 1954 roku, a pierwsi mieszkańcy dostali klucze w 1957. Przeważa średniowysoka zabudowa i trochę niskiej. W blokach skrzynka jest często mała, z kilkoma obwodami; do <a href="/inductiekookplaat-aansluiten-rotterdam/">płyty indukcyjnej</a>, suszarki albo zmywarki potrzebny jest wtedy <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Holy-Zuid i Holy-Noord.</strong> Budowane od końca lat 60., z wieżowcami i mieszkaniami socjalnymi, ale też z częściami z domami jednorodzinnymi i wolnostojącymi. Przy domach jednorodzinnych chodzi często o ładowarkę na własnym terenie, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">oświetlenie zewnętrzne i gniazdko ogrodowe</a> albo dodatkowe obwody.</span></li>
  <li>{check}<span><strong>Rivierzone i nowa zabudowa.</strong> Na południe od dworca Vlaardingen Centrum i nad rzeką powstają nowe mieszkania. Instalacja jest tam nowoczesna; pytania dotyczą raczej <a href="/lampen-ophangen-rotterdam/">oświetlenia</a>, <a href="/stopcontact-plaatsen-rotterdam/">dodatkowych gniazdek</a> albo ładowarki.</span></li>
</ul>
<div class="note-box"><p><strong>Źródła (po niderlandzku):</strong> <a href="https://www.vlaardingswonen.nl/De_wijken" target="_blank" rel="noopener noreferrer">Dzielnice, Wizja mieszkaniowa Vlaardingen 2020-2030</a> (gmina Vlaardingen) i Wikipedia o <a href="https://nl.wikipedia.org/wiki/Westwijk_(Vlaardingen)" target="_blank" rel="noopener noreferrer">Westwijk</a> i <a href="https://nl.wikipedia.org/wiki/Vlaardingen-Holy" target="_blank" rel="noopener noreferrer">Vlaardingen-Holy</a>.</p></div>

<h2>Rozdzielnica, indukcja <em>czy siła?</em></h2>
<p>Kto w Vlaardingen przechodzi z gazu na indukcję albo chce, żeby suszarka i zmywarka działały naraz, często trafia na ograniczenia rozdzielnicy. O tym, co jest potrzebne, decydują trzy pytania:</p>
<ul class="checks">
  <li>{check}<span><strong>Czy w skrzynce jest miejsce?</strong> Jest jeszcze miejsce na obwód kuchenny albo dodatkowy obwód, a na jednej różnicówce nie wisi więcej niż cztery obwody? Wtedy często wystarczy <a href="/groep-bijplaatsen-rotterdam/">dodatkowy obwód</a>.</span></li>
  <li>{check}<span><strong>Czy skrzynka jest przestarzała?</strong> Bezpieczniki wkręcane, brak różnicówki albo tylko jedna, albo brak wyłącznika głównego: wtedy lepszym wyborem jest zwykle <a href="/groepenkast-vervangen-rotterdam/">nowa rozdzielnica</a>.</span></li>
  <li>{check}<span><strong>Czy przyłącze ma dość mocy?</strong> Do indukcji zwykle tak, nawet przy jednej fazie. Jeśli dochodzą też pompa ciepła i ładowarka, liczymy, czy potrzebne jest <a href="/meterkast-verzwaren-rotterdam/">zwiększenie mocy do trzech faz</a>.</span></li>
</ul>
<p>Wyślij zdjęcie skrzynki na WhatsAppie. Wtedy z góry zobaczysz, co trzeba zrobić i ile to kosztuje.</p>

<h2>Ładowarka <em>w Vlaardingen.</em></h2>
<p>W Vlaardingen nie musisz wnioskować o publiczną ładowarkę. Gmina obserwuje wykorzystanie istniejących ładowarek i stawia nowe tam, gdzie są potrzebne, na podstawie obciążenia i liczby aut elektrycznych. Na mapie gminy są miejsca, gdzie w przyszłości może stanąć ładowarka.</p>
<p>Jeśli masz podjazd, wiatę albo garaż, montujemy tam <a href="/laadpaal-installeren-rotterdam/">własną ładowarkę</a> na własnym obwodzie. Najpierw sprawdzamy, czy skrzynka i przyłącze dadzą radę.</p>
<div class="note-box"><p><strong>Źródło (po niderlandzku):</strong> <a href="https://www.vlaardingen.nl/Onderwerpen/Duurzaamheid/Laadpaal_elektrisch_rijden" target="_blank" rel="noopener noreferrer">Ładowarka / jazda elektryczna</a>, gmina Vlaardingen.</p></div>

<h2>Najem, blok <em>czy VvE?</em></h2>
<p>Wiele osób w Vlaardingen wynajmuje mieszkanie albo mieszka w bloku ze wspólnotą (VvE). Prace w twoim mieszkaniu, jak dodatkowe gniazdko albo lampę, zwykle możesz zlecić sam. O rozdzielnicy, okablowaniu albo częściach wspólnych, jak oświetlenie klatki, decyduje właściciel albo VvE. Dla nich mamy <a href="/elektricien-verhuurders-vve-rotterdam/">osobną stronę</a>.</p>

<h2>W czym pomagamy <em>w Vlaardingen.</em></h2>
""" + services("Vlaardingen") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Czy przyjeżdżacie też do Vlaardingen?",
         "Tak. Pracujemy w całym Vlaardingen i w reszcie regionu Rotterdamu."),
        FAQ_SPEED("Vlaardingen"),
        FAQ_PRICE,
        ("Moja rozdzielnica jest stara. Czy trzeba ją wymienić?",
         "Nie zawsze. Czasem wystarczy rozbudowa, na przykład o dodatkowy obwód albo różnicówkę. Najpierw sprawdzamy, co jest i czego potrzebujesz. Dopiero gdy wymiana naprawdę ma sens, dostajesz na nią cenę."),
        ("Czy w Vlaardingen muszę wnioskować o publiczną ładowarkę?",
         "Nie. Według gminy Vlaardingen wniosek nie jest potrzebny: gmina sama patrzy na wykorzystanie istniejących ładowarek i liczbę aut elektrycznych i na tej podstawie stawia nowe. Jeśli masz podjazd, wiatę albo garaż, możesz też zamontować własną ładowarkę na własnym obwodzie."),
        ("Mieszkam na piętrze w Oostwijk. Na co zwracacie uwagę?",
         "W przedwojennych mieszkaniach najpierw patrzymy na okablowanie i rozdzielnicę: ile mają lat, czy wszystko jest uziemione i czy jest różnicówka. Potem omawiamy, co jest potrzebne do twoich planów, jak indukcja albo dodatkowe gniazdka. Cenę dostajesz z góry."),
        ("Czy mogę gotować na indukcji w moim mieszkaniu w Westwijk albo Holy?",
         "Zwykle tak. Większość płyt indukcyjnych potrzebuje obwodu kuchennego z perilex; często działa on spokojnie na przyłączu jednofazowym. Wyślij zdjęcie skrzynki na WhatsAppie, a powiemy, czy da się dołożyć obwód, czy skrzynkę trzeba najpierw rozbudować."),
        ("Czy potrzebuję siły?",
         "Do płyty indukcyjnej prawie nigdy. Przyłącze trójfazowe ma sens głównie wtedy, gdy naraz dochodzą pompa ciepła, ładowarka i indukcja. Moc przyłącza zwiększa operator sieci; my potem dostosowujemy rozdzielnicę. Najpierw liczymy, czy to potrzebne."),
        ("Wynajmuję mieszkanie. Mogę was wezwać?",
         "Przy drobnych rzeczach, które sam zamontowałeś, zwykle tak. W sprawie rozdzielnicy, okablowania albo nowego obwodu najpierw porozmawiaj z właścicielem albo spółdzielnią mieszkaniową. Dla wynajmujących i VvE mamy osobną stronę."),
    ],
}
