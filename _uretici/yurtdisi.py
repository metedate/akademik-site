# Yurt dışı deneyimlerinin fotoğraflı sayfaları (TR /yurt-disi/<ad>/, EN /en/abroad/<ad>/). gen.py çağırır, görünümü layouts/yurtdisi/single.html verir.
# Yeni sayfa: SAYFALAR'a kayıt eklenir, fotoğraflar assets/yurtdisi/ içine konur (yönü düzeltilmiş, konum bilgisi silinmiş, uzun kenar en çok 2000 piksel).
#   "satir": faaliyet_veri.py YURTDISI satırında geçen, o deneyime özgü söz. Akademik Faaliyetler'deki satır bu sözden bulunup sayfaya bağlanır.
#   "kareler": satır satır fotoğraflar. Aynı satırdakiler yan yana ve eşit boyda durur. Yatay 3:2, dikey 2:3 kırpılır.
#   Her fotoğraf: (dosya, kırpma yönü, sözlü karşılığı, üzerine gelince ya da telefonda "i" düğmesiyle çıkan not). Kırpma boşsa ortadan, "kesme" ise fotoğraf kendi oranıyla bütün durur (belge, program gibi yazılı görseller).
# Notlarda yalnız dayanağı olan bilgi yazılır (dosya tarihi, program, yazıt, Mete'nin söylediği). Kişi adı yüzden tahmin edilmez.
import os, json, shutil
L = {"tr": dict(sec="yurt-disi", on="/yurt-disi/", ad="Yurt Dışı Akademik Faaliyetler", ust="/yayinlar/#yurtdisi"),
     "en": dict(sec="abroad", on="/en/abroad/", ad="Academic Activities Abroad", ust="/en/publications/#yurtdisi")}
SAYFALAR = [
 {"id": "tiflis-2024", "tarih": "2024-10-02", "satir": {"tr": "35. Uluslararası Hegel Kongresi, International Hegel Society, Tiflis, Gürcistan", "en": "35th International Hegel Congress, International Hegel Society, Tbilisi, Georgia"},
  "tr": {"baslik": "Tiflis: 35. Uluslararası Hegel Kongresi", "alt": "Tiflis, Gürcistan, 30 Eylül–4 Ekim 2024",
   "kunye": [["Etkinlik", "35. Uluslararası Hegel Kongresi, International Hegel Society"], ["Tema", "Hegel Felsefesinde İyi İdesi ve Etik Yaşam"], ["Katılım", "Bildiri Sunumu"], ["Yer", "Gürcistan Teknik Üniversitesi"]],
   "metin": """International Hegel Society’nin 35. kongresi 30 Eylül–4 Ekim 2024 tarihlerinde Tiflis’te, Gürcistan Teknik Üniversitesinde yapıldı. Bildirimi 2 Ekim günü Giorgi Nikoladze Salonunda, tanınma ilkesi üzerine kurulan oturumda sundum. Honneth’in Hegel’in devlet anlayışıyla nasıl hesaplaştığını tartışan bildirinin özetine, metnine ve videosuna [kendi sayfasından](/yayinlar/normative-reconstruction-freedom/) ulaşılabilir.

Bildiride tartıştığım Axel Honneth de kongrenin davetli konuşmacıları arasındaydı. Programda 4 Ekim’deki konuşmasının başlığı “Hegel and Socialism. A Third Current of Hegel’s Political Heritage” olarak geçiyor."""},
  "en": {"baslik": "Tbilisi: The 35th International Hegel Congress", "alt": "Tbilisi, Georgia, 30 September–4 October 2024",
   "kunye": [["Event", "35th International Hegel Congress, International Hegel Society"], ["Theme", "The Idea of the Good and Ethical Life in Hegel’s Philosophy"], ["Role", "Paper Presentation"], ["Venue", "Georgian Technical University"]],
   "metin": """The International Hegel Society held its 35th congress at the Georgian Technical University in Tbilisi from 30 September to 4 October 2024. I gave my paper on 2 October in the Giorgi Nikoladze Hall, in a session on the principle of recognition. It asks how Honneth comes to terms with Hegel’s idea of the state. The abstract, the text and the video are on [the page of the paper](/en/publications/normative-reconstruction-freedom/).

Axel Honneth, whose work I discussed in the paper, was one of the keynote speakers. The programme lists his lecture on 4 October as “Hegel and Socialism. A Third Current of Hegel’s Political Heritage”."""},
  "kareler": [
   [("tiflis-universite", "Top",
     {"tr": ("Mete Han Arıtürk ve Eyüp Ali Kılıçaslan, sütunlarına kongre afişleri asılmış üniversite binasının önünde", "Ankara Üniversitesinden Prof. Dr. Eyüp Ali Kılıçaslan ile Gürcistan Teknik Üniversitesinin önünde, kongrenin ilk günü, 30 Eylül 2024. En sağdaki afiş kongrenin, ötekiler üniversitenin."),
      "en": ("Mete Han Arıtürk and Eyüp Ali Kılıçaslan in front of the university building, with congress banners between its columns", "With Prof. Eyüp Ali Kılıçaslan of Ankara University in front of the Georgian Technical University on the first day of the congress, 30 September 2024. The banner on the far right is for the congress, the others are the university’s own.")})],
   [("tiflis-sunum", "",
     {"tr": ("Tavanı resimli bir salonda kürsüde konuşan Mete Han Arıtürk ve dinleyiciler", "Bildirimi sunarken, 2 Ekim 2024, Giorgi Nikoladze Salonu. Duvardaki GTU, üniversitenin İngilizce adının kısaltması. Çevresinde Latince “bilgi güçtür” yazıyor."),
      "en": ("Mete Han Arıtürk speaking at the front of a hall with a painted ceiling, seen from the audience", "Giving my paper in the Giorgi Nikoladze Hall, 2 October 2024. GTU on the wall stands for the Georgian Technical University, and the Latin around it means “knowledge is power”.")}),
    ("tiflis-saat-kulesi", "",
     {"tr": ("Eğri bir saat kulesinin önünde beş kişi", "Rezo Gabriadze’nin yaptığı eğri saat kulesinin önünde. Yanımda Prof. Dr. Eyüp Ali Kılıçaslan (Ankara Üniversitesi), Dr. Öğr. Üyesi Saniye Vatansever (Boğaziçi Üniversitesi), Dr. Öğr. Üyesi Umut Eldem (Doğuş Üniversitesi) ve İhsan Berk Özcangiller (İstanbul Medeniyet Üniversitesi) var."),
      "en": ("Five people in front of a leaning clock tower", "In front of the leaning clock tower made by Rezo Gabriadze. With me are Prof. Eyüp Ali Kılıçaslan (Ankara University), Dr Saniye Vatansever (Boğaziçi University), Dr Umut Eldem (Doğuş University) and İhsan Berk Özcangiller (Istanbul Medeniyet University).")})],
   [("tiflis-kutuphane-kapisi", "",
     {"tr": ("Üzerinde Central Library yazan, vitraylı ve oymalı ahşap kapı", "Üniversitenin Merkez Kütüphanesinin kapısı, 30 Eylül 2024. Ahşabı oymalı, camları vitray."),
      "en": ("A carved wooden door with stained glass and the sign Central Library", "The door of the university’s Central Library, 30 September 2024, with carved wood and stained glass.")}),
    ("tiflis-kutuphane-koridoru", "",
     {"tr": ("Kırmızı halılı uzun koridor, solda kitap dolapları ve büstler, sağda vitrinler", "Kütüphanenin koridoru. Solda camlı dolaplarda eski kitaplar ve aralarında büstler, sağda vitrinler ve portreler var."),
      "en": ("A long corridor with a red carpet, bookcases and busts on the left and display cases on the right", "The library corridor. Old books stand in glass-fronted cases on the left with busts between them, and there are display cases and portraits on the right.")})],
   [("tiflis-sunumdan-once", "",
     {"tr": ("Mete Han Arıtürk, şövalelerdeki tabloların önünde", "Sunumumdan yaklaşık bir saat önce, 2 Ekim 2024. Arkamda üniversitede sergilenen resimler var."),
      "en": ("Mete Han Arıtürk in front of paintings on easels", "About an hour before my talk, 2 October 2024. Behind me are paintings on display at the university.")}),
    ("tiflis-kart-katalog", "",
     {"tr": ("Küçük çekmeceli ahşap kart katalog dolapları", "Kütüphanenin eski kart katalogları. Bilgisayardan önce kitaplar bu çekmecelerdeki fişlerden aranırdı."),
      "en": ("Wooden card catalogue cabinets with small drawers", "The library’s old card catalogues. Before computers, readers looked up books on the cards in these drawers.")})],
   [("tiflis-program", "kesme",
     {"tr": ("Kongre programında Mete Han Arıtürk’ün adının geçtiği sayfa", "Kongre programında benim oturumum. Bildirim saat 14.30’da, tanınma ve özgürlüğün gerçekleşmesi üzerine kurulan oturumda."),
      "en": ("The page of the congress programme with Mete Han Arıtürk’s name", "My session in the congress programme. My paper is listed at 14:30, in the session on recognition and the realization of freedom.")}),
    ("tiflis-katilim-belgesi", "kesme",
     {"tr": ("Mete Han Arıtürk adına düzenlenmiş kongre belgesi", "Bildiri sunduğumu gösteren belge. Altında üniversitenin rektörü ile International Hegel Society başkanının imzaları var."),
      "en": ("The congress certificate issued to Mete Han Arıtürk", "The certificate for my paper, signed by the rector of the university and the chairwoman of the International Hegel Society.")})],
  ]},
 {"id": "bochum-2018", "tarih": "2018-06-12", "satir": {"tr": "Ruhr-Universität Bochum, Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv, Bochum, Almanya", "en": "Ruhr-Universität Bochum, Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv, Bochum, Germany"},
  "tr": {"baslik": "Bochum: Hegel Arşivi", "alt": "Bochum, Almanya, 12 Haziran–12 Ağustos 2018",
   "kunye": [["Kurum", "Ruhr-Universität Bochum"], ["Birim", "Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv"], ["Katılım", "Misafir Araştırmacı"]],
   "metin": """2018 yazında iki ay boyunca Ruhr-Universität Bochum’da, Klasik Alman Felsefesi Araştırma Merkezi ile Hegel Arşivinde misafir araştırmacı olarak bulundum. O sırada Dokuz Eylül Üniversitesinde doktora öğrencisiydim. Araştırma sürecimin belgesinde merkezden Birgit Sandkaulen’in imzası var.

Hegel Arşivi 1958’de Bonn’da kuruldu, 1968’de Bochum’a taşındı. Hegel’in toplu eserlerinin tarihsel-eleştirel baskısı burada hazırlandı. Arşivin kitaplığında Hegel’in kendi eserleri, onun okuduğu kitaplar ve dünyanın dört yanından Hegel araştırmaları bir arada duruyor."""},
  "en": {"baslik": "Bochum: The Hegel Archive", "alt": "Bochum, Germany, 12 June–12 August 2018",
   "kunye": [["Institution", "Ruhr-Universität Bochum"], ["Unit", "Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv"], ["Role", "Visiting Scholar"]],
   "metin": """In the summer of 2018 I spent two months as a visiting scholar at the Research Centre for Classical German Philosophy and the Hegel Archive at Ruhr-Universität Bochum. I was a doctoral student at Dokuz Eylül University at the time. Birgit Sandkaulen of the centre signed the certificate for my stay.

The Hegel Archive was founded in Bonn in 1958 and moved to Bochum in 1968. The historical-critical edition of Hegel’s collected works was prepared here. Its library holds Hegel’s own works, the books he read, and research on Hegel from around the world."""},
  "kareler": [
   [("bochum-universite", "",
     {"tr": ("Mete Han Arıtürk, üzerinde Ruhr-Universität Bochum yazan beton bir kulenin önünde", "Ruhr-Universität Bochum kampüsü, 20 Haziran 2018. Üniversitenin adı beton kulenin üzerinde boydan boya yazıyor."),
      "en": ("Mete Han Arıtürk in front of a concrete tower that reads Ruhr-Universität Bochum", "The campus of Ruhr-Universität Bochum, 20 June 2018. The name of the university runs the full height of the concrete tower.")}),
    ("bochum-kutuphane", "",
     {"tr": ("Mete Han Arıtürk, kitap raflarının arasında ayakta kitap okurken", "Üniversitede kitap raflarının arasında, 3 Temmuz 2018 öğleden sonra."),
      "en": ("Mete Han Arıtürk reading a book, standing between library shelves", "Among the bookshelves at the university on the afternoon of 3 July 2018.")})],
   [("bochum-hegel-arsivi", "Bottom",
     {"tr": ("Mete Han Arıtürk bir kitaplığın önünde, masada Hegel üzerine kitaplar", "Bochum’da bir çalışma odası, 3 Temmuz 2018. Masadaki kitapların çoğu Hegel üzerine Almanca, Fransızca ve İngilizce çalışmalar."),
      "en": ("Mete Han Arıtürk at the shelves, with books on Hegel on the table", "A study room in Bochum, 3 July 2018. Most of the books on the table are studies of Hegel in German, French and English.")}),
    ("bochum-okurken", "",
     {"tr": ("Mete Han Arıtürk raflara dönük, elindeki kitabı okurken", "Aynı odada, rafların önünde okurken. Raflarda ciltli eserler ve süreli yayınlar duruyor."),
      "en": ("Mete Han Arıtürk facing the shelves and reading a book", "Reading at the shelves in the same room. The shelves hold bound volumes and periodicals.")})],
  ]},
 {"id": "cres-2014", "tarih": "2014-09-22", "satir": {"tr": "23rd Days of Frane Petrić, The Man-Made World Symposium, Cres, Hırvatistan", "en": "23rd Days of Frane Petrić, The Man-Made World Symposium, Cres, Croatia"},
  "tr": {"baslik": "Cres: Frane Petrić Günleri", "alt": "Cres, Hırvatistan, 21–24 Eylül 2014",
   "kunye": [["Etkinlik", "23rd Days of Frane Petrić, The Man-Made World Symposium"], ["Düzenleyen", "Hırvat Felsefe Topluluğu"], ["Katılım", "Bildiri Sunumu, Kurtul Gülenç ile"], ["Yer", "Cres Adası"]],
   "metin": """Frane Petrić Günleri adını Cres’te doğan Rönesans filozofu Frane Petrić’ten alıyor. Hırvat Felsefe Topluluğunun düzenlediği toplantının 2014’teki ana teması “Man-Made World” idi.

Kurtul Gülenç ile birlikte hazırladığımız bildiriyi 22 Eylül akşamı sundum. İnsanın teknoloji yoluyla özgürleşip özgürleşemeyeceğini Heidegger ve Marcuse üzerinden soruyorduk. Özetine ve videosuna [kendi sayfasından](/yayinlar/human-emancipation-technology-abstract/) ulaşılabilir."""},
  "en": {"baslik": "Cres: The Days of Frane Petrić", "alt": "Cres, Croatia, 21–24 September 2014",
   "kunye": [["Event", "23rd Days of Frane Petrić, The Man-Made World Symposium"], ["Organizer", "Croatian Philosophical Society"], ["Role", "Paper Presentation, with Kurtul Gülenç"], ["Venue", "Island of Cres"]],
   "metin": """The Days of Frane Petrić are named after the Renaissance philosopher who was born on Cres. The Croatian Philosophical Society organizes the meeting, and its main theme in 2014 was “Man-Made World”.

I presented the paper I had written with Kurtul Gülenç on the evening of 22 September. We asked, with Heidegger and Marcuse, whether human beings can be emancipated through technology. The abstract and the video are on [the page of the paper](/en/publications/human-emancipation-technology-abstract/)."""},
  "kareler": [
   [("cres-kursu", "",
     {"tr": ("Mete Han Arıtürk taş duvarlı bir salonda kürsüde, solda oturan Kurtul Gülenç ve perdeye yansıtılmış slayt", "Bildiriyi sunarken, 22 Eylül 2014. Solda, bilgisayarın arkasında bildiriyi birlikte yazdığımız Prof. Dr. Kurtul Gülenç (Mimar Sinan Güzel Sanatlar Üniversitesi) oturuyor. Kare, konuşmanın videosundan."),
      "en": ("Mete Han Arıtürk at the lectern in a stone-walled hall, with Kurtul Gülenç seated on the left and a slide on the screen", "Giving the paper, 22 September 2014. On the left, behind the laptop, is my co-author Prof. Kurtul Gülenç (Mimar Sinan Fine Arts University). This is a still from the video of the talk.")}),
    ("cres-notlar", "",
     {"tr": ("Mete Han Arıtürk kürsüde, elinde notlarıyla dinleyicilere bakarken", "Aynı konuşmanın ilerleyen dakikaları, solda yine Kurtul Gülenç. Akşam güneşi kürsüye vuruyor."),
      "en": ("Mete Han Arıtürk at the lectern with notes in hand, looking at the audience", "Later in the same talk, again with Kurtul Gülenç on the left. The evening sun is on the lectern.")})],
   [("cres-kitap", "kesme",
     {"tr": ("23. Frane Petrić Günleri kitapçığının kapağı", "Toplantının program ve özet kitapçığı. Ortadaki portre Frane Petrić’in, çerçevesinde adının Latincesi (Franciscus Patricius) yazıyor."),
      "en": ("Cover of the booklet for the 23rd Days of Frane Petrić", "The booklet with the programme and abstracts. The portrait is of Frane Petrić, with the Latin form of his name, Franciscus Patricius, around it.")}),
    ("cres-program", "kesme",
     {"tr": ("Programda Kurtul Gülenç ve Mete Han Arıtürk’ün bildirisinin yer aldığı sayfa", "Kitapçıktaki program. Bildirimiz saat 18.00’de, İngilizce oturumda."),
      "en": ("The programme page that lists the paper by Kurtul Gülenç and Mete Han Arıtürk", "The programme in the booklet. Our paper is listed at 18:00 in the English section.")})],
  ]},
 {"id": "batum-2021", "tarih": "2021-08-01", "satir": {"tr": "Batum Shota Rustaveli Devlet Üniversitesi, Felsefe Bölümü ve Kütüphanesi, Batum, Gürcistan", "en": "Batumi Shota Rustaveli State University, Department of Philosophy and Library, Batumi, Georgia"},
  "tr": {"baslik": "Batum: Shota Rustaveli Üniversitesi", "alt": "Batum, Gürcistan, 1 Ağustos–1 Eylül 2021",
   "kunye": [["Kurum", "Batum Shota Rustaveli Devlet Üniversitesi"], ["Birim", "Felsefe Bölümü ve Üniversite Kütüphanesi"], ["Katılım", "Misafir Araştırmacı"], ["Davet Eden", "Doç. Dr. Vardo Beridze, Felsefe Bölümü Başkanı"]],
   "metin": """2021 yazında bir ay boyunca Batum Shota Rustaveli Devlet Üniversitesinde misafir araştırmacıydım. Felsefe Bölümünde ve üniversitenin kütüphanesinde doktora tezim için çalıştım.

Aynı yılın kasımında bölümün Dünya Felsefe Günü için düzenlediği çevrimiçi konferansa da katıldım ve Honneth’in tanınma kuramının Hegel’deki köklerini anlattım. Konuşmanın özeti [kendi sayfasında](/etkinlik/hegelian-roots-batumi/). Batum defalarca gittiğim bir şehir, aşağıdaki şehir fotoğrafları da farklı gidişlerimden."""},
  "en": {"baslik": "Batumi: Shota Rustaveli State University", "alt": "Batumi, Georgia, 1 August–1 September 2021",
   "kunye": [["Institution", "Batumi Shota Rustaveli State University"], ["Unit", "Department of Philosophy and University Library"], ["Role", "Visiting Scholar"], ["Invited By", "Assoc. Prof. Vardo Beridze, Head of the Department of Philosophy"]],
   "metin": """In the summer of 2021 I was a visiting scholar at Batumi Shota Rustaveli State University for a month. I worked on my doctoral thesis in the Department of Philosophy and the university library.

In November of the same year I also took part in the online conference that the department held for World Philosophy Day, where I spoke about the Hegelian roots of Honneth’s theory of recognition. There is a summary on [the page of the talk](/en/event/hegelian-roots-batumi/). Batumi is a city I have visited many times, and the photographs of the city below come from different trips."""},
  "kareler": [
   [("batum-yazlik-tiyatro", "",
     {"tr": ("Mete Han Arıtürk, ahşap süslemeli Yazlık Tiyatro’nun önünde", "Batum Bulvarı’ndaki Yazlık Tiyatro’nun önünde. Bina baştan başa ahşap süslemeli, salonun tavanı da gökyüzü gibi boyanmış."),
      "en": ("Mete Han Arıtürk in front of the ornate wooden Summer Theatre", "In front of the Summer Theatre on Batumi Boulevard. The building is covered in carved wood, and the ceiling of the hall is painted to look like the sky.")}),
    ("batum-seyir-terasi", "",
     {"tr": ("Mete Han Arıtürk kırmızı bir dürbünle şehre bakarken", "Şehri tepeden gören bir seyir terasında, dürbünün başında."),
      "en": ("Mete Han Arıtürk looking through a red viewing telescope", "At the telescope on a viewing terrace in the hills above the city.")})],
   [("batum-ali-nino", "",
     {"tr": ("Gece ışıklandırılmış, metal halkalardan yapılma iki insan figürü", "Tamara Kvesitadze’nin Ali ve Nino heykeli. İki figür her gün birbirine doğru yürür, iç içe geçer ve ayrılır."),
      "en": ("Two human figures made of metal rings, lit up at night", "Ali and Nino, by Tamara Kvesitadze. Every day the two figures move towards each other, pass through one another and part.")}),
    ("batum-botanik-kiyi", "",
     {"tr": ("Yemyeşil yamaçların altında kıvrılan kıyı ve deniz", "Botanik Bahçesi’nden Karadeniz kıyısı. Demir yolu, yamaçla denizin arasından geçiyor."),
      "en": ("The coast curving below steep green slopes", "The Black Sea coast from the Botanical Garden. The railway runs between the slope and the water.")}),
    ("batum-piazza", "",
     {"tr": ("Bir kemerin altından görünen tuğla saat kulesi", "Batum Piazza’nın saat kulesi. Meydan, İtalyan meydanları örnek alınarak yapılmış."),
      "en": ("A brick clock tower seen from beneath an arch", "The clock tower of Batumi Piazza, a square modelled on the piazzas of Italy.")})],
   [("batum-botanik-bahcesi", "Bottom",
     {"tr": ("Mete Han Arıtürk ahşap bir çardakta otururken", "Batum Botanik Bahçesi’nde bir çardakta. Bahçeyi botanikçi Andrey Krasnov kurdu, 1912’de açıldı."),
      "en": ("Mete Han Arıtürk sitting in a wooden pavilion", "In a pavilion at the Batumi Botanical Garden, which was founded by the botanist Andrey Krasnov and opened in 1912.")}),
    ("batum-aziz-nikola", "Top",
     {"tr": ("Altın kubbeli, tuğla ve taş şeritli kilise", "Aziz Nikola Kilisesi. Batum’un Rum cemaati 1865’te, Osmanlı döneminde yaptırdı. İzin, çanların çalınmaması şartıyla verilmişti."),
      "en": ("A church with golden domes and bands of brick and stone", "The Church of St Nicholas, built by the Greek community of Batumi in 1865 under Ottoman rule. Permission came on the condition that its bells would not be rung.")})],
   [("batum-alfabe-kulesi", "",
     {"tr": ("Çelik kafesli, tepesinde küre bulunan yüksek kule", "Alfabe Kulesi. Gürcü alfabesinin harfleri, kulenin çevresini saran iki şeridin üzerinde yükseliyor."),
      "en": ("A tall steel lattice tower topped by a sphere", "The Alphabetic Tower. The letters of the Georgian alphabet climb the two bands that wind around it.")}),
    ("batum-piazza-tavan", "",
     {"tr": ("Kabartma süslemeli tonozlu tavan", "Piazza’nın çevresindeki kemerlerin altından tavan süslemeleri."),
      "en": ("A vaulted ceiling with ornate mouldings", "The decorated ceiling beneath the arches around the Piazza.")}),
    ("batum-kule", "",
     {"tr": ("Ağaçların ve havuzun ardında sivri tepeli bir gökdelen", "İki yüz metrelik Batum Kulesi. Cephesinin yukarısındaki yuvarlak, binaya gömülü küçük bir dönme dolap."),
      "en": ("A skyscraper with a tall spire behind trees and a pool", "Batumi Tower, two hundred metres high. The circle high on its façade is a small Ferris wheel built into the building.")})],
   [("batum-arastirma-belgesi", "kesme",
     {"tr": ("Üniversitenin Mete Han Arıtürk için düzenlediği İngilizce onay yazısı", "Beşeri Bilimler Fakültesinin, kütüphanede ve Felsefe Bölümünde tezim için çalıştığımı bildiren yazısı. Altında dekan Marine Giorgadze’nin imzası var."),
      "en": ("The university’s letter of confirmation for Mete Han Arıtürk", "The letter from the Faculty of Humanities confirming my thesis research in the library and the Department of Philosophy, signed by the dean, Marine Giorgadze.")}),
    ("batum-konferans-afisi", "kesme",
     {"tr": ("Problems of Modern Philosophy konferansının afişi", "Çevrimiçi konferansın afişi, 26 Kasım 2021. Konferans, Gürcü filozof Mikheil Makharadze’nin 75. yaşına adanmıştı."),
      "en": ("Poster of the conference Problems of Modern Philosophy", "The poster of the online conference, 26 November 2021. The conference was dedicated to the 75th birthday of the Georgian philosopher Mikheil Makharadze.")}),
    ("batum-konferans-belgesi", "kesme",
     {"tr": ("Mete Han Arıtürk adına düzenlenmiş konferans katılım belgesi", "Konferansın katılım belgesi. UNESCO programı kapsamında, Dünya Felsefe Günü için düzenlenmişti."),
      "en": ("The conference certificate issued to Mete Han Arıtürk", "The certificate of participation. The conference was held for World Philosophy Day within the UNESCO programme.")})],
  ]},
 {"id": "stuttgart-2018", "tarih": "2018-07-08", "satir": {"tr": "Universität Stuttgart, Institut für Philosophie, Stuttgart, Almanya", "en": "Universität Stuttgart, Institut für Philosophie, Stuttgart, Germany"},
  "tr": {"baslik": "Stuttgart: Hegel’in Doğduğu Ev", "alt": "Stuttgart, Almanya, 2018",
   "kunye": [["Kurum", "Universität Stuttgart"], ["Birim", "Institut für Philosophie"], ["Katılım", "Misafir Araştırmacı"], ["Davet Eden", "Prof. Dr. Catrin Misselhorn"]],
   "metin": """2018’de Prof. Dr. Catrin Misselhorn’un davetiyle Stuttgart Üniversitesi Felsefe Enstitüsünde misafir araştırmacıydım. O sırada Dokuz Eylül Üniversitesinde doktora öğrencisiydim.

Stuttgart aynı zamanda Hegel’in şehri. Filozof 1770’te Eberhardstraße 53 numaradaki evde doğdu. On altıncı yüzyıldan kalan bu ev 1991’den beri Hegel’in hayatını ve eserlerini anlatan bir müze. Buradaki fotoğraflar Temmuz 2018’den."""},
  "en": {"baslik": "Stuttgart: The House Where Hegel Was Born", "alt": "Stuttgart, Germany, 2018",
   "kunye": [["Institution", "Universität Stuttgart"], ["Unit", "Institut für Philosophie"], ["Role", "Visiting Scholar"], ["Invited By", "Prof. Catrin Misselhorn"]],
   "metin": """In 2018 I was a visiting scholar at the Institute of Philosophy of the University of Stuttgart, at the invitation of Professor Catrin Misselhorn. I was a doctoral student at Dokuz Eylül University at the time.

Stuttgart is also Hegel’s city. He was born in 1770 in the house at Eberhardstraße 53. The house dates from the sixteenth century, and since 1991 it has been a museum of his life and work. The photographs here are from July 2018."""},
  "kareler": [
   [("stuttgart-hegelhaus", "Top",
     {"tr": ("Mete Han Arıtürk, duvarında Museum Hegelhaus yazan evin önünde", "Hegel’in doğduğu evin önünde, 8 Temmuz 2018."),
      "en": ("Mete Han Arıtürk in front of a house with Museum Hegelhaus on its wall", "In front of the house where Hegel was born, 8 July 2018.")}),
    ("stuttgart-hegelhaus-afis", "",
     {"tr": ("Mete Han Arıtürk, Hegel büstünün basılı olduğu büyük afişin altında", "Müzenin afişinde Hegel’den bir söz var: “Tinin yolu dolayımdır, dolambaçlı yoldur.”"),
      "en": ("Mete Han Arıtürk beneath a large banner showing a bust of Hegel", "The museum’s banner quotes Hegel: ‘The way of spirit is mediation, the detour.’")}),
    ("stuttgart-hegel-madalyonu", "",
     {"tr": ("Mete Han Arıtürk, üzerinde Hegel madalyonu olan bir kapının önünde", "Hegelhaus’a birkaç adım ötede bir kapı. Madalyonda Hegel’in adı ve doğum yılı, 1770 yazıyor."),
      "en": ("Mete Han Arıtürk in front of a door with a medallion of Hegel", "A door a few steps from the Hegelhaus. The medallion bears Hegel’s name and the year of his birth, 1770.")})],
   [("stuttgart-schlossplatz", "Left",
     {"tr": ("Mete Han Arıtürk, ortasında yüksek bir sütun bulunan parkta", "Şehrin merkezindeki Schlossplatz’da, arkada Jübile Sütunu."),
      "en": ("Mete Han Arıtürk in a park with a tall column", "On Schlossplatz in the centre of the city, with the Jubilee Column behind me.")}),
    ("stuttgart-eckensee", "Left",
     {"tr": ("Mete Han Arıtürk havuzun kıyısında otururken, arkada saray", "Sarayın bahçesinde, Eckensee’nin kıyısında. Arkadaki Yeni Saray’da bugün bakanlıklar var."),
      "en": ("Mete Han Arıtürk sitting by the water with a palace behind", "Beside the Eckensee in the palace gardens. The New Palace in the background now houses government ministries.")})],
  ]},
 {"id": "leuven-2015", "tarih": "2015-05-27", "satir": {"tr": "Immunity and Modernity: Picturing Threat and Protection Konferansı, KU Leuven, Belçika", "en": "Immunity and Modernity: Picturing Threat and Protection Conference, KU Leuven, Belgium"},
  "tr": {"baslik": "KU Leuven: Immunity and Modernity Konferansı", "alt": "Leuven, Belçika, 27–29 Mayıs 2015",
   "kunye": [["Etkinlik", "Immunity and Modernity: Picturing Threat and Protection"], ["Katılım", "Misafir Araştırmacı"], ["Yer", "KU Leuven, Edebiyat Fakültesi ve Felsefe Enstitüsü"], ["Davetli Konuşmacılar", "Roberto Esposito, Bracha L. Ettinger, Johannes Türk, Arne De Boever"]],
   "metin": """2015 yılının Mayıs ayında misafir araştırmacı olarak KU Leuven’e gittim ve “Immunity and Modernity: Picturing Threat and Protection” başlıklı uluslararası konferansa katıldım. Edebiyat Fakültesi ile Felsefe Enstitüsünün düzenlediği konferans üç gün sürdü. Oturumlarda bağışıklık kavramı siyaset, hukuk, edebiyat ve sanat açısından tartışıldı.

İlk günün son konuşmasını Roberto Esposito yaptı. Esposito, *Communitas* ve *Immunitas* kitaplarında topluluk ile bağışıklığı birlikte düşünen İtalyan filozoftur. Leuven’deki konuşmasının başlığı “Community, Immunity, Biopolitics” idi."""},
  "en": {"baslik": "KU Leuven: The Immunity and Modernity Conference", "alt": "Leuven, Belgium, 27–29 May 2015",
   "kunye": [["Event", "Immunity and Modernity: Picturing Threat and Protection"], ["Role", "Visiting Scholar"], ["Venue", "KU Leuven, Faculty of Arts and Institute of Philosophy"], ["Keynote Speakers", "Roberto Esposito, Bracha L. Ettinger, Johannes Türk, Arne De Boever"]],
   "metin": """In May 2015 I went to KU Leuven as a visiting scholar and attended the international conference “Immunity and Modernity: Picturing Threat and Protection”. It was organised by the Faculty of Arts and the Institute of Philosophy and lasted three days. The sessions discussed the concept of immunity in politics, law, literature and the arts.

Roberto Esposito gave the last lecture of the first day. He is the Italian philosopher who thinks community and immunity together in his books *Communitas* and *Immunitas*. His lecture in Leuven was called “Community, Immunity, Biopolitics”."""},
  "kareler": [
   [("leuven-esposito", "Top",
     {"tr": ("Mete Han Arıtürk, Roberto Esposito ve bir kadın pencere önünde", "Solda Roberto Esposito, ortada ben. Konferansın ilk akşamı, 27 Mayıs 2015. Esposito o akşam “Community, Immunity, Biopolitics” başlıklı konuşmasını yaptı."),
      "en": ("Mete Han Arıtürk with Roberto Esposito and a woman by a window", "Roberto Esposito on the left, with me in the middle, on the first evening of the conference, 27 May 2015. Esposito gave his lecture “Community, Immunity, Biopolitics” that evening.")})],
   [("leuven-sencie-yaziti", "Right",
     {"tr": ("Mete Han Arıtürk, Latince yazılı mermer bir yazıtın yanında", "Monseigneur Sencie Enstitüsünün 1952 tarihli temel taşı. Latince yazıtta, enstitüye adı verilen Sencie’nin bu üniversitede hocalık yaptığı ve taşı rektör Van Waeyenbergh’in koyduğu yazıyor. İlk günün oturumları bu enstitüdeydi."),
      "en": ("Mete Han Arıtürk beside a marble plaque with a Latin inscription", "The foundation stone of the Monseigneur Sencie Institute, dated 1952. The Latin text says that Sencie, whose name the institute bears, was a professor here and that the rector, Van Waeyenbergh, laid the stone. The first day’s sessions were held in this institute.")}),
    ("leuven-salon-kapisi", "Left",
     {"tr": ("Mete Han Arıtürk, üzerinde konferans afişi asılı bir kapının yanında", "02.28 numaralı salonun kapısı. Konferansın açılışı ve ilk oturumu bu salondaydı. Afişte dört davetli konuşmacının adı yazıyor."),
      "en": ("Mete Han Arıtürk next to a door with the conference poster on it", "The door of room 02.28, where the conference opened and the first session was held. The poster names the four keynote speakers.")})],
   [("leuven-felsefe-enstitusu", "",
     {"tr": ("Mete Han Arıtürk, ahşap tavanlı ve avizeli bir salonda", "İlk günün akşamı, Felsefe Enstitüsünde. Elimde konferansın programı var. Arkadaki duvarda Meryem ile çocuk İsa heykeli duruyor."),
      "en": ("Mete Han Arıtürk in a hall with a wooden ceiling and chandeliers", "The evening of the first day at the Institute of Philosophy. I am holding the conference programme. On the wall behind me is a statue of the Virgin and Child.")}),
    ("leuven-ilk-oturum", "",
     {"tr": ("Sınıfta oturan katılımcılar ve tahtanın önünde ayakta duran konuşmacılar", "27 Mayıs sabahı, 02.28 numaralı salon. Programa göre ilk oturumun başlığı “The Politics of Immunity” idi. Ön sıradaki katılımcı programın o güne ait sayfasına bakıyor."),
      "en": ("Participants seated in a classroom and speakers standing in front of the board", "Room 02.28 on the morning of 27 May. According to the programme, the first session was called “The Politics of Immunity”. The participant in front has the programme open at that day’s page.")})],
  ]},
]
j = lambda s: json.dumps(s, ensure_ascii=False)

def bagla(satir, lang):
    """Akademik Faaliyetler'deki satırı, sayfası varsa o sayfaya bağlar."""
    for s in SAYFALAR:
        a = s["satir"][lang]
        if a in satir: return satir.replace(a, f"[{a}]({L[lang]['on']}{s['id']}/)")
    return satir

def sayfalar(site, lang, satirlar):
    x = L[lang]; kok = os.path.join(site, "content", lang, x["sec"])
    shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
    open(os.path.join(kok, "_index.md"), "w", encoding="utf-8").write(
        f"---\ntitle: {j(x['ad'])}\nkirinti: {j(x['ust'])}\nbuild:\n  render: never\n  list: never\n---\n")
    for s in SAYFALAR:
        assert sum(s["satir"][lang] in y for y in satirlar) == 1, f"yurtdisi.py: {s['id']} ({lang}) faaliyet_veri.py'de tam bir satırla eşleşmiyor"
        t = s[lang]; kareler = []
        for sira in s["kareler"]:
            for f in sira: assert os.path.exists(os.path.join(site, "assets/yurtdisi", f[0] + ".jpg")), f"yurtdisi.py: {f[0]}.jpg yok"
            kareler.append([dict(foto=f"yurtdisi/{f[0]}.jpg", kirp=f[1] or "Center", alt=f[2][lang][0], aciklama=f[2][lang][1]) for f in sira])
        ac = " ".join(t["metin"].split("\n\n")[0].replace("*", "").split())
        if len(ac) > 158: ac = ac[:158].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
        d = os.path.join(kok, s["id"]); os.makedirs(d)
        open(os.path.join(d, "index.md"), "w", encoding="utf-8").write(
            f"---\ntitle: {j(t['baslik'])}\nseo:\n  title: {j(t['baslik'] + ' (' + s['tarih'][:4] + ') | {brand}')}\ndescription: {j(ac)}\ntranslationKey: yurtdisi-{s['id']}\ntype: yurtdisi\ndate: {s['tarih']}\n"
            f"show_date: false\nreading_time: false\nshare: false\nalt: {j(t['alt'])}\nkunye: {j(t['kunye'])}\nkareler: {j(kareler)}\n---\n\n{t['metin']}\n")
