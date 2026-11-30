import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-rotterdam-zuid",
    "slug": "elektriker-rotterdam-zuid",
    "short": "Elektriker in Rotterdam-Zuid",
    "title": "Elektriker Rotterdam-Zuid | AlleKlussers, schnell vor Ort",
    "desc": "Elektriker in Rotterdam-Zuid: Feijenoord, Charlois und IJsselmonde, von der Tarwewijk bis zur Kop van Zuid. Störung, Sicherungskasten, Induktion. 24 h Antwort.",
    "service": "Elektriker in Rotterdam-Zuid",
    "say": "„Zuid? Da sitzen wir selbst.“",
    "eyebrow": "Elektriker in Rotterdam-Zuid",
    "h1": "Ihr Elektriker in <em>Rotterdam-Zuid.</em>",
    "lede": "Wir sitzen selbst in Zuid, an der Walravenstraat. Für Störungen, Sicherungskästen, Induktion, Beleuchtung und alles rund um die Elektrik, in Feijenoord, Charlois und IJsselmonde.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Rotterdam-Zuid. Es geht um: ",
    "body": """
<h2>Elektrik in Rotterdam-Zuid, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid; unsere Adresse ist Walravenstraat 17. In Zuid sind wir also schnell bei Ihnen. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>Wir arbeiten in allen Vierteln in Zuid: in Feijenoord (Afrikaanderwijk, Bloemhof, Hillesluis, Feijenoord, Katendrecht, Noordereiland, Kop van Zuid und Vreewijk), in Charlois (Tarwewijk, Carnisse, Oud-Charlois, Zuidwijk, Pendrecht, Wielewaal und Heijplaat) und in IJsselmonde (Oud-IJsselmonde, Lombardijen, Groot-IJsselmonde, Beverwaard und De Veranda).</p>
<p>In Zuid stehen Wohnungen aus fast jeder Zeit des letzten Jahrhunderts. In den Vorkriegsvierteln an der Maas, etwa der Tarwewijk und Bloemhof, gibt es oft noch alte Sicherungskästen und Leitungen. In den Nachkriegsvierteln wie Zuidwijk, Pendrecht und Lombardijen ist der Zählerschrank oft klein und nie an Induktion, Trockner oder Wärmepumpe angepasst worden. In der Kop van Zuid und in De Veranda ist die Installation neu, und Fragen gehen eher um Beleuchtung, zusätzliche Steckdosen oder Laden in der Tiefgarage.</p>

<h2>Elektrik Viertel für Viertel <em>in Zuid.</em></h2>
<p>Rotterdam-Zuid besteht aus drei Gebieten: Feijenoord, Charlois und IJsselmonde. Was in Ihrem Zählerschrank steckt, hängt vor allem davon ab, wann Ihr Viertel gebaut wurde.</p>
<ul class="checks">
  <li>{check}<span><strong>Tarwewijk, Bloemhof und die anderen Viertel an der Maas.</strong> Die Tarwewijk wurde zwischen 1900 und 1930 für Hafenarbeiter gebaut, vor allem mit Treppenhauswohnungen und kleinen Einfamilienhäusern. Bloemhof entstand Anfang der 1920er-Jahre. Hier finden wir noch Sicherungskästen mit Schraubsicherungen, wenige Stromkreise, keinen <a href="/aardlekschakelaar-rotterdam/">FI-Schalter</a> und manchmal Räume ohne Schutzkontakt. Bevor wir etwas ergänzen, schauen wir zuerst auf die <a href="/bedrading-vervangen-rotterdam/">Leitungen</a>.</span></li>
  <li>{check}<span><strong>Vreewijk.</strong> Die Gartenstadt, in der 1919 die ersten Wohnungen übergeben wurden. Vreewijk ist ein geschütztes Stadtbild mit fast 300 Denkmälern. Wir arbeiten hier besonders sorgfältig und besprechen vorher, wie neue Leitungen verlaufen.</span></li>
  <li>{check}<span><strong>Zuidwijk und Pendrecht.</strong> Gebaut in den 1950er-Jahren. In Pendrecht waren die Wohnungen bewusst klein, im Schnitt nicht größer als 53 Quadratmeter. Der Zählerschrank ist in diesen Wohnblöcken oft eng. Für ein <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktionskochfeld</a>, einen Trockner oder Geschirrspüler ist oft ein <a href="/groep-bijplaatsen-rotterdam/">zusätzlicher Stromkreis</a> nötig.</span></li>
  <li>{check}<span><strong>Lombardijen und Groot-IJsselmonde.</strong> Lombardijen wurde Anfang der 1960er-Jahre gebaut, mit Reihenhäusern und Wohnblöcken. Bei einer neuen Küche oder einem Umbau ist hier <a href="/groep-bijplaatsen-rotterdam/">Erweitern</a> oder <a href="/groepenkast-vervangen-rotterdam/">Erneuern des Sicherungskastens</a> oft der erste Schritt.</span></li>
  <li>{check}<span><strong>Kop van Zuid, Katendrecht und De Veranda.</strong> Die Kop van Zuid wird seit 1994 auf altem Hafengelände gebaut. In diesen Wohnungen ist die Installation modern; Fragen gehen eher um <a href="/lampen-ophangen-rotterdam/">Beleuchtung</a>, <a href="/stopcontact-plaatsen-rotterdam/">zusätzliche Steckdosen</a> oder Laden in der Tiefgarage der VvE.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (niederländische Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Rotterdam-Zuid" target="_blank" rel="noopener noreferrer">Rotterdam-Zuid</a>, <a href="https://nl.wikipedia.org/wiki/Tarwewijk" target="_blank" rel="noopener noreferrer">Tarwewijk</a>, <a href="https://nl.wikipedia.org/wiki/Bloemhof_(Rotterdam)" target="_blank" rel="noopener noreferrer">Bloemhof</a>, <a href="https://nl.wikipedia.org/wiki/Vreewijk_(Rotterdam)" target="_blank" rel="noopener noreferrer">Vreewijk</a>, <a href="https://nl.wikipedia.org/wiki/Zuidwijk_(Rotterdam)" target="_blank" rel="noopener noreferrer">Zuidwijk</a>, <a href="https://nl.wikipedia.org/wiki/Pendrecht" target="_blank" rel="noopener noreferrer">Pendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Lombardijen" target="_blank" rel="noopener noreferrer">Lombardijen</a> und <a href="https://nl.wikipedia.org/wiki/Kop_van_Zuid" target="_blank" rel="noopener noreferrer">Kop van Zuid</a>.</p></div>

<h2>Störung in Zuid? <em>Wir sind gleich um die Ecke.</em></h2>
<p>Fällt der Strom aus oder löst der FI-Schalter immer wieder aus? Schauen Sie zuerst, ob es nur bei Ihnen ist oder in der ganzen Straße. Ist es nur bei Ihnen, schalten Sie alle Stromkreise aus und einzeln wieder ein; so sehen Sie, welcher Stromkreis das Problem macht. Klappt es nicht, schreiben Sie uns. Wir sind rund um die Uhr erreichbar und sitzen selbst in Zuid. Mehr Tipps auf unserer Seite zu <a href="/storing-elektra-rotterdam/">Störungen</a>.</p>

<h2>Miete, Wohnungsbaugesellschaft <em>oder VvE?</em></h2>
<p>In Zuid wohnen viele zur Miete, oft bei einer Wohnungsbaugesellschaft. Kleine Dinge in Ihrer Wohnung, etwa eine Lampe oder eine zusätzliche Steckdose, können Sie meist selbst machen lassen. Sicherungskasten, Leitungen und Zählerschrank gehören dem Vermieter: Melden Sie Probleme damit zuerst bei Ihrer Wohnungsbaugesellschaft oder Ihrem Vermieter. In Wohngebäuden entscheidet die Eigentümergemeinschaft (VvE) über Gemeinschaftsteile, etwa die Treppenhausbeleuchtung oder Wallboxen in der Tiefgarage. Für Vermieter und VvEs haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Laden <em>in Rotterdam.</em></h2>
<p>In Rotterdam darf ein Ladekabel nicht über oder oberhalb des Gehwegs liegen, auch nicht abgedeckt. Haben Sie eine eigene Einfahrt oder Garage, setzen wir dort eine <a href="/laadpaal-installeren-rotterdam/">Wallbox</a> an einen eigenen Stromkreis. Ohne eigenen Grund laden Sie an einer öffentlichen Ladesäule; auf unserer Wallbox-Seite lesen Sie, wie die Gemeinde sie aufstellt.</p>

<h2>Wie wir Ihnen <em>in Rotterdam-Zuid helfen.</em></h2>
""" + services("Rotterdam-Zuid") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Rotterdam-Zuid"),
        FAQ_PRICE,
        ("Kommen Sie in ganz Rotterdam-Zuid?",
         "Ja. Wir sitzen selbst an der Walravenstraat und arbeiten in allen Vierteln von Feijenoord, Charlois und IJsselmonde, und auch gleich hinter der Grenze in Barendrecht, Ridderkerk und Albrandswaard."),
        ("Meine Treppenhauswohnung in der Tarwewijk hat noch Schraubsicherungen. Ist das gefährlich?",
         "Schraubsicherungen selbst sind nicht gleich gefährlich, aber so ein Kasten hat meist keine oder zu wenige FI-Schalter. Die schalten den Strom ab, wenn Strom abfließt, zum Beispiel über ein kaputtes Gerät. Schicken Sie ein Foto Ihres Zählerschranks per WhatsApp, dann sagen wir, ob Erweitern reicht oder ein neuer Sicherungskasten vernünftiger ist."),
        ("Arbeiten Sie auch in Vreewijk, mit all den Denkmälern?",
         "Ja. Vreewijk ist ein geschütztes Stadtbild mit fast 300 Denkmälern. Wir besprechen vorher, wie neue Leitungen so ordentlich und unsichtbar wie möglich verlaufen. Wohnen Sie in einem Reichsdenkmal, kann für manche Änderungen eine Genehmigung nötig sein; das klären wir mit Ihnen, bevor wir anfangen."),
        ("Ich miete bei einer Wohnungsbaugesellschaft. Darf ich Sie beauftragen?",
         "Für kleine Dinge in Ihrer Wohnung, etwa eine Lampe oder eine zusätzliche Steckdose, meistens ja. Sicherungskasten, Leitungen und Zählerschrank gehören dem Vermieter; dafür melden Sie sich zuerst bei Ihrer Wohnungsbaugesellschaft oder Ihrem Vermieter. Vermieter und VvEs können uns auch direkt beauftragen."),
        ("Kann ich in meiner Wohnung in Zuidwijk oder Pendrecht mit Induktion kochen?",
         "Meistens ja. Die meisten Induktionskochfelder brauchen einen Kochstromkreis mit Perilex; der geht oft an einem normalen einphasigen Anschluss. In Wohnblöcken aus den 1950er-Jahren sitzt oft ein kleiner Kasten mit wenigen Stromkreisen, manchmal muss er also zuerst erweitert werden. Ein Foto Ihres Zählerschranks reicht für eine erste Antwort."),
        ("Ich wohne in einer Wohnung in der Kop van Zuid. Kann ich eine Wallbox in der Tiefgarage bekommen?",
         "Das entscheidet die VvE, denn die Tiefgarage ist Gemeinschaftseigentum. Oft wählt eine VvE einen Plan für die ganze Garage, damit der Anschluss nicht überlastet wird. Wir denken gern mit dem Vorstand oder der Verwaltung mit."),
        ("Darf ich in Rotterdam mein Auto mit einem Kabel über den Gehweg laden?",
         "Nein. Die Gemeinde Rotterdam erlaubt kein Ladekabel über oder oberhalb des Gehwegs, auch nicht abgedeckt. Laden Sie auf eigenem Grund oder an einer öffentlichen Ladesäule. Mehr auf unserer Wallbox-Seite."),
    ],
}
