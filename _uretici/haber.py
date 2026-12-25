# Ana sayfanın sonundaki "Öne Çıkanlar" kartları. Kayıtları ve sırasını Mete seçer (25 Aralık 2026), yeni yayın kendiliğinden girmez.
# Değiştirmek için SECIM'i düzenle: pubs.py'deki slug ya da etkinlik.py'deki etkinlik adı. Künye bilgileri oradan gelir.
# SECIM ve AKIS_DISI dışında kalan bütün çalışma ve etkinlikler sayfa aşağı kaydırıldıkça, yeniden eskiye doğru eklenir (kalan()).
# Her iki sıra çalışmadan sonra bir sıra Ayraç gelir (layouts/_partials/ana-akis.html). İlk sıradaki iki parçayı AYRAC_ILK belirler.
import os
import etkinlik
from pubs import PUBS
KAPAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "kapak")
L = {"tr": dict(makale="Makale", konusma="Konuşma", bildiri="Bildiri", bolum="Kitap Bölümü", editorluk="Editörlük", ceviri="Çeviri", tez="Tez", on="/yayinlar/"),
     "en": dict(makale="Article", konusma="Talk", bildiri="Conference Paper", bolum="Book Chapter", editorluk="Editorial Work", ceviri="Translation", tez="Thesis", on="/en/publications/")}
TUR = {"klu-ansiklopedi-maddeleri": dict(tr="Ansiklopedi Maddeleri", en="Encyclopedia Entries")}
SECIM = ["wmde-omelas", "p4c-ile-dusunen-siniflar", "marcuse-mefisto",
         "normative-reconstruction-freedom", "yapay-zeka-etik-felsefe", "social-media-democracy-technology",
         "elestirel-teori-zorunlu-goc", "bauer-marx-emancipation", "rousseau-ozgurlugun-boyutlari"]

# Mete'nin ana sayfada istemediği çalışmalar (25 Aralık 2026): ana sayfa akışına girmez, Yayınlar listesinde ve kendi sayfalarında durur
AKIS_DISI = {"machine-ethics-utilitarianism", "toplum-sozlesmesi-leviathan", "eros-thanatos-state",
             "machiavelli-prens-soylevler", "honneth-taninma-ugruna-mucadele", "bilimsel-devrimler-politik-devrimler",
             "foucault-kendilik-kaygisi", "hoover-machiavelli-mansfield"}
# Dikey karta sığarken fotoğrafın hangi yanı kalsın (CSS object-position). Yazılmayan ortadan kırpılır
ODAK = {"yapay-zeka-etik-felsefe": "0% 50%"}
AYRAC_ILK = ["aristoteles-okulu", "ilk-satirlar-omelas"]

def yayin(lang, p):
    yer = (p.get("venue_en") if lang == "en" else p.get("venue_tr")) or p.get("venue") or (p.get("book_en") if lang == "en" else None) or p["book"]
    return dict(foto=f"kapak/{p['slug']}.jpg", kirp="", kapak=True, dil=lang, belge=p["cat"] == "bildiri", baslik=p.get("title_" + lang, p.get("title")),
                etkinlik=yer, tarih=f"{TUR.get(p['slug'], {}).get(lang, L[lang][p['cat']])} · {p['date'][:4]}", url=L[lang]["on"] + p["slug"] + "/")

def kartlar(lang, secim=SECIM):
    # Fotoğrafı olan etkinlik ve bildiri fotoğrafıyla, fotoğrafsız etkinlik afişiyle, öteki yayınlar kapağıyla gösterilir
    yayinlar = {p["slug"]: p for p in PUBS}
    etkinlikler = {e["ad"]: e for e in etkinlik.oku(lang)}
    konusmalar = {k["url"].rstrip("/").rsplit("/", 1)[1]: k for k in etkinlik.kartlar(lang)}
    r = []
    for ad in secim:
        if ad in konusmalar:
            k = dict(konusmalar[ad])
            if ad in ODAK: k["odak"] = ODAK[ad]
            k["tarih"] = f"{L[lang]['bildiri']} · {yayinlar[ad]['date'][:4]}" if ad in yayinlar else f"{L[lang]['konusma']} · {k['tarih']}"
            r.append(k)
        elif ad in yayinlar:
            assert os.path.exists(os.path.join(KAPAK, ad + ".jpg")), f"Öne Çıkanlar: {ad} için kapak yok"
            r.append(yayin(lang, yayinlar[ad]))
        else:
            e = etkinlikler[ad]
            r.append(dict(foto=f"etkinlik/{ad}.jpg", kirp="", kapak=True, dil=lang, belge=False, baslik=e["baslik"], etkinlik=e["etkinlik"],
                          tarih=f"{L[lang]['konusma']} · {' '.join(e['tarih'].split()[-2:])}", url=etkinlik.L[lang]["on"] + ad + "/"))
    return r

def kalan(lang):
    tarih = {e["ad"]: e["iso"] for e in etkinlik.oku(lang)} | {p["slug"]: p["date"] for p in PUBS}
    return kartlar(lang, sorted((ad for ad in tarih if ad not in SECIM and ad not in AKIS_DISI), key=tarih.get, reverse=True))
