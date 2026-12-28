# Atıflar sayfasındaki "En Çok Atıf Alan Çalışmalar" listesinin küçük portreleri. Zincire girmez, yeni portre eklenince bir kez çalıştırılır:
#   python3 -I _uretici/atif_portre.py $PWD
# Gravür arşivindeki (_uretici/gravur/<ad>.png) yüzü kareye keser, kâğıdı saydam yapar. Çıktı: static/simge/<ad>.webp
# gareth-matthews.webp buradan çıkmaz: gravürü henüz yok, UMass felsefe bölümündeki fotoğrafından bir kez elde edildi. Gravürü yapılınca YUZ listesine eklenir.
import os, sys
from PIL import Image
site = sys.argv[1]
BURA = os.path.dirname(os.path.abspath(__file__))
HEDEF = os.path.join(site, "static/simge")
os.makedirs(HEDEF, exist_ok=True)
# ad -> yüzün ortası (x, y) ve karenin kenarı, hepsi resmin genişliğine oranla
YUZ = {
    "platon": (.52, .49, .74),
    "herbert-marcuse": (.51, .48, .62),
    "axel-honneth": (.54, .37, .62),
    "niccolo-machiavelli": (.49, .36, .56),
    "jurgen-habermas": (.48, .48, .68),
    "georg-wilhelm-friedrich-hegel": (.49, .53, .66),
}
for ad, (x, y, k) in YUZ.items():
    g = Image.open(os.path.join(BURA, "gravur", ad + ".png")).convert("L")
    w = g.width
    g = g.crop(tuple(round(v * w) for v in (x - k / 2, y - k / 2, x + k / 2, y + k / 2))).resize((112, 112), Image.LANCZOS)
    sayim = g.histogram()
    kagit = max(range(180, 256), key=lambda t: sayim[t]) - 9
    son = Image.new("RGBA", g.size, (20, 24, 36, 0))
    son.putalpha(g.point([min(255, max(0, round((kagit - t) * 255 / (kagit - 50)))) for t in range(256)]))
    son.save(os.path.join(HEDEF, ad + ".webp"), quality=80, method=6)
    print(ad, os.path.getsize(os.path.join(HEDEF, ad + ".webp")), "bayt")
