import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-albrandswaard",
    "slug": "electrician-albrandswaard",
    "short": "Electrician in Albrandswaard",
    "title": "Electrician Albrandswaard, Rhoon and Poortugaal | AlleKlussers",
    "desc": "Electrician in Albrandswaard: Rhoon, Poortugaal and Portland. Fuse box, faults, induction, EV charger and lighting. Reply within 24 hours, price up front.",
    "service": "Electrician in Albrandswaard",
    "say": "“Rhoon, Poortugaal or Portland? We'll come.”",
    "eyebrow": "Electrician in Albrandswaard",
    "h1": "Your electrician in <em>Albrandswaard.</em>",
    "lede": "From Rotterdam-Zuid we are in Rhoon, Poortugaal and Portland quickly. For faults, fuse boxes, lighting, EV chargers and everything to do with electrics.",
    "wa": "Hello AlleKlussers, I'm looking for an electrician in Albrandswaard. It's about: ",
    "body": """
<h2>Electrics in Albrandswaard, <em>sorted quickly.</em></h2>
<p>AlleKlussers is an electrical company from Rotterdam-Zuid. Albrandswaard is close by, so we get there quickly. You get a reply within 24 hours and always a clear price up front, and for faults we are available 24/7.</p>
<p>Albrandswaard consists of three villages: Rhoon, Poortugaal and Portland. We work in all three, from the old buildings along the dykes to the new builds in Essendael and Portland. From Rotterdam-Zuid we get there quickly via the A15.</p>
<p>Rhoon and Poortugaal were dyke villages until the middle of the last century. After that new neighbourhoods were added in phases, from the 1950s to after 2000. In the older streets we more often find a fuse box with few circuits; in Portland and Essendael the installation is newer and questions are more often about charging, lighting and extra circuits.</p>

<h2>Electrics village by village <em>in Albrandswaard.</em></h2>
<p>The municipality of Albrandswaard was formed in 1985 from Rhoon and Poortugaal. Since 2000 Portland has been the third village, as part of the Midden-IJsselmonde Vinex area, together with Carnisselande in Barendrecht.</p>
<ul class="checks">
  <li>{check}<span><strong>Rhoon.</strong> A long dyke village until the mid-twentieth century, then greatly expanded: around the L.G. Molenaarstraat in the 1950s, Rhoon-Zuid in the 1950s and 60s, 't Ghijseland in the 1970s, the Huyters and Rhoon-Noord in the 1980s, and Essendael at the start of this century. The older the neighbourhood, the more often <a href="/groep-bijplaatsen-rotterdam/">extending</a> or <a href="/groepenkast-vervangen-rotterdam/">replacing the fuse box</a> is needed for induction or a dryer.</span></li>
  <li>{check}<span><strong>Poortugaal.</strong> An old village between the Rotterdam port and the Oude Maas, with neighbourhoods such as Poortugaal-dorp, Valckestijn and Kasteeltuin. In older homes we first look at the <a href="/bedrading-vervangen-rotterdam/">wiring</a> and whether there is an <a href="/aardlekschakelaar-rotterdam/">RCD</a> in the box.</span></li>
  <li>{check}<span><strong>Portland.</strong> The youngest village, built from 2000. Here it is often about an <a href="/laadpaal-installeren-rotterdam/">EV charger</a> on your own property, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outdoor lighting and a garden socket</a> or a <a href="/vrije-groep-stekkerbatterij-rotterdam/">dedicated circuit for a plug-in battery</a>.</span></li>
</ul>
<div class="note-box"><p><strong>Sources (Dutch Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Albrandswaard" target="_blank" rel="noopener noreferrer">Albrandswaard</a>, <a href="https://nl.wikipedia.org/wiki/Rhoon" target="_blank" rel="noopener noreferrer">Rhoon</a> and <a href="https://nl.wikipedia.org/wiki/Poortugaal" target="_blank" rel="noopener noreferrer">Poortugaal</a>.</p></div>

<h2>EV chargers in Albrandswaard: <em>what is allowed?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Your own property.</strong> With a driveway, carport or garage you can have your own charger installed and connected to your meter cupboard. We do that on its own circuit and first check whether your connection can handle it.</span></li>
  <li>{check}<span><strong>No cable channel across the pavement.</strong> The municipality does not allow charging with a cable through a cable channel across the pavement.</span></li>
  <li>{check}<span><strong>Public chargers.</strong> You can no longer apply yourself. The municipality places new chargers based on forecasts and the use of the existing ones; according to the municipality's planning, the new regional concession will be implemented from October 2026.</span></li>
  <li>{check}<span><strong>A VvE car park?</strong> Then the owners' association (VvE) arranges the charging solution. For independent advice a VvE can apply for a subsidy from RVO.</span></li>
</ul>
<div class="note-box"><p><strong>Source (in Dutch):</strong> <a href="https://www.albrandswaard.nl/direct-regelen/wonen-leefomgeving-verbouwen/parkeren/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">Chargers for electric cars</a>, municipality of Albrandswaard.</p></div>

<h2>Renting <em>or VvE?</em></h2>
<p>If you rent, you can usually have work inside your own home, such as an extra socket or light, done yourself. For the fuse box, the wiring or a new circuit, talk to your landlord first. In an apartment building the VvE decides on shared parts. For landlords and VvEs we have a <a href="/elektricien-verhuurders-vve-rotterdam/">separate page</a>.</p>

<h2>How we help you <em>in Albrandswaard.</em></h2>
""" + services("Albrandswaard") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Albrandswaard"),
        FAQ_PRICE,
        ("Do you come to Rhoon, Poortugaal and Portland?",
         "Yes. We work throughout Albrandswaard, and also in neighbouring Barendrecht and Hoogvliet."),
        ("Can I apply for a public charger in Albrandswaard?",
         "No. According to the municipality, you can no longer apply for a public charger yourself. New chargers are placed based on forecasts and the use of the existing ones. If you have your own driveway or garage, we can install a charger there."),
        ("Can I charge with a cable across the pavement or through a cable channel?",
         "No. The municipality of Albrandswaard does not allow charging with a cable channel across the pavement. Charge on your own property or at a public charger."),
        ("My house in 't Ghijseland is from the 1970s. Is the fuse box still OK?",
         "Often it still works, but it is set up for the appliances of that time. Homes from before 1975 often have no RCD, unless the box has been renewed since. If you want to add induction, a dryer or an EV charger, an extra circuit or a new box is often needed. Send a photo of your meter cupboard."),
        ("I live in Portland or Essendael. What can you do for me?",
         "In newer homes it is often about an EV charger on your own property, outdoor lighting, extra sockets or a dedicated circuit for a plug-in battery. We first check whether there is room in the fuse box."),
        ("I have a space in a car park. How can I charge?",
         "Then talk to your VvE, because the car park is shared. A VvE can get a subsidy for independent advice on charging. We are happy to think along about the connection and the capacity of the installation."),
    ],
}
