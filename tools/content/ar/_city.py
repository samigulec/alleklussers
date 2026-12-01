"""Shared Arabic blocks for the town pages (not a page itself: the loader skips files starting with _)."""


def services(town):
    """The standard service list. `town` is the place name, e.g. "هوخفليت"."""
    return f"""<ul class="checks">
  <li>{{check}}<span><a href="/storing-elektra-rotterdam/">إصلاح الأعطال</a>: انقطاع الكهرباء أو قاطع تسرّب يفصل باستمرار.</span></li>
  <li>{{check}}<span><a href="/groepenkast-vervangen-rotterdam/">استبدال لوحة التوزيع</a> أو <a href="/groep-bijplaatsen-rotterdam/">توسيعها</a>، مثلاً لموقد <a href="/inductiekookplaat-aansluiten-rotterdam/">الحث</a> مع <a href="/perilex-aansluiten-rotterdam/">مقبس بيريلكس</a> أو لمضخة حرارية.</span></li>
  <li>{{check}}<span><a href="/groep-bijplaatsen-rotterdam/">دائرة إضافية</a> للغسالة أو المجفف أو الفرن أو المكيّف، أو <a href="/infraroodpanelen-aansluiten-rotterdam/">لألواح الأشعة تحت الحمراء</a>.</span></li>
  <li>{{check}}<span><a href="/meterkast-verzwaren-rotterdam/">رفع قدرة التوصيل</a> أو <a href="/krachtstroom-aansluiten-rotterdam/">توصيل تيار ثلاثي الطور</a> لورشة أو ساونا أو آلة ثقيلة.</span></li>
  <li>{{check}}<span><a href="/vrije-groep-stekkerbatterij-rotterdam/">دائرة مستقلة لبطارية القابس</a>، أو تجهيز علبة الكهرباء <a href="/thuisbatterij-aansluiten-rotterdam/">لبطارية منزلية</a>، قبل عام 2027.</span></li>
  <li>{{check}}<span><a href="/lampen-ophangen-rotterdam/">تعليق المصابيح</a> والسبوتات ومخفّتات الإضاءة، و<a href="/elektra-badkamer-rotterdam/">كهرباء الحمّام الجديد</a>.</span></li>
  <li>{{check}}<span><a href="/stopcontact-plaatsen-rotterdam/">تركيب المقابس</a> أو نقلها، داخل المنزل و<a href="/buitenverlichting-tuinstopcontact-rotterdam/">خارجه في الحديقة</a>.</span></li>
  <li>{{check}}<span><a href="/laadpaal-installeren-rotterdam/">تركيب شاحن السيارة الكهربائية</a> عند منزلكم أو شركتكم.</span></li>
  <li>{{check}}<span><a href="/elektra-keuring-rotterdam/">فحص التمديدات الكهربائية</a> عند شراء منزل أو تأجيره في {town}.</span></li>
</ul>"""


HOWTO = """<h2>كيف <em>تسير الأمور؟</em></h2>
<p>أرسلوا لنا رسالة عبر واتساب بما يلزم عمله، ومعها صورة إن أمكن. ستحصلون على رد خلال 24 ساعة وسعر واضح مسبقاً. نحدد موعداً يناسبكم، وننفذ العمل، ثم نراجع كل شيء معكم.</p>"""

FAQ_SPEED = lambda town: (f"ما مدى سرعة وصول الكهربائي إليّ في {town}؟",
                          "ستحصلون على رد خلال 24 ساعة. في حالات الأعطال نحن متاحون على مدار الساعة ونحدد موعداً بأسرع ما يمكن.")
FAQ_PRICE = ("كم التكلفة؟",
             "يعتمد ذلك على العمل. ستحصلون دائماً على السعر أولاً، فتعرفون مسبقاً ما الذي ينتظركم.")
FAQ_RENT = ("أنا مستأجر. هل يمكنني أن أطلبكم بنفسي؟",
            "للأعمال الصغيرة داخل المنزل، مثل مصباح أو مقبس إضافي، غالباً نعم. لوحة التوزيع والتمديدات وعلبة الكهرباء ملك للمؤجر؛ أبلغوا عن مشاكلها أولاً المؤجر أو مؤسسة الإسكان.")
