import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-ridderkerk",
    "slug": "elektriker-ridderkerk",
    "short": "Elektriker in Ridderkerk",
    "title": "Elektriker Ridderkerk | AlleKlussers, schnell vor Ort",
    "desc": "Elektriker in Ridderkerk: Bolnes, Slikkerveer, Rijsoord, Zentrum und Drievliet/Het Zand. Sicherungskasten, Störung, Wallbox. Antwort in 24 Stunden.",
    "service": "Elektriker in Ridderkerk",
    "say": "„Ridderkerk? Ich bringe das Licht.“",
    "eyebrow": "Elektriker in Ridderkerk",
    "h1": "Ihr Elektriker in <em>Ridderkerk.</em>",
    "lede": "Von Rotterdam-Zuid aus sind wir schnell in Ridderkerk. Für Störungen, Sicherungskästen, Beleuchtung und alles rund um die Elektrik.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Ridderkerk. Es geht um: ",
    "body": """
<h2>Elektrik in Ridderkerk, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid. Ridderkerk liegt ganz in der Nähe, wir sind also schnell da. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>In Ridderkerk arbeiten wir in allen Ortsteilen: Bolnes, Slikkerveer, Rijsoord, Zentrum, Oost, West und Drievliet/Het Zand, und auch im Gewerbepark Donkersloot. Ridderkerk liegt direkt neben Rotterdam-Zuid, bei einer Störung sind wir also schnell da.</p>
<p>Ridderkerk besteht aus alten Deichdörfern und neueren Vierteln. In den älteren Straßen von Bolnes, Slikkerveer, Rijsoord und dem alten Zentrum finden wir häufiger einen Sicherungskasten mit wenigen Stromkreisen. In Drievliet/Het Zand, dem jüngsten Erweiterungsgebiet, ist die Installation neuer, und Fragen gehen eher um eine Wallbox, zusätzliche Stromkreise oder Außenbeleuchtung.</p>

<h2>Elektrik Ortsteil für Ortsteil <em>in Ridderkerk.</em></h2>
<p>Ridderkerk ist aus ein paar Dörfern an den Flüssen gewachsen. Jeder Ortsteil hat seinen eigenen Charakter, und das sieht man oft auch im Zählerschrank.</p>
<ul class="checks">
  <li>{check}<span><strong>Bolnes und Slikkerveer.</strong> Die beiden Ortsteile am Fluss, wo früher Werften waren. In älteren Wohnungen schauen wir zuerst auf die <a href="/bedrading-vervangen-rotterdam/">Leitungen</a> und ob ein <a href="/aardlekschakelaar-rotterdam/">FI-Schalter</a> im Kasten sitzt, bevor wir etwas ergänzen.</span></li>
  <li>{check}<span><strong>Rijsoord.</strong> Das kleinste Dorf der Gemeinde, mit der Windmühle De Kersenboom. Hier arbeiten wir oft in freistehenden und älteren Häusern, wo ein <a href="/groepenkast-vervangen-rotterdam/">neuer Sicherungskasten</a> oder ein Stromkreis für den Schuppen ansteht.</span></li>
  <li>{check}<span><strong>Zentrum, Oost und West.</strong> Das Zentrum hat einen alten Kern und seit 2007 ein neues Zentrum mit Rathaus und Geschäften. In den umliegenden Vierteln geht es oft um <a href="/groep-bijplaatsen-rotterdam/">zusätzliche Stromkreise</a> für eine neue Küche oder <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktion</a>.</span></li>
  <li>{check}<span><strong>Drievliet/Het Zand.</strong> Das jüngste Erweiterungsgebiet von Ridderkerk, mit gut 11.000 Einwohnern. Fragen gehen hier eher um eine Wallbox auf eigenem Grund, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">Außenbeleuchtung und eine Gartensteckdose</a> oder einen <a href="/vrije-groep-stekkerbatterij-rotterdam/">eigenen Stromkreis für einen Steckerspeicher</a>.</span></li>
  <li>{check}<span><strong>Donkersloot und andere Gewerbegebiete.</strong> In Gewerberäumen beheben wir Störungen, setzen Beleuchtung und legen zusätzliche Stromkreise.</span></li>
</ul>
<div class="note-box"><p><strong>Quelle (niederländische Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Ridderkerk" target="_blank" rel="noopener noreferrer">Ridderkerk</a>.</p></div>

<h2>Wallbox in Ridderkerk: <em>was ist erlaubt?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Laden auf eigenem Grund.</strong> Das ist erlaubt, und für eine Wallbox in Ihrer eigenen Einfahrt ist keine Genehmigung nötig. Wohnen Sie zur Miete, fragen Sie zuerst den Vermieter um Erlaubnis. Wir setzen die <a href="/laadpaal-installeren-rotterdam/">Wallbox</a> an einen eigenen Stromkreis und prüfen zuerst, ob Zählerschrank und Anschluss das schaffen.</span></li>
  <li>{check}<span><strong>Kein Kabel über den Gehweg.</strong> Auch nicht mit Kabelkanal, Matte oder Arm über den Gehweg. Der Versuch mit einem verlängerten privaten Anschluss (verlengd private aansluiting) ist beendet; die Gemeinde arbeitet an einer neuen Regelung.</span></li>
  <li>{check}<span><strong>Öffentliche Ladesäulen nach Daten.</strong> Seit 2026 wählt die Gemeinde die Standorte selbst. Ein Antrag geht nur noch mit einem eigenen Behindertenparkplatz. Steht innerhalb von 200 Metern eine Ladesäule mit genug Kapazität, kommt keine neue dazu.</span></li>
  <li>{check}<span><strong>Tiefgarage einer VvE?</strong> Dann regelt die Eigentümergemeinschaft (VvE) die Ladelösung. Für unabhängige Beratung kann eine VvE bei RVO eine Förderung beantragen.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (auf Niederländisch):</strong> Gemeinde Ridderkerk zu <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/verkeer-en-vervoer/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">Ladesäulen für Elektroautos</a> und zum <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/duurzaamheid/duurzaam/verlengd-private-aansluiting/" target="_blank" rel="noopener noreferrer">verlängerten privaten Anschluss</a>.</p></div>

<h2>Miete <em>oder VvE?</em></h2>
<p>Wohnen Sie zur Miete, können Sie Arbeiten in Ihrer eigenen Wohnung, etwa eine zusätzliche Steckdose oder Lampe, meist selbst machen lassen. Für Sicherungskasten, Leitungen oder einen neuen Stromkreis sprechen Sie zuerst mit Ihrem Vermieter. In einem Wohngebäude entscheidet die VvE über Gemeinschaftsteile. Für Vermieter und VvEs haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Wie wir Ihnen <em>in Ridderkerk helfen.</em></h2>
""" + services("Ridderkerk") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Kommen Sie auch nach Ridderkerk?",
         "Ja. Wir arbeiten in ganz Ridderkerk und im übrigen Raum Rotterdam."),
        FAQ_SPEED("Ridderkerk"),
        FAQ_PRICE,
        ("Berechnen Sie für Ridderkerk extra?",
         "Sie bekommen vorab einen klaren Preis für den Auftrag, damit Sie hinterher nicht überrascht werden."),
        ("Kann ich in Ridderkerk eine öffentliche Ladesäule beantragen?",
         "Meistens nicht mehr. Seit 2026 stellt die Gemeinde öffentliche Ladesäulen dort auf, wo die Daten zeigen, dass sie am meisten gebraucht werden. Ein Antrag geht nur noch, wenn Sie einen eigenen Behindertenparkplatz haben. Die Gemeinde erwartet, Mitte 2027 neue Ladesäulen aufzustellen."),
        ("Darf ich mit einem Kabel über den Gehweg laden?",
         "Nein. In Ridderkerk dürfen Sie nur aus Ihrer Wohnung laden, wenn das Auto auf eigenem Grund steht. Ein Kabel über den Gehweg ist nicht erlaubt, auch nicht mit Kabelkanal, Matte oder Arm. Der Versuch mit einem verlängerten privaten Anschluss ist beendet; die Gemeinde arbeitet an einer neuen Regelung."),
        ("Brauche ich eine Genehmigung für eine Wallbox in meiner Einfahrt?",
         "Nein, laut Gemeinde ist für eine Wallbox auf eigenem Grund keine Genehmigung nötig. Wohnen Sie zur Miete, brauchen Sie aber die Erlaubnis des Vermieters. Wir schließen die Wallbox an einen eigenen Stromkreis in Ihrem Zählerschrank an."),
        ("Ich habe einen Platz in einer Tiefgarage. Wie kann ich laden?",
         "Dann sprechen Sie mit Ihrer VvE, denn die Garage ist Gemeinschaftseigentum. Eine VvE kann eine Förderung für unabhängige Beratung zum Laden bekommen. Wir denken gern über den Anschluss und die Kapazität der Installation mit."),
        ("Mein Sicherungskasten in Bolnes oder Slikkerveer ist alt. Muss er raus?",
         "Nicht immer. Manchmal reicht Erweitern, etwa mit einem zusätzlichen Stromkreis oder einem FI-Schalter dazu. Gibt es noch Schraubsicherungen oder keinen FI-Schalter, ist Erneuern oft vernünftiger. Schicken Sie ein Foto des Zählerschranks, dann bekommen Sie Rat und einen Preis."),
    ],
}
