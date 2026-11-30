"""Shared Turkish blocks for the town pages (not a page itself: the loader skips files starting with _)."""


def services(where):
    """The standard service list. `where` is the locative, e.g. "Hoogvliet'te"."""
    return f"""<ul class="checks">
  <li>{{check}}<span><a href="/storing-elektra-rotterdam/">Arıza giderme</a>: elektrik kesintisi ya da sürekli atan bir kaçak akım rölesi.</span></li>
  <li>{{check}}<span><a href="/groepenkast-vervangen-rotterdam/">Sigorta panosu değişimi</a> ya da <a href="/groep-bijplaatsen-rotterdam/">genişletme</a>; örneğin <a href="/perilex-aansluiten-rotterdam/">perilex bağlantılı</a> <a href="/inductiekookplaat-aansluiten-rotterdam/">indüksiyon</a> ya da ısı pompası için.</span></li>
  <li>{{check}}<span>Çamaşır makinesi, kurutma makinesi, fırın ya da klima veya <a href="/infraroodpanelen-aansluiten-rotterdam/">kızılötesi paneller</a> için <a href="/groep-bijplaatsen-rotterdam/">ek hat</a>.</span></li>
  <li>{{check}}<span>Bir atölye, sauna ya da ağır makine için <a href="/meterkast-verzwaren-rotterdam/">bağlantıyı güçlendirme</a> ya da <a href="/krachtstroom-aansluiten-rotterdam/">trifaze bağlantı</a>.</span></li>
  <li>{{check}}<span>2027'ye zamanında, <a href="/vrije-groep-stekkerbatterij-rotterdam/">fişli batarya için ayrı hat</a> ya da sayaç dolabını bir <a href="/thuisbatterij-aansluiten-rotterdam/">ev bataryasına</a> hazırlama.</span></li>
  <li>{{check}}<span><a href="/lampen-ophangen-rotterdam/">Lamba montajı</a>, spotlar ve dimmerler ve <a href="/elektra-badkamer-rotterdam/">yeni bir banyonun elektriği</a>.</span></li>
  <li>{{check}}<span>İçeride ve <a href="/buitenverlichting-tuinstopcontact-rotterdam/">dışarıda bahçede</a> <a href="/stopcontact-plaatsen-rotterdam/">priz takma</a> ya da taşıma.</span></li>
  <li>{{check}}<span>Evinizde ya da işyerinizde <a href="/laadpaal-installeren-rotterdam/">şarj istasyonu kurulumu</a>.</span></li>
  <li>{{check}}<span>{where} bir evin alımında ya da kiralanmasında <a href="/elektra-keuring-rotterdam/">elektrik tesisatı kontrolü</a>.</span></li>
</ul>"""


HOWTO = """<h2>Süreç <em>nasıl işliyor?</em></h2>
<p>WhatsApp'tan ne yapılması gerektiğini, isterseniz bir fotoğrafla yazın. 24 saat içinde yanıt ve önceden net bir fiyat alırsınız. Size uygun bir zaman planlar, işi yapar ve her şeyi sizinle birlikte kontrol ederiz.</p>"""

FAQ_SPEED = lambda where: (f"{where} bir elektrikçi ne kadar çabuk gelebilir?",
                           "24 saat içinde yanıt alırsınız. Arızalarda 7/24 ulaşılabiliriz ve mümkün olan en kısa sürede randevu planlarız.")
FAQ_PRICE = ("Ne kadar tutar?",
             "İşe bağlıdır. Her zaman önce bir fiyat alırsınız; böylece neyle karşılaşacağınızı önceden bilirsiniz.")
FAQ_RENT = ("Evimde kiracıyım. Sizi çağırabilir miyim?",
            "Evinizin içindeki bir lamba ya da ek bir priz gibi küçük işler için genellikle evet. Sigorta panosu, tesisat ve sayaç dolabı ev sahibine aittir; bunlarla ilgili sorunları önce ev sahibinize ya da konut kooperatifinize bildirin.")
