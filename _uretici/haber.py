# Ana sayfanın sonundaki "Güncel" kartları: son iki makale (dergi kapağı), son iki konuşma (fotoğraf), son iki bildiri.
# Hepsi pubs.py ile talks_*.md'den kendiliğinden seçilir; elle kayıt gerekmez.
import os
import etkinlik
from pubs import PUBS
KAPAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "kapak")
L = {"tr": dict(makale="Makale", konusma="Konuşma", bildiri="Bildiri", on="/yayinlar/"),
     "en": dict(makale="Article", konusma="Talk", bildiri="Conference Paper", on="/en/publications/")}

def yayinlar(lang, cat):
    liste = sorted((p for p in PUBS if p["cat"] == cat and os.path.exists(os.path.join(KAPAK, p["slug"] + ".jpg"))), key=lambda p: p["date"], reverse=True)[:2]
    return [dict(foto=f"kapak/{p['slug']}.jpg", kirp="", kapak=True, dil=lang, belge=cat == "bildiri", baslik=p.get("title_" + lang, p.get("title")),
                 etkinlik=p.get("venue_en", p["venue"]) if lang == "en" else p["venue"],
                 tarih=f"{L[lang][cat]} · {p['date'][:4]}", url=L[lang]["on"] + p["slug"] + "/") for p in liste]

def kartlar(lang):
    # İki sıra: her sırada bir makale, bir konuşma, bir bildiri (ilk sıra en yeniler)
    konusma = [dict(k) for k in etkinlik.kartlar(lang) if "/event/" in k["url"] or "/etkinlik/" in k["url"]][:2]
    for k in konusma:
        k["tarih"] = f"{L[lang]['konusma']} · {k['tarih']}"
    return [k for sira in zip(yayinlar(lang, "makale"), konusma, yayinlar(lang, "bildiri")) for k in sira]
