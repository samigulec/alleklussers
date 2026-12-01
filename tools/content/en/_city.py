"""Shared English blocks for the town pages (not a page itself: the loader skips files starting with _)."""


def services(town):
    """The standard service list. `town` is the place name, e.g. "Hoogvliet"."""
    return f"""<ul class="checks">
  <li>{{check}}<span><a href="/storing-elektra-rotterdam/">Fixing faults</a>: a power cut or an RCD that keeps tripping.</span></li>
  <li>{{check}}<span><a href="/groepenkast-vervangen-rotterdam/">Replacing</a> or <a href="/groep-bijplaatsen-rotterdam/">extending the fuse box</a>, for example for <a href="/inductiekookplaat-aansluiten-rotterdam/">induction</a> with a <a href="/perilex-aansluiten-rotterdam/">perilex connection</a> or a heat pump.</span></li>
  <li>{{check}}<span><a href="/groep-bijplaatsen-rotterdam/">An extra circuit</a> for the washing machine, dryer, oven or air conditioning, or for <a href="/infraroodpanelen-aansluiten-rotterdam/">infrared panels</a>.</span></li>
  <li>{{check}}<span><a href="/meterkast-verzwaren-rotterdam/">Upgrading your connection</a> or <a href="/krachtstroom-aansluiten-rotterdam/">connecting three-phase power</a> for a workshop, sauna or heavy machine.</span></li>
  <li>{{check}}<span><a href="/vrije-groep-stekkerbatterij-rotterdam/">A dedicated circuit for a plug-in battery</a>, or getting the meter cupboard ready for a <a href="/thuisbatterij-aansluiten-rotterdam/">home battery</a>, in good time for 2027.</span></li>
  <li>{{check}}<span><a href="/lampen-ophangen-rotterdam/">Hanging lights</a>, spotlights and dimmers, and the <a href="/elektra-badkamer-rotterdam/">electrics for a new bathroom</a>.</span></li>
  <li>{{check}}<span><a href="/stopcontact-plaatsen-rotterdam/">Fitting</a> or moving sockets, indoors and <a href="/buitenverlichting-tuinstopcontact-rotterdam/">outside in the garden</a>.</span></li>
  <li>{{check}}<span><a href="/laadpaal-installeren-rotterdam/">Installing an EV charger</a> at your home or business.</span></li>
  <li>{{check}}<span>An <a href="/elektra-keuring-rotterdam/">electrical inspection</a> when you buy or let a home in {town}.</span></li>
</ul>"""


HOWTO = """<h2>How it <em>works.</em></h2>
<p>Send us a WhatsApp message saying what needs doing, with a photo if you like. You get a reply within 24 hours and a clear price up front. We book a time that suits you, do the work and go through everything with you afterwards.</p>"""

FAQ_SPEED = lambda town: (f"How quickly can an electrician get to me in {town}?",
                          "You get a reply within 24 hours. For faults we are available 24/7 and book an appointment as soon as possible.")
FAQ_PRICE = ("What does it cost?",
             "That depends on the job. You always get a price first, so you know where you stand before we start.")
FAQ_RENT = ("I rent my home. Can I call you myself?",
            "For small jobs inside your home, such as a light or an extra socket, usually yes. The fuse box, the wiring and the meter cupboard belong to the landlord, so report problems with those to your landlord or housing association first.")
