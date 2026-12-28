import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-barendrecht",
    "slug": "elektriker-barendrecht",
    "short": "Elektriker in Barendrecht",
    "title": "Elektriker Barendrecht | AlleKlussers, schnell vor Ort",
    "desc": "Elektriker in Barendrecht: Carnisselande, Smitshoek, das alte Dorf und das Zentrum. Wallbox, Sicherungskasten, neuer Stromkreis, Störung. Antwort in 24 h.",
    "service": "Elektriker in Barendrecht",
    "say": "„Barendrecht? Dann laden wir mal.“",
    "eyebrow": "Elektriker in Barendrecht",
    "h1": "Ihr Elektriker in <em>Barendrecht.</em>",
    "lede": "Von Rotterdam-Zuid aus sind wir schnell in Barendrecht. Für Störungen, Sicherungskästen, Beleuchtung und alles rund um die Elektrik.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Barendrecht. Es geht um: ",
    "body": """
<h2>Elektrik in Barendrecht, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid. Barendrecht liegt ganz in der Nähe, wir sind also schnell da. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>Barendrecht liegt ein paar Minuten von uns in Rotterdam-Zuid. Wir arbeiten im ganzen Ort: im alten Dorf rund um den Wasserturm und die Dorpsstraat, im Zentrum rund um die Middenbaan, in den Vierteln drumherum und in den Vierteln von Carnisselande und Smitshoek auf der anderen Seite der A29. Smitshoek liegt sogar in Laufweite des Rotterdamer Viertels Zuidwijk.</p>
<p>Barendrecht ist stark gewachsen: von etwa 2.200 Wohnungen im Jahr 1961 auf gut 18.000 im Jahr 2011. Deshalb stehen neben alten Dorfhäusern vor allem Wohnungen von nach 1960. In den älteren Straßen finden wir häufiger einen Sicherungskasten mit wenigen Stromkreisen. In Carnisselande und Smitshoek ist die Installation jünger, aber auch sie ist auf die Geräte von um 2000 ausgelegt: Induktion, eine Wärmepumpe oder eine Wallbox verlangen dann oft zusätzliche Stromkreise.</p>

<h2>Elektrik Viertel für Viertel <em>in Barendrecht.</em></h2>
<p>1930 wohnten noch keine 5.000 Menschen in Barendrecht, um 2010 fast 50.000. Dieses Wachstum steckt vor allem in den Nachkriegsvierteln und im Vinex-Viertel Carnisselande. Was im Zählerschrank steckt, hängt stark von der Gegend ab.</p>
<ul class="checks">
  <li>{check}<span><strong>Altes Dorf und Zentrum.</strong> Rund um den Wasserturm, die Dorpsstraat und die Middenbaan stehen die ältesten Häuser von Barendrecht, neben Geschäften und Oberwohnungen. Hier schauen wir zuerst auf den Zustand der <a href="/bedrading-vervangen-rotterdam/">Leitungen</a> und ob ein <a href="/aardlekschakelaar-rotterdam/">FI-Schalter</a> im Kasten sitzt, bevor wir etwas ergänzen.</span></li>
  <li>{check}<span><strong>Viertel aus den Wachstumsjahren.</strong> Rund ums Zentrum stehen viele Einfamilienhäuser und Wohnblöcke aus der Zeit des schnellen Wachstums nach 1960. Bei einer neuen Küche oder einem Umbau ist <a href="/groep-bijplaatsen-rotterdam/">Erweitern</a> oder <a href="/groepenkast-vervangen-rotterdam/">Erneuern des Sicherungskastens</a> oft der erste Schritt, vor allem wenn noch Schraubsicherungen darin sind.</span></li>
  <li>{check}<span><strong>Carnisselande.</strong> Das Vinex-Viertel zwischen dem alten Barendrecht und Smitshoek, gebaut ab 1997, mit etwa 7.500 Wohnungen und gut 14.000 Einwohnern. Meerwede ist der Teil von Barendrecht mit den meisten Einwohnern. Die Installation ist hier meist in Ordnung, hat aber oft wenige freie Plätze. Für <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktion</a>, einen Trockner oder eine Wärmepumpe ist dann ein <a href="/groep-bijplaatsen-rotterdam/">zusätzlicher Stromkreis</a> nötig.</span></li>
  <li>{check}<span><strong>Smitshoek, Riederhoek und Vrijheidsakker.</strong> Das „Dorfdreieck“ von Carnisselande, mit dem alten Straßendorf Smitshoek am Deich. Hier geht es oft um eine Wallbox auf eigenem Grund, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">Außenbeleuchtung und eine Gartensteckdose</a> oder einen <a href="/vrije-groep-stekkerbatterij-rotterdam/">eigenen Stromkreis für einen Steckerspeicher</a>.</span></li>
  <li>{check}<span><strong>Gewerbegebiete.</strong> In Gewerberäumen und Geschäften beheben wir Störungen, setzen Beleuchtung und legen zusätzliche Stromkreise.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (Wikipedia):</strong> <a href="https://en.wikipedia.org/wiki/Barendrecht" target="_blank" rel="noopener noreferrer">Barendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Carnisselande" target="_blank" rel="noopener noreferrer">Carnisselande</a> und <a href="https://nl.wikipedia.org/wiki/Smitshoek" target="_blank" rel="noopener noreferrer">Smitshoek</a> (die letzten beiden auf Niederländisch).</p></div>

<h2>Wallbox in Barendrecht: <em>was ist erlaubt?</em></h2>
<p>Die Gemeinde Barendrecht arbeitet mit der „Ladeleiter“: zuerst auf eigenem Grund laden, erst danach im öffentlichen Raum. Drei Dinge, die Sie wissen sollten:</p>
<ul class="checks">
  <li>{check}<span><strong>Kein Kabel über den Gehweg.</strong> Laden aus Ihrer Wohnung zu einem öffentlichen Parkplatz mit einem Kabel über den Gehweg erlaubt die Gemeinde nicht. Damit folgt Barendrecht den Regeln von Rotterdam.</span></li>
  <li>{check}<span><strong>Öffentliche Ladesäule: die Säule folgt dem Auto.</strong> Sind Sie auf einen öffentlichen Parkplatz angewiesen, können Sie einen öffentlichen Ladepunkt beantragen, sobald Sie ein Elektroauto haben oder bestellt haben. Die Gemeinde strebt an, dass so ein Ladepunkt innerhalb von 200 Metern vom Antragsteller entsteht.</span></li>
  <li>{check}<span><strong>Eigene Einfahrt oder Garage?</strong> Dann kommt keine öffentliche Säule. Wir setzen eine <a href="/laadpaal-installeren-rotterdam/">Wallbox auf Ihrem eigenen Grund</a> an einen eigenen Stromkreis und prüfen zuerst, ob Zählerschrank und Anschluss das schaffen. Ist das zu knapp, rechnen wir aus, ob eine <a href="/meterkast-verzwaren-rotterdam/">Verstärkung auf dreiphasig</a> nötig ist.</span></li>
</ul>
<div class="note-box"><p><strong>Quelle (auf Niederländisch):</strong> <a href="https://lokaleregelgeving.overheid.nl/CVDR663334" target="_blank" rel="noopener noreferrer">Umsetzungsplan Ladesäulen Barendrecht 2021</a> (Gemeinde Barendrecht, gültig seit dem 27. Oktober 2021).</p></div>

<h2>Solaranlage <em>ohne Saldierung.</em></h2>
<p>Haben Sie eine Solaranlage? Am 1. Januar 2027 ist die niederländische Saldierungsregelung ausgelaufen: Was Sie einspeisen, dürfen Sie nicht mehr mit dem verrechnen, was Sie beziehen. Mehr Strom selbst zu nutzen, wenn die Sonne scheint, ist jetzt wichtiger, etwa durch intelligentes Laden des Autos oder einen Steckerspeicher. Für einen Steckerspeicher legen wir einen <a href="/vrije-groep-stekkerbatterij-rotterdam/">eigenen Stromkreis</a>, damit er nicht an einem Stromkreis hängt, der schon voller anderer Geräte ist. Lesen Sie auch, was <a href="/salderen-stopt-2027/">das Ende der Saldierung</a> für Ihren Zählerschrank bedeutet.</p>

<h2>Miete <em>oder VvE?</em></h2>
<p>Wohnen Sie zur Miete, können Sie Arbeiten in Ihrer eigenen Wohnung, etwa eine zusätzliche Steckdose oder Lampe, meist selbst machen lassen. Für Sicherungskasten, Leitungen oder einen neuen Stromkreis sprechen Sie zuerst mit Ihrem Vermieter. In einem Wohngebäude entscheidet die Eigentümergemeinschaft (VvE) über Gemeinschaftsteile, etwa die Flurbeleuchtung oder Wallboxen in der Tiefgarage. Für Vermieter und VvEs haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Wie wir Ihnen <em>in Barendrecht helfen.</em></h2>
""" + services("Barendrecht") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Kommen Sie auch nach Barendrecht?",
         "Ja. Wir arbeiten in ganz Barendrecht und im übrigen Raum Rotterdam."),
        FAQ_SPEED("Barendrecht"),
        FAQ_PRICE,
        ("Darf ich in Barendrecht mein Auto mit einem Kabel über den Gehweg laden?",
         "Nein. Die Gemeinde Barendrecht erlaubt das Laden aus der Wohnung zu einem öffentlichen Parkplatz mit einem Kabel über den Gehweg nicht und folgt damit den Regeln von Rotterdam. Laden Sie auf eigenem Grund oder beantragen Sie eine öffentliche Ladesäule, wenn Sie auf einen öffentlichen Parkplatz angewiesen sind."),
        ("Wann kann ich eine öffentliche Ladesäule beantragen?",
         "Laut dem Umsetzungsplan der Gemeinde geht das, wenn Sie keinen eigenen Stellplatz haben und ein Elektroauto haben oder bestellt haben („die Säule folgt dem Auto“). Die Gemeinde strebt einen öffentlichen Ladepunkt innerhalb von 200 Metern vom Antragsteller an. Haben Sie eine Einfahrt oder Garage, kommt keine öffentliche Säule, und wir setzen gern eine Wallbox auf Ihrem eigenen Grund."),
        ("Mein Haus in Carnisselande ist von um 2000. Ist der Sicherungskasten noch gut?",
         "Oft ja, aber er ist auf die Geräte von damals ausgelegt. Wollen Sie Induktion, einen Trockner, eine Wärmepumpe oder eine Wallbox dazu, ist oft ein zusätzlicher Stromkreis nötig oder ein größerer Kasten, wenn kein Platz mehr ist. Schicken Sie ein Foto Ihres Zählerschranks per WhatsApp, dann sagen wir, was nötig ist."),
        ("Können Sie eine Wallbox und einen Stromkreis für einen Steckerspeicher gleichzeitig legen?",
         "Ja. Wir prüfen zuerst, ob Zählerschrank und Anschluss das schaffen, und geben Wallbox und Speicher jeweils einen eigenen Stromkreis."),
        ("Was hat sich geändert, seit die Saldierung beendet ist?",
         "Seit dem 1. Januar 2027 dürfen Sie den Strom Ihrer Solaranlage nicht mehr mit dem verrechnen, was Sie beziehen. Jetzt lohnt es sich mehr, ihn selbst zu nutzen, etwa indem Sie das Auto tagsüber laden oder Geräte einschalten, wenn die Sonne scheint. Für einen Steckerspeicher legen wir einen eigenen Stromkreis."),
        ("Ich wohne im alten Dorf. Worauf achten Sie?",
         "In älteren Wohnungen schauen wir zuerst auf Leitungen und Sicherungskasten: Wie alt ist alles, ist alles geerdet und gibt es FI-Schalter? Danach besprechen wir, was für Ihre Pläne nötig ist. Sie bekommen vorab einen Preis."),
        ("Arbeiten Sie auch in Smitshoek und Rhoon?",
         "Ja. Smitshoek gehört zu unserem Einsatzgebiet, auch der Teil mit Rhooner Postleitzahl. Auch in Rhoon und Poortugaal können Sie uns fragen."),
    ],
}
