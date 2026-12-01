import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-hoogvliet",
    "slug": "electrician-hoogvliet",
    "short": "Electrician in Hoogvliet",
    "title": "Electrician Hoogvliet | AlleKlussers, nearby and quick",
    "desc": "Electrician in Hoogvliet: Oudeland, Zalmplaat, Meeuwenplaat, Boomgaardshoek and Tussenwater. Fuse box, faults, induction, EV charger. Reply within 24 hours.",
    "service": "Electrician in Hoogvliet",
    "say": "“Hoogvliet? Via the A15 we're there in no time.”",
    "eyebrow": "Electrician in Hoogvliet",
    "h1": "Your electrician in <em>Hoogvliet.</em>",
    "lede": "From Rotterdam-Zuid we are in Hoogvliet quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Hoogvliet. It's about: ",
    "body": """
<h2>Electrics in Hoogvliet, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Hoogvliet is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>We work throughout Hoogvliet: in the central area around the Binnenban and the old Dorpskerk, in Oudeland, Nieuw Engeland, Zalmplaat, Meeuwenplaat, Westpunt, Boomgaardshoek and Tussenwater, and on the Gadering business park. From Rotterdam-Zuid we get there quickly via the A15, and we are also happy to come to Pernis, Poortugaal and Rhoon.</p>
<p>Hoogvliet was a small dyke village for a long time. In the 1950s and 60s it grew enormously, when many people who worked in the petrochemical industry came to live there. A large share of the homes date from that period; they often have a fuse box that was never adapted for induction, a dryer or a heat pump. In Boomgaardshoek from the 1980s, the renewed Nieuw Engeland and the youngest neighbourhood, Tussenwater, the installation is newer.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Hoogvliet.</em></h2>
<p>Hoogvliet has been part of Rotterdam since 1934 and has more than 36,000 residents. Little is left of the old village after the growth of the 1950s and 60s; only around the Dorpskerk do a few original buildings remain.</p>
<ul class="checks">
  <li>{check}<span><strong>Central area and Oudeland.</strong> Around the Binnenban shopping centre, Hoogvliet metro station and the Wilhelm Tellplaats there are many homes from the growth years. With a new kitchen or renovation, <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing the fuse box</a> is often the first step.</span></li>
  <li>{check}<span><strong>Zalmplaat and Meeuwenplaat.</strong> Neighbourhoods with high-rise and low-rise; Meeuwenplaat has been modernised on a large scale. In flats the meter cupboard is often small. For an <a href="/inductiekookplaat-aansluiten-rotterdam/">induction hob</a>, dryer or dishwasher an <a href="/groep-bijplaatsen-rotterdam/">extra circuit</a> is then needed.</span></li>
  <li>{check}<span><strong>Nieuw Engeland.</strong> The first new-build neighbourhood, from the 1930s and shortly after 1945, largely replaced by new homes in the late 1980s. Questions here are more often about extra sockets, lighting or a circuit for the dryer.</span></li>
  <li>{check}<span><strong>Boomgaardshoek.</strong> A typical 1980s neighbourhood with home zones and lots of greenery. Here it is often about <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a>, an EV charger on your own property or a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit for a plug-in battery</a>.</span></li>
  <li>{check}<span><strong>Tussenwater and Westpunt.</strong> Tussenwater is Hoogvliet's youngest neighbourhood; Westpunt lies on the Oude Maas by the Ruigeplaatbos. In newer homes the installation is modern; we help with <a href="/lampen-ophangen-rotterdam/">lighting</a>, extra sockets and faults.</span></li>
</ul>
<div class="note-box"><p><strong>Source (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Hoogvliet_(stadsdeel)" target="_blank" rel="noopener noreferrer">Hoogvliet</a>.</p></div>

<h2>Charging <em>in Hoogvliet.</em></h2>
<p>Hoogvliet is part of Rotterdam, so the Rotterdam rules apply: a charging cable may not run across or above the pavement, not even covered. If you have a driveway, carport or garage, we install an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> there on its own circuit, and first check whether your meter cupboard and connection can handle it. Without your own property you charge at a public charger.</p>

<h2>Renting, a flat <em>or VvE?</em></h2>
<p>Work inside your own home, such as an extra socket or light, you can usually have done yourself. For the fuse box, the wiring or shared parts such as the stairwell lighting, the landlord or the owners' association (VvE) decides. For them we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Hoogvliet.</em></h2>
""" + services("Hoogvliet") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Hoogvliet"),
        FAQ_PRICE,
        ("Do you cover the whole of Hoogvliet?",
         "Yes. From Oudeland and Nieuw Engeland to Zalmplaat, Meeuwenplaat, Boomgaardshoek and Tussenwater, and also in Pernis and Poortugaal."),
        ("My flat in Zalmplaat has an old fuse box. Does it need to go?",
         "Not always. Homes from before 1975 often have no RCD, unless the box has been renewed since. Sometimes extending is enough, sometimes replacing is wiser. Send a photo of your meter cupboard on WhatsApp and you will get advice and a price."),
        ("Can I cook on induction in my home in Hoogvliet?",
         "Usually yes. Most induction hobs need a cooking circuit with perilex; that can often simply go on a single-phase connection. We first check whether there is room in the fuse box."),
        ("Can I charge my car in Hoogvliet with a cable across the pavement?",
         "No. Hoogvliet is part of the municipality of Rotterdam, and Rotterdam does not allow a charging cable across or above the pavement, not even covered. Charge on your own property or at a public charger."),
        FAQ_RENT,
        ("Do you also work for businesses on Gadering?",
         "Yes. For business premises we fix faults, fit lighting and install extra circuits."),
    ],
}
