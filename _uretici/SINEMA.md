# Sinema / Cinema · Devir ve bakım

Önce `git status --short`, `git log -1 --oneline -- .` ve `python3 -I _uretici/sinema_guncelle.py` çalıştır. Son commit için [yayın dalına](https://github.com/metedate/akademik-site/commits/main/) bak. İşe güncel `main`'den açılan yeni bir dalda başla, eski `sinema-394` dalı artık kullanılmıyor. Yayın dalı `main` ve canlı alan adı [metehanariturk.com](https://metehanariturk.com/). Bir değişikliği önce kendi dalında denetle. Bu sayfa için kullanıcı testlerden sonra doğrudan yayını onayladı.

## Güncel sıralama ve özetler

İlk sürümden sonra süreye göre sıralama kaldırıldı. Açılışta Karışık seçilir. Diğer seçenekler Özgün ad (A–Z), En yeni, En eski ve IMDb ortalaması. Filmin süresi ayrıntıda kalır. Kişisel puana göre sıralama yok.

Seçkideki 394 filmin tamamında Türkçe ve İngilizce özgün özet var. 19 film 10, 71 film 9, 304 film 8 puanlı. 24 Aralık 2026 itibarıyla iki dosyada toplam 788 metin bulunuyor. Son eklenen film Amélie (tt0211915), Mete puanını 8’e çıkardığı için CSV olmadan elle eklendi. Sayıları yeniden hesaplarken IMDb kimliklerini karşılaştır. Özetlerde iki kısa cümleyle filmin başlangıcını ve ana çatışmayı anlat. Sonunu açıklama. Kişisel yorumları özetlerden ayrı tut.

### 23 Aralık · Türkçe adlar ve aynı adlı filmler

Kara Şahin Düştü, Ridley Scott’ın 2001 tarihli filmidir (tt0265086, 144 dakika). Önceki 1997 belgeselini (tt4330758) tekrar ekleme. IMDb kaydı, afiş bağlantısı, türler, iki özet ve sıra bilgisi doğru filme bağlandı. Seçkide 21 tür, 262 farklı yönetmen ve Ridley Scott’ın 7 filmi bulunuyor. Toplam 2.218 oy ve dağılımı değişmedi.

The Yes Men (tt0379593, 2003) belgeselinin Gezici Festival programındaki adı Evet Efendim. Jim Carrey’nin oynadığı Yes Man (tt1068680, 2008) ayrı bir filmdir. Türkçe adlar düzenlenirken yalnızca duzeltmeler.json kullanılır. Yeni bir döküm elle girilen adları değiştirmemeli.

### 24 Aralık · Görünmeyen Türkçe adlar

Türkçe ad özgün adla aynıysa sayfa ikinci satırı göstermez. Böyle 50 film Beyazperde, Sinemalar.com ve Netflix Türkiye kayıtlarıyla karşılaştırıldı. Türkiye'de Türkçe adla gösterilen üçü düzeltildi (Savaştan Sonra, Muhteşem Marty, El Camino: Bir Breaking Bad Filmi). Evlilik Hikâyesi, İrlandalı ve Yükselen Ay Krallığı yalnız Sinemalar.com'da geçer, resmî gösterim adı özgün addır. İkinci taramada (Box Office Türkiye, Sinematürk, TürkçeAltyazı) V for Vendetta’nın gösterim adı V ile gayriresmî Inisherin’in Ölüm Perileri eklendi. Kalan 42 filmin Türkçe adı bulunamadı, bunlara ad uydurma. Diğer filmlerin Türkçe adları bu turda denetlenmedi.

## Nerede çalışılır?

| Dosya | İşlev |
| --- | --- |
| [sinema/tr/sinema.md](../sinema/tr/sinema.md) ve [sinema/en/cinema.md](../sinema/en/cinema.md) | Giriş, açıklama, güncelleme günü, sayfa türü ve ortak `translationKey: sinema`. |
| [module.yaml](../config/_default/module.yaml) | Mevcut content/tr ve content/en yanında sinema/tr ve sinema/en dizinlerini Hugo içeriği olarak bağlar. Ana üreticinin temizlediği dizinlerin dışında kalırlar. |
| [menus.tr.yaml](../config/_default/menus.tr.yaml) ve [menus.en.yaml](../config/_default/menus.en.yaml) | Ana menüde Dersler ile Özgeçmiş arasında, ağırlık 37. |
| [single.html](../layouts/sinema/single.html) | İki dilde tek Hugo şablonu. Ortak başlık ve altbilgi. JSON derlemede gömülür. JavaScript kapalıysa film adları IMDb bağlantısı olarak kalır. |
| [sinema.css](../assets/css/sinema.css) ve [sinema.js](../assets/js/sinema.js) | Yalnızca bu sayfada yüklenir. Kartlar, klavye, sıralama, arama, filtreler, istatistikler, iki dilli pencere ve adres çubuğunda `?film=tt…`. |
| [filmler.json](../data/sinema/filmler.json) | IMDb kimliğine bağlı seçki verisi. Kaynak isim, yıl, uzunluk, tür, yönetmen, kişisel puan ve IMDb sıra bilgisi. |
| [duzeltmeler.json](../data/sinema/duzeltmeler.json) | Her film için elle düzenlenen `tr`, `turkceFilm` ve gerektiğinde `ad`, `en`, `yonetmen`, `tur`. Bu alanlar arayüzde önceliklidir. |
| [ozet_tr.json](../data/sinema/ozet_tr.json), [ozet_en.json](../data/sinema/ozet_en.json) | IMDb kimliğiyle iki dilde eşleşen özgün taslaklar. Yazarın bunları tek tek okuduğuna dair kayıt yok. |
| [arsiv.json](../data/sinema/arsiv.json) | Tüm arşivin yalnızca sayısal toplamları, kişisel oy ve genel puan verisinin ayrı tarihleri. |

## Tüm oyların dağılımı

İlk halkaya tıklanınca gösterilen sayılar `arsiv.json` içindeki `puanlar` alanından okunur. Her puan için bir sayı vardır. Seçkiye girmeyen eserler dahildir. Toplam tüm oyların sayısına eşit olmalı. CSV verildiğinde kontrol betiği hesaplamayı bütün satırlarda, film filtresinden önce yapar. Çubuklar en yüksek sayıya göre ölçeklenir. Kişisel dökümü depoya atma.

## Güncelleme

1. Özel IMDb CSV dosyasını depo dışında sakla. `python3 -I _uretici/sinema_guncelle.py "/özel/dizin/ratings.csv"` yalnızca farkları gösterir. Eşleşme anahtarı `Const`. Seçki için `Movie`, en az 8 ve türler arasında `Animation` bulunmaması gerekir. Film olarak kayıtlı belgeseller dahil. Diziler, bölümler, kısa filmler ve TV filmleri seçkiye girmez.
2. Seçkinin kimlikleri ve toplam oy sayısı aynıysa puan değişikliklerini `--puanlari-uygula` ile işle. Betik `filmler.json` içindeki değişen puanları ve `arsiv.json` içindeki 1–10 dağılımını günceller. Aynı döküm bir daha verildiğinde tekrar yazmaz. Yeni veya düşen kimlikler varsa yazmadan durur. Yeni kayıtlara aynı şemada künye ve düzeltme kaydı ekle. Ardından `python3 -I _uretici/sinema_afis.py` ile afişlerini siteye indir ve doğru filme ait olduklarına bak. Çıkan filmin düzenlenmiş ad ve özetlerini özel arşive al, yayımlanan dosyaları birlikte güncelle. Ham döküm, tarihçe veya oturum verisi depoya girmez.
3. `arsiv.json` içindeki toplamları ve oy tarihini kontrol et. `imdbSira` tüm seçkide genel IMDb puanına göre sıralamadır. Sıra verisi yenilenirse `veriTarihi` alanını da güncelle. Yerel gösterim adları taslaktır. Film adlarında özgün yazımı koru.
4. `python3 -I _uretici/sinema_guncelle.py --eksikler` eksik özetleri ve Türkçe adları güncel kimlik ve adlarıyla listeler. Her iki özet dosyasında yalnızca gerçekten metni bulunan aynı kimlikler olmalı. Boş metin ekleme. Kontrol betiği yinelenen ve sahipsiz kimlikleri reddeder.
5. Bu sayfa için site genelindeki üreticiyi çalıştırma. İki giriş dosyası doğrudan Hugo tarafından okunuyor. Genel üretici `content/` ve `static/uploads/` dizinlerini temizlediği için bu sayfaları oraya taşıma. Aynı girişleri bu dizinlere kopyalama. Sayfa değişikliğinde Markdown içindeki `lastmod` değerlerini güncelle. Sinema, diğer sayfaların üretim sırasına bağımlı değil.

## İlk yayın ve kalan işler

23 Aralık 2026 tarihli başlangıç denetiminde 2.218 eserden 394 film seçildi. 19 film 10, 72 film 9, 303 film 8 puan aldı. Bunlar ilk sürümün kontrol sayılarıdır. İstatistikleri arayüzde sabitleme. İlk seçkide 21 tür ve 263 farklı yönetmen vardı. Bir film birden fazla türde sayılabilir ve birden fazla yönetmeni olabilir. Oyuncu verisi bu dökümde yer almıyor.

- İlk 55 özet çiftine 23 Aralık’ta 9 puanlı 55 film daha eklendi. Ardından 8 puanlı 283 film için iki dilde 566 metin eklendi. Önceki 110 özet çifti korundu. Her filmde IMDb bağlantısı var. Kullanıcının 1bf02b8 sürümünde kesinleştirdiği iki giriş paragrafını koru. Özet yazmadan önce aynı adlı yapımlarda yılı ve IMDb kimliğini denetle. Afişlerin kullanım koşullarını ayrıca doğrula.
- Kullanıcının isteğiyle 393 afiş 23 Aralık’ta siteye alındı: `static/sinema/afis/tt….webp`, 400 piksel. Kaynak Cinemeta. Yeni film eklenince `python3 -I _uretici/sinema_afis.py` çalıştır, eksikleri indirir ve `arsiv.json` içindeki `afisler` dizisini yeniler. Yanlış afişi düzeltmek için aynı adla doğru görseli koy. Yerel afiş yoksa sayfa dış adresi dener, o da açılmazsa film adını gösterir.
- Puanlar kartlarda ve filtrelerde görünmez, film açıldığında gösterilir. JSON tarayıcıya gider, bu bir gizlilik mekanizması değildir.
- Gelecekte kişisel incelemeler veya okumalar eklenirse kısa özetlerden ayrı tut ve IMDb kimliği ile bağla.


- 23 Aralık’ta altı Türkçe ad tamamlandı. 393 filmin her birinin Türkçe ad alanı dolu. Tüm yerel adlar tek tek denetlenmedi. Özetler IMDb metninin kopyası ya da çevirisi değildir. Film başlıkları için sayfa içi arama var, Pagefind'da tek tek film sayfaları oluşturulmaz.

## 23 Aralık teslim denetimi

- Hugo Extended 0.162.0 ve Pagefind ile üretim derlemesi geçti. Önceden var olan `.Site.Languages` uyarısı sürüyor. Ayrı dizinden derlemede content altında Sinema sayfası olmadan önceki 171 HTML yolunun tamamı korundu. İki ana sayfa ve iki Sinema çıktısı ilk tasarımdakiyle bayt düzeyinde eşleşti. Genel betikler değiştirilmedi.
- Özel 03.08 dökümünde seçki farkı sıfır. İki kez aynı dosya, tek puan değişikliği, geri alma ve bir filmin eşiğin altına düşmesi sınandı. Değişiklikler yalnızca geçici kopyada yapıldı.
- Derlenmiş sayfalarda iki dil için DOM testleri geçti. 30 karttan 393 benzersiz filme ilerleme, yeniden karışma, arama, beş sıralama seçeneği, tür filtresi, puan, dil değiştirme, bağlantı, afiş hatası ve kapatınca odağın geri dönüşü sınandı. Chrome kontrollerinde 1440 px ekranda 1024 px içerik ve beş afiş, 1024 px ekranda 976 px içerik ve beş afiş, 390 px ekranda 342 px içerik ve iki afiş ölçüldü. Sayfada ve menüde yatay taşma yoktu. Enter ile Sin City açıldı, Türkçe ve İngilizcede 8/10 gösterildi, Escape odağı aynı filme döndürdü. Ekran görüntüleri özel teslimde tutuldu. Açık tema ve bütün uzak afişlerin tek tek çevrimiçi denetimi bu aşamada yapılmadı.

## Derleme ve kabul denetimi

Node 22, Hugo Extended 0.162.0 ve Python 3 ile depo kökünde çalış.

```sh
python3 _uretici/sinema_guncelle.py
npm ci
hugo --gc --minify
./node_modules/.bin/pagefind --site public
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

- [Türkçe](https://metehanariturk.com/sinema/) ve [İngilizce](https://metehanariturk.com/en/cinema/) ana menüsünü, dil bağlantılarını ve açık/koyu temayı kontrol et. Yerelde aynı yolları 8080 portunda aç.
- 1024 piksel içerik alanında beş, telefonda iki afiş yan yana görünmeli. İlk grup 30 film. Sayfa yenilenince sıra değişmeli. Kaydırma, ayrıntıyı kapatma ve aramayı temizleme aynı ziyarette sırayı bozmamalı. Tüm filmler tekrarsız yüklenmeli.
- “Başkalarının Hayatı”, “baskalarinin hayati”, “The Lives of Others”, “Günah Şehri” ve yönetmen adıyla ara. Arama ve sıralamayı birlikte dene. Film ayrıntısında doğru ikinci başlığı, dil geçişini ve IMDb bağlantısını kontrol et.
- Klavyeyle ayrıntıyı aç, Escape ile kapat ve odağın karta döndüğünü kontrol et. İstatistikleri açıp kapat. Ağdan afiş gelmediğinde satır düzeni korunmalı.
- Her teslimde dalı, son commit’i, testleri, gerçek yayın durumunu ve kalan işleri belirt. Sayfanın veri kaynağı Git deposudur. Tek dosyalık özel önizlemeden üretim sayfasını yeniden oluşturma.


## Yeni oturuma başlangıç

> metedate/akademik-site deposunda önce CLAUDE.md ve _uretici/SINEMA.md dosyalarını oku. Güncel main'den yeni bir dal aç. Güncel dosyalarla python3 -I _uretici/sinema_guncelle.py --eksikler çalıştır. En son yayımlanmış sürümü, eksikleri ve kullanıcı talebini doğrula. Özgün başlıkları, kişisel puanların yalnız ayrıntıda görünmesini, 1024 pikselde beş sütunu, her açılışta karışan sırayı ve iki dili koru. Ham CSV’yi depoya koyma. Girişleri sinema/tr ve sinema/en altında tut. Başka sayfalara dokunmadan sonucu denetle.
