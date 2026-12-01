import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-schiedam",
    "slug": "electrician-schiedam",
    "short": "Electrician in Schiedam",
    "title": "Electrician Schiedam | AlleKlussers, nearby and quick",
    "desc": "Electrician in Schiedam: city centre, Nieuwland, Groenoord, Kethel, Woudhoek and more. Fuse box, faults, induction, EV charger. Reply within 24 hours.",
    "service": "Electrician in Schiedam",
    "say": "“Schiedam? We'll be there in no time.”",
    "eyebrow": "Electrician in Schiedam",
    "h1": "Your electrician in <em>Schiedam.</em>",
    "lede": "From Rotterdam-Zuid we are in Schiedam quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Schiedam. It's about: ",
    "body": """
<h2>Electrics in Schiedam, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Schiedam is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>We work everywhere in Schiedam: in the historic city centre with its harbours and windmills, in Oost, West and Zuid, in Nieuwland and in Schiedam-Noord with Groenoord, Kethel, Woudhoek and Spaland/Sveaparken. From Rotterdam-Zuid we get there quickly via the Beneluxtunnel or the Maastunnel.</p>
<p>Schiedam has homes from almost every period, and you can see that in the meter cupboard. In the city centre and the old neighbourhoods we find old wiring and fuse boxes with few circuits. In Nieuwland's post-war walk-up homes and Groenoord's flats the box was often never adapted for induction, a dryer or a heat pump. In Woudhoek, on the other hand, it is more often about extra circuits, lighting or an EV charger at a family home.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Schiedam.</em></h2>
<p>Schiedam is an old city with many post-war neighbourhoods around it. What is in your meter cupboard depends largely on when your neighbourhood was built.</p>
<ul class="checks">
  <li>{check}<span><strong>City centre.</strong> The historic centre with its harbours and the tallest windmills in the world. In old buildings and upstairs flats we look at the condition of the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and whether everything is earthed before we add anything.</span></li>
  <li>{check}<span><strong>Nieuwland.</strong> Built in phases right after the Second World War, with four-storey walk-up homes and taller flats. Here the meter cupboard is often small; with a new kitchen the first step is often <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing</a> the fuse box.</span></li>
  <li>{check}<span><strong>Groenoord.</strong> Built in the 1960s, mostly with flats of 6, 8 or 12 storeys. An <a href="/inductiekookplaat-aansluiten-rotterdam/">induction hob</a>, dryer or dishwasher often needs an <a href="/groep-bijplaatsen-rotterdam/">extra circuit</a>. The lighting in the hall and stairwell is for the owners' association or the landlord.</span></li>
  <li>{check}<span><strong>Kethel.</strong> The old village of Kethel belonged to the municipality of Kethel en Spaland until 1941. Along the road there are new homes next to old houses; we adapt our approach to the year of construction.</span></li>
  <li>{check}<span><strong>Woudhoek.</strong> Developed in the 1970s and 80s with flats and family homes. Here questions are often about an EV charger on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> or extra circuits.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Schiedam" target="_blank" rel="noopener noreferrer">Schiedam</a>, <a href="https://nl.wikipedia.org/wiki/Nieuwland_(Schiedam)" target="_blank" rel="noopener noreferrer">Nieuwland</a>, <a href="https://nl.wikipedia.org/wiki/Groenoord_(Schiedam)" target="_blank" rel="noopener noreferrer">Groenoord</a>, <a href="https://nl.wikipedia.org/wiki/Kethel" target="_blank" rel="noopener noreferrer">Kethel</a> and <a href="https://nl.wikipedia.org/wiki/Woudhoek" target="_blank" rel="noopener noreferrer">Woudhoek</a>.</p></div>

<h2>EV chargers in Schiedam: <em>what is allowed?</em></h2>
<p>The municipality of Schiedam has clear rules for electric charging:</p>
<ul class="checks">
  <li>{check}<span><strong>No cable across the pavement.</strong> Running a charging cable from your home to a public parking space is not allowed, even if it is covered with a cable channel, mat or tiles, or led across with a swivel arm.</span></li>
  <li>{check}<span><strong>No more applications.</strong> Since 1 January 2026 the municipality places public chargers based on forecasts. You can no longer apply for a public charger yourself.</span></li>
  <li>{check}<span><strong>Your own driveway or garage?</strong> Then we install an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> there on its own circuit. Only then can you also charge with power from your own solar panels. We first check whether your meter cupboard and connection can handle it.</span></li>
</ul>
<div class="note-box"><p><strong>Source (in Dutch):</strong> municipality of Schiedam, <a href="https://www.schiedam.nl/a-tot-z/veelgestelde-vragen-over-laadpalen" target="_blank" rel="noopener noreferrer">frequently asked questions about EV chargers</a>.</p></div>

<h2>Renting, a flat <em>or VvE?</em></h2>
<p>In Schiedam many people rent their home or live in a flat with an owners' association (VvE). Work inside your own home, such as an extra socket or light, you can usually have done yourself. For the fuse box, the wiring or shared parts such as the stairwell lighting, the landlord or the VvE decides. For them we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Schiedam.</em></h2>
""" + services("Schiedam") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Schiedam?",
         "Yes. We work throughout Schiedam and the rest of the Rotterdam region."),
        FAQ_SPEED("Schiedam"),
        FAQ_PRICE,
        ("Do you also work in old buildings in the city centre?",
         "Yes. In older buildings we first check the existing installation and discuss with you what is needed before we start. In a listed building we discuss beforehand how new cables can run as neatly as possible."),
        ("Can I apply for a public charger in Schiedam?",
         "No. Since 1 January 2026 the municipality of Schiedam places public chargers based on forecasts, and you can no longer apply yourself. If you have your own driveway or garage, we can install a charger there."),
        ("Can I charge in Schiedam with a cable across the pavement?",
         "No. The municipality does not allow a cable across or above the pavement, not even if it is covered with a cable channel, mat or tiles. Charge on your own property or at a public charger."),
        ("I live in a flat in Groenoord. Can I cook on induction?",
         "Usually yes. Most induction hobs need a cooking circuit with perilex; that can often simply go on a single-phase connection. Send a photo of your meter cupboard on WhatsApp and we will tell you whether a circuit can be added or whether the box needs extending first."),
        ("My walk-up home in Nieuwland has an old fuse box. Does it need to go?",
         "Not always. Sometimes extending is enough, for example with an extra circuit or an added RCD. If there are still screw-in fuses or no RCD, replacing is often wiser. You first get advice and a price."),
        FAQ_RENT,
    ],
}
