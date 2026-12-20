# TR ve EN sayfalarını eşleştirir (translationKey), dil seçici her sayfada karşı dile gitsin diye.
# Kullanım: python3 -I _uretici/ceviri.py SITE_DIR  (diğer üreticilerden sonra çalıştır)
import os, re, sys
SITE = sys.argv[1]
C = os.path.join(SITE, "content")
PAIRS = [("atiflar/index.md", "citations/index.md", "atiflar"), ("dersler/index.md", "courses/index.md", "dersler"),
         ("iletisim/index.md", "contact/index.md", "iletisim"), ("ozgecmis.md", "cv.md", "ozgecmis"),
         ("konusmalar.md", "talks.md", "konusmalar"), ("yayinlar/_index.md", "publications/_index.md", "yayinlar")]
for d in sorted(os.listdir(os.path.join(C, "tr/yayinlar"))):
    if os.path.isdir(os.path.join(C, "tr/yayinlar", d)) and os.path.isdir(os.path.join(C, "en/publications", d)):
        PAIRS.append((f"yayinlar/{d}/index.md", f"publications/{d}/index.md", f"yayin-{d}"))
def ekle(path, key):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"^translationKey:.*\n", "", s, flags=re.M)
    s = s.replace("---\n", f"---\ntranslationKey: {key}\n", 1)
    open(path, "w", encoding="utf-8").write(s)
n = 0
for tr, en, key in PAIRS:
    a, b = os.path.join(C, "tr", tr), os.path.join(C, "en", en)
    if os.path.exists(a) and os.path.exists(b):
        ekle(a, key); ekle(b, key); n += 1
    else:
        print("eşleşmedi:", tr, en)
print("eşleşen", n)
