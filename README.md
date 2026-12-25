# metehanariturk.com

Mete Han Arıtürk'ün akademik web sitesi. Hugo Blox (Academic CV) ile kuruldu; Türkçe ana adreste, İngilizce /en/ altında.

## Cloudflare Pages ayarları

- Build command: `npm ci && hugo --gc --minify && npx pagefind --site public`
- Build output directory: `public`
- Environment variables: `HUGO_VERSION=0.162.0`, `NODE_VERSION=22`

Hugo modülleri `_vendor/` klasöründe hazır durur, derleme için Go gerekmez.

## Güncelleme

Çalışma kuralları [CLAUDE.md](CLAUDE.md) dosyasındadır. `main`'e gönderilen her şey yayına çıkar.

Üretilen sayfalar elle değiştirilmez. `_uretici` içindeki betik ya da veri değiştirilir, sonra zincirin tamamı bu sırayla depo kökünde çalıştırılır:

```sh
rm -rf _uretici/__pycache__; for x in gen iletisim dersler atiflar arsiv cv_detay ceviri meta; do python3 -I _uretici/$x.py $PWD; done
```

`gen` bütün `content` klasörünü silip yeniden kurar. `arsiv` adımı atlanırsa Açık Arşiv sayfaları silinmiş kalır. CV PDF'leri yalnız tarih yüzünden değiştiyse `git checkout static/cv` ile geri alınır.

- Yayınlar: `content/tr/yayinlar/` ve `content/en/publications/` (üretici: `_uretici/pubs.py`, `_uretici/gen.py`)
- Biyografi, deneyim, eğitim: `data/authors/me.yaml` (İngilizce), `data/tr/authors/me.yaml` (Türkçe)
- Atıflar sayfası: `_uretici/atiflar.py` (veri: `_uretici/atiflar_veri.py`, kaynak Atıf Takibi > 01 Tüm Atıflar).
- Açık Arşiv (`/acikarsiv/`, İngilizcesi `/en/openarchive/`): `_uretici/arsiv.py` (veri: `_uretici/arsiv_veri.json`, PDF'ler: `static/acikarsiv/KISA-AD/KISA-AD.pdf`). Yayınlara atıf yapan tezlerin sayfaları. Listede doktoralar üstte, yüksek lisanslar altta, her grupta en yeni başta. Yeni tez atıfı gelince buraya da eklenir. Yükleme izinleri Mete'dedir, ayrıca sorulmaz. Bağlantısı yalnız Atıflar ve Citations sayfalarının altındadır. Ana sayfaya, menüye, aramaya ve RSS'e girmez.
- Ayraç (`/ayrac/`, İngilizcesi `/en/bookmark/`): veri `_uretici/ayrac_veri.json`, uzun yazılar `_uretici/ayrac_yazi/KISA-AD.tr.md` ve `.en.md`, görseller `assets/ayrac/`, alanlar `_uretici/ayrac.py` başında yazılı. `arsiv.py` çalışınca üretilir. Liste boşken sayfa ve menü bağlantısı yayımlanmaz.
- Dersler sayfası: `_uretici/dersler.py`
- Sinema (`/sinema/`, İngilizcesi `/en/cinema/`): zincirin dışındadır. Adımlar [_uretici/SINEMA.md](_uretici/SINEMA.md) dosyasında, eksik afişleri `python3 -I _uretici/sinema_afis.py` indirir.
- Ana sayfadaki atıf sayıları: `_uretici/gen.py` içindeki stats bölümü

## Ders notları (kodlu doğrulama)

Sistem Mete açana kadar bekler.

- `functions/api/kod.js` öğrencinin @usr.aku.edu.tr adresine 6 haneli kod gönderir (Resend, notlar@metehanariturk.com).
- `functions/api/dogrula.js` kodu doğrular ve `NOTLAR` ortam değişkenindeki bağlantıları döndürür.
- Cloudflare Pages ortam değişkenleri (Production ve Preview): `RESEND_API_KEY` (Secret), `NOTLAR` (Secret, ders koduna göre JSON: `{"FEL207": "https://...", "FEL423": [{"ad": "1. Hafta", "url": "https://..."}]}`).
- Kod depolanmaz; HMAC ile 10 dakikalık dilimlere bağlıdır.
