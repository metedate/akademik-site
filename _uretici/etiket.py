# Etiket sayfaları (TR /etiket/<ad>/, EN /en/tag/<ad>/) ve bütün etiketlerin listesi (/etiket/, /en/tag/). Zincirde arsiv.py en son çağırır.
# Etiketlerin kendisi ve neyi topladıkları etiket_veri.py'dedir. Her içeriğin sayfasına da kendi etiketleri yazılır ("etiketler" alanı, layouts/_partials/etiketler.html gösterir).
import os, re, json, shutil
from etiket_veri import ETIKET, GRUP, BASKA, YOK, SOZLUK
BURA = os.path.dirname(os.path.abspath(__file__))
j = lambda x: json.dumps(x, ensure_ascii=False)
DIL = {"tr": dict(sec="etiket", on="/etiket/", ad="Etiketler", yol=dict(y="yayinlar", e="etkinlik", d="ders", a="ayrac", g="yurt-disi", t="acikarsiv"),
                  tanim="Mete Han Arıtürk'ün sitesindeki yayınlar, konuşmalar, dersler ve yazılar: düşünürlere, alanlara, kavramlara ve yazarlara göre.",
                  giris="Bir etikete tıklayınca o düşünür ya da konu üzerine sitede ne varsa bir arada görünür."),
       "en": dict(sec="tag", on="/en/tag/", ad="Tags", yol=dict(y="publications", e="event", d="course", a="bookmark", g="abroad", t="openarchive"),
                  tanim="Publications, talks, courses and notes on the site of Mete Han Arıtürk, arranged by thinker, field, concept and writer.",
                  giris="Click a tag to see everything on this site about that thinker or topic.")}
TUR = "yedagt"  # sayfadaki sıra: yayın, etkinlik, ders, Ayraç, yurt dışı, tez
def kucuk(s): return s.replace("İ", "i").replace("I", "ı").lower().strip().replace("ı", "i")

def topla():
    """Etiketlerin içeriği: her etikete "is" alanı, (tür, ad) listesi."""
    from ozetler import OZ
    sahip = {}
    for e in ETIKET:
        e["is"] = [(t, a) for t in TUR for a in e["ek"].get(t, [])]
        assert len(e["is"]) == len(set(e["is"])), "Etiket: yinelenen kayıt, " + e["ad"]["tr"]
        for k in e["kw"]:
            assert kucuk(k) not in sahip, f"Etiket: “{k}” iki etikette var"
            sahip[kucuk(k)] = e
    baska, yok, kayip = {(y, kucuk(k)): kucuk(v) for (y, k), v in BASKA.items()}, {kucuk(k) for k in YOK}, []
    for yayin, o in OZ.items():
        for k in filter(None, map(kucuk, re.split(r", | · ", o.get("kw_tr") or ""))):
            k = baska.get((yayin, k), k)
            if k in sahip:
                if ("y", yayin) not in sahip[k]["is"]: sahip[k]["is"].append(("y", yayin))
            elif k not in yok: kayip.append(f"{yayin}: {k}")
    if kayip: print("UYARI, etiketi olmayan anahtar kelimeler (etiket_veri.py):", "; ".join(kayip))
    return ETIKET

def yaz(site):
    etiketler = topla()
    kartlar = {k["id"]: k for k in json.load(open(os.path.join(BURA, "ayrac_veri.json"), encoding="utf-8"))}
    portre = [p["gravur"] for p in kartlar.get("gravur-galerisi", {}).get("tr", {}).get("portreler", [])]
    eksik = [p for p in portre if p not in {e["gravur"] for e in etiketler}]
    if eksik: print("UYARI, etiketi olmayan gravürler (etiket_veri.py, gravur):", ", ".join(eksik))
    import konu, sozluk
    assert set(SOZLUK) <= {k["ad"] for k in sozluk.KAVRAM} and set(SOZLUK.values()) <= {e["slug"]["tr"] for e in etiketler}, "Etiket: SOZLUK eşleşmiyor"
    for a in ("tr", "en"):
        s = [e["slug"][a] for e in etiketler]; assert len(s) == len(set(s)), "Etiket: aynı adres iki kez"
    for dil, L in DIL.items():
        kok = os.path.join(site, "content", dil, L["sec"]); shutil.rmtree(kok, ignore_errors=True)
        C = lambda t, a: os.path.join(site, "content", dil, L["yol"][t], a, "index.md")
        ait = {}  # içerik dosyası -> etiketleri
        def dosya(yol, alan):
            os.makedirs(os.path.dirname(yol), exist_ok=True)
            open(yol, "w", encoding="utf-8").write("---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n")
        ortak = dict(type="etiket", show_date=False, reading_time=False, share=False)
        bag = lambda e: dict(ad=e["ad"][dil], url=L["on"] + e["slug"][dil] + "/")
        liste = {g: [] for g in GRUP}
        for e in etiketler:
            isler = {t: [] for t in TUR}
            for t, a in e["is"]:
                if os.path.exists(C(t, a)):
                    isler[t].append(dict(sayfa=f"/{L['yol'][t]}/{a}")); ait.setdefault(C(t, a), []).append(e)
                    if t in "ye" and os.path.exists(p := os.path.join(site, "content", dil, "video", a, "index.md")):
                        ait.setdefault(p, []).append(e)
                        isler[t][-1]["video"] = f"{'/en' if dil == 'en' else ''}/video/{a}/"
                else:  # kendi sayfası olmayan söz kartı, Ayraç'taki yerine bağlanır
                    assert t == "a" and dil in kartlar[a], f"Etiket: {e['ad']['tr']}, {t} {a} sayfası yok"
                    isler[t].append(dict(ad=kartlar[a][dil]["baslik"], kart=a, gravur=kartlar[a].get("gravur")))
            tek = sum(map(len, isler.values())) == 1  # gravürü dışında tek içerik: sayfa sitede kalır, aramaya ve site haritasına kapanır (Mete, 28 Aralık 2026)
            if e["gravur"] in portre: isler["a"].append(dict(portre=e["gravur"]))
            n = sum(map(len, isler.values())); assert n, "Etiket: boş etiket, " + e["ad"]["tr"]
            ortaklik = sorted(((len(set(e["is"]) & set(o["is"])), -i, o) for i, o in enumerate(etiketler) if o is not e), key=lambda x: x[:2], reverse=True)
            yakin = [bag(o) for s, _, o in ortaklik[:8] if s]
            k = next((k for k in konu.KONU if k["anahtar"] == e["konu"]), None)
            ad = e["ad"][dil]
            if k: ait.setdefault(os.path.join(site, "content", dil, konu.SEC[dil][0], k["ad"][dil], "index.md"), []).append(e)
            kavram = [dict(ad=m[dil]["baslik"], url=f"{sozluk.SAYFA[dil]['on']}#{m['ad']}") for m in sozluk.KAVRAM
                      if SOZLUK.get(m["ad"]) == e["slug"]["tr"] or m["dusunur"] == e["ad"]["tr"]]
            dosya(os.path.join(kok, e["slug"][dil], "index.md"), dict(title=ad, seo=dict(title=ad + (": Bütün İçerikler" if dil == "tr" else ": All Content") + " | {brand}"),
                  description=(f"{ad} etiketi: Mete Han Arıtürk'ün bu etiketi taşıyan yayınları, konuşmaları, dersleri ve yazıları." if dil == "tr"
                               else f"Tagged {ad}: publications, talks, courses and notes by Mete Han Arıtürk."),
                  **ortak, **(dict(private=True) if tek else {}), translationKey="etiket-" + e["slug"]["tr"], tur=GRUP[e["grup"]][2 if dil == "tr" else 3], gravur=e["gravur"], sayi=n, isler=isler, yakin=yakin,
                  rehber=k and dict(ad=k[dil]["title"], url=konu.SEC[dil][1] + k["ad"][dil] + "/"), sozluk=kavram))
            liste[e["grup"]].append(bag(e) | dict(sayi=n))
        # Türkçe alfabe sırası
        abc = {h: i for i, h in enumerate(" -.abcçdefgğhıijklmnoöpqrsştuüvwxyz")}
        sira = lambda x: [abc.get(h, 99) for h in x["ad"].replace("İ", "i").replace("I", "ı").lower()] if dil == "tr" else x["ad"].lower()
        soyad = lambda x: sira(dict(ad=x["ad"].split()[-1]))
        dosya(os.path.join(kok, "_index.md"), dict(title=L["ad"], **ortak, translationKey="etiketler", outputs=["HTML"], description=L["tanim"], giris=L["giris"],
              gruplar=[dict(ad=GRUP[g][0 if dil == "tr" else 1], liste=v if g == "dusunur" else sorted(v, key=soyad if g == "yazar" else sira)) for g, v in liste.items()]))
        # İçerik sayfalarına kendi etiketleri: önce düşünürler ve yazarlar, sonra alanlar, sonra kavramlar
        onde = {"dusunur": 0, "yazar": 1, "alan": 2, "kavram": 3}
        for p, es in ait.items():
            s = open(p, encoding="utf-8").read()
            s = re.sub(r"^etiketler: .*\n", "", s, flags=re.M)
            open(p, "w", encoding="utf-8").write(s.replace("---\n", "---\netiketler: " + j([bag(e) for e in sorted(es, key=lambda e: onde[e["grup"]])]) + "\n", 1))
    print("Etiket:", len(etiketler), "etiket,", len(ait), "içerik")
