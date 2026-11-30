import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-capelle-aan-den-ijssel",
    "slug": "electrician-capelle-aan-den-ijssel",
    "short": "Electrician in Capelle aan den IJssel",
    "title": "Electrician Capelle aan den IJssel | AlleKlussers Rotterdam",
    "desc": "Electrician in Capelle aan den IJssel: Oostgaarde, Schollevaar, Middelwatering, Fascinatio and more. Fuse box, faults, EV charger. Reply within 24 hours.",
    "service": "Electrician in Capelle aan den IJssel",
    "say": "“Capelle? Just over the bridge.”",
    "eyebrow": "Electrician in Capelle aan den IJssel",
    "h1": "Your electrician in <em>Capelle aan den IJssel.</em>",
    "lede": "From Rotterdam-Zuid we are in Capelle aan den IJssel quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Capelle aan den IJssel. It's about: ",
    "body": """
<h2>Electrics in Capelle aan den IJssel, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Capelle aan den IJssel is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>Capelle aan den IJssel is right next to Rotterdam. We work in all neighbourhoods: in Middelwatering, 's-Gravenland, Capelle-West, Oostgaarde, Schenkel, Schollevaar and Fascinatio, and on the Rivium business park. Just across the border, in Rotterdam's Prins Alexander, we work in the same way.</p>
<p>Most homes in Capelle were built between the 1960s and 80s, when the village became a town. There we often find a fuse box that was never adapted to what is in the home today. In the newest neighbourhood, Fascinatio, it is more about an EV charger, a circuit for induction or garden lighting.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Capelle.</em></h2>
<p>After the war Capelle grew from a dyke village into a town: from about 9,000 residents in the mid-1950s to 57,000 in 1988. So each neighbourhood has its own building period, and you can see that in the meter cupboard.</p>
<ul class="checks">
  <li>{check}<span><strong>Oostgaarde.</strong> Building started in the late 1960s with the large flats on the Abram van Rijckevorselweg. Flats and walk-up homes often still have a meter cupboard with few circuits. If an induction hob, dryer or dishwasher is being added, <a href="/groep-bijplaatsen-rotterdam/">an extra circuit</a> or <a href="/groepenkast-vervangen-rotterdam/">a new fuse box</a> is often needed.</span></li>
  <li>{check}<span><strong>Schollevaar.</strong> Built from the early 1970s, mostly low-rise with home zones. Family homes from that period sometimes still have a box with screw-in fuses, or not all circuits are protected by an RCD. If something trips, first see our <a href="/aardlekschakelaar-rotterdam/">RCD</a> page.</span></li>
  <li>{check}<span><strong>Middelwatering, 's-Gravenland, Schenkel and Capelle-West.</strong> There are many homes here from the rapid-growth years. With a renovation or a new kitchen it is worth having the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and the fuse box checked, or having an <a href="/elektra-keuring-rotterdam/">inspection</a> done when you buy a home.</span></li>
  <li>{check}<span><strong>Fascinatio.</strong> Capelle's newest neighbourhood since 2001, with lots of homes by the water. Here the installation is usually more modern. Questions are more often about an EV charger on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> or a circuit for <a href="/inductiekookplaat-aansluiten-rotterdam/">induction</a>.</span></li>
  <li>{check}<span><strong>Rivium and business parks.</strong> In offices and business premises we fix faults, fit lighting and install extra circuits.</span></li>
</ul>

<h2>EV chargers in Capelle: <em>what is allowed?</em></h2>
<p>The municipality of Capelle aan den IJssel is clear: charge your car on your own property. Running a charging cable across the pavement or public space is not allowed, because people could trip over it. Nor can you claim a public parking space as your own charging spot.</p>
<p>If you have a driveway, carport or garage, we install an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> there on its own circuit, and first check whether your connection can handle it. If you have no property of your own, you can apply for a public charger near you via laadpaalnodig.nl.</p>
<div class="note-box"><p><strong>Source (in Dutch):</strong> <a href="https://www.duurzaamcapelle.nl/laadpalenbeleid-capelle-aan-den-ijssel/" target="_blank" rel="noopener noreferrer">Capelle aan den IJssel EV charger policy 2025-2026</a> (Duurzaam Capelle, municipality of Capelle aan den IJssel).</p></div>

<h2>A flat, renting <em>or VvE?</em></h2>
<p>In Capelle many people live in a flat or walk-up home. Work inside your own home, such as an extra socket or a new circuit, you can usually have done yourself. Shared parts such as the stairwell lighting or an EV charger in the car park are decided by the owners' association (VvE). If you rent, talk to your landlord first. For VvEs and landlords we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Capelle aan den IJssel.</em></h2>
""" + services("Capelle aan den IJssel") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Capelle aan den IJssel?",
         "Yes. We work throughout Capelle aan den IJssel and the rest of the Rotterdam region."),
        FAQ_SPEED("Capelle aan den IJssel"),
        FAQ_PRICE,
        ("Can I charge my car in Capelle with a cable across the pavement?",
         "No. The municipality of Capelle aan den IJssel does not allow you to run your connection across public space, because people could trip over the cable. Charge on your own property or apply for a public charger via laadpaalnodig.nl. If you have a driveway, carport or garage, we install a charger there on its own circuit."),
        ("My flat in Oostgaarde has an old meter cupboard. Can I cook on induction?",
         "Often yes, but you usually need an extra circuit or a perilex connection. Send a photo of your meter cupboard on WhatsApp; we will tell you what is needed and you get a price up front."),
        ("How do I know if my fuse box is outdated?",
         "Look out for screw-in fuses, few circuits, no RCD or a single RCD for all circuits, and circuits that trip often. If in doubt, send a photo of the meter cupboard and we will take a look together."),
        ("I live in a flat. Can I call an electrician myself?",
         "For work inside your own home, such as an extra socket or a new circuit, usually yes. Shared parts such as the stairwell lighting or an EV charger in the car park are decided by the VvE. If you rent, talk to your landlord first."),
        ("Do you also work in Prins Alexander?",
         "Yes. Ommoord, Zevenkamp, Het Lage Land, Prinsenland, Nesselande and the rest of Prins Alexander are part of our service area in Rotterdam."),
        ("Do you also work for businesses in Capelle?",
         "Yes. Besides private customers we also help businesses, shops and landlords with faults, maintenance and changes; on the Rivium and on other business parks too."),
    ],
}
