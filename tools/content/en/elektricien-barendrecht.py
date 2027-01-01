import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-barendrecht",
    "slug": "electrician-barendrecht",
    "short": "Electrician in Barendrecht",
    "title": "Electrician Barendrecht | AlleKlussers, nearby and quick",
    "desc": "Electrician in Barendrecht: Carnisselande, Smitshoek, the old village and the centre. EV charger, fuse box, extra circuit, faults. Reply within 24 hours.",
    "service": "Electrician in Barendrecht",
    "say": "“Barendrecht? Let's get charging.”",
    "eyebrow": "Electrician in Barendrecht",
    "h1": "Your electrician in <em>Barendrecht.</em>",
    "lede": "From Rotterdam-Zuid we are in Barendrecht quickly. For faults, fuse boxes, lighting and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Barendrecht. It's about: ",
    "body": """
<h2>Electrics in Barendrecht, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Barendrecht is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>Barendrecht is a few minutes from us in Rotterdam-Zuid. We work throughout the town: the old village around the water tower and the Dorpsstraat, the centre around the Middenbaan, the neighbourhoods around it and the neighbourhoods of Carnisselande and Smitshoek on the other side of the A29. Smitshoek is even within walking distance of the Rotterdam neighbourhood of Zuidwijk.</p>
<p>Barendrecht grew fast: from about 2,200 homes in 1961 to more than 18,000 in 2011. So next to old village houses there are mainly homes from after 1960. In the older streets we more often find a fuse box with few circuits. In Carnisselande and Smitshoek the installation is younger, but it too is set up for the appliances of around 2000: induction, a heat pump or an EV charger then often need extra circuits.</p>

<h2>Electrics neighbourhood by neighbourhood <em>in Barendrecht.</em></h2>
<p>In 1930 fewer than 5,000 people lived in Barendrecht, around 2010 almost 50,000. That growth is mainly in the post-war neighbourhoods and in the Vinex neighbourhood of Carnisselande. What is in the meter cupboard depends strongly on the area.</p>
<ul class="checks">
  <li>{check}<span><strong>Old village and centre.</strong> Around the water tower, the Dorpsstraat and the Middenbaan are Barendrecht's oldest houses, next to shops and upstairs flats. Here we first look at the condition of the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and whether there is an <a href="/aardlekschakelaar-rotterdam/">RCD</a> in the box, before we add anything.</span></li>
  <li>{check}<span><strong>Neighbourhoods from the growth years.</strong> Around the centre there are many family homes and flats from the period of rapid growth after 1960. With a new kitchen or renovation, <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing the fuse box</a> is often the first step, especially if there are still screw-in fuses.</span></li>
  <li>{check}<span><strong>Carnisselande.</strong> The Vinex neighbourhood between old Barendrecht and Smitshoek, built from 1997, with about 7,500 homes and more than 14,000 residents. Meerwede is the part of Barendrecht with the most residents. The installation here is usually fine, but often has few free spaces. For <a href="/inductiekookplaat-aansluiten-rotterdam/">induction</a>, a dryer or a heat pump an <a href="/groep-bijplaatsen-rotterdam/">extra circuit</a> is then needed.</span></li>
  <li>{check}<span><strong>Smitshoek, Riederhoek and Vrijheidsakker.</strong> Carnisselande's 'Village Triangle', with the old ribbon of Smitshoek along the dyke. Here it is often about an EV charger on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a>, or a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit for a plug-in battery</a>.</span></li>
  <li>{check}<span><strong>Business parks.</strong> For business premises and shops we fix faults, fit lighting and install extra circuits.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (Wikipedia):</strong> <a href="https://en.wikipedia.org/wiki/Barendrecht" target="_blank" rel="noopener noreferrer">Barendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Carnisselande" target="_blank" rel="noopener noreferrer">Carnisselande</a> and <a href="https://nl.wikipedia.org/wiki/Smitshoek" target="_blank" rel="noopener noreferrer">Smitshoek</a> (the last two in Dutch).</p></div>

<h2>EV chargers in Barendrecht: <em>what is allowed?</em></h2>
<p>The municipality of Barendrecht works with a 'charging ladder': first charging on your own property, only then in public space. Three things to know:</p>
<ul class="checks">
  <li>{check}<span><strong>No cable across the pavement.</strong> The municipality does not allow charging from your home to a public parking space with a cable across the pavement. In this Barendrecht follows the Rotterdam rules.</span></li>
  <li>{check}<span><strong>Public charger: the charger follows the car.</strong> If you rely on a public parking space, you can apply for a public charging point as soon as you have or have ordered an electric car. The municipality aims to place such a charging point within 200 metres of the applicant.</span></li>
  <li>{check}<span><strong>Your own driveway or garage?</strong> Then no public charger will come. We install an <a href="/laadpaal-installeren-rotterdam/">EV charger on your own property</a> on its own circuit, and first check whether your meter cupboard and connection can handle it. If that is too tight, we work out whether <a href="/meterkast-verzwaren-rotterdam/">upgrading to three-phase</a> is needed.</span></li>
</ul>
<div class="note-box"><p><strong>Source (in Dutch):</strong> <a href="https://lokaleregelgeving.overheid.nl/CVDR663334" target="_blank" rel="noopener noreferrer">EV charger implementation plan Barendrecht 2021</a> (municipality of Barendrecht, in force since 27 October 2021).</p></div>

<h2>Solar panels <em>without net metering.</em></h2>
<p>Do you have solar panels? On 1 January 2027 the Dutch net metering scheme ended: what you feed back can no longer be offset against what you use. Using more power yourself when the sun shines is now more important, for example with smart charging of the car or a plug-in battery. For a plug-in battery we install a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit</a>, so it is not on a circuit that is already full of other appliances. Also read what <a href="/salderen-stopt-2027/">the end of net metering</a> means for your meter cupboard.</p>

<h2>Renting <em>or VvE?</em></h2>
<p>If you rent, you can usually have work inside your own home, such as an extra socket or light, done yourself. For the fuse box, the wiring or a new circuit, talk to your landlord first. In an apartment building the owners' association (VvE) decides on shared parts, such as the hall lighting or EV chargers in the car park. For landlords and VvEs we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Barendrecht.</em></h2>
""" + services("Barendrecht") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Do you also come to Barendrecht?",
         "Yes. We work throughout Barendrecht and the rest of the Rotterdam region."),
        FAQ_SPEED("Barendrecht"),
        FAQ_PRICE,
        ("Can I charge my car in Barendrecht with a cable across the pavement?",
         "No. The municipality of Barendrecht does not allow charging from your home to a public parking space with a cable across the pavement, in line with the Rotterdam rules. Charge on your own property, or apply for a public charger if you rely on a public parking space."),
        ("When can I apply for a public charger?",
         "According to the municipality's EV charger implementation plan, you can if you have no parking space of your own and have or have ordered an electric car ('the charger follows the car'). The municipality aims for a public charging point within 200 metres of the applicant. If you do have a driveway or garage, no public charger will come and we are happy to install a charger on your own property."),
        ("My house in Carnisselande is from around 2000. Is the fuse box still OK?",
         "Often yes, but it is set up for the appliances of that time. If you want to add induction, a dryer, a heat pump or an EV charger, an extra circuit is often needed, or a roomier box if there is no space left. Send a photo of your meter cupboard on WhatsApp and we will tell you what is needed."),
        ("Can you install an EV charger and a circuit for a plug-in battery at the same time?",
         "Yes. We first check whether your meter cupboard and connection can handle it and give the charger and the battery each their own circuit."),
        ("What has changed now that net metering has ended?",
         "Since 1 January 2027 you can no longer offset the power from your solar panels against what you use. It now pays more to use it yourself, for example by charging the car during the day or switching appliances on when the sun shines. For a plug-in battery we install a dedicated circuit."),
        ("I live in the old village. What do you look out for?",
         "In older homes we first look at the wiring and the fuse box: how old is it, is everything earthed and are there RCDs? Then we discuss what is needed for your plans. You get a price up front."),
        ("Do you also work in Smitshoek and Rhoon?",
         "Yes. Smitshoek is part of our service area, including the part with a Rhoon postcode. You can also ask us in Rhoon and Poortugaal."),
    ],
}
