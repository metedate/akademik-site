# Kalıcı kurallar

- Üretilen her belge (PDF, Word, sunum çıktısı) **A4** olur (210 × 297 mm). ABD "letter" boyutu asla kullanılmaz; pandoc ve LibreOffice varsayılan olarak letter verebilir, çıktıyı `pdfinfo` ile denetle. Yayınevlerinin ve dergilerin özgün PDF'lerinde görünen içerik ve sayfa boyutu değiştirilmez. Yalnız gizli yazar ve başlık bilgisi düzeltilebilir, dosya boyutu küçültülebilir, taranmış sayfalara aranabilir metin eklenebilir (Google Akademik için her PDF 5 MB'ın altında kalır).
- Amartya Sen bildirisi hiçbir yere konmaz.
- 2012 lisans tezinin bilgileri (künye, danışman, özet) sitede durur; içeriği (tez metni, PDF) konmaz. Kaydın kaldırılması yeniden sorulmaz.
- Model önerisi iki yönlüdür. Büyük yapısal değişiklik, yeni bir sistem (ör. ders notları), üretici betiklerde kapsamlı iş ya da iki denemede çözülmeyen hata gelirse başlamadan önce Opus’a geçmeyi öner. Güçlü model açıkken iş basitse (görünüm, sıralama, simge, metin düzeltme) Sonnet’in yeteceğini söyle. Uygun model açıksa bir şey söyleme.
- Biyografi yalnız `_uretici/biyografi.md` dosyasındaki Türkçe ve İngilizce metindir; sitede, akademik profillerde ve istenen her yerde sözcüğü değiştirilmeden bu kullanılır. Metin değişirse `data/tr/authors/me.yaml` ve `data/authors/me.yaml` da güncellenir.

## Sinema / Cinema

Bu sayfada çalışmadan önce [SİNEMA bakım kılavuzunu](_uretici/SINEMA.md) oku ve `python3 _uretici/sinema_guncelle.py` çalıştır. Özetler ve elle düzeltilmiş adlar IMDb kimliği üzerinden korunur. Tam kişisel döküm depoya konmaz.
