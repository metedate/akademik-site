# Yayın sayfalarındaki başlık bandı için kapak görsellerini yayın PDF'lerinden (static/yayinlar ve static/en/publications) üretir.
# Kullanım: python3 -I _uretici/kapak.py SITE_DIR   (çıktı: assets/kapak/<slug>.jpg)
# Varsayılan: PDF'in son sayfası (dergi/kitap kapağı ya da katılım belgesi).
import os, sys, glob
import fitz
SITE = sys.argv[1]
ILK = {"deu-edebiyat-dergisi-2017-2019", "deu-edebiyat-dergisi-2020-2022", "edebiyatin-felsefi-yuzleri"}  # kapak ilk sayfada
SAYFA = {"normative-reconstruction-freedom": 2}  # katılım belgesi üçüncü sayfada
# Bildirilerde katılım belgesinin yanında gösterilen kongre kitabı kapağı: PDF'teki sayfası (0'dan sayılır), çıktı assets/kongre-kitabi/<slug>.jpg
# Gerçek afişi olan bildiriler (assets/afis/<slug>.jpg) burada yok. Mete (25 Aralık 2026) şu bildirilerde yalnız katılım belgesi istedi, eklenmez:
# machine-ethics-utilitarianism, toplum-sozlesmesi-leviathan, eros-thanatos-state, honneth-taninma-ugruna-mucadele, machiavelli-prens-soylevler
KITAP = {"bilimsel-devrimler-politik-devrimler": 4, "normative-reconstruction-freedom": 3, "honneth-taninma-kavrami-2018": 4}
YOK = {"platon-kadin", "pogge-rawls",  # kapak Drive ana klasördeki ayrı dosyadan elle eklendi
       "doktora-tezi-honneth", "yuksek-lisans-tezi-machiavelli", "lisans-tezi-devlet-toplum"}  # ciltli tez kapağının fotoğrafı (Mete'den)
KIRP = {"normative-reconstruction-freedom": (.107, .069, .920, .937)}  # kitap kapağının çevresindeki beyaz boşluk (sayfa oranı: sol, üst, sağ, alt)
def kaydet(pg, klasor, s, en, kirp=(0, 0, 1, 1)):
    w, h = pg.rect.width, pg.rect.height; alan = fitz.Rect(kirp[0] * w, kirp[1] * h, kirp[2] * w, kirp[3] * h)
    z = en / alan.width
    pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=alan).save(os.path.join(SITE, "assets", klasor, s + ".jpg"), jpg_quality=85)
for k in ("kapak", "kongre-kitabi"): os.makedirs(os.path.join(SITE, "assets", k), exist_ok=True)
for f in sorted(glob.glob(os.path.join(SITE, "static/yayinlar/*/*.pdf")) + glob.glob(os.path.join(SITE, "static/en/publications/*/*.pdf"))):
    s = os.path.basename(f)[:-4]
    if s in YOK: continue
    d = fitz.open(f)
    pg = d[SAYFA[s]] if s in SAYFA else (d[0] if s in ILK else d[-1])
    kaydet(pg, "kapak", s, 400)
    if s in KITAP: kaydet(d[KITAP[s]], "kongre-kitabi", s, 800, KIRP.get(s, (0, 0, 1, 1)))
