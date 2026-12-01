import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-krimpen-aan-den-ijssel",
    "slug": "electrician-krimpen-aan-den-ijssel",
    "short": "Electrician in Krimpen aan den IJssel",
    "title": "Electrician Krimpen aan den IJssel | AlleKlussers Rotterdam",
    "desc": "Electrician in Krimpen aan den IJssel: fuse box, faults, induction and charging via the municipality's cable channel tiles. Reply within 24 hours.",
    "service": "Electrician in Krimpen aan den IJssel",
    "say": "“Krimpen? Just across the Algerabrug.”",
    "eyebrow": "Electrician in Krimpen aan den IJssel",
    "h1": "Your electrician in <em>Krimpen aan den IJssel.</em>",
    "lede": "From Rotterdam-Zuid we are in Krimpen aan den IJssel quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Krimpen aan den IJssel. It's about: ",
    "body": """
<h2>Electrics in Krimpen aan den IJssel, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Krimpen aan den IJssel is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>In Krimpen aan den IJssel we work throughout the municipality: in the older buildings along the dykes, in neighbourhoods such as Kortland and Langeland, built from the 1960s, and on the Stormpolder industrial estate. From Rotterdam we get there quickly via the Algerabrug and Capelle aan den IJssel.</p>
<p>Krimpen really grew after 1958, when the Algerabrug became the first fixed link across the IJssel. From the mid-1960s Krimpen became a commuter town for Rotterdam and expanded fast. So most homes date from the 1960s and 70s. There we often find a fuse box that was never adapted for induction, a dryer or an EV charger.</p>

<h2>Charging in Krimpen: <em>cable channel tiles.</em></h2>
<p>Krimpen aan den IJssel has its own solution for people without a driveway. Residents with an electric car can apply to the municipality for cable channel paving tiles (kabelgoottegels): special paving stones with a channel for the charging cable, closed with a rubber strip. That way you can charge from your own home, for example with power from your solar panels, while the car is in a public parking space. According to the municipality this is the only way a charging cable may cross the public road.</p>
<ul class="checks">
  <li>{check}<span><strong>The municipality's conditions.</strong> You have an electric car and cannot park on your own property within 100 metres of your home. There is only pavement between your home and the parking space. The channel runs straight and is at most 3.2 metres long. The parking space stays public and the tiles remain the municipality's.</span></li>
  <li>{check}<span><strong>Applying.</strong> Via the municipality's online counter, with a photo of the situation. The municipality lays the tiles at cost price and decides within six weeks.</span></li>
  <li>{check}<span><strong>What we do.</strong> A charging point on the façade or on your own property, on its own <a href="/groep-bijplaatsen-rotterdam/">circuit</a> with the right RCD protection. We first check whether your <a href="/groepenkast-vervangen-rotterdam/">fuse box</a> and connection can handle it and whether <a href="/meterkast-verzwaren-rotterdam/">an upgrade</a> is needed. Read more about charging points on our <a href="/laadpaal-installeren-rotterdam/">EV charger page</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Source (in Dutch):</strong> municipality of Krimpen aan den IJssel, <a href="https://krimpenaandenijssel.nl/producten/kabelgoottegels/" target="_blank" rel="noopener noreferrer">Kabelgoottegels</a> (with a link to the binding conditions).</p></div>

<h2>Electrics <em>in Krimpen.</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Older buildings along the dykes.</strong> Here we first look at the condition of the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and whether there is an <a href="/aardlekschakelaar-rotterdam/">RCD</a> in the box.</span></li>
  <li>{check}<span><strong>Neighbourhoods from the 1960s and 70s.</strong> In Kortland, Langeland and the other expansion neighbourhoods the fuse box is often full. For <a href="/inductiekookplaat-aansluiten-rotterdam/">induction</a>, a dryer or a charging point an extra circuit or a new box is then needed.</span></li>
  <li>{check}<span><strong>Stormpolder.</strong> For business premises we fix faults, fit lighting and install extra circuits.</span></li>
</ul>
<div class="note-box"><p><strong>Source (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Krimpen_aan_den_IJssel" target="_blank" rel="noopener noreferrer">Krimpen aan den IJssel</a>.</p></div>

<h2>Renting, a flat <em>or VvE?</em></h2>
<p>Work inside your own home, such as an extra socket or light, you can usually have done yourself. For the fuse box, the wiring or a charging point on the façade, talk to your landlord or owners' association (VvE) first. For landlords and VvEs we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Krimpen aan den IJssel.</em></h2>
""" + services("Krimpen aan den IJssel") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Krimpen aan den IJssel?",
         "Yes. We work throughout Krimpen aan den IJssel and the rest of the Rotterdam region."),
        FAQ_SPEED("Krimpen aan den IJssel"),
        FAQ_PRICE,
        ("Can I charge my car in Krimpen with a cable across the pavement?",
         "Only with the municipality's cable channel tiles. These are special tiles with a covered channel for the charging cable. You apply to the municipality, which assesses whether it is possible at your home and lays the tiles at cost price. A loose cable or mat across the pavement is not allowed."),
        ("What are the conditions for cable channel tiles?",
         "According to the municipality, among other things: you have an electric car, you cannot park on your own property within 100 metres of your home, there is only pavement between your home and the parking space, the channel runs in a straight line and is at most 3.2 metres long, and the parking space stays public. The exact conditions are on the municipality's website."),
        ("What do you do if I get cable channel tiles?",
         "We take care of the connection on your side: a charging point on the façade or on your own property, on its own circuit with the right protection in the meter cupboard. We first check whether your fuse box and connection can handle it."),
        ("My home is from the 1970s. Is my fuse box still OK?",
         "Often it still works, but it is set up for the appliances of that time. Homes from before 1975 often have no RCD, unless the box has been renewed since. If you want to add induction, a dryer or a charging point, an extra circuit or a new box is often needed. Send a photo of your meter cupboard."),
        ("Do you also work for businesses in Stormpolder?",
         "Yes. For business premises we fix faults, fit lighting and install extra circuits."),
    ],
}
