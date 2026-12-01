import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-albrandswaard",
    "slug": "elektrikci-albrandswaard",
    "short": "Albrandswaard'da elektrikçi",
    "title": "Albrandswaard, Rhoon ve Poortugaal'da elektrikçi | AlleKlussers",
    "desc": "Albrandswaard'da elektrikçi: Rhoon, Poortugaal ve Portland. Sigorta panosu, arıza, indüksiyon, şarj istasyonu, aydınlatma. 24 saatte yanıt, önceden fiyat.",
    "service": "Albrandswaard'da elektrikçi",
    "say": "“Rhoon, Poortugaal ya da Portland mı? Geliyoruz.”",
    "eyebrow": "Albrandswaard'da elektrikçi",
    "h1": "Albrandswaard'daki <em>elektrikçiniz.</em>",
    "lede": "Rotterdam-Zuid'den Rhoon, Poortugaal ve Portland'a kısa sürede geliriz. Arızalar, sigorta panoları, aydınlatma, şarj istasyonları ve elektrikle ilgili her şey için.",
    "wa": "Merhaba AlleKlussers, Albrandswaard'da bir elektrikçi arıyorum. Konu şu: ",
    "body": """
<h2>Albrandswaard'da elektrik, <em>hızla halledilir.</em></h2>
<p>AlleKlussers, Rotterdam-Zuid merkezli bir elektrik firmasıdır. Albrandswaard çok yakın, bu yüzden kısa sürede oradayız. 24 saat içinde yanıt ve her zaman önceden net bir fiyat alırsınız; arızalarda 7/24 ulaşılabiliriz.</p>
<p>Albrandswaard üç yerleşimden oluşur: Rhoon, Poortugaal ve Portland. Setler boyunca uzanan eski yapılardan Essendael ve Portland'daki yeni konutlara kadar üçünde de çalışıyoruz. Rotterdam-Zuid'den A15 üzerinden çabuk oradayız.</p>
<p>Rhoon ve Poortugaal geçen yüzyılın ortasına kadar set köyleriydi. Sonra 1950'lerden 2000 sonrasına kadar aşamalar hâlinde yeni mahalleler eklendi. Eski sokaklarda daha sık az hatlı bir sigorta panosuna rastlıyoruz; Portland ve Essendael'de tesisat daha yenidir ve sorular daha çok şarj, aydınlatma ve ek hatlar hakkındadır.</p>

<h2>Albrandswaard'da <em>yerleşim yerleşim elektrik.</em></h2>
<p>Albrandswaard Belediyesi 1985'te Rhoon ve Poortugaal'dan oluştu. 2000'den beri Portland, Barendrecht'teki Carnisselande ile birlikte Midden-IJsselmonde Vinex bölgesinin bir parçası olarak üçüncü yerleşimdir.</p>
<ul class="checks">
  <li>{check}<span><strong>Rhoon.</strong> Yirminci yüzyılın ortasına kadar uzun bir set köyüydü, sonra hızla büyüdü: 1950'lerde L.G. Molenaarstraat çevresi, 1950'ler ve 60'larda Rhoon-Zuid, 1970'lerde 't Ghijseland, 1980'lerde de Huyters ve Rhoon-Noord, bu yüzyılın başında da Essendael. Mahalle ne kadar eskiyse indüksiyon ya da kurutma makinesi için sigorta panosunu <a href="/groep-bijplaatsen-rotterdam/">genişletmek</a> ya da <a href="/groepenkast-vervangen-rotterdam/">değiştirmek</a> o kadar sık gerekir.</span></li>
  <li>{check}<span><strong>Poortugaal.</strong> Rotterdam limanları ile Oude Maas arasında, Poortugaal-dorp, Valckestijn ve Kasteeltuin gibi mahalleleri olan eski bir köy. Eski evlerde önce <a href="/bedrading-vervangen-rotterdam/">tesisata</a> ve panoda bir <a href="/aardlekschakelaar-rotterdam/">kaçak akım rölesi</a> olup olmadığına bakarız.</span></li>
  <li>{check}<span><strong>Portland.</strong> 2000'den itibaren yapılan en yeni yerleşim. Burada iş çoğu zaman kendi arazinizde bir <a href="/laadpaal-installeren-rotterdam/">şarj istasyonu</a>, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">dış aydınlatma ve bahçe prizi</a> ya da <a href="/vrije-groep-stekkerbatterij-rotterdam/">fişli batarya için ayrı hatla</a> ilgilidir.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynaklar (Felemenkçe Wikipedia):</strong> <a href="https://nl.wikipedia.org/wiki/Albrandswaard" target="_blank" rel="noopener noreferrer">Albrandswaard</a>, <a href="https://nl.wikipedia.org/wiki/Rhoon" target="_blank" rel="noopener noreferrer">Rhoon</a> ve <a href="https://nl.wikipedia.org/wiki/Poortugaal" target="_blank" rel="noopener noreferrer">Poortugaal</a>.</p></div>

<h2>Albrandswaard'da şarj istasyonu: <em>neye izin var?</em></h2>
<ul class="checks">
  <li>{check}<span><strong>Kendi araziniz.</strong> Garaj yolunuz, araba sundurmanız ya da garajınız varsa kendi şarj istasyonunuzu kurdurup sayaç dolabınıza bağlatabilirsiniz. Bunu kendi hattında yapar ve önce bağlantınızın bunu kaldırıp kaldırmadığına bakarız.</span></li>
  <li>{check}<span><strong>Kaldırımda kablo kanalı olmaz.</strong> Belediye, kaldırımdaki bir kablo kanalından geçen kabloyla şarja izin vermiyor.</span></li>
  <li>{check}<span><strong>Kamuya açık şarj istasyonları.</strong> Artık kendiniz başvuramazsınız. Belediye yeni istasyonları tahminlere ve mevcut istasyonların kullanımına göre yerleştiriyor; belediyenin planına göre yeni bölgesel imtiyazın uygulanması Ekim 2026'dan itibaren başlıyor.</span></li>
  <li>{check}<span><strong>Site yönetiminin otoparkı mı?</strong> O zaman şarj çözümünü site yönetimi (VvE) ayarlar. Bağımsız danışmanlık için site yönetimi RVO'dan sübvansiyon isteyebilir.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynak (Felemenkçe):</strong> Albrandswaard Belediyesi, <a href="https://www.albrandswaard.nl/direct-regelen/wonen-leefomgeving-verbouwen/parkeren/laadpalen-elektrische-autos/" target="_blank" rel="noopener noreferrer">elektrikli araçlar için şarj istasyonları</a>.</p></div>

<h2>Kira <em>ya da site yönetimi mi?</em></h2>
<p>Kiracıysanız, kendi evinizin içindeki ek bir priz ya da lamba gibi işleri genellikle kendiniz yaptırabilirsiniz. Sigorta panosu, tesisat ya da yeni bir hat için önce ev sahibinizle görüşün. Bir apartmanda ortak alanlara site yönetimi (VvE) karar verir. Ev sahipleri ve site yönetimleri için <a href="/elektricien-verhuurders-vve-rotterdam/">ayrı bir sayfamız</a> var.</p>

<h2>Albrandswaard'da <em>size nasıl yardımcı oluyoruz?</em></h2>
""" + services("Albrandswaard'da") + "\n\n" + HOWTO + "\n",
    "faq": [
        FAQ_SPEED("Albrandswaard'da"),
        FAQ_PRICE,
        ("Rhoon, Poortugaal ve Portland'a geliyor musunuz?",
         "Evet. Albrandswaard'ın tamamında, ayrıca komşu Barendrecht ve Hoogvliet'te de çalışıyoruz."),
        ("Albrandswaard'da kamuya açık bir şarj istasyonu talep edebilir miyim?",
         "Hayır. Belediyeye göre artık kendiniz kamuya açık bir şarj istasyonu talep edemezsiniz. Yeni istasyonlar tahminlere ve mevcut istasyonların kullanımına göre yerleştiriliyor. Kendi garaj yolunuz ya da garajınız varsa oraya bir şarj istasyonu kurabiliriz."),
        ("Kaldırımdan ya da bir kablo kanalından geçen kabloyla şarj edebilir miyim?",
         "Hayır. Albrandswaard Belediyesi kaldırımdaki bir kablo kanalıyla şarja izin vermiyor. Kendi arazinizde ya da kamuya açık bir şarj istasyonunda şarj edin."),
        ("'t Ghijseland'daki evim 1970'lerden. Sigorta panom hâlâ iyi mi?",
         "Çoğu zaman hâlâ çalışır, ama o dönemin cihazlarına göre düzenlenmiştir. 1975 öncesi evlerde, pano sonradan yenilenmediyse çoğu zaman kaçak akım rölesi yoktur. İndüksiyon, kurutma makinesi ya da bir şarj istasyonu eklemek istiyorsanız çoğu zaman ek bir hat ya da yeni bir pano gerekir. Sayaç dolabınızın fotoğrafını gönderin."),
        ("Portland'da ya da Essendael'de oturuyorum. Benim için ne yapabilirsiniz?",
         "Daha yeni evlerde iş çoğu zaman kendi arazinizde bir şarj istasyonu, dış aydınlatma, ek prizler ya da fişli batarya için ayrı bir hatla ilgilidir. Önce sigorta panosunda yer olup olmadığına bakarız."),
        ("Bir otoparkta yerim var. Nasıl şarj edebilirim?",
         "O zaman site yönetiminizle konuşun, çünkü otopark ortak alandır. Site yönetimi, şarj hakkında bağımsız danışmanlık için sübvansiyon alabilir. Bağlantı ve tesisatın kapasitesi konusunda seve seve fikir veririz."),
    ],
}
