"""Shared German blocks for the town pages (not a page itself: the loader skips files starting with _)."""


def services(town):
    """The standard service list. `town` is the place name, e.g. "Hoogvliet"."""
    return f"""<ul class="checks">
  <li>{{check}}<span><a href="/storing-elektra-rotterdam/">Störungen beheben</a>: Stromausfall oder ein FI-Schalter, der immer wieder auslöst.</span></li>
  <li>{{check}}<span><a href="/groepenkast-vervangen-rotterdam/">Sicherungskasten erneuern</a> oder <a href="/groep-bijplaatsen-rotterdam/">erweitern</a>, zum Beispiel für <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktion</a> mit <a href="/perilex-aansluiten-rotterdam/">Perilex-Anschluss</a> oder eine Wärmepumpe.</span></li>
  <li>{{check}}<span><a href="/groep-bijplaatsen-rotterdam/">Zusätzlicher Stromkreis</a> für Waschmaschine, Trockner, Backofen oder Klimaanlage oder für <a href="/infraroodpanelen-aansluiten-rotterdam/">Infrarotheizungen</a>.</span></li>
  <li>{{check}}<span><a href="/meterkast-verzwaren-rotterdam/">Hausanschluss verstärken</a> oder <a href="/krachtstroom-aansluiten-rotterdam/">Starkstrom anschließen</a> für Werkstatt, Sauna oder schwere Maschinen.</span></li>
  <li>{{check}}<span><a href="/vrije-groep-stekkerbatterij-rotterdam/">Eigener Stromkreis für einen Steckerspeicher</a> oder den Zählerschrank für einen <a href="/thuisbatterij-aansluiten-rotterdam/">Heimspeicher</a> vorbereiten, rechtzeitig vor 2027.</span></li>
  <li>{{check}}<span><a href="/lampen-ophangen-rotterdam/">Lampen aufhängen</a>, Spots und Dimmer sowie die <a href="/elektra-badkamer-rotterdam/">Elektrik für ein neues Bad</a>.</span></li>
  <li>{{check}}<span><a href="/stopcontact-plaatsen-rotterdam/">Steckdosen setzen</a> oder versetzen, drinnen und <a href="/buitenverlichting-tuinstopcontact-rotterdam/">draußen im Garten</a>.</span></li>
  <li>{{check}}<span><a href="/laadpaal-installeren-rotterdam/">Wallbox installieren</a> an Ihrem Haus oder Betrieb.</span></li>
  <li>{{check}}<span><a href="/elektra-keuring-rotterdam/">Elektroprüfung</a> beim Kauf oder bei der Vermietung einer Wohnung in {town}.</span></li>
</ul>"""


HOWTO = """<h2>So <em>läuft es ab.</em></h2>
<p>Schicken Sie uns per WhatsApp, was gemacht werden soll, gern mit einem Foto. Sie bekommen innerhalb von 24 Stunden eine Antwort und vorab einen klaren Preis. Wir vereinbaren einen Termin, der Ihnen passt, führen die Arbeit aus und gehen danach alles gemeinsam mit Ihnen durch.</p>"""

FAQ_SPEED = lambda town: (f"Wie schnell kann ein Elektriker in {town} bei mir sein?",
                          "Sie bekommen innerhalb von 24 Stunden eine Antwort. Bei Störungen sind wir rund um die Uhr erreichbar und vereinbaren so schnell wie möglich einen Termin.")
FAQ_PRICE = ("Was kostet das?",
             "Das hängt vom Auftrag ab. Sie bekommen immer zuerst einen Preis, damit Sie vorher wissen, woran Sie sind.")
FAQ_RENT = ("Ich wohne zur Miete. Darf ich Sie selbst beauftragen?",
            "Für kleine Arbeiten in Ihrer Wohnung, etwa eine Lampe oder eine zusätzliche Steckdose, meistens ja. Sicherungskasten, Leitungen und Zählerschrank gehören dem Vermieter; melden Sie Probleme damit zuerst Ihrem Vermieter oder der Wohnungsbaugesellschaft.")
