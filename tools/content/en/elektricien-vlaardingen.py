import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-vlaardingen",
    "slug": "electrician-vlaardingen",
    "short": "Electrician in Vlaardingen",
    "title": "Electrician Vlaardingen | AlleKlussers, nearby and quick",
    "desc": "Electrician in Vlaardingen: Westwijk, Holy, Ambacht, Babberspolder, Oostwijk and the centre. Fuse box replacement, faults, induction. Reply within 24 hours.",
    "service": "Electrician in Vlaardingen",
    "say": "“Vlaardingen? I'm on my way.”",
    "eyebrow": "Electrician in Vlaardingen",
    "h1": "Your electrician in <em>Vlaardingen.</em>",
    "lede": "From Rotterdam-Zuid we are in Vlaardingen quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Vlaardingen. It's about: ",
    "body": """
<h2>Electrics in Vlaardingen, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Vlaardingen is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>In Vlaardingen we work in all neighbourhoods: the centre around the Oude Haven, the Oostwijk, Vlaardinger Ambacht and the Babberspolders, the Westwijk, Holy-Zuid and Holy-Noord, and the new builds in the Rivierzone. From Rotterdam-Zuid we get there quickly, and Schiedam is right next door.</p>
<p>Vlaardingen has homes from almost every building period, and you can see that in the meter cupboard. In the pre-war Oostwijk and the 1930s houses in Ambacht we often find old wiring and a fuse box with few circuits. In the post-war Westwijk, the Babberspolders and Holy it is often a box that was never adapted for induction, a dryer or a heat pump.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Vlaardingen.</em></h2>
<p>Vlaardingen grew quickly after the war. First came the Westwijk and the Babberspolders, then Holy, which now covers about a third of the city's built-up area. So each neighbourhood has its own building period, and each period its own meter cupboard.</p>
<ul class="checks">
  <li>{check}<span><strong>Centre and Oude Haven.</strong> Historic buildings on the Oost- and Westhavenkade and in the streets behind, often with upstairs flats. Before we connect anything, we look at the condition of the <a href="/bedrading-vervangen-rotterdam/">wiring</a>. In a listed building we discuss beforehand how new cables can run as neatly and invisibly as possible.</span></li>
  <li>{check}<span><strong>Oostwijk.</strong> Largely built before the Second World War; more than 40 percent of the homes are upstairs flats or apartments. Here we still come across fuse boxes with few circuits or without an <a href="/aardlekschakelaar-rotterdam/">RCD</a>, and sometimes rooms where not everything is earthed.</span></li>
  <li>{check}<span><strong>Vlaardinger Ambacht and the Babberspolders.</strong> From the old village of Ambacht and the many 1930s homes to the 1950s houses in the Babberspolders and the renewed Babberspolder-Oost. With a new kitchen or renovation, <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing the fuse box</a> is often the first step.</span></li>
  <li>{check}<span><strong>Westwijk.</strong> Building began in 1954 and the first residents got their keys in 1957. It is mainly mid-rise with some low-rise. In the flats the meter cupboard is often small with few circuits; for an <a href="/inductiekookplaat-aansluiten-rotterdam/">induction hob</a>, dryer or dishwasher an <a href="/groep-bijplaatsen-rotterdam/">extra circuit</a> is then needed.</span></li>
  <li>{check}<span><strong>Holy-Zuid and Holy-Noord.</strong> Built from the late 1960s, with high-rise and social housing, but also areas with family homes and detached houses. With the family homes it is often about an EV charger on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> or extra circuits.</span></li>
  <li>{check}<span><strong>Rivierzone and new builds.</strong> New homes are being added in the area south of Vlaardingen Centrum station and along the river. The installation there is modern; questions are more often about <a href="/lampen-ophangen-rotterdam/">lighting</a>, <a href="/stopcontact-plaatsen-rotterdam/">extra sockets</a> or an EV charger.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (in Dutch):</strong> <a href="https://www.vlaardingswonen.nl/De_wijken" target="_blank" rel="noopener noreferrer">The neighbourhoods, Housing Vision Vlaardingen 2020-2030</a> (municipality of Vlaardingen) and Wikipedia on the <a href="https://nl.wikipedia.org/wiki/Westwijk_(Vlaardingen)" target="_blank" rel="noopener noreferrer">Westwijk</a> and <a href="https://nl.wikipedia.org/wiki/Vlaardingen-Holy" target="_blank" rel="noopener noreferrer">Vlaardingen-Holy</a>.</p></div>

<h2>Fuse box, induction <em>or three-phase power?</em></h2>
<p>If you switch from gas to induction in Vlaardingen, or want to run a dryer and dishwasher at the same time, you often run into the fuse box. Three questions determine what is needed:</p>
<ul class="checks">
  <li>{check}<span><strong>Is there room in the box?</strong> Is there still space for a cooking circuit or an extra circuit, and are no more than four circuits on one RCD? Then <a href="/groep-bijplaatsen-rotterdam/">adding a circuit</a> is often enough.</span></li>
  <li>{check}<span><strong>Is the box outdated?</strong> Screw-in fuses, no RCD or only one, or no main switch: then <a href="/groepenkast-vervangen-rotterdam/">a new fuse box</a> is usually the better choice.</span></li>
  <li>{check}<span><strong>Is your connection heavy enough?</strong> For induction usually yes, even on single-phase. If a heat pump and an EV charger are also coming, we work out whether <a href="/meterkast-verzwaren-rotterdam/">upgrading to three-phase</a> is needed.</span></li>
</ul>
<p>Send a photo of your meter cupboard on WhatsApp. Then you see beforehand what needs to happen and what it costs.</p>

<h2>EV charger <em>in Vlaardingen.</em></h2>
<p>You do not need to apply for a public charger in Vlaardingen. The municipality monitors the use of the existing chargers and places new ones where they are needed, based on how busy they are and the number of electric cars. A municipal map shows the locations where a charger may come in the future.</p>
<p>If you have a driveway, carport or garage, we install <a href="/laadpaal-installeren-rotterdam/">your own EV charger</a> there on its own circuit. We first check whether your meter cupboard and connection can handle it.</p>
<div class="note-box"><p><strong>Source (in Dutch):</strong> <a href="https://www.vlaardingen.nl/Onderwerpen/Duurzaamheid/Laadpaal_elektrisch_rijden" target="_blank" rel="noopener noreferrer">EV chargers / electric driving</a>, municipality of Vlaardingen.</p></div>

<h2>Renting, a flat <em>or VvE?</em></h2>
<p>Many people in Vlaardingen rent their home or live in a flat with an owners' association (VvE). Work inside your own home, such as an extra socket or light, you can usually have done yourself. For the fuse box, the wiring or shared parts such as the stairwell lighting, the landlord or the VvE decides. For them we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Vlaardingen.</em></h2>
""" + services("Vlaardingen") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Vlaardingen?",
         "Yes. We work throughout Vlaardingen and the rest of the Rotterdam region."),
        FAQ_SPEED("Vlaardingen"),
        FAQ_PRICE,
        ("My fuse box is old. Does it need replacing?",
         "Not always. Sometimes extending is enough, for example with an extra circuit or an added RCD. We first check what is there and what you need. Only if replacing really makes sense do you get a price for it."),
        ("Do I need to apply for a public charger in Vlaardingen?",
         "No. According to the municipality of Vlaardingen, applying is not necessary: the municipality itself looks at the use of the existing chargers and the number of electric cars, and places new ones on that basis. If you have a driveway, carport or garage, you can also have your own charger installed on its own circuit."),
        ("I live in an upstairs flat in the Oostwijk. What do you look out for?",
         "In pre-war homes we first look at the wiring and the fuse box: how old is it, is everything earthed and is there an RCD? Then we discuss what is needed for your plans, such as induction or extra sockets. You get a price up front."),
        ("Can I cook on induction in my flat in the Westwijk or Holy?",
         "Usually yes. Most induction hobs need a cooking circuit with perilex; that can often simply go on a single-phase connection. Send a photo of your meter cupboard on WhatsApp and we will tell you whether a circuit can be added or whether the box needs extending first."),
        ("Do I need three-phase power?",
         "For an induction hob almost never. A three-phase connection mainly makes sense if a heat pump, EV charger and induction are all coming at once. The grid operator upgrades the connection; we then adapt the fuse box. We first work out whether it is needed."),
        ("I rent my home. Can I hire you?",
         "For small things you installed yourself, usually yes. For the fuse box, the wiring or a new circuit, talk to your landlord or housing association first. For landlords and VvEs we have a separate page."),
    ],
}
