import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-albrandswaard",
    "slug": "elektriker-albrandswaard",
    "short": "Elektriker in Albrandswaard",
    "title": "Elektriker Albrandswaard, Rhoon und Poortugaal | AlleKlussers",
    "desc": "Elektriker in Albrandswaard: Rhoon, Poortugaal und Portland. Sicherungskasten, Störung, Induktion, Wallbox und Beleuchtung. Antwort in 24 Stunden, Preis vorab.",
    "service": "Elektriker in Albrandswaard",
    "say": "„Rhoon, Poortugaal oder Portland? Wir kommen.“",
    "eyebrow": "Elektriker in Albrandswaard",
    "h1": "Ihr Elektriker in <em>Albrandswaard.</em>",
    "lede": "Von Rotterdam-Zuid aus sind wir schnell in Rhoon, Poortugaal und Portland. Für Störungen, Sicherungskästen, Beleuchtung, Wallboxen und alles rund um die Elektrik.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Albrandswaard. Es geht um: ",
    "body": """
<h2>Elektrik in Albrandswaard, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid. Albrandswaard liegt ganz in der Nähe, wir sind also schnell da. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>Albrandswaard besteht aus drei Orten: Rhoon, Poortugaal und Portland. Wir arbeiten in allen dreien, von den alten Gebäuden an den Deichen bis zu den Neubauten in Essendael und Portland. Von Rotterdam-Zuid aus sind wir über die A15 schnell dort.</p>
<p>Rhoon und Poortugaal waren bis zur Mitte des letzten Jahrhunderts Deichdörfer. Danach kamen in Etappen neue Viertel dazu, von den 1950er-Jahren bis nach 2000. In den älteren Straßen finden wir häufiger einen Sicherungskasten mit wenigen Stromkreisen; in Portland und Essendael ist die Installation neuer, und Fragen gehen eher um Laden, Beleuchtung und zusätzliche Stromkreise.</p>

<h2>Elektrik Ort für Ort <em>in Albrandswaard.</em></h2>
<p>Die Gemeinde Albrandswaard entstand 1985 aus Rhoon und Poortugaal. Seit 2000 ist Portland der dritte Ort, als Teil des Vinex-Gebiets Midden-IJsselmonde, zusammen mit Carnisselande in Barendrecht.</p>
<ul class="checks">
  <li>{check}<span><strong>Rhoon.</strong> Bis Mitte des 20. Jahrhunderts ein langes Deichdorf, danach stark gewachsen: in den 1950er-Jahren rund um die L.G. Molenaarstraat, in den 1950er- und 60er-Jahren Rhoon-Zuid, in den 1970er-Jahren 't Ghijseland, in den 1980er-Jahren die Huyters und Rhoon-Noord und zu Beginn dieses Jahrhunderts Essendael. Je älter das Viertel, desto öfter ist <a href="/groep-bijplaatsen-rotterdam/">Erweitern</a> oder <a href="/groepenkast-vervangen-rotterdam/">Erneuern des Sicherungskastens</a> für Induktion oder einen Trockner nötig.</span></li>
  <li>{check}<span><strong>Poortugaal.</strong> Ein altes Dorf zwischen den Rotterdamer Häfen und der Oude Maas, mit Vierteln wie Poortugaal-dorp, Valckestijn und Kasteeltuin. In älteren Wohnungen schauen wir zuerst auf die <a href="/bedrading-vervangen-rotterdam/">Leitungen</a> und ob ein <a href="/aardlekschakelaar-rotterdam/">FI-Schalter</a> im Kasten sitzt.</span></li>
  <li>{check}<span><strong>Portland.</strong> Der jüngste Ort, gebaut ab 2000. Hier geht es oft um eine <a href="/laadpaal-installeren-rotterdam/">Wallbox</a> auf eigenem Grund, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">Außenbeleuchtung und eine Gartensteckdose</a> oder einen <a href="/vrije-groep-stekkerbatterij-rotterdam/">eigenen Stromkreis für einen Steckerspeicher</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (niederländische Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Albrandswaard" target="_blank" rel="noopener noreferrer">Albrandswaard</a>, <a href="https://nl.wikipedia.org/wiki/Rhoon" target="_blank" rel="noopener noreferrer">Rhoon</a> und <a href="https://nl.wikipedia.org/wiki/Poortugaal" target="_blank" rel="noopener noreferrer">Poortugaal</a>.</p></div>

<h2>Wallbox in Albrandswaard: <em>was ist erlaubt?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Eigener Grund.</strong> Mit Einfahrt, Carport oder Garage können Sie eine eigene Wallbox setzen und an Ihren Zählerschrank anschließen lassen. Wir machen das an einem eigenen Stromkreis und prüfen zuerst, ob Ihr Anschluss das schafft.</span></li>
  <li>{check}<span><strong>Kein Kabelkanal über den Gehweg.</strong> Laden mit einem Kabel durch einen Kabelkanal über den Gehweg erlaubt die Gemeinde nicht.</span></li>
  <li>{check}<span><strong>Öffentliche Ladesäulen.</strong> Selbst beantragen geht nicht mehr. Die Gemeinde stellt neue Säulen nach Prognosen und der Nutzung der vorhandenen auf; laut Planung der Gemeinde beginnt die Umsetzung der neuen regionalen Konzession ab Oktober 2026.</span></li>
  <li>{check}<span><strong>Tiefgarage einer VvE?</strong> Dann regelt die Eigentümergemeinschaft (VvE) die Ladelösung. Für unabhängige Beratung kann eine VvE bei RVO eine Förderung beantragen.</span></li>
</ul>
<div class="note-box"><p><strong>Quelle (auf Niederländisch):</strong> <a href="https://www.albrandswaard.nl/direct-regelen/wonen-leefomgeving-verbouwen/parkeren/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">Ladesäulen für Elektroautos</a>, Gemeinde Albrandswaard.</p></div>

<h2>Miete <em>oder VvE?</em></h2>
<p>Wohnen Sie zur Miete, können Sie Arbeiten in Ihrer eigenen Wohnung, etwa eine zusätzliche Steckdose oder Lampe, meist selbst machen lassen. Für Sicherungskasten, Leitungen oder einen neuen Stromkreis sprechen Sie zuerst mit Ihrem Vermieter. In einem Wohngebäude entscheidet die VvE über Gemeinschaftsteile. Für Vermieter und VvEs haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Wie wir Ihnen <em>in Albrandswaard helfen.</em></h2>
""" + services("Albrandswaard") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Albrandswaard"),
        FAQ_PRICE,
        ("Kommen Sie nach Rhoon, Poortugaal und Portland?",
         "Ja. Wir arbeiten in ganz Albrandswaard und auch im benachbarten Barendrecht und Hoogvliet."),
        ("Kann ich in Albrandswaard eine öffentliche Ladesäule beantragen?",
         "Nein. Laut Gemeinde können Sie selbst keine öffentliche Ladesäule mehr beantragen. Neue Säulen werden nach Prognosen und der Nutzung der vorhandenen aufgestellt. Haben Sie eine eigene Einfahrt oder Garage, können wir dort eine Wallbox setzen."),
        ("Darf ich mit einem Kabel über den Gehweg oder durch einen Kabelkanal laden?",
         "Nein. Die Gemeinde Albrandswaard erlaubt das Laden mit einem Kabelkanal über den Gehweg nicht. Laden Sie auf eigenem Grund oder an einer öffentlichen Ladesäule."),
        ("Mein Haus in 't Ghijseland ist aus den 1970er-Jahren. Ist der Sicherungskasten noch gut?",
         "Oft funktioniert er noch, ist aber auf die Geräte von damals ausgelegt. In Wohnungen von vor 1975 gibt es oft keinen FI-Schalter, es sei denn, der Kasten wurde später erneuert. Wollen Sie Induktion, einen Trockner oder eine Wallbox dazu, ist oft ein zusätzlicher Stromkreis oder ein neuer Kasten nötig. Schicken Sie ein Foto Ihres Zählerschranks."),
        ("Ich wohne in Portland oder Essendael. Was können Sie für mich tun?",
         "In neueren Wohnungen geht es oft um eine Wallbox auf eigenem Grund, Außenbeleuchtung, zusätzliche Steckdosen oder einen eigenen Stromkreis für einen Steckerspeicher. Wir prüfen zuerst, ob im Sicherungskasten Platz ist."),
        ("Ich habe einen Platz in einer Tiefgarage. Wie kann ich laden?",
         "Dann sprechen Sie mit Ihrer VvE, denn die Garage ist Gemeinschaftseigentum. Eine VvE kann eine Förderung für unabhängige Beratung zum Laden bekommen. Wir denken gern über den Anschluss und die Kapazität der Installation mit."),
    ],
}
