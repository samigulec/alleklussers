import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _city import FAQ_PRICE, FAQ_SPEED, HOWTO, services  # noqa: E402

PAGE = {
    "nl_slug": "elektricien-barendrecht",
    "slug": "elektrikci-barendrecht",
    "short": "Barendrecht'te elektrikçi",
    "title": "Barendrecht'te elektrikçi | AlleKlussers, hemen yanınızda",
    "desc": "Barendrecht'te elektrikçi: Carnisselande, Smitshoek, eski köy ve merkez. Şarj istasyonu, sigorta panosu, ek hat, arıza. 24 saatte yanıt.",
    "service": "Barendrecht'te elektrikçi",
    "say": "“Barendrecht mi? Şarja hazır.”",
    "eyebrow": "Barendrecht'te elektrikçi",
    "h1": "Barendrecht'teki <em>elektrikçiniz.</em>",
    "lede": "Rotterdam-Zuid'den Barendrecht'e kısa sürede geliriz. Arızalar, sigorta panoları, aydınlatma ve elektrikle ilgili her şey için.",
    "wa": "Merhaba AlleKlussers, Barendrecht'te bir elektrikçi arıyorum. Konu şu: ",
    "body": """
<h2>Barendrecht'te elektrik, <em>hızla halledilir.</em></h2>
<p>AlleKlussers, Rotterdam-Zuid merkezli bir elektrik firmasıdır. Barendrecht çok yakın, bu yüzden kısa sürede oradayız. 24 saat içinde yanıt ve her zaman önceden net bir fiyat alırsınız; arızalarda 7/24 ulaşılabiliriz.</p>
<p>Barendrecht, Rotterdam-Zuid'deki merkezimizden birkaç dakika uzaklıkta. Bütün köyde çalışıyoruz: su kulesi ve Dorpsstraat çevresindeki eski köyde, Middenbaan çevresindeki merkezde, çevresindeki mahallelerde ve A29'un öbür tarafındaki Carnisselande ve Smitshoek mahallelerinde. Smitshoek, Rotterdam'ın Zuidwijk mahallesine yürüme mesafesindedir.</p>
<p>Barendrecht hızla büyüdü: 1961'de yaklaşık 2.200 olan konut sayısı 2011'de 18.000'i aştı. Bu yüzden eski köy evlerinin yanında çoğunlukla 1960 sonrası evler bulunur. Eski sokaklarda daha sık az hatlı bir sigorta panosuna rastlıyoruz. Carnisselande ve Smitshoek'te tesisat daha yenidir, ama o da 2000 civarının cihazlarına göre düzenlenmiştir: indüksiyon, ısı pompası ya da şarj istasyonu bu durumda çoğu zaman ek hatlar ister.</p>

<h2>Barendrecht'te <em>mahalle mahalle elektrik.</em></h2>
<p>1930'da Barendrecht'te 5.000'den az kişi yaşıyordu, 2010 civarında ise yaklaşık 50.000. Bu büyüme çoğunlukla savaş sonrası mahallelerde ve Vinex mahallesi Carnisselande'de. Sayaç dolabında ne olduğu büyük ölçüde semte bağlıdır.</p>
<ul class="checks">
  <li>{check}<span><strong>Eski köy ve merkez.</strong> Su kulesi, Dorpsstraat ve Middenbaan çevresinde, dükkânların ve üst kat dairelerinin yanında Barendrecht'in en eski evleri bulunur. Burada bir şey eklemeden önce <a href="/bedrading-vervangen-rotterdam/">tesisatın</a> durumuna ve panoda bir <a href="/aardlekschakelaar-rotterdam/">kaçak akım rölesi</a> olup olmadığına bakarız.</span></li>
  <li>{check}<span><strong>Büyüme yıllarının mahalleleri.</strong> Merkezin çevresinde 1960 sonrasının hızlı büyüme döneminden kalma çok sayıda müstakil ev ve apartman var. Yeni bir mutfakta ya da tadilatta, özellikle hâlâ vidalı sigortalar varsa, ilk adım çoğu zaman sigorta panosunu <a href="/groep-bijplaatsen-rotterdam/">genişletmek</a> ya da <a href="/groepenkast-vervangen-rotterdam/">değiştirmektir</a>.</span></li>
  <li>{check}<span><strong>Carnisselande.</strong> Eski Barendrecht ile Smitshoek arasındaki Vinex mahallesi; 1997'den itibaren yaklaşık 7.500 konut ve 14.000'i aşkın sakinle yapıldı. Meerwede, Barendrecht'in en kalabalık bölümüdür. Burada tesisat genellikle yerindedir ama çoğu zaman az boş yer vardır. <a href="/inductiekookplaat-aansluiten-rotterdam/">İndüksiyon</a>, kurutma makinesi ya da ısı pompası için o zaman <a href="/groep-bijplaatsen-rotterdam/">ek bir hat</a> gerekir.</span></li>
  <li>{check}<span><strong>Smitshoek, Riederhoek ve Vrijheidsakker.</strong> Carnisselande'nin, setteki eski Smitshoek yoluyla birlikte 'Köy Üçgeni' (Dorpse Driehoek). Burada iş çoğu zaman kendi arazinizde bir şarj istasyonu, <a href="/buitenverlichting-tuinstopcontact-rotterdam/">dış aydınlatma ve bahçe prizi</a> ya da <a href="/vrije-groep-stekkerbatterij-rotterdam/">fişli batarya için ayrı hat</a> ile ilgilidir.</span></li>
  <li>{check}<span><strong>Sanayi bölgeleri.</strong> İşyerlerinde ve mağazalarda arızaları giderir, aydınlatma kurar ve ek hatlar çekeriz.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynaklar (Wikipedia):</strong> <a href="https://en.wikipedia.org/wiki/Barendrecht" target="_blank" rel="noopener noreferrer">Barendrecht</a>, <a href="https://nl.wikipedia.org/wiki/Carnisselande" target="_blank" rel="noopener noreferrer">Carnisselande</a> ve <a href="https://nl.wikipedia.org/wiki/Smitshoek" target="_blank" rel="noopener noreferrer">Smitshoek</a>.</p></div>

<h2>Barendrecht'te şarj istasyonu: <em>neye izin var?</em></h2>
<p>Barendrecht Belediyesi 'şarj merdiveni' (ladder van laden) ilkesiyle çalışır: önce kendi arazinizde şarj, ancak sonra kamusal alanda. Bilinmesi gereken üç şey:</p>
<ul class="checks">
  <li>{check}<span><strong>Kaldırımdan kablo olmaz.</strong> Belediye, evinizden kamuya ait bir park yerine kaldırımdan geçen bir kabloyla şarja izin vermiyor. Barendrecht bu konuda Rotterdam'ın kurallarını izliyor.</span></li>
  <li>{check}<span><strong>Kamuya açık şarj istasyonu: istasyon aracı izler.</strong> Kamuya ait bir park yerine bağımlıysanız, elektrikli bir aracınız olur olmaz ya da sipariş ettiğinizde kamuya açık bir şarj noktası talep edebilirsiniz. Belediye böyle bir noktanın talep edene 200 metre içinde olmasını hedefliyor.</span></li>
  <li>{check}<span><strong>Kendi garaj yolunuz ya da garajınız mı var?</strong> O zaman kamuya açık istasyon gelmez. Kendi arazinize, kendi hattında bir <a href="/laadpaal-installeren-rotterdam/">şarj istasyonu</a> kurarız ve önce sayaç dolabınızın ve bağlantınızın bunu kaldırıp kaldırmadığına bakarız. Yetmiyorsa <a href="/meterkast-verzwaren-rotterdam/">üç faza güçlendirmenin</a> gerekip gerekmediğini hesaplarız.</span></li>
</ul>
<div class="note-box"><p><strong>Kaynak (Felemenkçe):</strong> <a href="https://lokaleregelgeving.overheid.nl/CVDR663334" target="_blank" rel="noopener noreferrer">Barendrecht şarj istasyonu uygulama planı 2021</a> (Barendrecht Belediyesi, 27 Ekim 2021'den beri yürürlükte).</p></div>

<h2>Güneş panelleri <em>ve 2027.</em></h2>
<p>Güneş panelleriniz mi var? 1 Ocak 2027'den itibaren net mahsuplaşma düzenlemesi sona eriyor: şebekeye verdiğinizi çektiğinizden düşemeyeceksiniz. O zaman güneş varken elektriğin daha fazlasını kendiniz kullanmak daha önemli olur; örneğin aracı akıllı şarj ederek ya da fişli bir bataryayla. Fişli bir batarya için <a href="/vrije-groep-stekkerbatterij-rotterdam/">ayrı bir hat</a> çekeriz; böylece başka cihazlarla zaten dolu bir hatta durmaz. <a href="/salderen-stopt-2027/">Net mahsuplaşmanın sona ermesinin</a> sayaç dolabınız için ne anlama geldiğini de okuyun.</p>

<h2>Kira <em>ya da site yönetimi mi?</em></h2>
<p>Kiracıysanız kendi evinizin içindeki ek bir priz ya da lamba gibi işleri genellikle kendiniz yaptırabilirsiniz. Sigorta panosu, tesisat ya da yeni bir hat için önce ev sahibinizle görüşün. Bir apartmanda holdeki aydınlatma ya da otoparktaki şarj istasyonları gibi ortak alanlara site yönetimi (VvE) karar verir. Ev sahipleri ve site yönetimleri için <a href="/elektricien-verhuurders-vve-rotterdam/">ayrı bir sayfamız</a> var.</p>

<h2>Barendrecht'te <em>size nasıl yardımcı oluyoruz?</em></h2>
""" + services("Barendrecht'te") + "\n\n" + HOWTO + "\n",
    "faq": [
        ("Barendrecht'e de geliyor musunuz?",
         "Evet. Barendrecht'in tamamında ve Rotterdam bölgesinin geri kalanında çalışıyoruz."),
        FAQ_SPEED("Barendrecht'te"),
        FAQ_PRICE,
        ("Barendrecht'te aracımı kaldırımdan geçen bir kabloyla şarj edebilir miyim?",
         "Hayır. Barendrecht Belediyesi evden kamuya ait bir park yerine kaldırımdan geçen bir kabloyla şarja izin vermiyor ve bu konuda Rotterdam'ın kurallarına uyuyor. Kendi arazinizde şarj edin ya da kamuya ait bir park yerine bağımlıysanız kamuya açık bir şarj istasyonu talep edin."),
        ("Kamuya açık bir şarj istasyonunu ne zaman talep edebilirim?",
         "Belediyenin şarj istasyonu uygulama planına göre kendi park yeriniz yoksa ve elektrikli bir aracınız varsa ya da sipariş ettiyseniz ('istasyon aracı izler'). Belediye, talep edene 200 metre içinde kamuya açık bir şarj noktası hedefliyor. Garaj yolunuz ya da garajınız varsa kamuya açık istasyon gelmez; kendi arazinize memnuniyetle bir şarj istasyonu kurarız."),
        ("Carnisselande'deki evim 2000 civarından. Sigorta panosu hâlâ iyi mi?",
         "Çoğu zaman evet, ama o dönemin cihazlarına göre düzenlenmiştir. İndüksiyon, kurutma makinesi, ısı pompası ya da şarj istasyonu eklemek istiyorsanız çoğu zaman ek bir hat ya da yer kalmadıysa daha geniş bir pano gerekir. Sayaç dolabınızın fotoğrafını WhatsApp'tan gönderin, neyin gerektiğini söyleyelim."),
        ("Şarj istasyonunu ve fişli batarya için hattı aynı anda çekebilir misiniz?",
         "Evet. Önce sayaç dolabınızın ve bağlantınızın bunu kaldırıp kaldırmadığına bakar, şarj istasyonuna ve bataryaya ayrı ayrı kendi hatlarını veririz."),
        ("2027'de net mahsuplaşma sona erince ne değişiyor?",
         "1 Ocak 2027'den itibaren güneş panellerinizin elektriğini çektiğinizden düşemeyeceksiniz. O zaman kendiniz tüketmek daha kârlı olur; örneğin aracı gündüz şarj ederek ya da güneş varken cihazları çalıştırarak. Fişli bir batarya için ayrı bir hat çekeriz."),
        ("Eski köyde oturuyorum. Nelere dikkat ediyorsunuz?",
         "Eski evlerde önce tesisata ve sigorta panosuna bakarız: ne kadar eski, her şey topraklı mı ve kaçak akım röleleri var mı? Ardından planlarınız için neyin gerektiğini konuşuruz. Önceden bir fiyat alırsınız."),
        ("Smitshoek ve Rhoon'da da çalışıyor musunuz?",
         "Evet. Smitshoek, Rhoon posta kodlu kısmı da dahil hizmet bölgemizde. Rhoon ve Poortugaal için de bize başvurabilirsiniz."),
    ],
}
