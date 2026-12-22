# Davetli konuşma ve etkinlik sayfaları (TR /etkinlik/<ad>/, EN /en/event/<ad>/). Metin talks_*.md dosyasından,
# afiş assets/etkinlik/<ad>.jpg dosyasından gelir; görsel yoksa sayfa afişsiz üretilir. gen.py çağırır.
import os, re, json, shutil
from etkinlik_ozet import OZET
BURA = os.path.dirname(os.path.abspath(__file__))
BELGE = {"cocuk-ve-toplum"}  # afiş yerine katılım belgesi
# talks_*.md ile aynı sırada: (ad, konu/üst etkinlik tr, en, yer tr, en)
KAYIT = [
 ("cocuk-ve-toplum", "", "", "", ""),
 ("p4c-ile-dusunen-siniflar", "", "", "", ""),
 ("mutlak-otekiden-trajik-oncuye", "", "", "MSGSÜ Bomonti Konferans Salonu", "MSGSÜ Bomonti Conference Hall"),
 ("toplum-sozlesmesi-kurami", "", "", "Erdal Akar Konferans Salonu", "Erdal Akar Conference Hall"),
 ("yapay-zeka-etik-felsefe", "Panel: Yapay Zekâ ile Değişen Etik Değerlerimiz", "Panel: Our Ethical Values Changing with Artificial Intelligence", "Konferans Salonu, Balçova, İzmir", "Conference Hall, Balçova, Izmir"),
 ("felsefede-yeni-yaklasimlar", "", "", "Çevrimiçi", "Online"),
 ("teknoloji-felsefesi", "", "", "Çevrimiçi", "Online"),
 ("social-media-democracy-technology", "Panel: Political Use and Abuse of Social Media", "Panel: Political Use and Abuse of Social Media", "", ""),
 ("antikcagdan-gunumuze-politika-felsefesi", "", "", "Çevrimiçi", "Online"),
 ("toplumsal-patolojiler-taninma", "Tanıma ve Tanınma: Ben ve Öteki", "Recognizing and Being Recognized: The Self and the Other", "Gençlik Tiyatrosu, Kültürpark, İzmir", "Gençlik Tiyatrosu, Kültürpark, Izmir"),
 ("nowheresville-adalet", "", "", "Karşıyaka, İzmir", "Karşıyaka, Izmir"),
 ("hegelian-roots-batumi", "", "", "", ""),
 ("honneth-hegelci-kokenler", "", "", "", ""),
 ("oznelerarasilik-honneth", "Özne Meselesi", "The Question of the Subject", "", ""),
 ("hayata-felsefeyle-bakmak", "Dünya Felsefe Günü Etkinliği", "World Philosophy Day Event", "Konferans Salonu", "Conference Hall"),
 ("insan-haklari-bildirgesi", "İnsan Hakları Günü", "Human Rights Day", "Çok Amaçlı Salon", "Multipurpose Hall"),
 ("machiavelli-guvenlik-ozgurluk", "", "", "Aeneas Butik Otel, Altınoluk", "Aeneas Butik Otel, Altınoluk"),
 ("meslek-etigi", "", "", "Toplantı Salonu, İzmir", "Meeting Hall, Izmir"),
 ("omelas", "", "", "İzmir Özel Çamlaraltı Koleji", "İzmir Özel Çamlaraltı College"),
 ("machiavelli-virtu", "", "", "Felsefe Bölümü Seminer Odası, Tınaztepe Yerleşkesi", "Department Seminar Room, Tınaztepe Campus"),
]
AY = {a: i + 1 for d in ("Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık",
      "January February March April May June July August September October November December") for i, a in enumerate(d.split())}
L = {"tr": dict(sec="etkinlik", on="/etkinlik/", ad="Davetli Konuşmalar & Etkinlikler", ust="/yayinlar/#konusmalar", ozet="Özet"),
     "en": dict(sec="event", on="/en/event/", ad="Invited Talks & Events", ust="/en/publications/#konusmalar", ozet="Summary")}

def oku(lang):
    t = open(os.path.join(BURA, f"talks_{lang}.md"), encoding="utf-8").read()
    ham = [l for l in t.splitlines() if l.startswith("- ")]
    assert len(ham) == len(KAYIT), "talks_%s.md ile KAYIT sayısı farklı" % lang
    out = []
    for l, k in zip(ham, KAYIT):
        m = re.match(r"- \*\*(\d{4})\*\* (.+?)\. (.+), ((?:\d+–)?(\d+) (\S+) (\d{4}))\.$", l)
        yil, baslik, etkinlik, tarih, g, ay, y = m.groups()
        out.append(dict(ad=k[0], yil=yil, baslik=baslik, etkinlik=etkinlik, tarih=tarih, iso=f"{y}-{AY[ay]:02d}-{int(g):02d}",
                        konu=k[1 if lang == "tr" else 2], yer=k[3 if lang == "tr" else 4]))
    return out

# Fotoğraflı etkinlikler kartla gösterilir: assets/etkinlik/kareler/<ad>/ içinde fotoğraf varsa etkinlik kendiliğinden karta geçer.
# (fotoğraf, kırpma): kırpma boşsa ortadan; "Bottom" gibi yön ya da önce alınacak parça ("1000x600 Right"). Burada yoksa ilk fotoğraf kullanılır.
FOTO = {
 "p4c-ile-dusunen-siniflar": ("2-2", "Bottom"), "mutlak-otekiden-trajik-oncuye": ("3-2", "720x432 TopLeft"), "yapay-zeka-etik-felsefe": ("1-2", "Bottom"),
 "hayata-felsefeyle-bakmak": ("1-1", "1100x900 TopRight"), "insan-haklari-bildirgesi": ("2-2", ""), "machiavelli-guvenlik-ozgurluk": ("1-2", ""),
 "meslek-etigi": ("1-3", "1250x750 Right"), "omelas": ("1-1", ""), "normative-reconstruction-freedom": ("1-1", ""),
}
# Fotoğrafı olan kongre bildirileri: Bildiriler listesinde de durur, kartı yayın sayfasına gider
BILDIRI = [dict(ad="normative-reconstruction-freedom", iso="2024-10-02",
  tr=("The Normative Reconstruction of Freedom: Honneth's Dialogue with Hegel on the Ethical State", "35. Uluslararası Hegel Kongresi, International Hegel Society, Tiflis, Gürcistan", "2024 · Kongre Bildirisi", "/yayinlar/"),
  en=("The Normative Reconstruction of Freedom: Honneth's Dialogue with Hegel on the Ethical State", "35th International Hegel Congress, International Hegel Society, Tbilisi, Georgia", "2024 · Conference Paper", "/en/publications/"))]
KARE = os.path.join(BURA, "..", "assets", "etkinlik", "kareler")
def foto(ad):
    d = os.path.join(KARE, ad)
    var = sorted(f for f in os.listdir(d) if f.endswith(".jpg")) if os.path.isdir(d) else []
    if not var: return None
    f, kirp = FOTO.get(ad, (var[0][:-4], ""))
    assert f + ".jpg" in var, f"{ad}: {f}.jpg yok"
    return f"etkinlik/kareler/{ad}/{f}.jpg", kirp

def kartlar(lang):
    x = L[lang]; out = []
    for e in oku(lang):
        if foto(e["ad"]):
            out.append((e["iso"], e["ad"], e["baslik"], e["etkinlik"], " ".join(e["tarih"].split()[-2:]), x["on"] + e["ad"] + "/"))
    for b in BILDIRI:
        baslik, etk, tarih, on = b[lang]
        out.append((b["iso"], b["ad"], baslik, etk, tarih, on + b["ad"] + "/"))
    r = []
    for _, ad, baslik, etk, tarih, url in sorted(out, reverse=True):
        f, kirp = foto(ad); r.append(dict(foto=f, kirp=kirp, baslik=baslik, etkinlik=etk, tarih=tarih, url=url))
    return r

# Kartlardaki tarih yanına yazılan etkinlik türü (yalnız Akademik Faaliyetler; kongre bildirisinde tür zaten yazılı)
TUR = {"p4c-ile-dusunen-siniflar": ("Seminer", "Seminar"), "mutlak-otekiden-trajik-oncuye": ("Davetli Konuşma", "Invited Talk"),
       "yapay-zeka-etik-felsefe": ("Panel", "Panel"), "hayata-felsefeyle-bakmak": ("Konuşma", "Talk"), "insan-haklari-bildirgesi": ("Çalıştay", "Workshop"),
       "machiavelli-guvenlik-ozgurluk": ("Konuşma", "Talk"), "meslek-etigi": ("Seminer", "Seminar"), "omelas": ("Konuşma", "Talk")}
def turlu_kartlar(lang):
    r = kartlar(lang)
    for k in r:
        ad = k["url"].rstrip("/").rsplit("/", 1)[1]
        if ad in TUR: k["tarih"] += " · " + TUR[ad][0 if lang == "tr" else 1]
    return r

def liste(lang):
    x = L[lang]
    return [f"- **{e['yil']}** [{e['baslik']}]({x['on'] + e['ad']}/). {e['etkinlik']}, {e['tarih']}." for e in oku(lang) if not foto(e["ad"])]

def sayfalar(site, lang):
    x = L[lang]; kok = os.path.join(site, "content", lang, x["sec"]); j = lambda s: json.dumps(s, ensure_ascii=False)
    shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
    open(os.path.join(kok, "_index.md"), "w", encoding="utf-8").write(
        f"---\ntitle: {j(x['ad'])}\nkirinti: {j(x['ust'])}\nbuild:\n  render: never\n  list: never\n---\n")
    assert set(OZET) == {k[0] for k in KAYIT}, "etkinlik_ozet.py ile KAYIT aynı etkinlikleri içermiyor"
    for e, tr in zip(oku(lang), oku("tr")):
        oz = OZET[e["ad"]][0 if lang == "tr" else 1].strip()
        ozgun = tr["baslik"] if tr["baslik"] != e["baslik"] else ""  # İngilizce sayfada konuşmanın özgün (Türkçe) adı
        d = os.path.join(kok, e["ad"]); os.makedirs(d)
        ac = " ".join(oz.split("\n\n")[0].split())
        if len(ac) > 158: ac = ac[:158].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
        with open(os.path.join(d, "index.md"), "w", encoding="utf-8") as f:
            f.write(f"---\ntitle: {j(e['baslik'])}\ndescription: {j(ac)}\ntranslationKey: etkinlik-{e['ad']}\ntype: etkinlik\ndate: {e['iso']}\n"
                    f"show_date: false\nreading_time: false\nshare: false\netkinlik: {j(e['etkinlik'])}\ntarih: {j(e['tarih'])}\nkonu: {j(e['konu'])}\nyer: {j(e['yer'])}\n"
                    f"kartli: {str(bool(foto(e['ad']))).lower()}\nbelge: {str(e['ad'] in BELGE).lower()}\nozgun: {j(ozgun)}\n---\n\n{oz}\n")
