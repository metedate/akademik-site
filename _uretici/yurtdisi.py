# Yurt dışı deneyimlerinin fotoğraflı sayfaları (TR /yurt-disi/<ad>/, EN /en/abroad/<ad>/). gen.py çağırır, görünümü layouts/yurtdisi/single.html verir.
# Yeni sayfa: SAYFALAR'a kayıt eklenir, fotoğraflar assets/yurtdisi/ içine konur (yönü düzeltilmiş, konum bilgisi silinmiş, uzun kenar en çok 2000 piksel).
#   "satir": faaliyet_veri.py YURTDISI satırında geçen, o deneyime özgü söz. Akademik Faaliyetler'deki satır bu sözden bulunup sayfaya bağlanır.
#   "kareler": satır satır fotoğraflar. Aynı satırdakiler yan yana ve eşit boyda durur. Yatay 3:2, dikey 2:3 kırpılır.
#   Her fotoğraf: (dosya, kırpma yönü, sözlü karşılığı, üzerine gelince ya da telefonda "i" düğmesiyle çıkan not). Kırpma boşsa ortadan.
# Notlarda yalnız dayanağı olan bilgi yazılır (dosya tarihi, program, yazıt, Mete'nin söylediği). Kişi adı yüzden tahmin edilmez.
import os, json, shutil
L = {"tr": dict(sec="yurt-disi", on="/yurt-disi/", ad="Yurt Dışı Akademik Faaliyetler", ust="/yayinlar/#yurtdisi"),
     "en": dict(sec="abroad", on="/en/abroad/", ad="Academic Activities Abroad", ust="/en/publications/#yurtdisi")}
SAYFALAR = [
 {"id": "leuven-2015", "tarih": "2015-05-27", "satir": {"tr": "Immunity and Modernity: Picturing Threat and Protection Konferansı, KU Leuven, Belçika", "en": "Immunity and Modernity: Picturing Threat and Protection Conference, KU Leuven, Belgium"},
  "tr": {"baslik": "KU Leuven: Immunity and Modernity Konferansı", "alt": "Leuven, Belçika, 27–29 Mayıs 2015",
   "kunye": [["Etkinlik", "Immunity and Modernity: Picturing Threat and Protection"], ["Katılım", "Misafir Araştırmacı"], ["Yer", "KU Leuven, Edebiyat Fakültesi ve Felsefe Enstitüsü"], ["Davetli Konuşmacılar", "Roberto Esposito, Bracha L. Ettinger, Johannes Türk, Arne De Boever"]],
   "metin": """2015 yılının Mayıs ayında misafir araştırmacı olarak KU Leuven’e gittim ve “Immunity and Modernity: Picturing Threat and Protection” başlıklı uluslararası konferansa katıldım. Edebiyat Fakültesi ile Felsefe Enstitüsünün düzenlediği konferans üç gün sürdü. Oturumlarda bağışıklık kavramı siyaset, hukuk, edebiyat ve sanat açısından tartışıldı.

İlk günün son konuşmasını Roberto Esposito yaptı. Esposito, *Communitas* ve *Immunitas* kitaplarında topluluk ile bağışıklığı birlikte düşünen İtalyan filozoftur. Leuven’deki konuşmasının başlığı “Community, Immunity, Biopolitics” idi."""},
  "en": {"baslik": "KU Leuven: The Immunity and Modernity Conference", "alt": "Leuven, Belgium, 27–29 May 2015",
   "kunye": [["Event", "Immunity and Modernity: Picturing Threat and Protection"], ["Role", "Visiting Scholar"], ["Venue", "KU Leuven, Faculty of Arts and Institute of Philosophy"], ["Keynote Speakers", "Roberto Esposito, Bracha L. Ettinger, Johannes Türk, Arne De Boever"]],
   "metin": """In May 2015 I went to KU Leuven as a visiting scholar and attended the international conference “Immunity and Modernity: Picturing Threat and Protection”. It was organised by the Faculty of Arts and the Institute of Philosophy and lasted three days. The sessions discussed the concept of immunity in politics, law, literature and the arts.

Roberto Esposito gave the last lecture of the first day. He is the Italian philosopher who thinks community and immunity together in his books *Communitas* and *Immunitas*. His lecture in Leuven was called “Community, Immunity, Biopolitics”."""},
  "kareler": [
   [("leuven-esposito", "Top",
     {"tr": ("Mete Han Arıtürk, Roberto Esposito ve bir kadın pencere önünde", "Solda Roberto Esposito, ortada ben. Konferansın ilk akşamı, 27 Mayıs 2015. Esposito o akşam “Community, Immunity, Biopolitics” başlıklı konuşmasını yaptı."),
      "en": ("Mete Han Arıtürk with Roberto Esposito and a woman by a window", "Roberto Esposito on the left, with me in the middle, on the first evening of the conference, 27 May 2015. Esposito gave his lecture “Community, Immunity, Biopolitics” that evening.")})],
   [("leuven-sencie-yaziti", "Right",
     {"tr": ("Mete Han Arıtürk, Latince yazılı mermer bir yazıtın yanında", "Monseigneur Sencie Enstitüsünün 1952 tarihli temel taşı. Latince yazıtta, enstitüye adı verilen Sencie’nin bu üniversitede hocalık yaptığı ve taşı rektör Van Waeyenbergh’in koyduğu yazıyor. İlk günün oturumları bu enstitüdeydi."),
      "en": ("Mete Han Arıtürk beside a marble plaque with a Latin inscription", "The foundation stone of the Monseigneur Sencie Institute, dated 1952. The Latin text says that Sencie, whose name the institute bears, was a professor here and that the rector, Van Waeyenbergh, laid the stone. The first day’s sessions were held in this institute.")}),
    ("leuven-salon-kapisi", "Left",
     {"tr": ("Mete Han Arıtürk, üzerinde konferans afişi asılı bir kapının yanında", "02.28 numaralı salonun kapısı. Konferansın açılışı ve ilk oturumu bu salondaydı. Afişte dört davetli konuşmacının adı yazıyor."),
      "en": ("Mete Han Arıtürk next to a door with the conference poster on it", "The door of room 02.28, where the conference opened and the first session was held. The poster names the four keynote speakers.")})],
   [("leuven-felsefe-enstitusu", "",
     {"tr": ("Mete Han Arıtürk, ahşap tavanlı ve avizeli bir salonda", "İlk günün akşamı, Felsefe Enstitüsünde. Elimde konferansın programı var. Arkadaki duvarda Meryem ile çocuk İsa heykeli duruyor."),
      "en": ("Mete Han Arıtürk in a hall with a wooden ceiling and chandeliers", "The evening of the first day at the Institute of Philosophy. I am holding the conference programme. On the wall behind me is a statue of the Virgin and Child.")}),
    ("leuven-ilk-oturum", "",
     {"tr": ("Sınıfta oturan katılımcılar ve tahtanın önünde ayakta duran konuşmacılar", "27 Mayıs sabahı, 02.28 numaralı salon. Programa göre ilk oturumun başlığı “The Politics of Immunity” idi. Ön sıradaki katılımcı programın o güne ait sayfasına bakıyor."),
      "en": ("Participants seated in a classroom and speakers standing in front of the board", "Room 02.28 on the morning of 27 May. According to the programme, the first session was called “The Politics of Immunity”. The participant in front has the programme open at that day’s page.")})],
  ]},
]
j = lambda s: json.dumps(s, ensure_ascii=False)

def bagla(satir, lang):
    """Akademik Faaliyetler'deki satırı, sayfası varsa o sayfaya bağlar."""
    for s in SAYFALAR:
        a = s["satir"][lang]
        if a in satir: return satir.replace(a, f"[{a}]({L[lang]['on']}{s['id']}/)")
    return satir

def sayfalar(site, lang, satirlar):
    x = L[lang]; kok = os.path.join(site, "content", lang, x["sec"])
    shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
    open(os.path.join(kok, "_index.md"), "w", encoding="utf-8").write(
        f"---\ntitle: {j(x['ad'])}\nkirinti: {j(x['ust'])}\nbuild:\n  render: never\n  list: never\n---\n")
    for s in SAYFALAR:
        assert sum(s["satir"][lang] in y for y in satirlar) == 1, f"yurtdisi.py: {s['id']} ({lang}) faaliyet_veri.py'de tam bir satırla eşleşmiyor"
        t = s[lang]; kareler = []
        for sira in s["kareler"]:
            for f in sira: assert os.path.exists(os.path.join(site, "assets/yurtdisi", f[0] + ".jpg")), f"yurtdisi.py: {f[0]}.jpg yok"
            kareler.append([dict(foto=f"yurtdisi/{f[0]}.jpg", kirp=f[1] or "Center", alt=f[2][lang][0], aciklama=f[2][lang][1]) for f in sira])
        ac = " ".join(t["metin"].split("\n\n")[0].replace("*", "").split())
        if len(ac) > 158: ac = ac[:158].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
        d = os.path.join(kok, s["id"]); os.makedirs(d)
        open(os.path.join(d, "index.md"), "w", encoding="utf-8").write(
            f"---\ntitle: {j(t['baslik'])}\nseo:\n  title: {j(t['baslik'] + ' (' + s['tarih'][:4] + ') | {brand}')}\ndescription: {j(ac)}\ntranslationKey: yurtdisi-{s['id']}\ntype: yurtdisi\ndate: {s['tarih']}\n"
            f"show_date: false\nreading_time: false\nshare: false\nalt: {j(t['alt'])}\nkunye: {j(t['kunye'])}\nkareler: {j(kareler)}\n---\n\n{t['metin']}\n")
