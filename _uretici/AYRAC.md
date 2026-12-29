# Ayraç (/ayrac/, /en/bookmark/)

Kayıt alanları, görsel ayarları ve yeni parça ekleme `_uretici/ayrac.py` başında anlatılır.

## Kartlar

- Boy sabittir: genişlik 500 piksel, oran bilgisayarda 3:2 (500 × 333), telefonda 4:5. Metin karta uyar, kart metne göre büyümez. Sığmayan alıntı kısaltılır. Oran ve kartların görünümü Mete'ye sorulmadan değiştirilmez.
- Aynı türden kartlar ne yan yana ne alt alta gelir. Sırayı `ayrac.py` `karistir` verir, iki sütunda dama düzenini `custom.css` `.ayrac-dama` kurar.

## Yazı içi görseller

Oran sabittir: yatay 3:2, dikey 2:3, film, dizi ve anime sahnesi 16:9. Kitap sayfası, çizgi roman, tablo ve yazılı görseller kesilmez, zemin rengiyle çerçeveye sığdırılır (`sigdir`).

Kitap listelerinde her maddenin başına o baskının kapağı konur (`#kitap`): TR sayfasında Türkçe baskının, EN sayfasında İngilizce baskının. Kapak gözle doğrulanır.

Karttaki görsel kaydın `kapak` alanıdır. Yeni yazıda `kapak` boş bırakılmaz, yazı içine de açıklamalı (üzerine gelince okunan) görseller konur.

## Gravürler

- Sarı söz kartlarında gravür durur: tek kişinin sözleriyse portresi ve adı, birkaç kişininse konuyu anlatan sahne ve konunun adı.
- Bütün gravürlerin büyük boy asılları `_uretici/gravur/` içinde arşivlenir, var olan yeniden ürettirilmez.
- Yeni portre Gravür Galerisi'ne (`gravur-galerisi`) de eklenir, portreler doğum tarihine göre kendiliğinden dizilir. Etiket bağlantısı: [BOLUMLER](BOLUMLER.md) Etiketler.
