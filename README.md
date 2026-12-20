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
- Atıf sayıları: `content/*/_index.md` içindeki stats bölümü
