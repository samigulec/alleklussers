import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-ridderkerk",
    "slug": "electrician-ridderkerk",
    "short": "Electrician in Ridderkerk",
    "title": "Electrician Ridderkerk | AlleKlussers, nearby and quick",
    "desc": "Electrician in Ridderkerk: Bolnes, Slikkerveer, Rijsoord, the centre and Drievliet/Het Zand. Fuse box, faults, EV charger. Reply within 24 hours.",
    "service": "Electrician in Ridderkerk",
    "say": "“Ridderkerk? I'll bring the light.”",
    "eyebrow": "Electrician in Ridderkerk",
    "h1": "Your electrician in <em>Ridderkerk.</em>",
    "lede": "From Rotterdam-Zuid we are in Ridderkerk quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Ridderkerk. It's about: ",
    "body": """
<h2>Electrics in Ridderkerk, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Ridderkerk is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>In Ridderkerk we work in all the villages: Bolnes, Slikkerveer, Rijsoord, the centre, Oost, West and Drievliet/Het Zand, and also on the Donkersloot business park. Ridderkerk is right next to Rotterdam-Zuid, so we are there quickly when there is a fault.</p>
<p>Ridderkerk consists of old dyke villages and newer neighbourhoods. In the older streets of Bolnes, Slikkerveer, Rijsoord and the old centre we more often find a fuse box with few circuits. In Drievliet/Het Zand, the youngest expansion, the installation is newer and questions are more often about an EV charger, extra circuits or outdoor lighting.</p>

<h2>Electrics village by village <em>in Ridderkerk.</em></h2>
<p>Ridderkerk grew out of a few villages along the rivers. Each village has its own character, and you often see that in the meter cupboard too.</p>
<ul class="checks">
  <li>{check}<span><strong>Bolnes and Slikkerveer.</strong> The two villages on the river, where shipyards used to be. In older homes we first look at the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and whether there is an <a href="/aardlekschakelaar-rotterdam/">RCD</a> in the box, before we add anything.</span></li>
  <li>{check}<span><strong>Rijsoord.</strong> The smallest village in the municipality, with De Kersenboom windmill. Here we often work in detached and older homes, where a <a href="/groepenkast-vervangen-rotterdam/">new fuse box</a> or a circuit for the shed is on the agenda.</span></li>
  <li>{check}<span><strong>Centre, Oost and West.</strong> The centre has an old core and, since 2007, a new centre with the town hall and shops. In the surrounding neighbourhoods it is often about <a href="/groep-bijplaatsen-rotterdam/">extra circuits</a> for a new kitchen or <a href="/inductiekookplaat-aansluiten-rotterdam/">induction</a>.</span></li>
  <li>{check}<span><strong>Drievliet/Het Zand.</strong> Ridderkerk's youngest expansion, with more than 11,000 residents. Questions here are more often about an EV charger on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> or a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit for a plug-in battery</a>.</span></li>
  <li>{check}<span><strong>Donkersloot and other business parks.</strong> For business premises we fix faults, fit lighting and install extra circuits.</span></li>
</ul>
<div class="note-box"><p><strong>Source (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Ridderkerk" target="_blank" rel="noopener noreferrer">Ridderkerk</a>.</p></div>

<h2>EV chargers in Ridderkerk: <em>what is allowed?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Charging on your own property.</strong> That is allowed, and no permit is needed for a charger on your own driveway. If you rent, ask the landlord for permission first. We install the <a href="/laadpaal-installeren-rotterdam/">EV charger</a> on its own circuit and first check whether your meter cupboard and connection can handle it.</span></li>
  <li>{check}<span><strong>No cable across the pavement.</strong> Not with a cable channel, mat or arm over the pavement either. The trial with an extended private connection (verlengd private aansluiting) has ended; the municipality is working on new policy.</span></li>
  <li>{check}<span><strong>Public chargers based on data.</strong> Since 2026 the municipality chooses the locations itself. You can now only apply if you have your own disabled parking space. If there is a charger with enough capacity within 200 metres, no new one is added.</span></li>
  <li>{check}<span><strong>A VvE car park?</strong> Then the owners' association (VvE) arranges the charging solution. For independent advice a VvE can apply for a subsidy from RVO.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (in Dutch):</strong> municipality of Ridderkerk on <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/verkeer-en-vervoer/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">chargers for electric cars</a> and the <a href="https://www.ridderkerk.nl/direct-regelen/wonen-leefomgeving-verbouwen/duurzaamheid/duurzaam/verlengd-private-aansluiting/" target="_blank" rel="noopener noreferrer">extended private connection</a>.</p></div>

<h2>Renting <em>or VvE?</em></h2>
<p>If you rent, you can usually have work inside your own home, such as an extra socket or light, done yourself. For the fuse box, the wiring or a new circuit, talk to your landlord first. In an apartment building the VvE decides on shared parts. For landlords and VvEs we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Ridderkerk.</em></h2>
""" + services("Ridderkerk") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Ridderkerk?",
         "Yes. We work throughout Ridderkerk and the rest of the Rotterdam region."),
        FAQ_SPEED("Ridderkerk"),
        FAQ_PRICE,
        ("Do you charge extra for Ridderkerk?",
         "You get one clear price for the job up front, so you are not surprised afterwards."),
        ("Can I apply for a public charger in Ridderkerk?",
         "Usually not any more. Since 2026 the municipality places public chargers where the data shows they are most needed. You can now only apply if you have your own disabled parking space. The municipality expects to place new chargers in mid-2027."),
        ("Can I charge with a cable across the pavement?",
         "No. In Ridderkerk you may only charge from your home if the car is on your own property. A cable across the pavement is not allowed, not even with a cable channel, mat or arm. The trial with an extended private connection has ended; the municipality is working on new policy."),
        ("Do I need a permit for a charger on my driveway?",
         "No, according to the municipality no permit is needed for a charger on your own property. If you rent, you do need the landlord's permission. We connect the charger to its own circuit in your meter cupboard."),
        ("I have a space in a car park. How can I charge?",
         "Then talk to your VvE, because the car park is shared. A VvE can get a subsidy for independent advice on charging. We are happy to think along about the connection and the capacity of the installation."),
        ("My fuse box in Bolnes or Slikkerveer is old. Does it need to go?",
         "Not always. Sometimes extending is enough, for example with an extra circuit or an added RCD. If there are still screw-in fuses or no RCD, replacing is often wiser. Send a photo of the meter cupboard and you will get advice and a price."),
    ],
}
