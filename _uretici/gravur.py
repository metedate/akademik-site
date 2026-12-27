# Gravür arşivinden (_uretici/gravur/<ad>.png) sitede kullanılan saydam görselleri üretir. Zincire girmez, yeni gravür eklenince bir kez çalıştırılır:
#   python3 -I _uretici/gravur.py $PWD
# Arşivdeki dosyalar büyük boy asıllardır, değiştirilmez. Yalnız mürekkep alınır, kâğıt saydam olur, böylece aynı gravür her zemin renginde durur.
# Boş kenarlar kesilir. Çıktı: assets/ayrac/gravur/<ad>.webp
import os, sys, glob
from PIL import Image, ImageFilter
site = sys.argv[1]
BURA = os.path.dirname(os.path.abspath(__file__))
HEDEF = os.path.join(site, "assets/ayrac/gravur")
os.makedirs(HEDEF, exist_ok=True)
for f in sorted(glob.glob(os.path.join(BURA, "gravur", "*.png"))):
    g = Image.open(f).convert("L")
    # Kâğıdın tonu: en sık görülen açık gri. Onun biraz altı saydam, en koyu ton tam mürekkep
    sayim = g.histogram()
    kagit = max(range(180, 256), key=lambda t: sayim[t]) - 9
    murekkep = g.point([min(255, max(0, round((kagit - t) * 255 / (kagit - 28)))) for t in range(256)])
    # Kâğıt dokusundaki tek tük nokta kutuyu genişletmesin diye bulanık kopyadan ölçülür
    kutu = murekkep.resize((g.width // 4, g.height // 4)).filter(ImageFilter.GaussianBlur(4)).point(lambda t: 255 if t > 7 else 0).getbbox()
    x0, y0, x1, y1 = (4 * v for v in kutu)
    m = murekkep.crop((max(0, x0 - 6), max(0, y0 - 6), min(g.width, x1 + 6), min(g.height, y1 + 6)))
    m.thumbnail((900, 1100), Image.LANCZOS)
    son = Image.new("RGBA", m.size, (33, 27, 18, 0))
    son.putalpha(m)
    ad = os.path.splitext(os.path.basename(f))[0]
    son.save(os.path.join(HEDEF, ad + ".webp"), quality=82, alpha_quality=88, method=6)
    print(ad, m.size, os.path.getsize(os.path.join(HEDEF, ad + ".webp")) // 1024, "KB")
