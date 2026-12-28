# Kalıcı kurallar

## Bölüm kılavuzları

İlgili işe başlamadan önce oku. Oradaki kurallar da bu dosyadakiler kadar bağlayıcıdır.

- [AYRAC](_uretici/AYRAC.md): Ayraç yazıları ve kartları, söz kartları, gravürler.
- [BOLUMLER](_uretici/BOLUMLER.md): yeni yayın, konuşma, video, ders ya da tez eklerken ve Akademik Faaliyetler, atıf penceresi, ana sayfa akışı, Özgeçmiş (PDF dahil), yurt dışı, slayt fotoğrafları, etiket, sözlük, test, arama sonucu (SEO) ve ders notları işlerinde.
- [SINEMA](_uretici/SINEMA.md): Sinema / Cinema sayfası. Çalışmadan önce `python3 _uretici/sinema_guncelle.py` de çalıştır. Özetler ve elle düzeltilmiş adlar IMDb kimliği üzerinden korunur, tam kişisel döküm depoya konmaz, eksik afişleri `python3 -I _uretici/sinema_afis.py` indirir. Sayfanın bakımı Claude'dadır.

## Genel

- Üretilen her belge (PDF, Word, sunum) **A4** olur, asla "letter" değil. pandoc ve LibreOffice varsayılan olarak letter verebilir, `pdfinfo` ile denetle. Yayınevi ve dergilerin özgün PDF'lerinde görünen içerik ve sayfa boyutu değişmez. Yalnız gizli yazar ve başlık bilgisi düzeltilebilir, dosya küçültülebilir, taranmış sayfalara aranabilir metin eklenebilir. Her PDF 5 MB'ın altında kalır (Google Akademik).
- Thread'in modelini koordinatör Mete'ye sormadan seçer. Küçük ve belirli işler (bilgi, sayı ya da bağlantı düzeltme, kayıt ekleme, sıralama) Sonnet'te, siteye konacak yazılar, tasarım, büyük ya da karmaşık işler ve Sonnet'in çözemediği hatalar Opus'ta yapılır.
- Biyografi her yerde (site, akademik profiller, istenen her yer) `_uretici/biyografi.md` dosyasındaki Türkçe ve İngilizce metindir, sözcüğü değiştirilmez. Metin değişirse `data/tr/authors/me.yaml` ve `data/authors/me.yaml` da güncellenir.

## Çalışma ve yayın

- `main`'e gönderilen her şey yayına çıkar. Her iş güncel `main`'den açılan kendi dalında yapılır, derlenip denetlenir, `main`'deki yeni değişiklikler alınır, `main`'e gönderilir ve canlıda doğrulanır.
- `claude/quirky-euler-16xt4x` ve `sinema-394` dalları kullanılmaz.
- Yeni yazılar (Ayraç dahil) ve görünümü değiştiren işler yayından önce dalın Cloudflare önizlemesinde (`https://<dal-adı>.akademik-site.pages.dev`, `/` yerine `-`) Mete'ye gösterilir, onaylayınca `main`'e gönderilir. Büyük işlerden önce sorulur.
- Depoya gizli bağlantı ya da anahtar eklenmez.
- Yayın canlıda doğrulandıktan sonra `python3 -I _uretici/indexnow.py` çalıştırılır (değişen sayfaları Bing'e bildirir, Google site haritasından görür).
- Yeni afiş ya da dosya yayından hemen sonra kısa süre 404 verebilir, bir iki dakika sonra yeniden denetle.

## Üretim zinciri

Üretilen sayfalar elle değiştirilmez. `_uretici` içindeki betik ya da veri değiştirilir, sonra zincirin tamamı bu sırayla depo kökünde çalıştırılır:

```sh
rm -rf _uretici/__pycache__; for x in gen iletisim dersler atiflar arsiv cv_detay ceviri meta; do python3 -I _uretici/$x.py $PWD; done
```

- `gen` bütün `content` klasörünü silip yeniden kurar. `arsiv` atlanırsa Açık Arşiv sayfaları (`/acikarsiv/`, `/en/openarchive/`) silinmiş kalır.
- CV PDF'leri yalnız tarih yüzünden değiştiyse `git checkout static/cv`.
- Sinema sayfası zincirin dışındadır.

## Tasarım

- Korunur: koyu lacivert, tırnaklı başlık, açık/koyu mod, 1024 piksel içerik genişliği. Kartların boyu, oranı ve görünümü Mete'ye sorulmadan değiştirilmez.
- Başlıklarda kelimelerin baş harfleri büyüktür (İngilizcede Title Case). Sayfa başlıkları soldadır.
- Ana sayfa dışında her sayfada (yenilerde de) başlık altı boşluk aynıdır: `assets/css/custom.css` içinde `--baslik-alti` (altından yazı geliyorsa), `--baslik-alti-kutu` (kutu ya da düğme geliyorsa).
- E-posta adresi sitede yalnız görsel olarak yer alır, sayfa kodunda düz yazı geçmez. İletişim'deki Adresi Kopyala düğmesi adresi ancak tıklanınca kurar.
- Yazı tipleri Google'dan değil siteden gelir (`static/yazitipi`).
- Mete'nin gönderdiği fotoğraf ve PDF'lerin izinleri kendisindedir, telif konusu açılmaz.
