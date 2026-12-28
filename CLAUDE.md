# Kalıcı kurallar

- Üretilen her belge (PDF, Word, sunum çıktısı) **A4** olur (210 × 297 mm). ABD "letter" boyutu asla kullanılmaz; pandoc ve LibreOffice varsayılan olarak letter verebilir, çıktıyı `pdfinfo` ile denetle. Yayınevlerinin ve dergilerin özgün PDF'lerinde görünen içerik ve sayfa boyutu değiştirilmez. Yalnız gizli yazar ve başlık bilgisi düzeltilebilir, dosya boyutu küçültülebilir, taranmış sayfalara aranabilir metin eklenebilir (Google Akademik için her PDF 5 MB'ın altında kalır).
- Thread'in modelini koordinatör işe göre Mete'ye sormadan seçer (Mete, 28 Aralık 2026). Küçük ve belirli işler (bilgi, sayı ya da bağlantı düzeltme, kayıt ekleme, sıralama) Sonnet'te açılır. Siteye konacak yazılar, tasarım, büyük ya da karmaşık işler ve Sonnet'in çözemediği hatalar Opus'ta yapılır.
- Biyografi yalnız `_uretici/biyografi.md` dosyasındaki Türkçe ve İngilizce metindir; sitede, akademik profillerde ve istenen her yerde sözcüğü değiştirilmeden bu kullanılır. Metin değişirse `data/tr/authors/me.yaml` ve `data/authors/me.yaml` da güncellenir.

## Çalışma ve yayın

- `main`'e gönderilen her şey yayına çıkar. Her iş güncel `main`'den açılan kendi dalında yapılır, derlenip denetlenir, sonra `main`'e gönderilir ve canlıda doğrulanır. Göndermeden önce `main`'deki yeni değişiklikler alınır.
- `claude/quirky-euler-16xt4x` ve `sinema-394` dalları artık kullanılmaz.
- Yeni yazılar (Ayraç dahil) ve görünümü değiştiren işler, yayından önce dalın Cloudflare önizleme adresinde (`https://<dal-adı>.akademik-site.pages.dev`, dal adındaki `/` yerine `-`) Mete'ye gösterilir. Bağlantı verilir, Mete onaylayınca `main`'e gönderilir. Büyük işlerden önce sorulur.
- Depoya gizli bağlantı ya da anahtar eklenmez.
- Yayın canlıda doğrulandıktan sonra `python3 -I _uretici/indexnow.py` çalıştırılır, değişen sayfaları Bing'e bildirir. Google değişiklikleri site haritasından kendisi görür.
- Arama sonuçlarındaki başlık (`seo.title`) sayfadaki başlıktan ayrıdır: bölümlerinki `_uretici/meta.py` BASLIK, ötekiler kendi üretici betiğindedir. Paylaşım görseli ve yapılandırılmış veri sayfanın kendi görselini kullanır (`layouts/_partials/sayfa-gorsel.html`). Yeni videoya `data/video.yaml` içinde `yayin` tarihi yazılır, kendi sayfası (`/video/<ad>/`, `/en/video/<ad>/`) `_uretici/video.py` ile kendiliğinden oluşur. Altyazı dosyaları aramaya kapalıdır ve depoya konmaz: R2'deki `konusma-altyazilari` deposunda `<video adı>.<dil>.vtt` adıyla durur, `functions/altyazi/[ad].js` gösterir.
- Yeni afiş ya da dosya yayından hemen sonra kısa süre 404 verebilir. Bir iki dakika sonra yeniden denetle.

## Üretim zinciri

Üretilen sayfalar elle değiştirilmez. `_uretici` içindeki betik ya da veri değiştirilir, sonra zincirin tamamı bu sırayla depo kökünde çalıştırılır:

```sh
rm -rf _uretici/__pycache__; for x in gen iletisim dersler atiflar arsiv cv_detay ceviri meta; do python3 -I _uretici/$x.py $PWD; done
```

- `gen` bütün `content` klasörünü silip yeniden kurar. `arsiv` adımı atlanırsa Açık Arşiv sayfaları (`/acikarsiv/`, `/en/openarchive/`) silinmiş kalır.
- CV PDF'leri yalnız tarih yüzünden değiştiyse `git checkout static/cv` çalıştır.
- Sinema sayfası bu zincirin dışındadır.

## Tasarım ve içerik

- Tasarım korunur: koyu lacivert, tırnaklı başlık, açık/koyu mod, 1024 piksel içerik genişliği.
- Başlıklarda kelimelerin baş harfleri büyüktür, İngilizcede Title Case kullanılır.
- Atıf penceresinde APA 7, BibTeX ve RIS bulunur (Mete, 27 Aralık 2026), APA 7 önce açılır. BibTeX ve RIS kayıtlarını `_uretici/kunye.py` kendiliğinden üretir. DOI etiketi "DOI" kalır.
- Sayfa başlığının altındaki boşluk ana sayfa dışında her yerde aynıdır (Mete, 27 Aralık 2026). Ölçü `assets/css/custom.css` içindeki `--baslik-alti` (altından yazı geliyorsa) ve `--baslik-alti-kutu` (kutu ya da düğme geliyorsa) değişkenleridir, yeni sayfa da bunları kullanır. Sayfa başlıkları soldadır.
- E-posta adresi sitede yalnız görsel olarak yer alır. İletişim'deki Adresi Kopyala düğmesi adresi ancak tıklanınca kurar, adres sayfa kodunda düz yazı olarak geçmez.
- Yazı tipleri Google'dan değil sitenin kendisinden gelir (`static/yazitipi`).
- Mete'nin gönderdiği fotoğraf ve PDF'lerin izinleri kendisindedir, telif konusu açılmaz.
- Ayraç kartlarının boyu sabittir: genişlik 500 piksel, oran bilgisayarda 3:2 (500 × 333), telefonda 4:5. Metin karta uyar, kart metne göre büyümez. Sığmayan alıntı kısaltılır. Bu oran ve kartların görünümü Mete'ye sorulmadan değiştirilmez.
- Sarı söz kartlarında gravür durur (Mete seçti, 27 Aralık 2026): tek kişinin sözleriyse portresi ve adı, birkaç kişininse konuyu anlatan sahne ve konunun adı. Bütün gravürlerin büyük boy asılları `_uretici/gravur/` içinde arşivlenir, var olan yeniden ürettirilmez. Yeni portre Ayraç'taki Gravür Galerisi'ne (`gravur-galerisi`) de eklenir, portreler doğum tarihine göre kendiliğinden dizilir (Mete istedi, 27 Aralık 2026).
- Ayraç sayfasında aynı türden kartlar ne yan yana ne alt alta gelir (Mete, 27 Aralık 2026). Sırayı `_uretici/ayrac.py` `karistir` verir, iki sütunda dama düzenini `custom.css` `.ayrac-dama` kurar.
- Ayraç yazılarının içindeki görsellerin oranı sabittir: yatay görsel 3:2, dikey görsel 2:3, film, dizi ve anime sahnesi 16:9. Kitap sayfası, çizgi roman, tablo ve yazılı görseller kesilmez, zemin rengiyle çerçeveye sığdırılır (`sigdir`). Ayarlar `_uretici/ayrac.py` başında yazar.
- Akademik Faaliyetler dergi düzenindedir (Mete seçti, 26 Aralık 2026): bölüm adı ve kayıt sayısı solda, küçük kapaklı künyeler sağda, bütün kayıtlar aynı boyda, en yenisi öne çıkarılmaz. Yeni yayının kapağı yoksa derleme durur.
- Yurt dışı deneyimlerinin fotoğraflı sayfaları (`/yurt-disi/<ad>/`, `/en/abroad/<ad>/`) `_uretici/yurtdisi.py` dosyasından gelir, düzenini Mete onayladı (27 Aralık 2026). Fotoğraf notları Ayraç'taki gibi üzerine gelince, telefonda "i" ile çıkar. Fotoğraftaki kişinin adı yüzden tahmin edilmez. Etkinlik ve yayın sayfalarındaki slayt fotoğraflarının notları `data/kareler.yaml` dosyasındadır, notsuz fotoğraf derlemeyi durdurur.
- Akademik Faaliyetler'de büyük etkinlik kartı yoktur, etkinlikler küçük afişleriyle (`assets/etkinlik/<ad>.jpg`) aynı dergi düzeninde Bildiriler'in altında, tezler en sonda durur. Kartlar yalnız ana sayfadadır.
- Ana sayfa akışında her zaman iki sıra dikey kart (6), ardından bir sıra yatay kart (2) gelir (Mete'nin kuralı, 26 Aralık 2026). İki yatay sıra üst üste gelmez. Yatay sıralar bir Ayraç, bir konuşma videosu diye değişir, videolar `data/video.yaml`'dan yeniden eskiye gelir. Video kutucuğu bilgisayarda 500 × 333, telefonda boyu içeriğe göredir. Video basılmadan inmez.
- Özgeçmiş'te Deneyim ve Eğitim dışındaki bölümler de aynı zaman çizgisi görünümündedir, bütün bölümler Deneyim'in mavi beyaz görünümündedir, başka renk kullanılmaz (Mete, 27 Aralık 2026, `_uretici/cv_detay.py` RENK). Akademik Görevler yalnız PDF'tedir, sayfada aynı kayıtlar Deneyim'de durur.
- PDF özgeçmişin tasarımı `_uretici/cv_pdf.py` dosyasındadır (Mete seçti, 26 Aralık 2026): Garamond, solda mavi yıllar, sağ üstte yuvarlak profil fotoğrafı, üstte renkli bar yok. Chromium ile basılır. Hakemlikler PDF'te de durur. Sayfada başlığın altında PDF düğmesi yoktur, indirme cümlesi en alttadır (Mete, 28 Aralık 2026, `cv_detay.py` S pdf).
- Kavram Sözlüğü (`/sozluk/`, `/en/glossary/`) `_uretici/sozluk.py` dosyasından, testler (`/testler/`, `/en/quizzes/`) `_uretici/testler.py`, `test_filozof.py` ve `test_ders.py` dosyalarından üretilir. Sözlükte yalnız Mete'nin yayınlarında geçen kavramlar, kendi çalışmasına bağlantıyla durur. Test sorularında `denetle()` puan dengesini ve doğru şıkkın hep en uzun olmamasını denetler, sorun varsa üretim durur. İki bölüm de ana menüye ve ana sayfaya konmaz.
- Etiketler (`/etiket/<ad>/`, `/en/tag/<ad>/`) `_uretici/etiket_veri.py` dosyasından gelir, `_uretici/etiket.py` üretir (Mete istedi, 27 Aralık 2026). Yeni yayının anahtar kelimesi listede yoksa zincir uyarı verir: kelime benzer bir etikete eklenir ya da yeni etiket açılır. Yeni konuşma, ders, Ayraç yazısı, yurt dışı sayfası ve tez elle eklenir. Gravür Galerisi'ndeki portre düşünürün etiketine bağlanır, yeni portrenin dosya adı etiketin `gravur` alanına yazılır. Gravürü dışında tek içeriği olan etiket sitede durur ama aramaya ve site haritasına kapalıdır, ikinci içerik eklenince kendiliğinden açılır. Etiketler birleştirilmez (Mete, 28 Aralık 2026).
- Ders notları sistemi Mete açana kadar bekler. O istemeden etkinleştirilmez. Kapalıyken sitede düğmesi ve metni görünmez, `/api/kod` ve `/api/dogrula` yanıt vermez. Mete isteyince `_uretici/ayar.py` içinde `NOTLAR_ACIK = True` yapılır ve Cloudflare Pages ayarlarına `DERS_NOTLARI` = `acik` değişkeni eklenir.

## Sinema / Cinema

Bu sayfada çalışmadan önce [SİNEMA bakım kılavuzunu](_uretici/SINEMA.md) oku ve `python3 _uretici/sinema_guncelle.py` çalıştır. Özetler ve elle düzeltilmiş adlar IMDb kimliği üzerinden korunur. Tam kişisel döküm depoya konmaz.

Seçkide 394 film var (24 Aralık 2026), hepsinin iki dilde özeti ve afişi sitede. Yeni film eklenince kılavuzdaki adımlar izlenir, eksik afişleri `python3 -I _uretici/sinema_afis.py` indirir. Sayfanın bakımı Claude'dadır.
