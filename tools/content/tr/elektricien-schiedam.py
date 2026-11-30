import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_RENT, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-schiedam",
    "slug": "elektrikci-schiedam",
    "short": "Schiedam'da elektrikçi",
    "title": "Schiedam'da elektrikçi | AlleKlussers, hemen yanınızda",
    "desc": "Schiedam'da elektrikçi: şehir merkezi, Nieuwland, Groenoord, Kethel, Woudhoek ve daha fazlası. Sigorta panosu, arıza, indüksiyon, şarj. 24 saatte yanıt.",
    "service": "Schiedam'da elektrikçi",
    "say": "“Schiedam mı? Hemen oradayız.”",
    "eyebrow": "Schiedam'da elektrikçi",
    "h1": "Schiedam'daki <em>elektrikçiniz.</em>",
    "lede": "Rotterdam-Zuid'den Schiedam'a kısa sürede geliriz. Arızalar, sigorta panoları, aydınlatma ve elektrikle ilgili her şey için.",
    "wa": "Merhaba AlleKlussers, Schiedam'da bir elektrikçi arıyorum. Konu şu: ",
    "body": """
<h2>Schiedam'da elektrik, <em>hızla halledilir.</em></h2>
<p>AlleKlussers, Rotterdam-Zuid merkezli bir elektrik firmasıdır. Schiedam çok yakın, bu yüzden kısa sürede oradayız. 24 saat içinde yanıt ve her zaman önceden net bir fiyat alırsınız; arızalarda 7/24 ulaşılabiliriz.</p>
<p>Schiedam'ın her yerinde çalışıyoruz: limanları ve yel değirmenleriyle tarihi şehir merkezinde, Oost, West ve Zuid'de, Nieuwland'da ve Groenoord, Kethel, Woudhoek ve Spaland/Sveaparken ile Schiedam-Noord'da. Rotterdam-Zuid'den Beneluxtunnel ya da Maastunnel üzerinden çabuk oradayız.</p>
<p>Schiedam'da neredeyse her dönemden evler var ve bunu sayaç dolabında görürsünüz. Şehir merkezinde ve eski mahallelerde eski tesisata ve az hatlı sigorta panolarına rastlıyoruz. Nieuwland'ın savaş sonrası merdiven boşluklu evlerinde ve Groenoord'un apartmanlarında pano çoğu zaman indüksiyona, kurutma makinesine ya da ısı pompasına hiç uyarlanmamıştır. Woudhoek'te ise iş daha çok müstakil bir evde ek hatlar, aydınlatma ya da şarj istasyonuyla ilgilidir.</p>

<h2>Schiedam'da <em>mahalle mahalle elektrik.</em></h2>
<p>Schiedam, çevresinde çok sayıda savaş sonrası mahalle bulunan eski bir şehirdir. Sayaç dolabınızda ne olduğu büyük ölçüde mahallenizin ne zaman yapıldığına bağlıdır.</p>
<ul class="checks">
  <li>{check}<span><strong>Şehir merkezi.</strong> Limanları ve dünyanın en yüksek yel değirmenleriyle tarihi şehir merkezi. Eski binalarda ve üst kat dairelerinde bir şey eklemeden önce <a href="/bedrading-vervangen-rotterdam/">tesisatın</a> durumuna ve her şeyin topraklı olup olmadığına bakarız.</span></li>
  <li>{check}<span><strong>Nieuwland.</strong> İkinci Dünya Savaşı'nın hemen ardından aşamalar hâlinde, dört katlı merdiven boşluklu evler ve daha yüksek apartmanlarla kuruldu. Burada sayaç dolabı çoğu zaman küçüktür; yeni bir mutfakta ilk adım çoğu zaman sigorta panosunu <a href="/groep-bijplaatsen-rotterdam/">genişletmek</a> ya da <a href="/groepenkast-vervangen-rotterdam/">değiştirmektir</a>.</span></li>
  <li>{check}<span><strong>Groenoord.</strong> 1960'larda, çoğunlukla 6, 8 ya da 12 katlı apartmanlarla yapıldı. Bir <a href="/inductiekookplaat-aansluiten-rotterdam/">indüksiyon ocak</a>, kurutma makinesi ya da bulaşık makinesi için çoğu zaman <a href="/groep-bijplaatsen-rotterdam/">ek bir hat</a> gerekir. Holdeki ve merdiven boşluğundaki aydınlatma site yönetiminin ya da ev sahibinin işidir.</span></li>
  <li>{check}<span><strong>Kethel.</strong> Eski Kethel köyü 1941'e kadar Kethel en Spaland belediyesine bağlıydı. Yol boyunca eski evlerin yanında yeni konutlar da var; yaklaşımımızı yapım yılına göre ayarlarız.</span></li>
  <li>{check}<span><strong>Woudhoek.</strong> 1970'ler ve 80'lerde apartmanlar ve müstakil evlerle oluştu. Burada sorular çoğu zaman kendi arazinizde bir şarj istasyonu, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">dış aydınlatma ve bahçe prizi</a> ya da ek hatlar hakkındadır.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynaklar (Felemenkçe Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Schiedam" target="_blank" rel="noopener noreferrer">Schiedam</a>, <a href="https://nl.wikipedia.org/wiki/Nieuwland_(Schiedam)" target="_blank" rel="noopener noreferrer">Nieuwland</a>, <a href="https://nl.wikipedia.org/wiki/Groenoord_(Schiedam)" target="_blank" rel="noopener noreferrer">Groenoord</a>, <a href="https://nl.wikipedia.org/wiki/Kethel" target="_blank" rel="noopener noreferrer">Kethel</a> ve <a href="https://nl.wikipedia.org/wiki/Woudhoek" target="_blank" rel="noopener noreferrer">Woudhoek</a>.</p></div>

<h2>Schiedam'da şarj istasyonu: <em>neye izin var?</em></h2>
<p>Schiedam Belediyesi'nin elektrikli şarj için net kuralları var:</p>
<ul class="checks">
  <li>{check}<span><strong>Kaldırımdan kablo olmaz.</strong> Evinizden kamuya ait bir park yerine şarj kablosu çekmek yasaktır; kablo kanalı, paspas ya da taşla örtülse veya döner bir kolla geçirilse bile.</span></li>
  <li>{check}<span><strong>Artık başvuru yok.</strong> 1 Ocak 2026'dan beri belediye kamuya açık şarj istasyonlarını tahminlere göre yerleştiriyor. Kamuya açık bir şarj istasyonu için artık kendiniz başvuramazsınız.</span></li>
  <li>{check}<span><strong>Kendi garaj yolunuz ya da garajınız mı var?</strong> O zaman oraya kendi hattında bir <a href="/laadpaal-installeren-rotterdam/">şarj istasyonu</a> kurarız. Yalnızca bu durumda kendi güneş panellerinizin elektriğiyle de şarj edebilirsiniz. Önce sayaç dolabınızın ve bağlantınızın bunu kaldırıp kaldırmadığına bakarız.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynak (Felemenkçe):</strong> Schiedam Belediyesi, <a href="https://www.schiedam.nl/a-tot-z/veelgestelde-vragen-over-laadpalen" target="_blank" rel="noopener noreferrer">şarj istasyonları hakkında sık sorulan sorular</a>.</p></div>

<h2>Kira, apartman <em>ya da site yönetimi mi?</em></h2>
<p>Schiedam'da birçok kişi evini kiralıyor ya da site yönetimi (VvE) olan bir apartmanda oturuyor. Kendi evinizin içindeki ek bir priz ya da lamba gibi işleri genellikle kendiniz yaptırabilirsiniz. Sigorta panosu, tesisat ya da merdiven boşluğu aydınlatması gibi ortak alanlar için ev sahibi ya da site yönetimi karar verir. Onlar için <a href="/elektricien-verhuurders-vve-rotterdam/">ayrı bir sayfamız</a> var.</p>

<h2>Schiedam'da <em>size nasıl yardımcı oluyoruz?</em></h2>
""" + services("Schiedam'da") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Schiedam'a da geliyor musunuz?",
         "Evet. Schiedam'ın tamamında ve Rotterdam bölgesinin geri kalanında çalışıyoruz."),
        FAQ_SPEED("Schiedam'da"),
        FAQ_PRICE,
        ("Şehir merkezindeki eski binalarda da çalışıyor musunuz?",
         "Evet. Eski binalarda önce mevcut tesisatı kontrol eder ve işe başlamadan önce neyin gerektiğini sizinle konuşuruz. Tescilli bir yapıda yeni hatların mümkün olduğunca düzgün geçmesini önceden konuşuruz."),
        ("Schiedam'da kamuya açık bir şarj istasyonu talep edebilir miyim?",
         "Hayır. 1 Ocak 2026'dan beri Schiedam Belediyesi kamuya açık şarj istasyonlarını tahminlere göre yerleştiriyor ve artık kendiniz başvuramazsınız. Kendi garaj yolunuz ya da garajınız varsa oraya bir şarj istasyonu kurabiliriz."),
        ("Schiedam'da kaldırımdan geçen bir kabloyla şarj edebilir miyim?",
         "Hayır. Belediye, kablo kanalı, paspas ya da taşla örtülse bile kaldırımın üstünden ya da yukarısından kablo geçirilmesine izin vermiyor. Kendi arazinizde ya da kamuya açık bir şarj istasyonunda şarj edin."),
        ("Groenoord'da bir apartmanda oturuyorum. İndüksiyonla pişirebilir miyim?",
         "Genellikle evet. İndüksiyon ocakların çoğu perilexli bir ocak hattına ihtiyaç duyar; bu çoğu zaman normal tek fazlı bir bağlantıda çalışır. Sayaç dolabınızın fotoğrafını WhatsApp'tan gönderin; bir hat eklenebilir mi yoksa panonun önce genişletilmesi mi gerekir, söyleriz."),
        ("Nieuwland'daki merdiven boşluklu evimde eski bir sigorta panosu var. Değişmesi gerekir mi?",
         "Her zaman değil. Bazen genişletmek yeterlidir; örneğin ek bir hat ya da bir kaçak akım rölesi ekleyerek. Hâlâ vidalı sigortalar varsa ya da kaçak akım rölesi yoksa değiştirmek çoğu zaman daha akıllıcadır. Önce tavsiye ve fiyat alırsınız."),
        FAQ_RENT,
    ],
}
