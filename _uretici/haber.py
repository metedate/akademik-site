# Ana sayfanın sonundaki "Güncel" kartları: son makale (dergi kapağı), son konuşma (fotoğraf), son bildiri.
# Hepsi pubs.py ile talks_*.md'den kendiliğinden seçilir; elle kayıt gerekmez.
import os
import etkinlik
from pubs import PUBS
KAPAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "kapak")
L = {"tr": dict(makale="Son Makale", konusma="Son Konuşma", bildiri="Son Bildiri", on="/yayinlar/"),
     "en": dict(makale="Latest Article", konusma="Latest Talk", bildiri="Latest Conference Paper", on="/en/publications/")}

def yayin(lang, cat):
    p = max((p for p in PUBS if p["cat"] == cat and os.path.exists(os.path.join(KAPAK, p["slug"] + ".jpg"))), key=lambda p: p["date"])
    yer = p.get("venue_en", p["venue"]) if lang == "en" else p["venue"]
    return dict(foto=f"kapak/{p['slug']}.jpg", kirp="", kapak=True, baslik=p.get("title_" + lang, p.get("title")),
                etkinlik=yer, tarih=f"{L[lang][cat]} · {p['date'][:4]}", url=L[lang]["on"] + p["slug"] + "/")

def kartlar(lang):
    k = dict(next(k for k in etkinlik.kartlar(lang) if "/event" in k["url"] or "/etkinlik/" in k["url"]))
    k["tarih"] = f"{L[lang]['konusma']} · {k['tarih']}"
    return [yayin(lang, "makale"), k, yayin(lang, "bildiri")]
