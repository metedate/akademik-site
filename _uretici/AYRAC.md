# Ayraç (/ayrac/, /en/bookmark/)

Kayıt alanları, görsel ayarları ve yeni parça ekleme `_uretici/ayrac.py` başında anlatılır.

## Kartlar

- Boy sabittir: genişlik 500 piksel, oran bilgisayarda 3:2 (500 × 333), telefonda 4:5. Metin karta uyar, kart metne göre büyümez. Sığmayan alıntı kısaltılır. Oran ve kartların görünümü Mete'ye sorulmadan değiştirilmez.
- Aynı türden kartlar ne yan yana ne alt alta gelir. Sırayı `ayrac.py` `karistir` verir, iki sütunda dama düzenini `custom.css` `.ayrac-dama` kurar.

## Yazım

Ses samimi ve konuşma dilidir, akademik metin değildir. Bu kurallar yeni yazılarda da düzeltmelerde de geçerlidir.

**Dil**

1. Görüş aktarırken, kitap, film, oyun ya da olay anlatırken ve genel yargıda geniş zaman kullanılır ("düşünür", "anlatır"). Bildirmede "vardır", "yoktur", "-dır" yazılır.
2. "-iyor" alıntıda, yazarın kendi ağzından söylediğinde, fotoğrafta o an görüneni anlatırken ve bugün gerçekten süren durumda kalır. "-dır" cümleyi zorluyorsa konmaz.
3. Paragraf tek kiple yazılır. Genel doğru, bugüne uzanan yorum ve arka plan cümlesi bunun dışındadır.
4. "Ama", "fakat", "çünkü" ve "ve" önüne zorunlu olmadıkça virgül konmaz. Noktalı virgül kullanılmaz.
5. İki nokta azdır, açıklama cümleye yedirilir. Kalan iki noktadan sonra cümle gelirse büyük, örnek sıralanırsa küçük harfle başlanır.
6. Çeviri kokan uzun cümle yerine kısa ve doğal Türkçe yazılır.
7. "Ona göre" ve "X'e göre" az kullanılır.
8. İsim, tarih ve kitap adı yığılmaz. Yorumcunun adı ancak görüşü tartışılıyorsa ve bir kez geçer.
9. Kişi adı ilk geçişte tam, sonra soyadıyla yazılır.
10. Terim ilk geçtiği yerde kısaca açıklanır ve yazı boyunca aynı kalır. Gereksiz yabancı sözcük parantezi konmaz. Yabancı eserin Türkçe adı varsa o yazılır.
11. Çift tırnak yalnız alıntıda, kavram vurgusu tek tırnakla. Tam cümle alıntıda nokta tırnağın içinde, parça alıntıda dışında durur.
12. Kitap, film, dizi, anime, oyun, dergi ve tablo adları Türkçede de İngilizcede de italiktir (`*Prens*'in`, ek italiğin dışında), karttaki tanıtım (`metin`) dahil. Makale, deneme, şiir ve şarkı adları çift tırnakta kalır. Başlıklar, söz kartları ve görselin üzerine gelince çıkan açıklamalar düz yazılır. Oralarda biçim işlemez.

**Kuruluş**

13. Yazı bir sahne, olay, soru ya da kişiyle açılır. Önce gündelik örnek, sonra kavramın adı gelir.
14. Karşı görüşün hakkı verilir. Düşünürün sözü, yorumcunun okuması ve yazarın çıkarımı birbirine karışmaz.
15. Paragraf alıntıyla bitmez. Yol tabelası cümlesi ("şimdi şuna bakalım") yoktur, yazı bir yargıyla biter.
16. Yazarın söylemediği anı ya da yargı eklenmez.
17. Temkinli olunur: iyi duran cümle, alıntı, başlık ve gerçek bir "X değil, Y" karşıtlığı bozulmaz, düzeltirken yeni ad ya da örnek eklenmez.

## Yazı içi görseller

Oran sabittir: yatay 3:2, dikey 2:3, film, dizi ve anime sahnesi 16:9. Kitap sayfası, çizgi roman, tablo ve yazılı görseller kesilmez, zemin rengiyle çerçeveye sığdırılır (`sigdir`).

Kitap listelerinde her maddenin başına o baskının kapağı konur (`#kitap`): TR sayfasında Türkçe baskının, EN sayfasında İngilizce baskının. Kapak gözle doğrulanır.

Karttaki görsel kaydın `kapak` alanıdır. Yeni yazıda `kapak` boş bırakılmaz, yazı içine de açıklamalı (üzerine gelince okunan) görseller konur.

## Gravürler

- Sarı söz kartlarında gravür durur: tek kişinin sözleriyse portresi ve adı, birkaç kişininse konuyu anlatan sahne ve konunun adı.
- Bütün gravürlerin büyük boy asılları `_uretici/gravur/` içinde arşivlenir, var olan yeniden ürettirilmez.
- Yeni portre Gravür Galerisi'ne (`gravur-galerisi`) de eklenir, portreler doğum tarihine göre kendiliğinden dizilir. Etiket bağlantısı: [BOLUMLER](BOLUMLER.md) Etiketler.
