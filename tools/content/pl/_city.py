"""Shared Polish blocks for the town pages (not a page itself: the loader skips files starting with _)."""


def services(town):
    """The standard service list. `town` is the place name as used after "w", e.g. "Hoogvliet"."""
    return f"""<ul class="checks">
  <li>{{check}}<span><a href="/storing-elektra-rotterdam/">Usuwanie awarii</a>: brak prądu albo różnicówka, która ciągle wybija.</span></li>
  <li>{{check}}<span><a href="/groepenkast-vervangen-rotterdam/">Wymiana rozdzielnicy</a> albo jej <a href="/groep-bijplaatsen-rotterdam/">rozbudowa</a>, na przykład pod <a href="/inductiekookplaat-aansluiten-rotterdam/">indukcję</a> z <a href="/perilex-aansluiten-rotterdam/">gniazdem perilex</a> albo pompę ciepła.</span></li>
  <li>{{check}}<span><a href="/groep-bijplaatsen-rotterdam/">Dodatkowy obwód</a> dla pralki, suszarki, piekarnika albo klimatyzacji lub dla <a href="/infraroodpanelen-aansluiten-rotterdam/">paneli na podczerwień</a>.</span></li>
  <li>{{check}}<span><a href="/meterkast-verzwaren-rotterdam/">Zwiększenie mocy przyłącza</a> albo <a href="/krachtstroom-aansluiten-rotterdam/">podłączenie siły (400 V)</a> dla warsztatu, sauny albo ciężkiej maszyny.</span></li>
  <li>{{check}}<span><a href="/vrije-groep-stekkerbatterij-rotterdam/">Osobny obwód dla magazynu energii na wtyczkę</a> albo przygotowanie skrzynki pod <a href="/thuisbatterij-aansluiten-rotterdam/">domowy magazyn energii</a>, przed 2027 rokiem.</span></li>
  <li>{{check}}<span><a href="/lampen-ophangen-rotterdam/">Wieszanie lamp</a>, oczka i ściemniacze oraz <a href="/elektra-badkamer-rotterdam/">elektryka w nowej łazience</a>.</span></li>
  <li>{{check}}<span><a href="/stopcontact-plaatsen-rotterdam/">Montaż</a> albo przenoszenie gniazdek, w środku i <a href="/buitenverlichting-tuinstopcontact-rotterdam/">na zewnątrz w ogrodzie</a>.</span></li>
  <li>{{check}}<span><a href="/laadpaal-installeren-rotterdam/">Montaż ładowarki EV</a> przy domu albo firmie.</span></li>
  <li>{{check}}<span><a href="/elektra-keuring-rotterdam/">Przegląd instalacji elektrycznej</a> przy kupnie albo wynajmie mieszkania w {town}.</span></li>
</ul>"""


HOWTO = """<h2>Jak to <em>wygląda?</em></h2>
<p>Napisz na WhatsAppie, co trzeba zrobić, najlepiej ze zdjęciem. W ciągu 24 godzin dostaniesz odpowiedź i jasną cenę z góry. Umawiamy termin, który ci pasuje, wykonujemy pracę i na koniec wszystko razem sprawdzamy.</p>"""

FAQ_SPEED = lambda town: (f"Jak szybko elektryk może być u mnie w {town}?",
                          "Odpowiedź dostaniesz w ciągu 24 godzin. Przy awarii jesteśmy dostępni 24/7 i umawiamy wizytę najszybciej, jak się da.")
FAQ_PRICE = ("Ile to kosztuje?",
             "To zależy od zlecenia. Zawsze najpierw dostajesz cenę, więc z góry wiesz, na czym stoisz.")
FAQ_RENT = ("Wynajmuję mieszkanie. Mogę was sam wezwać?",
            "Przy drobnych pracach w mieszkaniu, na przykład lampie albo dodatkowym gniazdku, zwykle tak. Rozdzielnica, okablowanie i skrzynka elektryczna należą do właściciela; problemy z nimi zgłoś najpierw właścicielowi albo spółdzielni mieszkaniowej.")
