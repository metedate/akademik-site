# Yayın sayfalarındaki başlık bandı için kapak görsellerini yayın PDF'lerinden (static/yayinlar ve static/en/publications) üretir.
# Kullanım: python3 -I _uretici/kapak.py SITE_DIR   (çıktı: assets/kapak/<slug>.jpg)
# Varsayılan: PDF'in son sayfası (dergi/kitap kapağı ya da katılım belgesi).
import os, sys, glob
import fitz
SITE = sys.argv[1]
ILK = {"deu-edebiyat-dergisi-2017-2019", "deu-edebiyat-dergisi-2020-2022", "edebiyatin-felsefi-yuzleri"}  # kapak ilk sayfada
SAYFA = {"normative-reconstruction-freedom": 3}  # kongre kitapçığının kapağı
YOK = {"platon-kadin", "pogge-rawls",  # kapak Drive ana klasördeki ayrı dosyadan elle eklendi
       "doktora-tezi-honneth", "yuksek-lisans-tezi-machiavelli", "lisans-tezi-devlet-toplum"}  # ciltli tez kapağının fotoğrafı (Mete'den)
os.makedirs(os.path.join(SITE, "assets/kapak"), exist_ok=True)
for f in sorted(glob.glob(os.path.join(SITE, "static/yayinlar/*/*.pdf")) + glob.glob(os.path.join(SITE, "static/en/publications/*/*.pdf"))):
    s = os.path.basename(f)[:-4]
    if s in YOK: continue
    d = fitz.open(f)
    pg = d[SAYFA[s]] if s in SAYFA else (d[0] if s in ILK else d[-1])
    z = 400 / pg.rect.width
    pg.get_pixmap(matrix=fitz.Matrix(z, z)).save(os.path.join(SITE, "assets/kapak", s + ".jpg"), jpg_quality=85)
