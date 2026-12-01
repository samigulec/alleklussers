import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-vlaardingen",
    "slug": "elektriker-vlaardingen",
    "short": "Elektriker in Vlaardingen",
    "title": "Elektriker Vlaardingen | AlleKlussers, schnell vor Ort",
    "desc": "Elektriker in Vlaardingen: Westwijk, Holy, Ambacht, Babberspolder, Oostwijk und Zentrum. Sicherungskasten erneuern, Störung, Induktion. Antwort in 24 h.",
    "service": "Elektriker in Vlaardingen",
    "say": "„Vlaardingen? Ich bin unterwegs.“",
    "eyebrow": "Elektriker in Vlaardingen",
    "h1": "Ihr Elektriker in <em>Vlaardingen.</em>",
    "lede": "Von Rotterdam-Zuid aus sind wir schnell in Vlaardingen. Für Störungen, Sicherungskästen, Beleuchtung und alles rund um die Elektrik.",
    "wa": "Hallo AlleKlussers, ich suche einen Elektriker in Vlaardingen. Es geht um: ",
    "body": """
<h2>Elektrik in Vlaardingen, <em>schnell geregelt.</em></h2>
<p>AlleKlussers ist ein Elektrobetrieb aus Rotterdam-Zuid. Vlaardingen liegt ganz in der Nähe, wir sind also schnell da. Sie bekommen innerhalb von 24 Stunden eine Antwort und immer vorab einen klaren Preis, und bei Störungen sind wir rund um die Uhr erreichbar.</p>
<p>In Vlaardingen arbeiten wir in allen Vierteln: im Zentrum rund um den Oude Haven, in der Oostwijk, in Vlaardinger Ambacht und den Babberspolders, in der Westwijk, in Holy-Zuid und Holy-Noord und in den Neubauten der Rivierzone. Von Rotterdam-Zuid aus sind wir schnell dort, und Schiedam liegt direkt nebenan.</p>
<p>Vlaardingen hat Wohnungen aus fast jeder Bauzeit, und das sieht man im Zählerschrank. In der Vorkriegs-Oostwijk und den Häusern der 1930er-Jahre in Ambacht finden wir oft alte Leitungen und einen Sicherungskasten mit wenigen Stromkreisen. In der Nachkriegs-Westwijk, den Babberspolders und Holy geht es oft um einen Kasten, der nie an Induktion, Trockner oder Wärmepumpe angepasst wurde.</p>

<h2>Elektrik Viertel für Viertel <em>in Vlaardingen.</em></h2>
<p>Vlaardingen wuchs nach dem Krieg schnell. Zuerst kamen die Westwijk und die Babberspolders, danach Holy, das inzwischen etwa ein Drittel der bebauten Fläche der Stadt einnimmt. So hat jedes Viertel seine eigene Bauzeit, und jede Zeit ihren eigenen Zählerschrank.</p>
<ul class="checks">
  <li>{check}<span><strong>Zentrum und Oude Haven.</strong> Historische Gebäude an der Oost- und Westhavenkade und in den Straßen dahinter, oft mit Oberwohnungen. Bevor wir etwas anschließen, schauen wir auf den Zustand der <a href="/bedrading-vervangen-rotterdam/">Leitungen</a>. In einem denkmalgeschützten Gebäude besprechen wir vorher, wie neue Leitungen so ordentlich und unsichtbar wie möglich verlaufen.</span></li>
  <li>{check}<span><strong>Oostwijk.</strong> Größtenteils vor dem Zweiten Weltkrieg gebaut; gut 40 Prozent der Wohnungen sind Ober- oder Etagenwohnungen. Hier finden wir noch Sicherungskästen mit wenigen Stromkreisen oder ohne <a href="/aardlekschakelaar-rotterdam/">FI-Schalter</a> und manchmal Räume, in denen nicht alles geerdet ist.</span></li>
  <li>{check}<span><strong>Vlaardinger Ambacht und die Babberspolders.</strong> Vom alten Dorf Ambacht und den vielen Wohnungen der 1930er-Jahre bis zu den Häusern der 1950er-Jahre in den Babberspolders und dem erneuerten Babberspolder-Oost. Bei einer neuen Küche oder einem Umbau ist <a href="/groep-bijplaatsen-rotterdam/">Erweitern</a> oder <a href="/groepenkast-vervangen-rotterdam/">Erneuern des Sicherungskastens</a> oft der erste Schritt.</span></li>
  <li>{check}<span><strong>Westwijk.</strong> Der Bau begann 1954, und die ersten Bewohner bekamen 1957 den Schlüssel. Es gibt vor allem mittelhohe Bebauung und etwas Flachbau. In den Wohnblöcken ist der Zählerschrank oft klein mit wenigen Stromkreisen; für ein <a href="/inductiekookplaat-aansluiten-rotterdam/">Induktionskochfeld</a>, einen Trockner oder Geschirrspüler ist dann ein <a href="/groep-bijplaatsen-rotterdam/">zusätzlicher Stromkreis</a> nötig.</span></li>
  <li>{check}<span><strong>Holy-Zuid und Holy-Noord.</strong> Ab Ende der 1960er-Jahre gebaut, mit Hochhäusern und Sozialwohnungen, aber auch Gegenden mit Einfamilien- und freistehenden Häusern. Bei den Einfamilienhäusern geht es oft um eine Wallbox auf eigenem Grund, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">Außenbeleuchtung und eine Gartensteckdose</a> oder zusätzliche Stromkreise.</span></li>
  <li>{check}<span><strong>Rivierzone und Neubau.</strong> Im Gebiet südlich des Bahnhofs Vlaardingen Centrum und am Fluss entstehen neue Wohnungen. Die Installation ist dort modern; Fragen gehen eher um <a href="/lampen-ophangen-rotterdam/">Beleuchtung</a>, <a href="/stopcontact-plaatsen-rotterdam/">zusätzliche Steckdosen</a> oder eine Wallbox.</span></li>
</ul>
<div class="note-box"><p><strong>Quellen (auf Niederländisch):</strong> <a href="https://www.vlaardingswonen.nl/De_wijken" target="_blank" rel="noopener noreferrer">Die Viertel, Wohnvision Vlaardingen 2020-2030</a> (Gemeinde Vlaardingen) und Wikipedia über die <a href="https://nl.wikipedia.org/wiki/Westwijk_(Vlaardingen)" target="_blank" rel="noopener noreferrer">Westwijk</a> und <a href="https://nl.wikipedia.org/wiki/Vlaardingen-Holy" target="_blank" rel="noopener noreferrer">Vlaardingen-Holy</a>.</p></div>

<h2>Sicherungskasten, Induktion <em>oder Starkstrom?</em></h2>
<p>Wer in Vlaardingen von Gas auf Induktion umsteigt oder Trockner und Geschirrspüler gleichzeitig laufen lassen will, stößt oft an den Sicherungskasten. Drei Fragen bestimmen, was nötig ist:</p>
<ul class="checks">
  <li>{check}<span><strong>Ist Platz im Kasten?</strong> Ist noch Platz für einen Kochstromkreis oder einen zusätzlichen Stromkreis, und hängen nicht mehr als vier Stromkreise an einem FI-Schalter? Dann reicht oft <a href="/groep-bijplaatsen-rotterdam/">ein zusätzlicher Stromkreis</a>.</span></li>
  <li>{check}<span><strong>Ist der Kasten veraltet?</strong> Schraubsicherungen, kein oder nur ein FI-Schalter oder kein Hauptschalter: Dann ist <a href="/groepenkast-vervangen-rotterdam/">ein neuer Sicherungskasten</a> meist die bessere Wahl.</span></li>
  <li>{check}<span><strong>Ist Ihr Anschluss stark genug?</strong> Für Induktion meistens ja, auch einphasig. Kommen auch eine Wärmepumpe und eine Wallbox dazu, rechnen wir aus, ob <a href="/meterkast-verzwaren-rotterdam/">eine Verstärkung auf dreiphasig</a> nötig ist.</span></li>
</ul>
<p>Schicken Sie ein Foto Ihres Zählerschranks per WhatsApp. Dann sehen Sie vorher, was passieren muss und was es kostet.</p>

<h2>Wallbox <em>in Vlaardingen.</em></h2>
<p>Eine öffentliche Ladesäule müssen Sie in Vlaardingen nicht beantragen. Die Gemeinde beobachtet die Nutzung der vorhandenen Säulen und stellt neue auf, wo sie gebraucht werden, nach Auslastung und Zahl der Elektroautos. Auf einer Karte der Gemeinde stehen die Orte, an denen künftig möglicherweise eine Ladesäule kommt.</p>
<p>Haben Sie eine Einfahrt, einen Carport oder eine Garage, setzen wir dort <a href="/laadpaal-installeren-rotterdam/">eine eigene Wallbox</a> an einen eigenen Stromkreis. Wir prüfen zuerst, ob Zählerschrank und Anschluss das schaffen.</p>
<div class="note-box"><p><strong>Quelle (auf Niederländisch):</strong> <a href="https://www.vlaardingen.nl/Onderwerpen/Duurzaamheid/Laadpaal_elektrisch_rijden" target="_blank" rel="noopener noreferrer">Ladesäule / elektrisch fahren</a>, Gemeinde Vlaardingen.</p></div>

<h2>Miete, Etagenwohnung <em>oder VvE?</em></h2>
<p>Viele in Vlaardingen wohnen zur Miete oder in einem Wohnblock mit Eigentümergemeinschaft (VvE). Arbeiten in Ihrer eigenen Wohnung, etwa eine zusätzliche Steckdose oder Lampe, können Sie meist selbst machen lassen. Über Sicherungskasten, Leitungen oder Gemeinschaftsteile wie die Treppenhausbeleuchtung entscheidet der Vermieter oder die VvE. Für sie haben wir eine <a href="/elektricien-verhuurders-vve-rotterdam/">eigene Seite</a>.</p>

<h2>Wie wir Ihnen <em>in Vlaardingen helfen.</em></h2>
""" + services("Vlaardingen") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Kommen Sie auch nach Vlaardingen?",
         "Ja. Wir arbeiten in ganz Vlaardingen und im übrigen Raum Rotterdam."),
        FAQ_SPEED("Vlaardingen"),
        FAQ_PRICE,
        ("Mein Sicherungskasten ist alt. Muss er erneuert werden?",
         "Nicht immer. Manchmal reicht Erweitern, etwa mit einem zusätzlichen Stromkreis oder einem FI-Schalter dazu. Wir schauen zuerst, was da ist und was Sie brauchen. Erst wenn Erneuern wirklich sinnvoll ist, bekommen Sie dafür einen Preis."),
        ("Muss ich in Vlaardingen eine öffentliche Ladesäule beantragen?",
         "Nein. Laut Gemeinde Vlaardingen ist kein Antrag nötig: Die Gemeinde schaut selbst auf die Nutzung der vorhandenen Säulen und die Zahl der Elektroautos und stellt danach neue auf. Haben Sie eine Einfahrt, einen Carport oder eine Garage, können Sie auch eine eigene Wallbox an einem eigenen Stromkreis setzen lassen."),
        ("Ich wohne in einer Oberwohnung in der Oostwijk. Worauf achten Sie?",
         "In Vorkriegswohnungen schauen wir zuerst auf Leitungen und Sicherungskasten: Wie alt ist alles, ist alles geerdet und gibt es einen FI-Schalter? Danach besprechen wir, was für Ihre Pläne nötig ist, etwa Induktion oder zusätzliche Steckdosen. Sie bekommen vorab einen Preis."),
        ("Kann ich in meiner Wohnung in der Westwijk oder in Holy mit Induktion kochen?",
         "Meistens ja. Die meisten Induktionskochfelder brauchen einen Kochstromkreis mit Perilex; der geht oft problemlos an einem einphasigen Anschluss. Schicken Sie ein Foto Ihres Zählerschranks per WhatsApp, dann sagen wir, ob ein Stromkreis dazukann oder der Kasten zuerst erweitert werden muss."),
        ("Brauche ich Starkstrom?",
         "Für ein Induktionskochfeld fast nie. Ein dreiphasiger Anschluss ist vor allem sinnvoll, wenn Wärmepumpe, Wallbox und Induktion gleichzeitig kommen. Der Netzbetreiber verstärkt den Anschluss; wir passen danach den Sicherungskasten an. Wir rechnen zuerst aus, ob es nötig ist."),
        ("Ich wohne zur Miete. Darf ich Sie beauftragen?",
         "Für kleine Dinge, die Sie selbst angebracht haben, meistens ja. Für Sicherungskasten, Leitungen oder einen neuen Stromkreis sprechen Sie zuerst mit Ihrem Vermieter oder Ihrer Wohnungsbaugesellschaft. Für Vermieter und VvEs haben wir eine eigene Seite."),
    ],
}
