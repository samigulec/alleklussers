import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-schiedam",
    "slug": "elektriker-schiedam",
    "short": "Elektriker in Schiedam",
    "title": "Elektriker Schiedam | AlleKlussers, schnell vor Ort",
    "desc": "Elektriker in Schiedam: Innenstadt, Nieuwland, Groenoord, Kethel, Woudhoek und mehr. Sicherungskasten, Störung, Induktion, Wallbox. Antwort in 24 Stunden.",
    "service": "Elektriker in Schiedam",
    "say": "„Schiedam? Da sind wir gleich.“",
    "eyebrow": "Elektriker in Schiedam",
    "h1": "Ihr Elektriker in <em>Schiedam.</em>",
    "lede": "Von Rotterdam-Zuid aus sind wir schnell in Schiedam. Für Störungen, Sicherungskästen, Beleuchtung und alles rund um die Elektrik.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Schiedam. Es geht um: ",
    "body": """
<h2>Elektrik in Schiedam, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid. Schiedam liegt ganz in der Nähe, wir sind also schnell da. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>Wir arbeiten überall in Schiedam: in der historischen Innenstadt mit ihren Häfen und Windmühlen, in Oost, West und Zuid, in Nieuwland und in Schiedam-Noord mit Groenoord, Kethel, Woudhoek und Spaland/Sveaparken. Von Rotterdam-Zuid aus sind wir über den Beneluxtunnel oder den Maastunnel schnell dort.</p>
<p>In Schiedam gibt es Wohnungen aus fast jeder Zeit, und das sieht man im Zählerschrank. In der Innenstadt und den alten Vierteln finden wir alte Leitungen und Sicherungskästen mit wenigen Stromkreisen. In den Nachkriegs-Treppenhauswohnungen in Nieuwland und den Wohnblöcken in Groenoord wurde der Kasten oft nie an Induktion, Trockner oder Wärmepumpe angepasst. In Woudhoek geht es dagegen eher um zusätzliche Stromkreise, Beleuchtung oder eine Wallbox an einem Einfamilienhaus.</p>

<h2>Elektrik Viertel für Viertel <em>in Schiedam.</em></h2>
<p>Schiedam ist eine alte Stadt mit vielen Nachkriegsvierteln drumherum. Was in Ihrem Zählerschrank steckt, hängt stark davon ab, wann Ihr Viertel gebaut wurde.</p>
<ul class="checks">
  <li>{check}<span><strong>Innenstadt.</strong> Die historische Innenstadt mit ihren Häfen und den höchsten Windmühlen der Welt. In alten Gebäuden und Oberwohnungen schauen wir auf den Zustand der <a href="/bedrading-vervangen-rotterdam/">Leitungen</a> und ob alles geerdet ist, bevor wir etwas ergänzen.</span></li>
  <li>{check}<span><strong>Nieuwland.</strong> Gleich nach dem Zweiten Weltkrieg in Etappen gebaut, mit vierstöckigen Treppenhauswohnungen und höheren Wohnblöcken. Hier ist der Zählerschrank oft klein; bei einer neuen Küche ist der erste Schritt oft, den Sicherungskasten zu <a href="/groep-bijplaatsen-rotterdam/">erweitern</a> oder zu <a href="/groepenkast-vervangen-rotterdam/">erneuern</a>.</span></li>
  <li>{check}<span><strong>Groenoord.</strong> In den 1960er-Jahren gebaut, meist mit Wohnblöcken von 6, 8 oder 12 Stockwerken. Ein <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktionskochfeld</a>, ein Trockner oder Geschirrspüler braucht oft einen <a href="/groep-bijplaatsen-rotterdam/">zusätzlichen Stromkreis</a>. Die Beleuchtung in Flur und Treppenhaus ist Sache der Eigentümergemeinschaft oder des Vermieters.</span></li>
  <li>{check}<span><strong>Kethel.</strong> Das alte Dorf Kethel gehörte bis 1941 zur Gemeinde Kethel en Spaland. An der Straße stehen neben alten Häusern auch Neubauten; wir passen unser Vorgehen an das Baujahr an.</span></li>
  <li>{check}<span><strong>Woudhoek.</strong> In den 1970er- und 80er-Jahren mit Wohnblöcken und Einfamilienhäusern entstanden. Hier geht es oft um eine Wallbox auf eigenem Grund, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">Außenbeleuchtung und eine Gartensteckdose</a> oder zusätzliche Stromkreise.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (niederländische Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Schiedam" target="_blank" rel="noopener noreferrer">Schiedam</a>, <a href="https://nl.wikipedia.org/wiki/Nieuwland_(Schiedam)" target="_blank" rel="noopener noreferrer">Nieuwland</a>, <a href="https://nl.wikipedia.org/wiki/Groenoord_(Schiedam)" target="_blank" rel="noopener noreferrer">Groenoord</a>, <a href="https://nl.wikipedia.org/wiki/Kethel" target="_blank" rel="noopener noreferrer">Kethel</a> und <a href="https://nl.wikipedia.org/wiki/Woudhoek" target="_blank" rel="noopener noreferrer">Woudhoek</a>.</p></div>

<h2>Wallbox in Schiedam: <em>was ist erlaubt?</em></h2>
<p>Die Gemeinde Schiedam hat klare Regeln für das Laden:</p>
<ul class="checks">
  <li>{check}<span><strong>Kein Kabel über den Gehweg.</strong> Ein Ladekabel von Ihrer Wohnung zu einem öffentlichen Parkplatz zu legen, ist verboten, auch wenn es mit Kabelkanal, Matte oder Platten abgedeckt oder mit einem Schwenkarm geführt wird.</span></li>
  <li>{check}<span><strong>Keine Anträge mehr.</strong> Seit dem 1. Januar 2026 stellt die Gemeinde öffentliche Ladesäulen nach Prognosen auf. Selbst können Sie keine öffentliche Ladesäule mehr beantragen.</span></li>
  <li>{check}<span><strong>Eigene Einfahrt oder Garage?</strong> Dann setzen wir dort eine <a href="/laadpaal-installeren-rotterdam/">Wallbox</a> an einen eigenen Stromkreis. Nur dann können Sie auch mit Strom aus Ihrer eigenen Solaranlage laden. Wir prüfen zuerst, ob Zählerschrank und Anschluss das schaffen.</span></li>
</ul>
<div class="note-box"><p><strong>Quelle (auf Niederländisch):</strong> Gemeinde Schiedam, <a href="https://www.schiedam.nl/a-tot-z/veelgestelde-vragen-over-laadpalen" target="_blank" rel="noopener noreferrer">häufige Fragen zu Ladesäulen</a>.</p></div>

<h2>Miete, Etagenwohnung <em>oder VvE?</em></h2>
<p>In Schiedam wohnen viele zur Miete oder in einem Wohnblock mit Eigentümergemeinschaft (VvE). Arbeiten in Ihrer eigenen Wohnung, etwa eine zusätzliche Steckdose oder Lampe, können Sie meist selbst machen lassen. Über Sicherungskasten, Leitungen oder Gemeinschaftsteile wie die Treppenhausbeleuchtung entscheidet der Vermieter oder die VvE. Für sie haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Wie wir Ihnen <em>in Schiedam helfen.</em></h2>
""" + services("Schiedam") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Kommen Sie auch nach Schiedam?",
         "Ja. Wir arbeiten in ganz Schiedam und im übrigen Raum Rotterdam."),
        FAQ_SPEED("Schiedam"),
        FAQ_PRICE,
        ("Arbeiten Sie auch in alten Gebäuden in der Innenstadt?",
         "Ja. In älteren Gebäuden prüfen wir zuerst die vorhandene Installation und besprechen mit Ihnen, was nötig ist, bevor wir anfangen. In einem Denkmal besprechen wir vorher, wie neue Leitungen so ordentlich wie möglich verlaufen."),
        ("Kann ich in Schiedam eine öffentliche Ladesäule beantragen?",
         "Nein. Seit dem 1. Januar 2026 stellt die Gemeinde Schiedam öffentliche Ladesäulen nach Prognosen auf, und Sie können selbst keinen Antrag mehr stellen. Haben Sie eine eigene Einfahrt oder Garage, können wir dort eine Wallbox setzen."),
        ("Darf ich in Schiedam mit einem Kabel über den Gehweg laden?",
         "Nein. Die Gemeinde erlaubt kein Kabel über oder oberhalb des Gehwegs, auch nicht, wenn es mit Kabelkanal, Matte oder Platten abgedeckt ist. Laden Sie auf eigenem Grund oder an einer öffentlichen Ladesäule."),
        ("Ich wohne in einem Wohnblock in Groenoord. Kann ich mit Induktion kochen?",
         "Meistens ja. Die meisten Induktionskochfelder brauchen einen Kochstromkreis mit Perilex; der geht oft problemlos an einem einphasigen Anschluss. Schicken Sie ein Foto Ihres Zählerschranks per WhatsApp, dann sagen wir, ob ein Stromkreis dazukann oder der Kasten zuerst erweitert werden muss."),
        ("Meine Treppenhauswohnung in Nieuwland hat einen alten Sicherungskasten. Muss er raus?",
         "Nicht immer. Manchmal reicht Erweitern, etwa mit einem zusätzlichen Stromkreis oder einem FI-Schalter dazu. Gibt es noch Schraubsicherungen oder keinen FI-Schalter, ist Erneuern oft vernünftiger. Sie bekommen zuerst Rat und einen Preis."),
        FAQ_RENT,
    ],
}
