# Çalışma kuralları

1. Her görevden önce `CLAUDE.md` dosyasını oku. Görev ilgili bölümleri kapsıyorsa `_uretici/AYRAC.md` ve `_uretici/BOLUMLER.md` dosyalarını da oku.
2. Üretilen sayfaları elle değiştirme. `_uretici` içindeki betikleri düzenle ve üretim zincirinin tamamını çalıştır.
3. Her iş için ayrı bir dal aç. Siteyi derle ve doğrula. Göndermeden önce `origin/main` üzerindeki değişiklikleri al. `_uretici/tarih.json` çakışırsa `origin/main` sürümünü kullan ve üretim zincirini yeniden çalıştır.
4. Kullanıcı onayı olmadan tasarımı, kart boyunu (sabit 3:2), renkleri veya sayfa düzenini değiştirme. Tüm düz yazılar masaüstünde ve mobilde iki yana yaslı ve hecelemeli kalsın.
5. Yeni yazıları ve görsel değişiklikleri yayından önce Türkçe ve İngilizce ekran görüntüleriyle göster. Yalnızca `pages.dev` bağlantısı paylaşmakla yetinme. Canlı sitede Türkçe sürümü `/?tr` ile denetle.
6. Yayından sonra `python3 -I _uretici/indexnow.py` komutunu çalıştır.
7. Depoya gizli anahtar, parola, kişisel belge veya altyazı dosyası ekleme.
