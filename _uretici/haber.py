# Ana sayfada Eğitim'in altındaki "Öne Çıkan Çalışmalar" kartları. Kayıtları ve sırasını Mete seçer (25 Aralık 2026), yeni yayın kendiliğinden girmez.
# Değiştirmek için SECIM'i düzenle: pubs.py'deki slug ya da etkinlik.py'deki etkinlik adı. Künye bilgileri oradan gelir.
import os
import etkinlik
from pubs import PUBS
KAPAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "kapak")
L = {"tr": dict(makale="Makale", konusma="Konuşma", bildiri="Bildiri", on="/yayinlar/"),
     "en": dict(makale="Article", konusma="Talk", bildiri="Conference Paper", on="/en/publications/")}
SECIM = ["wmde-omelas", "p4c-ile-dusunen-siniflar", "elestirel-teori-zorunlu-goc",
         "marcuse-mefisto", "bauer-marx-emancipation", "rousseau-ozgurlugun-boyutlari",
         "normative-reconstruction-freedom", "yapay-zeka-etik-felsefe", "social-media-democracy-technology"]

def yayin(lang, p):
    return dict(foto=f"kapak/{p['slug']}.jpg", kirp="", kapak=True, dil=lang, belge=p["cat"] == "bildiri", baslik=p.get("title_" + lang, p.get("title")),
                etkinlik=p.get("venue_en", p["venue"]) if lang == "en" else p["venue"],
                tarih=f"{L[lang][p['cat']]} · {p['date'][:4]}", url=L[lang]["on"] + p["slug"] + "/")

def kartlar(lang):
    # Fotoğrafı olan etkinlik ve bildiri fotoğrafıyla, fotoğrafsız etkinlik afişiyle, öteki yayınlar kapağıyla gösterilir
    yayinlar = {p["slug"]: p for p in PUBS}
    etkinlikler = {e["ad"]: e for e in etkinlik.oku(lang)}
    konusmalar = {k["url"].rstrip("/").rsplit("/", 1)[1]: k for k in etkinlik.kartlar(lang)}
    r = []
    for ad in SECIM:
        if ad in konusmalar:
            k = dict(konusmalar[ad])
            k["tarih"] = f"{L[lang]['bildiri']} · {yayinlar[ad]['date'][:4]}" if ad in yayinlar else f"{L[lang]['konusma']} · {k['tarih']}"
            r.append(k)
        elif ad in yayinlar:
            assert os.path.exists(os.path.join(KAPAK, ad + ".jpg")), f"Öne Çıkan Çalışmalar: {ad} için kapak yok"
            r.append(yayin(lang, yayinlar[ad]))
        else:
            e = etkinlikler[ad]
            r.append(dict(foto=f"etkinlik/{ad}.jpg", kirp="", kapak=True, dil=lang, belge=False, baslik=e["baslik"], etkinlik=e["etkinlik"],
                          tarih=f"{L[lang]['konusma']} · {' '.join(e['tarih'].split()[-2:])}", url=etkinlik.L[lang]["on"] + ad + "/"))
    return r
