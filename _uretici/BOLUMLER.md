# Bölüm kuralları

## Akademik Faaliyetler

- Dergi düzeni: bölüm adı ve kayıt sayısı solda, küçük kapaklı künyeler sağda, bütün kayıtlar aynı boyda, en yenisi öne çıkarılmaz. Yeni yayının kapağı yoksa derleme durur.
- Büyük etkinlik kartı yoktur. Etkinlikler küçük afişleriyle (`assets/etkinlik/<ad>.jpg`) aynı düzende Bildiriler'in altında, tezler en sonda durur. Kartlar yalnız ana sayfadadır.
- Atıf penceresinde APA 7, BibTeX ve RIS bulunur, APA 7 önce açılır. BibTeX ve RIS'i `_uretici/kunye.py` kendiliğinden üretir. DOI etiketi "DOI" kalır.
- Etkinlik ve yayın sayfalarındaki slayt fotoğraflarının notları `data/kareler.yaml` dosyasındadır, notsuz fotoğraf derlemeyi durdurur.

## Ana sayfa akışı

- Her zaman iki sıra dikey kart (6), ardından bir sıra yatay kart (2). İki yatay sıra üst üste gelmez.
- Yatay sıralar bir Ayraç, bir konuşma videosu diye değişir, videolar `data/video.yaml`'dan yeniden eskiye gelir.
- Video kutucuğu bilgisayarda 500 × 333, telefonda boyu içeriğe göredir. Video basılmadan inmez.

## Özgeçmiş

- Deneyim ve Eğitim dışındaki bölümler de aynı zaman çizgisindedir. Bütün bölümler Deneyim'in mavi beyaz görünümündedir, başka renk kullanılmaz (`_uretici/cv_detay.py` RENK).
- Akademik Görevler yalnız PDF'tedir, sayfada aynı kayıtlar Deneyim'de durur.
- PDF tasarımı `_uretici/cv_pdf.py` dosyasındadır: Garamond, solda mavi yıllar, sağ üstte yuvarlak profil fotoğrafı, üstte renkli bar yok, Chromium ile basılır. Hakemlikler PDF'te de durur.
- Sayfada başlığın altında PDF düğmesi yoktur, indirme cümlesi en alttadır (`cv_detay.py` S pdf).

## Yurt dışı (/yurt-disi/<ad>/, /en/abroad/<ad>/)

- `_uretici/yurtdisi.py` dosyasından gelir, düzeni onaylıdır. Fotoğraf notları Ayraç'taki gibi üzerine gelince, telefonda "i" ile çıkar.
- Fotoğraftaki kişinin adı yüzden tahmin edilmez.

## Etiketler (/etiket/<ad>/, /en/tag/<ad>/)

- Veri `_uretici/etiket_veri.py`, üretici `_uretici/etiket.py`.
- Yeni yayının anahtar kelimesi listede yoksa zincir uyarır: kelime benzer bir etikete eklenir ya da yeni etiket açılır. Yeni konuşma, ders, Ayraç yazısı, yurt dışı sayfası ve tez elle eklenir.
- Gravür Galerisi'ndeki portre düşünürün etiketine bağlanır, yeni portrenin dosya adı etiketin `gravur` alanına yazılır.
- Gravürü dışında tek içeriği olan etiket sitede durur ama aramaya ve site haritasına kapalıdır, ikinci içerik eklenince kendiliğinden açılır.
- Etiketler birleştirilmez.

## Kavram Sözlüğü ve testler

- Sözlük (`/sozluk/`, `/en/glossary/`): `_uretici/sozluk.py`. Yalnız Mete'nin yayınlarında geçen kavramlar, kendi çalışmasına bağlantıyla.
- Testler (`/testler/`, `/en/quizzes/`): `_uretici/testler.py`, `test_filozof.py`, `test_ders.py`. `denetle()` puan dengesini ve doğru şıkkın hep en uzun olmamasını denetler, sorun varsa üretim durur.
- İki bölüm de ana menüye ve ana sayfaya konmaz.

## Arama sonuçları, video, altyazı

- Arama sonucundaki başlık (`seo.title`) sayfadaki başlıktan ayrıdır: bölümlerinki `_uretici/meta.py` BASLIK, ötekiler kendi üretici betiğinde.
- Paylaşım görseli ve yapılandırılmış veri sayfanın kendi görselini kullanır (`layouts/_partials/sayfa-gorsel.html`).
- Yeni videoya `data/video.yaml` içinde `yayin` tarihi yazılır, sayfasını (`/video/<ad>/`, `/en/video/<ad>/`) `_uretici/video.py` oluşturur.
- Altyazı dosyaları aramaya kapalıdır ve depoya konmaz: R2'deki `konusma-altyazilari` deposunda `<video adı>.<dil>.vtt` adıyla durur, `functions/altyazi/[ad].js` gösterir.

## Ders notları

Mete açana kadar bekler, o istemeden etkinleştirilmez. Kapalıyken sitede düğmesi ve metni görünmez, `/api/kod` ve `/api/dogrula` yanıt vermez. Mete isteyince `_uretici/ayar.py` içinde `NOTLAR_ACIK = True` yapılır ve Cloudflare Pages ayarlarına `DERS_NOTLARI` = `acik` eklenir.
