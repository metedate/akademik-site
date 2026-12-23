# metehanariturk.com

Mete Han Arıtürk'ün akademik web sitesi. Hugo Blox (Academic CV) ile kuruldu; Türkçe ana adreste, İngilizce /en/ altında.

## Cloudflare Pages ayarları

- Build command: `npm ci && hugo --gc --minify && npx pagefind --site public`
- Build output directory: `public`
- Environment variables: `HUGO_VERSION=0.162.0`, `NODE_VERSION=22`

Hugo modülleri `_vendor/` klasöründe hazır durur, derleme için Go gerekmez.

## Güncelleme

- Yayınlar: `content/tr/yayinlar/` ve `content/en/publications/` (üretici: `_uretici/pubs.py`, `_uretici/gen.py`)
- Biyografi, deneyim, eğitim: `data/authors/me.yaml` (İngilizce), `data/tr/authors/me.yaml` (Türkçe)
- Atıflar sayfası: `python3 -I _uretici/atiflar.py .` (veri: `_uretici/atiflar_veri.py`, kaynak Atıf Takibi > 01 Tüm Atıflar). `gen.py` içeriği yeniden ürettiğinde bunu da çalıştır.
- Açık Arşiv (`/acikarsiv/`, İngilizcesi `/en/openarchive/`): `python3 -I _uretici/arsiv.py .` (veri: `_uretici/arsiv_veri.json`, PDF'ler: `static/acikarsiv/KISA-AD/KISA-AD.pdf`). Yayınlara atıf yapan tezlerin, yazarı tam metin için yazılı izin verenlerin sayfaları. Bağlantısı yalnız Atıflar ve Citations sayfalarının altındadır. Ana sayfaya, menüye, aramaya ve RSS'e girmez.
- Ayraç (`/ayrac/`, İngilizcesi `/en/bookmark/`): veri `_uretici/ayrac_veri.json`, görseller `assets/ayrac/`, alanlar `_uretici/ayrac.py` başında yazılı. `arsiv.py` çalışınca üretilir. Liste boşken sayfa ve menü bağlantısı yayımlanmaz.
- Dersler sayfası: `python3 -I _uretici/dersler.py .`
- Atıf sayıları: `content/*/_index.md` içindeki stats bölümü

## Ders notları (kodlu doğrulama)

- `functions/api/kod.js` öğrencinin @usr.aku.edu.tr adresine 6 haneli kod gönderir (Resend, notlar@metehanariturk.com).
- `functions/api/dogrula.js` kodu doğrular ve `NOTLAR` ortam değişkenindeki bağlantıları döndürür.
- Cloudflare Pages ortam değişkenleri (Production ve Preview): `RESEND_API_KEY` (Secret), `NOTLAR` (Text, JSON: `[{"ders": "...", "url": "..."}]`).
- Kod depolanmaz; HMAC ile 10 dakikalık dilimlere bağlıdır.
