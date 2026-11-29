/*
 * AlleKlussers — all interface text in six languages.
 * Order in every array: nl, en, tr, ar, pl, de.
 * Dutch is also written in index.html, so the page reads well before JS runs.
 */
window.AK_LANGS = ['nl', 'en', 'tr', 'ar', 'pl', 'de'];

window.AK_I18N = {
  // Navigation
  'nav.home': ['Home', 'Home', 'Ana sayfa', 'الرئيسية', 'Strona główna', 'Startseite'],
  'nav.services': ['Diensten', 'Services', 'Hizmetler', 'الخدمات', 'Usługi', 'Leistungen'],
  'nav.projects': ['Projecten', 'Projects', 'Projeler', 'المشاريع', 'Projekty', 'Projekte'],
  'nav.about': ['Over ons', 'About us', 'Hakkımızda', 'من نحن', 'O nas', 'Über uns'],
  'nav.contact': ['Contact', 'Contact', 'İletişim', 'اتصل بنا', 'Kontakt', 'Kontakt'],
  'nav.menu': ['Menu', 'Menu', 'Menü', 'القائمة', 'Menu', 'Menü'],
  'nav.lang': ['Taal kiezen', 'Choose language', 'Dil seçin', 'اختر اللغة', 'Wybierz język', 'Sprache wählen'],
  'nav.skip': ['Naar de inhoud', 'Skip to content', 'İçeriğe geç', 'انتقل إلى المحتوى', 'Przejdź do treści', 'Zum Inhalt'],
  'nav.close': ['Sluiten', 'Close', 'Kapat', 'إغلاق', 'Zamknij', 'Schließen'],
  'nav.prev': ['Vorige', 'Previous', 'Önceki', 'السابق', 'Poprzednie', 'Zurück'],
  'nav.next': ['Volgende', 'Next', 'Sonraki', 'التالي', 'Następne', 'Weiter'],
  'rev.google': ['Bekijk onze reviews op Google', 'See our reviews on Google', 'Google yorumlarımızı görün', 'شاهدوا تقييماتنا على Google', 'Zobacz nasze opinie w Google', 'Unsere Bewertungen auf Google ansehen'],
  'contact.spoed': ['Spoed? Bel direct, 24/7', 'Urgent? Call us, 24/7', 'Acil mi? Hemen arayın, 7/24', 'طارئ؟ اتصلوا بنا، 24/7', 'Pilne? Zadzwoń, 24/7', 'Notfall? Rufen Sie an, 24/7'],
  'foot.spoed': ['Spoed, bel:', 'Urgent, call:', 'Acil, arayın:', 'للطوارئ، اتصلوا:', 'Pilne, zadzwoń:', 'Notfall, anrufen:'],
  'nav.cookies': ['Cookie-instellingen', 'Cookie settings', 'Çerez ayarları', 'إعدادات ملفات تعريف الارتباط', 'Ustawienia cookies', 'Cookie-Einstellungen'],

  // Top bar + trust
  'top.247': ['Spoed 24/7 bereikbaar', 'Emergencies 24/7', 'Acil durumlar için 7/24', 'الطوارئ على مدار 24/7', 'Awarie 24/7', 'Notdienst 24/7'],
  'top.insured': ['Verzekerde vakmensen', 'Insured professionals', 'Sigortalı ustalar', 'فنيون مؤمَّنون', 'Ubezpieczeni fachowcy', 'Versicherte Fachkräfte'],
  'top.nen': ['Werken volgens NEN 1010', 'Work according to NEN 1010', 'NEN 1010’a uygun çalışma', 'نعمل وفق معيار NEN 1010', 'Praca zgodna z NEN 1010', 'Arbeiten nach NEN 1010'],
  'trust.certified': ['Verzekerde vakmensen', 'Insured professionals', 'Sigortalı ustalar', 'فنيون مؤمَّنون', 'Ubezpieczeni fachowcy', 'Versicherte Fachkräfte'],
  'wa.href': ['https://wa.me/31685484000?text=Hallo%20AlleKlussers%2C%20ik%20heb%20een%20vraag%20over%20elektra.%20Het%20gaat%20om%3A%20', 'https://wa.me/31685484000?text=Hello%20AlleKlussers%2C%20I%20have%20a%20question%20about%20electrical%20work.%20It%20is%20about%3A%20', 'https://wa.me/31685484000?text=Merhaba%20AlleKlussers%2C%20elektrikle%20ilgili%20bir%20sorum%20var.%20Konu%3A%20', 'https://wa.me/31685484000?text=%D9%85%D8%B1%D8%AD%D8%A8%D9%8B%D8%A7%20AlleKlussers%D8%8C%20%D9%84%D8%AF%D9%8A%20%D8%B3%D8%A4%D8%A7%D9%84%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A1.%20%D8%A7%D9%84%D9%85%D9%88%D8%B6%D9%88%D8%B9%3A%20', 'https://wa.me/31685484000?text=Dzie%C5%84%20dobry%20AlleKlussers%2C%20mam%20pytanie%20dotycz%C4%85ce%20elektryki.%20Chodzi%20o%3A%20', 'https://wa.me/31685484000?text=Hallo%20AlleKlussers%2C%20ich%20habe%20eine%20Frage%20zur%20Elektrik.%20Es%20geht%20um%3A%20'],
  'nav.privacy': ['Privacyverklaring', 'Privacy policy', 'Gizlilik politikası', 'سياسة الخصوصية', 'Polityka prywatności', 'Datenschutzerklärung'],
  'trust.viaMail': ['Via mail of WhatsApp', 'Via e-mail or WhatsApp', 'E-posta veya WhatsApp ile', 'عبر البريد الإلكتروني أو واتساب', 'Przez e-mail lub WhatsApp', 'Per E-Mail oder WhatsApp'],
  'trust.reply24': ['Offerte binnen 24 uur', 'Quote within 24 hours', '24 saat içinde teklif', 'عرض سعر خلال 24 ساعة', 'Wycena w ciągu 24 godzin', 'Angebot innerhalb von 24 Std.'],
  'trust.reply24Sub': ['Spoed? Bel of app direct', 'Urgent? Call or message us right away', 'Acil mi? Hemen arayın veya yazın', 'طارئ؟ اتصلوا أو راسلونا فوراً', 'Pilne? Zadzwoń lub napisz od razu', 'Notfall? Sofort anrufen oder schreiben'],
  'trust.talk': ['Vrijblijvend gesprek', 'No-obligation consultation', 'Bağlayıcı olmayan görüşme', 'استشارة دون التزام', 'Niezobowiązująca rozmowa', 'Unverbindliches Gespräch'],
  'trust.talkSub': ['Bij u thuis', 'At your home', 'Evinizde', 'في منزلكم', 'U Ciebie w domu', 'Bei Ihnen zu Hause'],
  'trust.onTime': ['Op tijd opgeleverd', 'Completed on time', 'Zamanında teslim', 'إنجاز في الموعد', 'Wykonane na czas', 'Termingerecht fertiggestellt'],
  'trust.onTimeSub': ['Zoals afgesproken', 'As agreed', 'Anlaştığımız gibi', 'كما هو متفق عليه', 'Zgodnie z umową', 'Wie vereinbart'],
  'trust.prices': ['Transparante prijzen', 'Transparent pricing', 'Şeffaf fiyatlar', 'أسعار شفافة', 'Przejrzyste ceny', 'Transparente Preise'],
  'trust.pricesSub': ['Geen verrassingen achteraf.', 'No surprises afterwards.', 'Sonradan sürpriz yok.', 'لا مفاجآت لاحقاً.', 'Bez niespodzianek na koniec.', 'Keine Überraschungen im Nachhinein.'],
  'trust.advice': ['Advies via WhatsApp', 'Advice via WhatsApp', 'WhatsApp üzerinden danışma', 'استشارة عبر واتساب', 'Porada przez WhatsApp', 'Beratung per WhatsApp'],
  'trust.adviceSub': ['Snel antwoord op al uw vragen.', 'Quick answers to all your questions.', 'Tüm sorularınıza hızlı yanıt.', 'إجابة سريعة على كل أسئلتكم.', 'Szybka odpowiedź na wszystkie pytania.', 'Schnelle Antwort auf alle Fragen.'],
  'trust.install': ['Vakkundige installatie', 'Expert installation', 'Uzman montaj', 'تركيب احترافي', 'Fachowy montaż', 'Fachgerechte Installation'],
  'trust.installSub': ['Veilig, netjes en volgens de norm.', 'Safe, neat and up to standard.', 'Güvenli, temiz ve standartlara uygun.', 'آمن ومرتّب ووفق المعايير.', 'Bezpieczny, staranny i zgodny z normą.', 'Sicher, sauber und nach Norm.'],
  'trust.247Sub': ['Hulp wanneer u het nodig hebt.', 'Help when you need it.', 'İhtiyacınız olduğunda yanınızda.', 'مساعدة وقتما تحتاجونها.', 'Pomoc, gdy jej potrzebujesz.', 'Hilfe, wann immer Sie sie brauchen.'],

  // Buttons
  'cta.quote': ['Offerte aanvragen', 'Request a quote', 'Teklif al', 'اطلب عرض سعر', 'Poproś o wycenę', 'Angebot anfordern'],
  'cta.whatsapp': ['Direct WhatsAppen', 'WhatsApp us', "WhatsApp'tan yazın", 'راسلنا على واتساب', 'Napisz na WhatsApp', 'Per WhatsApp schreiben'],
  'cta.projects': ['Projecten bekijken', 'View projects', 'Projeleri gör', 'عرض المشاريع', 'Zobacz projekty', 'Projekte ansehen'],
  'cta.viewProject': ['Bekijk project', 'View project', 'Projeyi gör', 'عرض المشروع', 'Zobacz projekt', 'Projekt ansehen'],
  'cta.allProjects': ['Alle projecten bekijken', 'View all projects', 'Tüm projeleri gör', 'عرض جميع المشاريع', 'Zobacz wszystkie projekty', 'Alle Projekte ansehen'],
  'cta.allServices': ['Alle diensten bekijken', 'View all services', 'Tüm hizmetleri gör', 'عرض جميع الخدمات', 'Zobacz wszystkie usługi', 'Alle Leistungen ansehen'],
  'cta.moreAbout': ['Meer over ons', 'More about us', 'Hakkımızda daha fazla bilgi', 'المزيد عنا', 'Więcej o nas', 'Mehr über uns'],
  'cta.sendMail': ['Stuur een mail', 'Send an e-mail', 'E-posta gönder', 'أرسل بريداً إلكترونياً', 'Wyślij e-mail', 'E-Mail senden'],
  'cta.sendMessage': ['Stuur een bericht', 'Send a message', 'Mesaj gönder', 'أرسل رسالة', 'Wyślij wiadomość', 'Nachricht senden'],

  // Hero
  'hero.eyebrow': ['Elektricien in Rotterdam', 'Electrician in Rotterdam', "Rotterdam'da elektrikçi", 'كهربائي في روتردام', 'Elektryk w Rotterdamie', 'Elektriker in Rotterdam'],
  'hero.title': ['Uw elektra, <em>zonder gedoe.</em>', 'Your electrics, <em>hassle-free.</em>', 'Elektrik işleriniz, <em>sorunsuz.</em>', 'أعمال الكهرباء لديكم، <em>دون عناء.</em>', 'Twoja elektryka <em>bez kłopotów.</em>', 'Ihre Elektrik, <em>ohne Stress.</em>'],
  'hero.lede': [
    'Storingen, groepenkasten, verlichting, bedrading en veilige installaties — snel, veilig en netjes afgewerkt.',
    'Faults, fuse boxes, lighting, wiring and safe installations — fast, safe and neatly finished.',
    'Arızalar, sigorta panoları, aydınlatma, kablolama ve güvenli tesisat — hızlı, güvenli ve temiz işçilik.',
    'أعطال، لوحات توزيع، إضاءة، تمديدات وتركيبات آمنة — بسرعة وأمان وإتقان.',
    'Awarie, rozdzielnice, oświetlenie, okablowanie i bezpieczne instalacje — szybko, bezpiecznie i starannie wykonane.',
    'Störungen, Sicherungskästen, Beleuchtung, Verkabelung und sichere Installationen — schnell, sicher und sauber ausgeführt.'
  ],
  'hero.photoAlt': ['Elektricien van AlleKlussers aan het werk', 'AlleKlussers electrician at work', 'AlleKlussers elektrikçisi çalışırken', 'كهربائي AlleKlussers أثناء العمل', 'Elektryk AlleKlussers przy pracy', 'Elektriker von AlleKlussers bei der Arbeit'],

  // Stats
  'stat.reach': ['Bereikbaar', 'Available', 'Ulaşılabilir', 'متاحون', 'Dostępni', 'Erreichbar'],
  'stat.reachSub': ['Spoed: bel of WhatsApp', 'Urgent: call or WhatsApp', 'Acil: arayın veya WhatsApp', 'للطوارئ: اتصال أو واتساب', 'Pilne: telefon lub WhatsApp', 'Notfall: Anruf oder WhatsApp'],
  'stat.projects': ['Projecten', 'Projects', 'Projeler', 'المشاريع', 'Projekty', 'Projekte'],
  'stat.projectsSub': ['Succesvol opgeleverd', 'Successfully completed', 'Başarıyla tamamlandı', 'أُنجزت بنجاح', 'Pomyślnie zrealizowane', 'Erfolgreich abgeschlossen'],
  'stat.rating': ['Beoordeling', 'Rating', 'Değerlendirme', 'التقييم', 'Ocena', 'Bewertung'],
  'stat.ratingSub': ['Op basis van reviews', 'Based on reviews', 'Yorumlara göre', 'استناداً إلى المراجعات', 'Na podstawie opinii', 'Basierend auf Bewertungen'],
  'stat.insured': ['Verzekerd', 'Insured', 'Sigortalı', 'مؤمَّن', 'Ubezpieczeni', 'Versichert'],
  'stat.insuredSub': ['Werken volgens NEN 1010', 'Work according to NEN 1010', 'NEN 1010’a uygun çalışma', 'نعمل وفق معيار NEN 1010', 'Praca zgodna z NEN 1010', 'Arbeiten nach NEN 1010'],

  // Services
  'svc.eyebrow': ['Onze diensten', 'Our services', 'Hizmetlerimiz', 'خدماتنا', 'Nasze usługi', 'Unsere Leistungen'],
  'svc.title': ['Onze elektrische <em>diensten.</em>', 'Our electrical <em>services.</em>', 'Elektrik <em>hizmetlerimiz.</em>', 'خدماتنا <em>الكهربائية.</em>', 'Nasze usługi <em>elektryczne.</em>', 'Unsere <em>Elektro-Leistungen.</em>'],
  'svc.lede': [
    'Voor particulieren en bedrijven. Van een storing tot een complete installatie.',
    'For homes and businesses. From a fault to a complete installation.',
    'Ev ve iş yerleri için. Bir arızadan komple tesisata kadar.',
    'للمنازل والشركات. من عطل بسيط إلى تركيب كامل.',
    'Dla domów i firm. Od awarii po kompletną instalację.',
    'Für Privat- und Geschäftskunden. Von der Störung bis zur kompletten Installation.'
  ],
  'svc.1': ['Storingen en spoed', 'Faults and urgent help', 'Arıza ve acil destek', 'الأعطال والطوارئ', 'Awarie i pilna pomoc', 'Störungen und Notdienst'],
  'svc.1.desc': [
    'Snelle hulp bij stroomuitval, kortsluiting en urgente elektrische problemen.',
    'Fast help with power outages, short circuits and urgent electrical issues.',
    'Elektrik kesintisi, kısa devre ve acil elektrik sorunlarında hızlı destek.',
    'مساعدة سريعة عند انقطاع الكهرباء، القصر الكهربائي والمشاكل العاجلة.',
    'Szybka pomoc przy awarii prądu, zwarciu i pilnych problemach elektrycznych.',
    'Schnelle Hilfe bei Stromausfall, Kurzschluss und dringenden Elektroproblemen.'
  ],
  'svc.2': ['Groepenkasten', 'Fuse boxes', 'Sigorta panoları', 'لوحات التوزيع', 'Rozdzielnice', 'Sicherungskästen'],
  'svc.2.desc': [
    'Vervangen, uitbreiden en veilig aanpassen van groepenkasten en zekeringen.',
    'Replacement, expansion and safe adjustment of fuse boxes and circuits.',
    'Sigorta panosu yenileme, genişletme ve güvenli devre düzenlemeleri.',
    'استبدال وتوسيع وضبط لوحات التوزيع والقواطع بأمان.',
    'Wymiana, rozbudowa i bezpieczne dostosowanie rozdzielnic.',
    'Austausch, Erweiterung und sichere Anpassung von Sicherungskästen.'
  ],
  'svc.3': ['Verlichting', 'Lighting', 'Aydınlatma', 'الإضاءة', 'Oświetlenie', 'Beleuchtung'],
  'svc.3.desc': [
    'Binnen- en buitenverlichting, spots, dimmers en nette montage.',
    'Indoor and outdoor lighting, spots, dimmers and neat installation.',
    'İç ve dış aydınlatma, spot, dimmer ve temiz montaj.',
    'إضاءة داخلية وخارجية، سبوتات، مخفتات وتركيب نظيف.',
    'Oświetlenie wewnętrzne i zewnętrzne, spoty, ściemniacze i staranny montaż.',
    'Innen- und Außenbeleuchtung, Spots, Dimmer und saubere Montage.'
  ],
  'svc.4': ['Stopcontacten en schakelaars', 'Sockets and switches', 'Prizler ve anahtarlar', 'المقابس والمفاتيح', 'Gniazdka i przełączniki', 'Steckdosen und Schalter'],
  'svc.4.desc': [
    'Extra stopcontacten, schakelaars en aansluitpunten veilig geplaatst.',
    'Extra sockets, switches and connection points safely installed.',
    'Ek priz, anahtar ve bağlantı noktaları güvenli şekilde kurulur.',
    'تركيب مقابس ومفاتيح ونقاط توصيل إضافية بأمان.',
    'Dodatkowe gniazdka, przełączniki i punkty podłączeń montowane bezpiecznie.',
    'Zusätzliche Steckdosen, Schalter und Anschlüsse sicher installiert.'
  ],
  'svc.5': ['Bedrading en aansluitingen', 'Wiring and connections', 'Kablolama ve bağlantılar', 'التمديدات والتوصيلات', 'Okablowanie i podłączenia', 'Verkabelung und Anschlüsse'],
  'svc.5.desc': [
    'Nieuwe leidingen en aansluitingen voor keuken, wasmachine en apparatuur.',
    'New wiring and connections for kitchen, washing machine and appliances.',
    'Mutfak, çamaşır makinesi ve cihazlar için yeni kablolama ve bağlantılar.',
    'تمديدات وتوصيلات جديدة للمطبخ والغسالة والأجهزة.',
    'Nowe przewody i podłączenia do kuchni, pralki i innych urządzeń.',
    'Neue Leitungen und Anschlüsse für Küche, Waschmaschine und Geräte.'
  ],
  'svc.6': ['Keuring en veiligheid', 'Inspection and safety', 'Kontrol ve güvenlik', 'الفحص والسلامة', 'Kontrola i bezpieczeństwo', 'Prüfung und Sicherheit'],
  'svc.6.desc': [
    'Controle van uw elektrische installatie, veilig en volgens de norm.',
    'Inspection of your electrical installation, safe and up to standard.',
    'Elektrik tesisatınızın güvenli ve standartlara uygun kontrolü.',
    'فحص تركيباتكم الكهربائية بأمان ووفق المعايير.',
    'Kontrola instalacji elektrycznej, bezpiecznie i zgodnie z normą.',
    'Prüfung Ihrer Elektroinstallation, sicher und nach Norm.'
  ],
  'svc.7': ['Laadpalen en slimme elektra', 'EV chargers and smart electrics', 'Şarj istasyonu ve akıllı elektrik', 'شواحن السيارات والكهرباء الذكية', 'Ładowarki i smart elektryka', 'Ladestationen und Smart-Elektro'],
  'svc.7.desc': [
    'Een laadpaal bij uw woning en slimme schakelingen voor licht en apparaten.',
    'An EV charger at your home and smart switching for lights and appliances.',
    'Evinize şarj istasyonu ve ışıklar ile cihazlar için akıllı kontrol.',
    'شاحن سيارات كهربائية في منزلكم وتحكّم ذكي بالإضاءة والأجهزة.',
    'Ładowarka przy domu i inteligentne sterowanie oświetleniem i urządzeniami.',
    'Eine Ladestation an Ihrem Zuhause und smarte Schaltungen für Licht und Geräte.'
  ],
  'svc.other.title': ['Staat uw klus er niet bij?', 'Not seeing your job?', 'İşiniz listede yok mu?', 'لا تجدون عملكم في القائمة؟', 'Nie widzisz swojego zlecenia?', 'Ihr Auftrag ist nicht dabei?'],
  'svc.other.desc': [
    'Alles wat met elektra te maken heeft: vertel ons wat er moet gebeuren en wij denken mee.',
    'Anything electrical: tell us what needs doing and we’ll think along with you.',
    'Elektrikle ilgili her şey: ne yapılması gerektiğini anlatın, birlikte çözüm bulalım.',
    'كل ما يتعلق بالكهرباء: أخبرونا بما يلزم وسنساعدكم في إيجاد الحل.',
    'Wszystko, co dotyczy elektryki: powiedz, co trzeba zrobić, a my doradzimy.',
    'Alles rund um Elektrik: Sagen Sie uns, was zu tun ist, und wir denken mit.'
  ],

  // Projects
  'proj.eyebrow': ['Projecten', 'Projects', 'Projeler', 'المشاريع', 'Projekty', 'Projekte'],
  'proj.title': ['Projecten die <em>netjes zijn afgewerkt.</em>', 'Projects, <em>neatly finished.</em>', '<em>Özenle tamamlanan</em> projeler.', 'مشاريع <em>منجزة بإتقان.</em>', 'Projekty <em>starannie wykończone.</em>', 'Projekte, <em>sauber abgeschlossen.</em>'],
  'proj.lede': [
    'Bij AlleKlussers leveren we strak afgewerkt elektrawerk, van een extra stopcontact tot een compleet verlichtingsplan. We denken mee, werken netjes en zorgen voor veilige, duurzame resultaten met oog voor detail.',
    'At AlleKlussers we deliver neatly finished electrical work, from an extra socket to a complete lighting plan. We think along with you, work tidily and ensure safe, lasting results with an eye for detail.',
    'AlleKlussers olarak tek bir prizden komple aydınlatma planına kadar özenli elektrik işleri yapıyoruz. Birlikte çözüm üretiyor, temiz çalışıyor ve detaylara önem vererek güvenli, uzun ömürlü sonuçlar sunuyoruz.',
    'في AlleKlussers نقدّم أعمالاً كهربائية متقنة، من مقبس إضافي إلى خطة إضاءة متكاملة. نشارككم الرأي، نعمل بترتيب ونحرص على نتائج آمنة وطويلة الأمد مع الاهتمام بأدق التفاصيل.',
    'W AlleKlussers wykonujemy staranne prace elektryczne — od dodatkowego gniazdka po kompletny plan oświetlenia. Doradzamy, pracujemy czysto i dbamy o bezpieczne, trwałe efekty z dbałością o detale.',
    'Bei AlleKlussers liefern wir sauber ausgeführte Elektroarbeiten, von der zusätzlichen Steckdose bis zum kompletten Lichtplan. Wir denken mit, arbeiten ordentlich und sorgen für sichere, langlebige Ergebnisse mit Blick fürs Detail.'
  ],
  'proj.photos': ["foto's", 'photos', 'fotoğraf', 'صور', 'zdj.', 'Fotos'],
  'proj.bath.title': ['Elektra en LED-verlichting in een badkamer', 'Electrics and LED lighting in a bathroom', 'Banyoda elektrik tesisatı ve LED aydınlatma', 'كهرباء وإضاءة LED في حمّام', 'Elektryka i oświetlenie LED w łazience', 'Elektrik und LED-Beleuchtung im Badezimmer'],
  'proj.bath.tag': ['Badkamer', 'Bathroom', 'Banyo', 'حمّام', 'Łazienka', 'Badezimmer'],
  'proj.bath.desc': [
    'Nieuwe elektra, LED-spiegelverlichting en een verlichtingsplan voor de hele badkamer, strak afgewerkt.',
    'New electrics, LED mirror lighting and a lighting plan for the whole bathroom, neatly finished.',
    'Yeni elektrik tesisatı, LED ayna aydınlatması ve tüm banyo için aydınlatma planı, özenle tamamlandı.',
    'كهرباء جديدة، إضاءة مرآة LED وخطة إضاءة للحمّام بالكامل، بتشطيب أنيق.',
    'Nowa elektryka, oświetlenie LED lustra i plan oświetlenia całej łazienki, starannie wykończone.',
    'Neue Elektrik, LED-Spiegelbeleuchtung und ein Lichtplan für das ganze Bad, sauber ausgeführt.'
  ],
  'proj.bath.h1': ['LED spiegelverlichting', 'LED mirror lighting', 'LED ayna aydınlatması', 'إضاءة مرآة LED', 'Oświetlenie LED lustra', 'LED-Spiegelbeleuchtung'],
  'proj.bath.h2': ['Nieuwe aansluitpunten', 'New connection points', 'Yeni bağlantı noktaları', 'نقاط توصيل جديدة', 'Nowe punkty podłączeń', 'Neue Anschlusspunkte'],
  'proj.bath.h3': ['Strakke afwerking', 'Neat finish', 'Özenli işçilik', 'تشطيب أنيق', 'Staranne wykończenie', 'Saubere Ausführung'],
  'proj.dine.title': ['Eettafelverlichting en aansluitpunten', 'Dining-table lighting and connections', 'Yemek masası aydınlatması ve bağlantılar', 'إضاءة طاولة الطعام والتوصيلات', 'Oświetlenie nad stołem i przyłącza', 'Esstisch-Beleuchtung und Anschlüsse'],
  'proj.dine.desc': [
    'Hanglampen op maat geplaatst met nieuwe bedrading en dimbare schakeling.',
    'Custom pendant lights installed with new wiring and dimmable switching.',
    'Yeni kablolama ve dimmerli anahtarla özel sarkıt aydınlatma.',
    'إنارة معلّقة مخصّصة مع تمديدات جديدة وإمكانية تعتيم الإضاءة.',
    'Lampy wiszące na wymiar z nową instalacją i ściemnianiem.',
    'Maßgefertigte Pendelleuchten mit neuer Verkabelung und Dimmer.'
  ],
  'proj.dine.h1': ['Hanglampen op maat', 'Custom pendants', 'Özel sarkıt', 'إنارة معلّقة مخصّصة', 'Lampy na wymiar', 'Pendel nach Maß'],
  'proj.dine.h2': ['Nieuwe bedrading', 'New wiring', 'Yeni kablolama', 'تمديدات جديدة', 'Nowa instalacja', 'Neue Verkabelung'],
  'proj.dine.h3': ['Dimbare schakeling', 'Dimmable switching', 'Dimmerli anahtar', 'إضاءة قابلة للتعتيم', 'Ściemnianie', 'Dimmer-Schaltung'],
  'proj.gym.title': ['Verlichting voor fitnessruimte', 'Lighting for a home gym', 'Fitness odası aydınlatması', 'إضاءة غرفة لياقة', 'Oświetlenie siłowni domowej', 'Beleuchtung für Fitnessraum'],
  'proj.gym.desc': [
    'Sfeervolle LED-verlichting en extra groepen voor apparatuur.',
    'Ambient LED lighting and extra circuits for equipment.',
    'Ortam LED aydınlatması ve cihazlar için ek hatlar.',
    'إضاءة LED مريحة ودوائر إضافية للأجهزة.',
    'Klimatyczne oświetlenie LED i dodatkowe obwody dla sprzętu.',
    'Stimmungsvolle LED-Beleuchtung und Extra-Stromkreise für Geräte.'
  ],
  'proj.gym.h1': ['Sfeer-LED', 'Ambient LED', 'Ambiyans LED', 'إضاءة LED مريحة', 'Klimatyczne LED', 'Ambiente-LED'],
  'proj.gym.h2': ['Extra groepen', 'Extra circuits', 'Ek hatlar', 'دوائر إضافية', 'Dodatkowe obwody', 'Extra-Stromkreise'],
  'proj.gym.h3': ['Veilige montage', 'Safe installation', 'Güvenli montaj', 'تركيب آمن', 'Bezpieczny montaż', 'Sichere Montage'],

  // Process
  'step.eyebrow': ['Werkwijze', 'Process', 'Çalışma şeklimiz', 'منهجية العمل', 'Proces', 'Vorgehen'],
  'step.title': ['In vier stappen <em>van vraag naar oplevering.</em>', 'Four steps <em>from question to handover.</em>', 'Sorudan teslime <em>dört adımda.</em>', 'أربع خطوات <em>من الطلب إلى التسليم.</em>', 'Cztery kroki <em>od pytania do odbioru.</em>', 'In vier Schritten <em>von der Anfrage zur Übergabe.</em>'],
  'step.1': ['Kennismaking', 'First contact', 'Tanışma', 'تعارف', 'Zapoznanie', 'Kennenlernen'],
  'step.1.desc': [
    'U vertelt wat er moet gebeuren, telefonisch of vrijblijvend bij u thuis.',
    'You tell us what needs doing, by phone or in a no-obligation visit at your home.',
    'Ne yapılması gerektiğini telefonla ya da evinizde bağlayıcı olmayan bir görüşmede anlatırsınız.',
    'تخبروننا بما يلزم، عبر الهاتف أو خلال زيارة دون التزام في منزلكم.',
    'Powiesz nam, co trzeba zrobić — telefonicznie lub podczas niezobowiązującej wizyty u Ciebie w domu.',
    'Sie erzählen uns, was zu tun ist, telefonisch oder unverbindlich bei Ihnen zu Hause.'
  ],
  'step.2': ['Voorstel', 'Proposal', 'Teklif', 'عرض', 'Propozycja', 'Angebot'],
  'step.2.desc': [
    'Binnen 24 uur een heldere offerte op maat. Geen verrassingen achteraf.',
    'A clear, tailored quote within 24 hours. No surprises afterwards.',
    '24 saat içinde net ve size özel bir teklif. Sonradan sürpriz yok.',
    'عرض سعر واضح ومخصّص خلال 24 ساعة. لا مفاجآت لاحقاً.',
    'Jasna, indywidualna wycena w ciągu 24 godzin. Bez niespodzianek na koniec.',
    'Innerhalb von 24 Stunden ein klares, individuelles Angebot. Keine Überraschungen im Nachhinein.'
  ],
  'step.3': ['Uitvoering', 'Execution', 'Uygulama', 'تنفيذ', 'Realizacja', 'Ausführung'],
  'step.3.desc': [
    'Verzekerde vakmensen werken veilig, netjes en volgens NEN 1010.',
    'Insured professionals work safely, neatly and according to NEN 1010.',
    'Sigortalı ustalar güvenli, temiz ve NEN 1010’a uygun çalışır.',
    'فنيون مؤمَّنون يعملون بأمان وترتيب ووفق معيار NEN 1010.',
    'Ubezpieczeni fachowcy pracują bezpiecznie, starannie i zgodnie z NEN 1010.',
    'Versicherte Fachkräfte arbeiten sicher, sauber und nach NEN 1010.'
  ],
  'step.4': ['Oplevering', 'Handover', 'Teslim', 'تسليم', 'Odbiór', 'Übergabe'],
  'step.4.desc': [
    'We lopen alles samen na en laten de ruimte netjes achter. Zoals afgesproken.',
    'We go through everything together and leave the space tidy. As agreed.',
    'Her şeyi birlikte kontrol eder, alanı temiz bırakırız. Anlaştığımız gibi.',
    'نراجع كل شيء معاً ونترك المكان مرتباً. كما هو متفق عليه.',
    'Wspólnie wszystko sprawdzamy i zostawiamy porządek. Zgodnie z umową.',
    'Wir gehen alles gemeinsam durch und hinterlassen alles ordentlich. Wie vereinbart.'
  ],

  // About
  'about.eyebrow': ['Over ons', 'About us', 'Hakkımızda', 'من نحن', 'O nas', 'Über uns'],
  'about.title': ['Wij regelen uw elektra. <em>U blijft zorgeloos.</em>', 'We handle your electrics. <em>You stay worry-free.</em>', 'Elektrik işlerinizi biz hallederiz. <em>İçiniz rahat olsun.</em>', 'نتولى أعمال الكهرباء لديكم. <em>وأنتم مطمئنون.</em>', 'Zajmiemy się Twoją elektryką. <em>Ty masz spokój.</em>', 'Wir regeln Ihre Elektroarbeiten. <em>Sie bleiben sorgenfrei.</em>'],
  'about.lede': [
    'Wij zijn uw betrouwbare elektrotechnisch specialist voor particulieren en bedrijven. Met veilige installaties, snelle communicatie en netjes werk zorgen wij voor zekerheid in elke situatie.',
    'We are your reliable electrical specialist for homes and businesses. With safe installations, fast communication and neat workmanship, we give you peace of mind in every situation.',
    'Ev ve iş yerleri için güvenilir elektrik uzmanınızız. Güvenli tesisat, hızlı iletişim ve temiz işçilikle her durumda içinizin rahat olmasını sağlıyoruz.',
    'نحن خبراؤكم الموثوقون في أعمال الكهرباء للمنازل والشركات. بتركيبات آمنة وتواصل سريع وعمل متقن، نمنحكم الاطمئنان في كل موقف.',
    'Jesteśmy zaufanym specjalistą od elektryki dla domów i firm. Dzięki bezpiecznym instalacjom, szybkiej komunikacji i starannemu wykonaniu zapewniamy pewność w każdej sytuacji.',
    'Wir sind Ihr zuverlässiger Elektrotechnik-Spezialist für Privat- und Geschäftskunden. Mit sicheren Installationen, schneller Kommunikation und sauberer Ausführung sorgen wir in jeder Situation für Sicherheit.'
  ],
  'about.approach': ['Aanpak', 'Approach', 'Yaklaşım', 'نهجنا', 'Podejście', 'Ansatz'],
  'about.approachSub': ['Eén aanspreekpunt voor uw elektra.', 'One point of contact for your electrics.', 'Elektrik işleriniz için tek muhatap.', 'نقطة اتصال واحدة لكل أعمال الكهرباء لديكم.', 'Jedna osoba kontaktowa do Twojej elektryki.', 'Ein Ansprechpartner für Ihre Elektrik.'],
  'about.projectsSub': ['Afgeronde elektra-opdrachten.', 'Completed electrical projects.', 'Tamamlanan elektrik işleri.', 'أعمال كهربائية مكتملة.', 'Ukończone zlecenia elektryczne.', 'Abgeschlossene Elektroaufträge.'],
  'about.langs': ['Talen', 'Languages', 'Diller', 'اللغات', 'Języki', 'Sprachen'],
  'about.langsSub': ['Duidelijke communicatie voor elke klant.', 'Clear communication for every client.', 'Her müşteri için net iletişim.', 'تواصل واضح مع كل عميل.', 'Przejrzysta komunikacja z każdym klientem.', 'Klare Kommunikation für jeden Kunden.'],
  'about.photoAlt': ['Elektricien van AlleKlussers bij een groepenkast', 'AlleKlussers electrician at a fuse box', 'Sigorta panosunda çalışan AlleKlussers elektrikçisi', 'كهربائي AlleKlussers عند لوحة التوزيع', 'Elektryk AlleKlussers przy rozdzielnicy', 'Elektriker von AlleKlussers am Sicherungskasten'],

  // Reviews + partners
  'rev.eyebrow': ['Klanten', 'Clients', 'Müşteriler', 'العملاء', 'Klienci', 'Kunden'],
  'rev.title': ['Wat zij <em>zeggen.</em>', 'What they <em>say.</em>', 'Ne <em>diyorlar.</em>', 'ما <em>يقولونه.</em>', 'Co <em>mówią.</em>', 'Was sie <em>sagen.</em>'],
  'rev.1': [
    '“Snel geholpen bij een storing. Rustige communicatie, nette afwerking en geen verrassingen achteraf.”',
    '“Quick help with an electrical fault. Calm communication, tidy work and no surprises afterwards.”',
    '“Elektrik arızasında hızlı yardımcı oldular. Sakin iletişim, temiz işçilik ve sonradan sürpriz yok.”',
    '”ساعدونا بسرعة عند حدوث عطل كهربائي. تواصل واضح، عمل مرتب ولا مفاجآت لاحقاً.“',
    '„Szybka pomoc przy awarii elektrycznej. Spokojna komunikacja, staranne wykonanie i bez niespodzianek.”',
    '„Schnelle Hilfe bei einer Störung. Ruhige Kommunikation, saubere Arbeit und keine Überraschungen im Nachhinein.“'
  ],
  'rev.1.tag': ['Storingen', 'Electrical fault', 'Arıza', 'أعطال كهربائية', 'Awarie', 'Störung'],
  'rev.2': [
    '“Groepenkast netjes vervangen en alles duidelijk uitgelegd. Binnen één dag geregeld.”',
    '“The fuse box was replaced neatly and everything was explained clearly. All sorted within one day.”',
    '“Sigorta panosu temiz şekilde değiştirildi ve her şey net anlatıldı. Bir gün içinde tamamlandı.”',
    '”تم استبدال لوحة التوزيع بشكل مرتب وشرحوا كل شيء بوضوح. أُنجز العمل خلال يوم واحد.“',
    '„Rozdzielnica została starannie wymieniona, a wszystko jasno wyjaśniono. Załatwione w jeden dzień.”',
    '„Der Sicherungskasten wurde sauber ersetzt und alles klar erklärt. Innerhalb eines Tages erledigt.“'
  ],
  'rev.2.tag': ['Groepenkast', 'Fuse box', 'Sigorta panosu', 'لوحة التوزيع', 'Rozdzielnica', 'Sicherungskasten'],
  'rev.3': [
    '“Nieuwe stopcontacten en verlichting laten plaatsen. Alles strak afgewerkt en schoon achtergelaten.”',
    '“We had new sockets and lighting installed. Everything was neatly finished and left spotless.”',
    '“Yeni prizler ve aydınlatma yaptırdık. Her şey özenli tamamlandı ve temiz bırakıldı.”',
    '”ركّبوا مقابس جديدة وإضاءة. كان التشطيب أنيقاً وتركوا المكان نظيفاً.“',
    '„Zamontowano nowe gniazdka i oświetlenie. Wszystko starannie wykończone i zostawione w czystości.”',
    '„Neue Steckdosen und Beleuchtung montieren lassen. Alles sauber ausgeführt und ordentlich hinterlassen.“'
  ],
  'rev.3.tag': ['Verlichting', 'Lighting', 'Aydınlatma', 'إضاءة', 'Oświetlenie', 'Beleuchtung'],
  'partners': ['Onze partners', 'Our partners', 'Birlikte çalıştıklarımız', 'شركاؤنا', 'Nasi partnerzy', 'Unsere Partner'],

  // Contact + form
  'contact.title': ['Vraag een <em>offerte</em> aan.', 'Request a <em>quote.</em>', '<em>Teklif</em> isteyin.', 'اطلبوا <em>عرض سعر.</em>', 'Poproś o <em>wycenę.</em>', 'Fordern Sie ein <em>Angebot</em> an.'],
  'contact.pageTitle': ['Stuur een <em>bericht.</em>', 'Send a <em>message.</em>', 'Bir <em>mesaj</em> gönderin.', 'أرسلوا <em>رسالةً.</em>', 'Wyślij <em>wiadomość.</em>', 'Senden Sie eine <em>Nachricht.</em>'],
  'contact.lede': [
    'Vertel kort wat er moet gebeuren. U krijgt binnen 24 uur reactie, inclusief offerte op maat.',
    "Tell us briefly what needs doing. You'll get a reply within 24 hours, including a tailored quote.",
    'Ne yapılması gerektiğini kısaca anlatın. 24 saat içinde size özel teklifle birlikte yanıt alırsınız.',
    'أخبرونا باختصار بما يلزم. ستتلقون رداً خلال 24 ساعة مع عرض سعر مخصّص.',
    'Opisz krótko, co trzeba zrobić. Odpowiemy w ciągu 24 godzin, wraz z indywidualną wyceną.',
    'Beschreiben Sie kurz, was zu tun ist. Sie erhalten innerhalb von 24 Stunden eine Antwort inkl. individuellem Angebot.'
  ],
  'contact.direct': ['Of neem direct contact op', 'Or contact us directly', 'Ya da doğrudan ulaşın', 'أو تواصلوا معنا مباشرة', 'Lub skontaktuj się bezpośrednio', 'Oder direkt Kontakt aufnehmen'],
  'contact.strip': ['Hulp nodig met uw elektra?', 'Need help with your electrics?', 'Elektrik işlerinizde yardıma mı ihtiyacınız var?', 'هل تحتاجون مساعدة في الكهرباء؟', 'Potrzebujesz pomocy z elektryką?', 'Brauchen Sie Hilfe bei Ihrer Elektrik?'],
  'form.name': ['Naam', 'Name', 'Adınız', 'الاسم', 'Imię i nazwisko', 'Name'],
  'form.postcode': ['Postcode', 'Postcode', 'Posta kodu', 'الرمز البريدي', 'Kod pocztowy', 'Postleitzahl'],
  'form.city': ['Plaats', 'City', 'Şehir', 'المدينة', 'Miejscowość', 'Ort'],
  'form.type': ['Soort werk', 'Type of work', 'İş türü', 'نوع العمل', 'Rodzaj pracy', 'Art der Arbeit'],
  'form.other': ['Anders', 'Other', 'Diğer', 'أخرى', 'Inne', 'Sonstiges'],
  'form.desc': ['Omschrijving', 'Description', 'Açıklama', 'الوصف', 'Opis', 'Beschreibung'],
  'form.descPh': ['Beschrijf kort wat er moet gebeuren', 'Briefly describe what needs doing', 'Ne yapılması gerektiğini kısaca yazın', 'صفوا باختصار ما يلزم', 'Opisz krótko, co trzeba zrobić', 'Beschreiben Sie kurz, was zu tun ist'],
  'form.sendWa': ['Verstuur via WhatsApp', 'Send via WhatsApp', 'WhatsApp ile gönder', 'إرسال عبر واتساب', 'Wyślij przez WhatsApp', 'Per WhatsApp senden'],
  'form.sendMail': ['Verstuur via e-mail', 'Send via e-mail', 'E-posta ile gönder', 'إرسال عبر البريد الإلكتروني', 'Wyślij e-mailem', 'Per E-Mail senden'],
  'form.note': [
    'Uw aanvraag komt direct bij ons binnen. Wij antwoorden binnen 24 uur.',
    'Your request comes straight to us. We reply within 24 hours.',
    'Talebiniz doğrudan bize ulaşır. 24 saat içinde yanıt veririz.',
    'يصلنا طلبكم مباشرة. نرد خلال 24 ساعة.',
    'Zapytanie trafia bezpośrednio do nas. Odpowiadamy w ciągu 24 godzin.',
    'Ihre Anfrage kommt direkt bei uns an. Wir antworten innerhalb von 24 Stunden.'
  ],
  'form.error': ['Vul uw naam, telefoon of e-mail en een korte omschrijving in.', 'Please fill in your name, phone or e-mail and a short description.', 'Lütfen adınızı, telefon veya e-postanızı ve kısa bir açıklama yazın.', 'يرجى إدخال الاسم والهاتف أو البريد الإلكتروني ووصف قصير.', 'Podaj swoje imię, telefon lub e-mail oraz krótki opis.', 'Bitte Namen, Telefon oder E-Mail und eine kurze Beschreibung angeben.'],
  'form.contact': ['Telefoon of e-mail', 'Phone or e-mail', 'Telefon veya e-posta', 'الهاتف أو البريد الإلكتروني', 'Telefon lub e-mail', 'Telefon oder E-Mail'],
  'form.send': ['Verstuur aanvraag', 'Send request', 'Talebi gönder', 'إرسال الطلب', 'Wyślij zapytanie', 'Anfrage senden'],
  'form.sending': ['Bezig met versturen…', 'Sending…', 'Gönderiliyor…', 'جارٍ الإرسال…', 'Wysyłanie…', 'Wird gesendet…'],
  'form.doneTitle': ['Bedankt, uw aanvraag is verstuurd.', 'Thank you, your request has been sent.', 'Teşekkürler, talebiniz gönderildi.', 'شكراً، تم إرسال طلبكم.', 'Dziękujemy, zapytanie zostało wysłane.', 'Danke, Ihre Anfrage wurde gesendet.'],
  'form.doneText': ['Wij nemen binnen 24 uur contact met u op. Heeft u haast? Stuur ons een WhatsApp-bericht.', 'We will contact you within 24 hours. In a hurry? Send us a WhatsApp message.', '24 saat içinde sizinle iletişime geçeceğiz. Acil mi? Bize WhatsApp’tan yazın.', 'سنتواصل معكم خلال 24 ساعة. مستعجلون؟ أرسلوا لنا رسالة واتساب.', 'Skontaktujemy się w ciągu 24 godzin. Pilne? Napisz do nas na WhatsApp.', 'Wir melden uns innerhalb von 24 Stunden. Eilig? Schicken Sie uns eine WhatsApp-Nachricht.'],
  'form.fail': ['Versturen is niet gelukt. Stuur uw bericht via WhatsApp of mail naar alleklussers@gmail.com.', 'Sending failed. Please send your message via WhatsApp or e-mail alleklussers@gmail.com.', 'Gönderilemedi. Mesajınızı WhatsApp ile gönderin veya alleklussers@gmail.com adresine yazın.', 'تعذّر الإرسال. أرسلوا رسالتكم عبر واتساب أو إلى alleklussers@gmail.com.', 'Nie udało się wysłać. Napisz przez WhatsApp lub na alleklussers@gmail.com.', 'Das Senden ist fehlgeschlagen. Bitte schreiben Sie uns per WhatsApp oder an alleklussers@gmail.com.'],
  'msg.intro': ['Hallo AlleKlussers, ik wil graag een offerte aanvragen.', 'Hello AlleKlussers, I would like to request a quote.', 'Merhaba AlleKlussers, teklif almak istiyorum.', 'مرحباً AlleKlussers، أود طلب عرض سعر.', 'Dzień dobry AlleKlussers, proszę o wycenę.', 'Hallo AlleKlussers, ich möchte gerne ein Angebot anfordern.'],
  'msg.subject': ['Offerteaanvraag', 'Quote request', 'Teklif talebi', 'طلب عرض سعر', 'Prośba o wycenę', 'Angebotsanfrage'],

  // De Stroomploeg (characters)
  'cast.eyebrow': ['De Stroomploeg', 'The Power Crew', 'Akım Ekibi', 'فريق الكهرباء', 'Ekipa Prądu', 'Die Stromtruppe'],
  'cast.title': ['Maak kennis met <em>de Stroomploeg.</em>', 'Meet <em>the Power Crew.</em>', '<em>Akım Ekibi</em> ile tanışın.', 'تعرّفوا على <em>فريق الكهرباء.</em>', 'Poznaj <em>Ekipę Prądu.</em>', 'Lernen Sie <em>die Stromtruppe</em> kennen.'],
  'cast.lede': [
    'Onze kleine helpers wijzen u de weg op de site. Het echte werk doen onze verzekerde vakmensen.',
    'Our little helpers guide you around the site. The real work is done by our insured professionals.',
    'Küçük yardımcılarımız size sitede yol gösterir. Asıl işi sigortalı ustalarımız yapar.',
    'مساعدونا الصغار يرشدونكم في الموقع. أما العمل الحقيقي فيقوم به فنيونا المؤمَّنون.',
    'Nasi mali pomocnicy oprowadzą Cię po stronie. Prawdziwą pracę wykonują nasi ubezpieczeni fachowcy.',
    'Unsere kleinen Helfer zeigen Ihnen die Seite. Die echte Arbeit machen unsere versicherten Fachkräfte.'
  ],
  'ch.stekkie': ['De regelaar', 'The fixer', 'İş bitirici', 'المنظِّم', 'Złota rączka', 'Der Macher'],
  'ch.vonk': ['Spoedhulp, 24/7', 'Urgent help, 24/7', 'Acil destek, 7/24', 'مساعدة عاجلة، 24/7', 'Pilna pomoc, 24/7', 'Notdienst, 24/7'],
  'ch.kastje': ['Groepenkast-kenner', 'Fuse box expert', 'Sigorta panosu uzmanı', 'خبير لوحات التوزيع', 'Znawca rozdzielnic', 'Sicherungskasten-Profi'],
  'ch.lampje': ['Lichtexpert', 'Lighting expert', 'Aydınlatma uzmanı', 'خبير الإضاءة', 'Ekspert od światła', 'Lichtexperte'],
  'ch.dosie': ['Stopcontact-maatje', 'Socket buddy', 'Priz dostu', 'صديق المقابس', 'Kumpel od gniazdek', 'Steckdosen-Kumpel'],
  'ch.schildje': ['Veiligheidscheck', 'Safety check', 'Güvenlik kontrolü', 'فحص السلامة', 'Kontrola bezpieczeństwa', 'Sicherheitscheck'],
  'ch.laadie': ['Laadpaal-specialist', 'EV charger specialist', 'Şarj istasyonu uzmanı', 'خبير شواحن السيارات', 'Specjalista od ładowarek', 'Ladestation-Profi'],
  'say.hero': ['“Even appen? Wij regelen het.”', '“Just send a WhatsApp. We’ll handle it.”', '“Bir mesaj atın, gerisini biz hallederiz.”', '”أرسلوا رسالة، ونحن نتولى الباقي.“', '„Napisz do nas — resztą się zajmiemy.”', '„Kurz schreiben? Wir regeln das.“'],
  'say.services': ['“Stroom uit? Wij zijn 24/7 bereikbaar.”', '“Power out? We’re available 24/7.”', '“Elektrik mi kesildi? 7/24 ulaşılabiliriz.”', '”انقطعت الكهرباء؟ نحن متاحون 24/7.“', '„Brak prądu? Jesteśmy dostępni 24/7.”', '„Strom weg? Wir sind 24/7 erreichbar.“'],
  'say.projects': ['“Kijk gerust rond!”', '“Have a look around!”', '“Rahatça göz atın!”', '”تفضّلوا بالاطلاع!“', '„Rozejrzyj się!”', '„Schauen Sie sich um!“'],
  'say.about': ['“Veilig, netjes en volgens de norm.”', '“Safe, neat and up to standard.”', '“Güvenli, temiz ve standartlara uygun.”', '”آمن ومرتّب ووفق المعايير.“', '„Bezpiecznie, starannie i zgodnie z normą.”', '„Sicher, sauber und nach Norm.“'],
  'say.steps': ['“Eerst kijken, dan pas klussen.”', '“First we look, then we work.”', '“Önce bakarız, sonra işe koyuluruz.”', '”ننظر أولاً، ثم نبدأ العمل.“', '„Najpierw patrzymy, potem działamy.”', '„Erst schauen, dann loslegen.“'],
  'say.contact': ['“Vertel het maar. Binnen 24 uur hoort u van ons.”', '“Tell us all about it. You’ll hear from us within 24 hours.”', '“Anlatın, 24 saat içinde size dönüyoruz.”', '”أخبرونا، وسنرد عليكم خلال 24 ساعة.“', '„Opowiedz nam — odezwiemy się w ciągu 24 godzin.”', '„Erzählen Sie es uns. Innerhalb von 24 Stunden hören Sie von uns.“'],

  'say.stekkie': ['“Eén aanspreekpunt voor al uw elektra.”', '“One point of contact for all your electrics.”', '“Tüm elektrik işleriniz için tek muhatap.”', '”نقطة اتصال واحدة لكل أعمال الكهرباء.“', '„Jedna osoba kontaktowa do całej elektryki.”', '„Ein Ansprechpartner für Ihre ganze Elektrik.“'],
  'say.kastje': ['“Slaan de stoppen door? Ik kijk even.”', '“Fuses keep tripping? Let me take a look.”', '“Sigortalar mı atıyor? Bir bakayım.”', '”القواطع تفصل باستمرار؟ دعوني أتحقق.“', '„Wywala korki? Zaraz sprawdzę.”', '„Fliegt die Sicherung raus? Ich schaue mal.“'],
  'say.lampje': ['“Spots, dimmers of een hanglamp? Ik zorg voor sfeer.”', '“Spots, dimmers or a pendant? I bring the mood.”', '“Spot, dimmer ya da sarkıt? Ortamı ben ayarlarım.”', '”سبوتات أو مخفتات أو إنارة معلّقة؟ أنا أصنع الأجواء.“', '„Spoty, ściemniacze czy lampa wisząca? Zadbam o klimat.”', '„Spots, Dimmer oder Pendelleuchte? Ich sorge für Stimmung.“'],
  'say.dosie': ['“Een stopcontact erbij? Komt goed.”', '“An extra socket? No problem.”', '“Bir priz daha mı? Hallederiz.”', '”مقبس إضافي؟ لا مشكلة.“', '„Dodatkowe gniazdko? Nie ma sprawy.”', '„Eine Steckdose mehr? Kein Problem.“'],
  'say.laadie': ['“Thuis laden? Ik regel de laadpaal.”', '“Charging at home? I’ll sort the charger.”', '“Evde şarj mı? Şarj istasyonunu ben hallederim.”', '”الشحن في المنزل؟ أتولى أمر الشاحن.“', '„Ładowanie w domu? Zajmę się ładowarką.”', '„Zu Hause laden? Ich kümmere mich um die Ladestation.“'],
  'cast.tap': ['Tik op een helper', 'Tap a helper', 'Bir yardımcıya dokunun', 'اضغطوا على أحد المساعدين', 'Kliknij pomocnika', 'Tippen Sie auf einen Helfer'],

  // Footer
  'foot.company': ['Bedrijf', 'Company', 'Şirket', 'الشركة', 'Firma', 'Unternehmen'],
  'foot.part': ['Onderdeel van Boss Tech VOF', 'Part of Boss Tech VOF', 'Boss Tech VOF bünyesindedir', 'جزء من Boss Tech VOF', 'Część Boss Tech VOF', 'Teil der Boss Tech VOF'],

  // Service and area link names, section labels and photo descriptions
  'pg.elektricien-rotterdam': ["Elektricien Rotterdam", "Electrician Rotterdam", "Rotterdam elektrikçi", "كهربائي في روتردام", "Elektryk Rotterdam", "Elektriker Rotterdam"],
  'pg.storing-elektra-rotterdam': ["Storing verhelpen", "Fixing electrical faults", "Arıza giderme", "إصلاح الأعطال", "Usuwanie awarii", "Störungen beheben"],
  'pg.groepenkast-vervangen-rotterdam': ["Groepenkast vervangen", "Replacing a fuse box", "Sigorta panosu değişimi", "استبدال لوحة التوزيع", "Wymiana rozdzielnicy", "Sicherungskasten austauschen"],
  'pg.groep-bijplaatsen-rotterdam': ["Groepenkast uitbreiden", "Extending a fuse box", "Sigorta panosu genişletme", "توسيع لوحة التوزيع", "Rozbudowa rozdzielnicy", "Sicherungskasten erweitern"],
  'pg.inductiekookplaat-aansluiten-rotterdam': ["Inductiekookplaat aansluiten", "Connecting an induction hob", "İndüksiyon ocak bağlantısı", "توصيل موقد الحث", "Podłączenie płyty indukcyjnej", "Induktionskochfeld anschließen"],
  'pg.perilex-aansluiten-rotterdam': ["Perilex aansluiten", "Perilex connection", "Perilex bağlantısı", "توصيل مقبس Perilex", "Podłączenie gniazda Perilex", "Perilex-Anschluss"],
  'pg.meterkast-verzwaren-rotterdam': ["Meterkast verzwaren", "Upgrading the main connection", "Ana bağlantı gücünü artırma", "رفع قدرة توصيل الكهرباء", "Zwiększenie mocy przyłącza", "Hausanschluss verstärken"],
  'pg.warmtepomp-aansluiten-rotterdam': ["Warmtepomp aansluiten", "Connecting a heat pump", "Isı pompası bağlantısı", "توصيل المضخة الحرارية", "Podłączenie pompy ciepła", "Wärmepumpe anschließen"],
  'pg.krachtstroom-aansluiten-rotterdam': ["Krachtstroom aansluiten", "Three-phase power connection", "Trifaze elektrik bağlantısı", "توصيل كهرباء ثلاثية الطور", "Podłączenie prądu siłowego", "Starkstrom anschließen"],
  'pg.infraroodpanelen-aansluiten-rotterdam': ["Infraroodpanelen aansluiten", "Connecting infrared panels", "Kızılötesi panel bağlantısı", "توصيل ألواح الأشعة تحت الحمراء", "Podłączenie paneli na podczerwień", "Infrarotpaneele anschließen"],
  'pg.aardlekschakelaar-rotterdam': ["Aardlekschakelaar", "Residual current device (RCD)", "Kaçak akım rölesi", "قاطع التسرب الأرضي", "Wyłącznik różnicowoprądowy", "FI-Schutzschalter"],
  'pg.thuisbatterij-aansluiten-rotterdam': ["Meterkast voor thuisbatterij", "Fuse box ready for a home battery", "Ev bataryası için pano hazırlığı", "تجهيز اللوحة لبطارية منزلية", "Rozdzielnica pod magazyn energii", "Zählerschrank für Heimspeicher"],
  'pg.vrije-groep-stekkerbatterij-rotterdam': ["Vrije groep stekkerbatterij", "Dedicated circuit for a plug-in battery", "Fişli batarya için ayrı hat", "دائرة مستقلة لبطارية بالقابس", "Osobny obwód dla baterii wtykowej", "Eigener Stromkreis für Steckerspeicher"],
  'pg.salderen-stopt-2027': ["Salderen stopt in 2027", "Net metering ends in 2027", "Net mahsuplaşma 2027'de bitiyor", "انتهاء نظام المقاصة في 2027", "Koniec net meteringu w 2027", "Saldierung endet 2027"],
  'pg.lampen-ophangen-rotterdam': ["Lampen ophangen", "Hanging lights", "Lamba montajı", "تركيب المصابيح", "Montaż lamp", "Lampen aufhängen"],
  'pg.elektra-badkamer-rotterdam': ["Elektra badkamer", "Bathroom electrics", "Banyo elektriği", "كهرباء الحمام", "Elektryka w łazience", "Elektrik im Badezimmer"],
  'pg.stopcontact-plaatsen-rotterdam': ["Stopcontact plaatsen", "Installing sockets", "Priz montajı", "تركيب المقابس", "Montaż gniazdek", "Steckdosen setzen"],
  'pg.bedrading-vervangen-rotterdam': ["Bedrading vervangen", "Replacing wiring", "Kablo yenileme", "استبدال التمديدات", "Wymiana okablowania", "Verkabelung erneuern"],
  'pg.elektra-keuring-rotterdam': ["Elektra keuring", "Electrical inspection", "Elektrik kontrolü", "فحص الكهرباء", "Kontrola instalacji elektrycznej", "Elektroprüfung"],
  'pg.laadpaal-installeren-rotterdam': ["Laadpaal installeren", "Installing an EV charger", "Şarj istasyonu kurulumu", "تركيب شاحن السيارة", "Montaż ładowarki EV", "Ladestation installieren"],
  'pg.buitenverlichting-tuinstopcontact-rotterdam': ["Buitenverlichting en tuinstopcontact", "Outdoor lighting and garden sockets", "Dış aydınlatma ve bahçe prizi", "الإضاءة الخارجية ومقبس الحديقة", "Oświetlenie zewnętrzne i gniazdko ogrodowe", "Außenbeleuchtung und Gartensteckdose"],
  'pg.elektricien-verhuurders-vve-rotterdam': ["Voor verhuurders en VvE's", "For landlords and owners' associations", "Ev sahipleri ve site yönetimleri için", "للمؤجرين وجمعيات الملاك", "Dla wynajmujących i wspólnot", "Für Vermieter und Eigentümergemeinschaften"],
  'more.svc': ["Meer per dienst:", "More per service:", "Hizmete göre daha fazlası:", "المزيد حسب الخدمة:", "Więcej o usługach:", "Mehr pro Leistung:"],
  'more.area': ["Ook in de regio:", "Also in the region:", "Bölgede de:", "أيضاً في المنطقة:", "Również w regionie:", "Auch in der Region:"],
  'nav.main': ["Hoofdmenu", "Main menu", "Ana menü", "القائمة الرئيسية", "Menu główne", "Hauptmenü"],
  'aria.svc': ["Elektra", "Electrical work", "Elektrik işleri", "الأعمال الكهربائية", "Prace elektryczne", "Elektroarbeiten"],
  'aria.work': ["Werk", "Our work", "Çalışmalarımız", "أعمالنا", "Nasza praca", "Unsere Arbeit"],
  'aria.why': ["Waarom AlleKlussers", "Why AlleKlussers", "Neden AlleKlussers", "لماذا AlleKlussers", "Dlaczego AlleKlussers", "Warum AlleKlussers"],
  'alt.bath': ["Badkamer met LED-spiegelverlichting", "Bathroom with LED mirror lighting", "LED ayna aydınlatmalı banyo", "حمام بإضاءة مرآة LED", "Łazienka z podświetlanym lustrem LED", "Badezimmer mit LED-Spiegelbeleuchtung"],
  'alt.dine': ["Hanglampen boven een eettafel", "Pendant lights above a dining table", "Yemek masası üzerinde sarkıt lambalar", "مصابيح معلقة فوق طاولة الطعام", "Lampy wiszące nad stołem", "Pendelleuchten über einem Esstisch"],
  'alt.gym': ["Fitnessruimte met sfeervolle LED-verlichting", "Gym with atmospheric LED lighting", "Ambiyans LED aydınlatmalı spor salonu", "صالة رياضية بإضاءة LED هادئة", "Siłownia z nastrojowym oświetleniem LED", "Fitnessraum mit stimmungsvoller LED-Beleuchtung"],
  'alt.werk': ["Elektricien van AlleKlussers monteert een stopcontact", "AlleKlussers electrician installing a socket", "AlleKlussers elektrikçisi priz monte ediyor", "كهربائي من AlleKlussers يركّب مقبساً", "Elektryk AlleKlussers montuje gniazdko", "Elektriker von AlleKlussers montiert eine Steckdose"],
  'gal.bath.0': ["Badkamer met LED-verlichting — overzicht", "Bathroom with LED lighting — overview", "LED aydınlatmalı banyo — genel görünüm", "حمام بإضاءة LED — نظرة عامة", "Łazienka z oświetleniem LED — widok ogólny", "Badezimmer mit LED-Beleuchtung — Übersicht"],
  'gal.bath.1': ["Badkamer met LED-verlichting — detail 1", "Bathroom with LED lighting — detail 1", "LED aydınlatmalı banyo — detay 1", "حمام بإضاءة LED — تفاصيل 1", "Łazienka z oświetleniem LED — szczegół 1", "Badezimmer mit LED-Beleuchtung — Detail 1"],
  'gal.bath.2': ["Badkamer met LED-verlichting — detail 2", "Bathroom with LED lighting — detail 2", "LED aydınlatmalı banyo — detay 2", "حمام بإضاءة LED — تفاصيل 2", "Łazienka z oświetleniem LED — szczegół 2", "Badezimmer mit LED-Beleuchtung — Detail 2"],
  'gal.bath.3': ["Badkamer met LED-verlichting — detail 3", "Bathroom with LED lighting — detail 3", "LED aydınlatmalı banyo — detay 3", "حمام بإضاءة LED — تفاصيل 3", "Łazienka z oświetleniem LED — szczegół 3", "Badezimmer mit LED-Beleuchtung — Detail 3"],
  'gal.bath.4': ["Badkamer met LED-verlichting — detail 4", "Bathroom with LED lighting — detail 4", "LED aydınlatmalı banyo — detay 4", "حمام بإضاءة LED — تفاصيل 4", "Łazienka z oświetleniem LED — szczegół 4", "Badezimmer mit LED-Beleuchtung — Detail 4"],
  'gal.dine.0': ["Eettafelverlichting — overzicht", "Dining table lighting — overview", "Yemek masası aydınlatması — genel görünüm", "إضاءة طاولة الطعام — نظرة عامة", "Oświetlenie stołu — widok ogólny", "Esstischbeleuchtung — Übersicht"],
  'gal.dine.1': ["Eettafelverlichting — detail 1", "Dining table lighting — detail 1", "Yemek masası aydınlatması — detay 1", "إضاءة طاولة الطعام — تفاصيل 1", "Oświetlenie stołu — szczegół 1", "Esstischbeleuchtung — Detail 1"],
  'gal.dine.2': ["Eettafelverlichting — detail 2", "Dining table lighting — detail 2", "Yemek masası aydınlatması — detay 2", "إضاءة طاولة الطعام — تفاصيل 2", "Oświetlenie stołu — szczegół 2", "Esstischbeleuchtung — Detail 2"],
  'gal.dine.3': ["Eettafelverlichting — detail 3", "Dining table lighting — detail 3", "Yemek masası aydınlatması — detay 3", "إضاءة طاولة الطعام — تفاصيل 3", "Oświetlenie stołu — szczegół 3", "Esstischbeleuchtung — Detail 3"],
  'gal.dine.4': ["Eettafelverlichting — detail 4", "Dining table lighting — detail 4", "Yemek masası aydınlatması — detay 4", "إضاءة طاولة الطعام — تفاصيل 4", "Oświetlenie stołu — szczegół 4", "Esstischbeleuchtung — Detail 4"],
  'gal.gym.0': ["Fitnessruimte — LED-verlichting", "Gym — LED lighting", "Spor salonu — LED aydınlatma", "صالة رياضية — إضاءة LED", "Siłownia — oświetlenie LED", "Fitnessraum — LED-Beleuchtung"],
  'gal.gym.1': ["Fitnessruimte — detail", "Gym — detail", "Spor salonu — detay", "صالة رياضية — تفاصيل", "Siłownia — szczegół", "Fitnessraum — Detail"],
};
