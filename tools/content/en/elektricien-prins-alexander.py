import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-prins-alexander",
    "slug": "electrician-prins-alexander",
    "short": "Electrician in Prins Alexander",
    "title": "Electrician Prins Alexander, Ommoord, Zevenkamp | AlleKlussers",
    "desc": "Electrician in Prins Alexander: Ommoord, Zevenkamp, Nesselande, Het Lage Land and Prinsenland. Fuse box, faults, induction. Reply within 24 hours.",
    "service": "Electrician in Prins Alexander",
    "say": "“Ommoord, Zevenkamp or Nesselande? We'll come.”",
    "eyebrow": "Electrician in Prins Alexander",
    "h1": "Your electrician in <em>Prins Alexander.</em>",
    "lede": "For faults, fuse boxes, induction, lighting and EV chargers in Ommoord, Zevenkamp, Nesselande, Het Lage Land, Prinsenland and Oosterflank.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Prins Alexander. It's about: ",
    "body": """
<h2>Electrics in Prins Alexander, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam. Prins Alexander is on the east side of the city; via the ring road we get there quickly from Zuid. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>We work in all neighbourhoods of Prins Alexander: Het Lage Land, Prinsenland and 's-Gravenland, Ommoord, Zevenkamp, Oosterflank, Kralingseveer and Nesselande. We are also quick just across the border in Capelle aan den IJssel and Krimpen aan den IJssel.</p>
<p>Prins Alexander was built in phases after the war, and you can see that in the meter cupboard. In the 1960s homes in Het Lage Land and Ommoord we often find a fuse box that was never adapted for induction, a dryer or a heat pump, sometimes without an RCD. In Zevenkamp, built from 1979, the box is often a bit younger but also full. In Nesselande, the youngest neighbourhood, it is more often about an EV charger, outdoor lighting or extra circuits.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Prins Alexander.</em></h2>
<p>Prins Alexander has almost 100,000 residents. The neighbourhoods were built one after another, from the early 1960s to after 2000.</p>
<ul class="checks">
  <li>{check}<span><strong>Het Lage Land, Prinsenland and 's-Gravenland.</strong> Building of Het Lage Land began in November 1961; Prinsenland followed shortly after, part of it only built in the 1990s. In the older homes, <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing the fuse box</a> is often the first step with a new kitchen.</span></li>
  <li>{check}<span><strong>Ommoord.</strong> Built from 1965, with high-rise and low-rise. Homes from before 1975 often have no <a href="/aardlekschakelaar-rotterdam/">RCD</a>, unless the box has been renewed since. For an <a href="/inductiekookplaat-aansluiten-rotterdam/">induction hob</a> or dryer an <a href="/groep-bijplaatsen-rotterdam/">extra circuit</a> is often needed.</span></li>
  <li>{check}<span><strong>Zevenkamp.</strong> In March 1979 the first pile went into the ground for a 220-hectare residential area. Here it is often about a full fuse box, extra sockets or <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> at a family home.</span></li>
  <li>{check}<span><strong>Nesselande.</strong> A Vinex neighbourhood where building began in 2000, with more than 4,700 homes. The installation is newer here; questions are more often about an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> on your own property, lighting or a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit for a plug-in battery</a>.</span></li>
  <li>{check}<span><strong>Oosterflank and Kralingseveer.</strong> In Oosterflank and in Kralingseveer on the Hollandse IJssel we work in apartments and family homes, on faults, lighting and extra circuits.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Prins_Alexander_(stadsdeel)" target="_blank" rel="noopener noreferrer">Prins Alexander</a>, <a href="https://nl.wikipedia.org/wiki/Ommoord" target="_blank" rel="noopener noreferrer">Ommoord</a> and <a href="https://nl.wikipedia.org/wiki/Nesselande" target="_blank" rel="noopener noreferrer">Nesselande</a>.</p></div>

<h2>Charging <em>in Rotterdam.</em></h2>
<p>In Rotterdam a charging cable may not run across or above the pavement, not even covered. If you have a driveway, carport or garage, we install an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> there on its own circuit, and first check whether your meter cupboard and connection can handle it. Without your own property you charge at a public charger; on our EV charger page you can read how the municipality places them.</p>

<h2>Renting, a flat <em>or VvE?</em></h2>
<p>Work inside your own home, such as an extra socket or light, you can usually have done yourself. For the fuse box, the wiring or shared parts such as the stairwell lighting or EV chargers in the car park, the landlord or the owners' association (VvE) decides. For them we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Prins Alexander.</em></h2>
""" + services("Prins Alexander") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Prins Alexander"),
        FAQ_PRICE,
        ("Do you also come to Nesselande and Zevenkamp?",
         "Yes. We work throughout Prins Alexander, from Het Lage Land and Ommoord to Zevenkamp and Nesselande, and also in Capelle aan den IJssel."),
        ("My flat in Ommoord still has the old fuse box. Does it need to go?",
         "Not always. Ommoord was built from 1965; homes from before 1975 often have no RCD, unless the box has been renewed since. Sometimes extending is enough, sometimes a new fuse box is wiser. Send a photo of your meter cupboard on WhatsApp and you will get advice and a price."),
        ("Can I cook on induction in my home in Zevenkamp?",
         "Usually yes. Most induction hobs need a cooking circuit with perilex; that can often simply go on a single-phase connection. We check whether there is room in the fuse box or whether it needs extending first."),
        ("Can I charge my car in Rotterdam with a cable across the pavement?",
         "No. The municipality of Rotterdam does not allow a charging cable across or above the pavement, not even covered. Charge on your own property or at a public charger."),
        ("I live in an apartment with a VvE. Who decides on an EV charger in the garage?",
         "The VvE, because the garage is shared. We are happy to think along about the connection and the capacity of the installation, so more charging points can be added later."),
        FAQ_RENT,
    ],
}
