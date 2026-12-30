# Ayraç bölümünü (TR /ayrac/, EN /en/bookmark/) ayrac_veri.json'dan üretir. arsiv.py çağırır, zincire ayrıca eklenmez.
# Yeni parça: listeye bir kayıt ekle, zinciri çalıştır. Bölüm ve menü bağlantısı ilk kayıtla birlikte kendiliğinden açılır.
#   {"id": "kisa-ad", "tarih": "2026-12-23", "tur": TURLER'den biri,
#    "ek": ["felsefe", "sanat"],  (isteğe bağlı: Felsefe ya da Sanat & Kültür süzgecinde de görünsün)
#    "kapak": "dosya.jpg",       (çizgi roman, kitap, dizi, anime, oyun: kartta ve sayfada kapak. Kartta başka kapak isteniyorsa tr ya da en içine "kart_kapak",
#                                bir dilin kapağı bütünüyle farklıysa o dilin içine "kapak")
#                                Kapağın üzerine gelince çıkacak açıklama istenirse tr ve en içine "kapak_aciklama" yazılır
#    "film": "tt0405094",        (yalnız film: afiş, ad ve yönetmen Sinema sayfasının verisinden gelir)
#    "gorsel": "dosya.png",      (infografikte zorunlu. İki dilde ayrı görsel gerekiyorsa tr ve en içine yazılır)
#    "tr": {"baslik": "", "alt_baslik": "Art Spiegelman, 1991", "metin": "karttaki kısa tanıtım", "kaynak": "", "alt": "görselin sözlü karşılığı",
#           "kunye": [["Yazan ve Çizen", "Art Spiegelman"], ...]}, "en": {aynı alanlar}}
# Söz kartı: "tur": "soz" kaydında tr ve en içine "baslik" ve "sozler": [["söz", "kişi", "eser ve yeri"], ...] yazılır, birbiriyle ilişkili 5-10 söz.
#   Kartın tamamı saman kâğıdıdır, tıklayınca sıradaki söz gelir. Metin, kaynak ve kendi sayfası olmaz. Yalnız metinde yeri doğrulanmış söz konur.
#   Görselli söz kartı: her sözün sonuna {"gorsel": "dosya.png", "zemin": "#renk", "yazi": "#renk", "ceviren": "..."} eklenir, dile "gorsel_kaynak" yazılır (görselin üzerine gelince çıkar). Söz birkaç cümle olabilir, 330 karakteri geçmesin. Kart boyu sabittir (3:2, telefonda 4:5), sığmayan söz kısaltılır. Çeviri bize aitse Türkçe baskısı varsa Türkçe adı, yoksa özgün adı, "ceviren" alanına da yalnız özgün yayınevi yazılır. Görseli biz çizdiysek "cizim": true eklenir, kaynak yazısı çıkmaz.
#   Şiir kartı: görselli söz kartında tr ve en içine "dize": true yazılır, dizeler söz içinde \n ile ayrılır ve kartta alt alta kalır (2 ya da 4 dize).
#   Gravürlü söz kartı: kayda "gravur": "ad" yazılır (assets/ayrac/gravur/ad.webp). Solda gravür, altında başlık durur: tek kişinin sözleriyse kişinin adı, birkaç kişininse konunun adı.
#   Yeni gravürün büyük boy aslı _uretici/gravur/ad.png olarak saklanır, saydam hâlini _uretici/gravur.py üretir.
# Kendi sayfası: ayrac_yazi/KISA-AD.tr.md ve ayrac_yazi/KISA-AD.en.md. Dosya varsa kart /ayrac/KISA-AD/ sayfasını açar.
# Yazı içinde görsel: ![sözlü karşılığı](dosya.jpg "üzerine gelince çıkan açıklama"). Bütün görseller assets/ayrac/ içinde durur.
#   Oran sabittir, şablon kendisi uygular: yatay 3:2, dikey 2:3, film, dizi ve anime sahnesi 16:9. Fazlası ortadan kırpılır.
#   dosya.jpg#560 en büyük genişlik (piksel), #ust alttan kırpar, #sigdir=ffffff kesmeden o zemin renginde çerçeveye sığdırır (kitap sayfası, çizgi roman, tablo, yazılı görsel).
#   dosya.jpg#tam görseli kendi oranında, kesmeden ve çerçevesiz gösterir. Kaynak dosyada beyaz çerçeve varsa önce kırpılır.
#   dosya.jpg#kitap listedeki kitap kapağıdır: kesilmez, küçük durur, maddenin yazısı sağından akar.
#   Birden çok ayar virgülle ayrılır: #560,sigdir=f9f5e9. Yazının ilk satırına konan dosya.jpg#sag, ilk iki paragrafın sağında durur.
#   Art arda satırlardaki (arada boş satır yok) iki görsel yan yana, üç ve fazlası ikişerli dizilir.
# Felsefe Mimleri: yeni mim için görsel (Türkçesi -tr, İngilizcesi -en) assets/ayrac içine konur, 3:2 hazırlanır, ayrac_yazi/felsefe-mimleri.*.md sonuna boş satır bırakmadan bir görsel satırı eklenir.
# Karttaki tanıtım ("metin") üç satırı geçmesin, yaklaşık 150 karakter. Bütün kartlar en uzununa göre boylanır.
# Fotoğraf slaytı (Çalışma Odalarım): tr ve en içine "odalar": [{"ad": "düğme yazısı", "alt": "yer, yıl", "foto": [["odalar/dosya.jpg", "sözlü karşılığı"], ...]}, ...] yazılır, sayfada yazının altında slayt açılır (layouts/_partials/ayrac-odalar.html).
#   Dosyalar assets/ayrac içinde, 3:2 ya da 2:3 kırpılmış ve konum bilgisi silinmiş olarak durur.
# Gravür Galerisi: tr ve en içine "portreler": [{"gravur": "ad", "ad": "", "yil": "", "soz": "", "yer": "eser ve yeri", "yayin": "yayınlar klasöründeki ad" ya da "ayrac": "söz kartının id'si"}, ...] yazılır (layouts/_partials/ayrac-portreler.html). Portreler doğum yılına göre kendiliğinden dizilir.
#   Yeni gravür yapılınca listenin sonuna eklenir. Yalnız metinde yeri doğrulanmış söz konur.
# Dili olmayan kayıt o dilin sayfasında görünmez. Metinde Markdown kullanılabilir.
# Sıra karışıktır: en yeni kayıt başta durur, sonra türler dönüşümlü gelir, her türün içinde yeni olan öndedir (karistir). Yeni kaydı listenin başına ekle.
import os, re, json, shutil, datetime
BURA = os.path.dirname(os.path.abspath(__file__))
TURLER = ("cizgiroman", "kitap", "film", "dizi", "anime", "oyun", "soz", "infografik", "not")
EK = ("felsefe", "sanat")  # ikinci süzgeç: parça kendi türünün yanında bunlarda da görünür
DIL = {
 "tr": ("ayrac", "Ayraç",
        "Ayraç, sonra dönmek istediğimiz sayfayı unutmamak için kitabın arasına konur. Ben de dönüp yeniden bakmak istediğim çizgi romanları, kitapları, filmleri, dizileri, oyunları ve sözleri burada ayırıyorum.",
        "Bu yazıları sohbet havasında yazıyorum. Akademik metin değil, bir arkadaşa tavsiye gibi okuyun.",
        "Mete Han Arıtürk'ün dönüp yeniden bakmak için ayırdığı çizgi romanlar, kitaplar, filmler, diziler, animeler, oyunlar ve sözler."),
 "en": ("bookmark", "Bookmark",
        "A bookmark goes between the pages so that we don't lose a place we want to come back to. This is where I keep the comics, books, films, series, games and quotations I want to return to.",
        "I write these pieces in a casual, conversational way. They are not academic writing, just recommendations as I would give them to a friend.",
        "Comics, books, films, series, anime, games and quotations that Mete Han Arıtürk has set aside to come back to."),
}
j = lambda x: json.dumps(x, ensure_ascii=False)

def dogum(g):
    # "MÖ 4 – MS 65", "121–180" ya da "Born 1949": ilk sayı doğum yılıdır, milattan önceyse eksi
    yil = g["yil"]; once = "BC" in yil.split("AD")[0] or yil.startswith("MÖ")
    return int(re.search(r"\d+", yil).group()) * (-1 if once else 1)

def denetle(site, veri):
    filmler = json.load(open(os.path.join(site, "data/sinema/filmler.json"), encoding="utf-8"))
    gorulen = set()
    for k in veri:
        ad = k["id"]
        assert ad not in gorulen, f"Ayraç: {ad} iki kez var"
        gorulen.add(ad)
        assert k["tur"] in TURLER, f"Ayraç: {ad} türü tanınmıyor"
        assert set(k.get("ek", [])) <= set(EK), f"Ayraç: {ad} ek süzgeci tanınmıyor"
        datetime.date.fromisoformat(k["tarih"])
        assert "tr" in k or "en" in k, f"Ayraç: {ad} için metin yok"
        assert not k.get("kapak") or os.path.exists(os.path.join(site, "assets/ayrac", k["kapak"])), f"Ayraç: {k.get('kapak')} assets/ayrac içinde yok"
        assert re.fullmatch(r"[a-z0-9-]+", ad), f"Ayraç: {ad} yalnız küçük harf, rakam ve tire içerebilir"
        assert not k.get("gravur") or os.path.exists(os.path.join(site, "assets/ayrac/gravur", k["gravur"] + ".webp")), f"Ayraç: {k.get('gravur')} gravürü yok, önce _uretici/gravur.py çalıştırılır"
        if k.get("film"): assert k["film"] in filmler, f"Ayraç: {k['film']} Sinema seçkisinde yok"
        for dil in DIL:
            if dil not in k: continue
            if k[dil].get("sozler"):
                assert k["tur"] == "soz" and k[dil].get("baslik"), f"Ayraç: {ad} ({dil}) söz kartının türü soz olmalı, başlığı bulunmalı"
                assert len(k[dil]["sozler"]) > 1 and all(len(s) in (3, 4) and all(s) for s in k[dil]["sozler"]), f"Ayraç: {ad} ({dil}) her sözde söz, kişi ve yer bulunmalı"
                for s in k[dil]["sozler"]:
                    if len(s) == 4: assert os.path.exists(os.path.join(site, "assets/ayrac", s[3]["gorsel"])) and s[3].get("zemin") and s[3].get("yazi") and k[dil].get("gorsel_kaynak"), f"Ayraç: {ad} ({dil}) görselli sözün dosyası, renkleri ya da görsel kaynağı eksik"
                    if k[dil].get("dize"): assert len(s) == 4 and 2 <= len(s[0].split("\n")) <= 4, f"Ayraç: {ad} ({dil}) şiir kartında her söz 2-4 dize olmalı ve görseli bulunmalı"
                continue
            assert k["tur"] == "infografik" or k[dil].get("metin"), f"Ayraç: {ad} ({dil}) metni boş"
            assert k["tur"] != "soz" or k[dil].get("kaynak"), f"Ayraç: {ad} ({dil}) sözün kaynağı yok"
            assert k.get("film") or k["tur"] in ("soz", "not") or k[dil].get("baslik"), f"Ayraç: {ad} ({dil}) başlığı yok"
            assert not k[dil].get("kart_kapak") or os.path.exists(os.path.join(site, "assets/ayrac", k[dil]["kart_kapak"])), f"Ayraç: {ad} ({dil}) kart kapağı assets/ayrac içinde yok"
            assert not k[dil].get("kapak") or os.path.exists(os.path.join(site, "assets/ayrac", k[dil]["kapak"])), f"Ayraç: {ad} ({dil}) kapağı assets/ayrac içinde yok"
            for g in k[dil].get("portreler", []):
                assert all(g.get(a) for a in ("ad", "yil", "soz", "yer")) and os.path.exists(os.path.join(site, "assets/ayrac/gravur", g["gravur"] + ".webp")), f"Ayraç: {g.get('ad')} portresinin görseli ya da bilgisi eksik"
            if k[dil].get("portreler"): k[dil]["portreler"].sort(key=dogum)
            for o in k[dil].get("odalar", []):
                for f, alt in o["foto"]: assert alt and os.path.exists(os.path.join(site, "assets/ayrac", f)), f"Ayraç: {f} yok ya da sözlü karşılığı boş"
            gorsel = k[dil].get("gorsel") or k.get("gorsel")
            assert gorsel or k.get("kapak") or k["tur"] != "infografik", f"Ayraç: {ad} ({dil}) görseli yok"
            if gorsel:
                assert os.path.exists(os.path.join(site, "assets/ayrac", gorsel)), f"Ayraç: {gorsel} assets/ayrac içinde yok"
                assert k[dil].get("alt"), f"Ayraç: {ad} ({dil}) görselin sözlü karşılığı (alt) yok"

def sirala(parcalar):
    """Yeniden eskiye sıralı listeyi, aynı tür olabildiğince art arda gelmeyecek biçimde dizer. Aynı veri hep aynı sırayı verir."""
    kalan = {}
    for p in parcalar: kalan.setdefault(p["tur"], []).append(p)
    son, sira = {t: i - len(kalan) for i, t in enumerate(kalan)}, []  # türün en son kullanıldığı yer, en eskisi önce gelir
    while kalan:
        toplam = sum(map(len, kalan.values()))
        aday = [t for t in kalan if not sira or t != sira[-1]["tur"]] or list(kalan)
        cok = [t for t in aday if 2 * len(kalan[t]) > toplam]  # sona yığılacak kadar çoksa öne alınır
        t = cok[0] if cok else min(aday, key=son.get)
        son[t] = len(sira)
        sira.append(kalan[t].pop(0))
        if not kalan[t]: del kalan[t]
    return sira

def karistir(parcalar):
    """Kart sırası (Mete istedi, 27 Aralık 2026): aynı tür art arda gelmez. Bir tür kartların üçte birinden çoksa (şimdi sözler)
    ötekilerin arasına eşit aralıkla serpilir. İki sütunda alt alta da gelmesin diye her ikinci satır yer değiştirir (custom.css, .ayrac-dama)."""
    turler = [p["tur"] for p in parcalar]
    cok = max(turler, key=turler.count)
    if 3 * turler.count(cok) <= len(turler): return sirala(parcalar)
    seyrek, sik = sirala([p for p in parcalar if p["tur"] != cok]), [p for p in parcalar if p["tur"] == cok]
    sira, k = [], 0
    for i in range(len(seyrek) + 1):
        while k < len(sik) and round((k + 1) * len(seyrek) / (len(sik) + 1)) <= i: sira.append(sik[k]); k += 1
        if i < len(seyrek): sira.append(seyrek[i])
    return sira

# Arama sonuçlarındaki başlık: eserlerde tür ve yıl ("Pluribus (Dizi, 2025)"), notlarda alt başlık eklenir. Sayfadaki başlık değişmez.
TUR = {"tr": dict(kitap="Kitap", cizgiroman="Çizgi Roman", film="Film", dizi="Dizi", anime="Anime", oyun="Oyun"),
       "en": dict(kitap="Book", cizgiroman="Graphic Novel", film="Film", dizi="TV Series", anime="Anime", oyun="Video Game")}
def arama_basligi(p, dil):
    b, alt = re.sub("[“”]", "", p["baslik"]), re.sub("[“”]", "", p.get("alt_baslik") or "")
    if p["tur"] in TUR[dil]:
        yil = re.search(r"\d{4}$", alt)
        return f"{b} ({TUR[dil][p['tur']]}{', ' + yil[0] if yil else ''})"
    return b + ("" if not alt else " " if b[-1] in "?!" else ": ") + alt

# İtalikten, bağlantıdan ya da tırnaktan sonra gelen kesme işareti Hugo'da açılış tırnağına dönüşüyor (*Rocky*'yi), doğru işaret baştan konur.
kesme = lambda m: re.sub(r"(?<=[*)\]\"”])'(?=[a-zçğıöşü])", "’", m)

def yaz(site):
    veri = json.load(open(os.path.join(BURA, "ayrac_veri.json"), encoding="utf-8"))
    denetle(site, veri)
    veri.sort(key=lambda k: k["tarih"], reverse=True)
    filmler = json.load(open(os.path.join(site, "data/sinema/filmler.json"), encoding="utf-8"))
    duzeltme = json.load(open(os.path.join(site, "data/sinema/duzeltmeler.json"), encoding="utf-8"))
    def dosya(yol, alan, govde=""):
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        open(yol, "w", encoding="utf-8").write("---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n" + govde)
    sayfa = 0
    for dil, (bolum, ad, giris, notu, tanim) in DIL.items():
        K = os.path.join(site, "content", dil, bolum)
        shutil.rmtree(K, ignore_errors=True)
        ortak = dict(type="ayrac", show_date=False, reading_time=False, share=False)
        parcalar = []
        for k in veri:
            if dil not in k: continue
            p = {a: k[a] for a in ("id", "tur", "ek", "kapak", "gorsel", "film", "gravur") if k.get(a)}
            if k.get("film"):
                f, d = filmler[k["film"]], duzeltme.get(k["film"], {})
                p["baslik"] = d.get("tr") or d.get("ad") or f["ad"] if dil == "tr" else d.get("en") or f.get("en") or f["ad"]
                p["alt_baslik"] = ", ".join(d.get("yonetmen") or f["yonetmen"]) + f", {f['yil']}"
            p |= k[dil]
            if p.get("metin"): p["metin"] = kesme(p["metin"])
            yazi = os.path.join(BURA, "ayrac_yazi", f"{k['id']}.{dil}.md")
            if os.path.exists(yazi):
                assert p.get("baslik"), f"Ayraç: {k['id']} ({dil}) sayfasının başlığı yok"
                duz = " ".join(re.sub(r"\[([^\]]*)\]\([^)]*\)|[*_`]", r"\1", p.get("metin", "")).split())
                if len(duz) > 158: duz = duz[:158].rsplit(" ", 1)[0].rstrip(",;:") + "…"
                dosya(f"{K}/{k['id']}/index.md", dict(title=p["baslik"], seo=dict(title=arama_basligi(p, dil) + " | {brand}"), yayin=k["tarih"], **ortak, translationKey="ayrac-" + k["id"], description=duz, parca={a: b for a, b in p.items() if a != "ek"}),
                      "\n" + kesme(open(yazi, encoding="utf-8").read()).strip() + "\n")
                p = p | dict(sayfa=True); sayfa += 1
            if p.get("kart_kapak"): p = p | dict(kapak=p["kart_kapak"])
            parcalar.append({a: b for a, b in p.items() if a not in ("kunye", "kart_kapak", "kapak_aciklama", "odalar", "portreler")})
        if not parcalar: continue  # boş bölüm yayımlanmaz, menüye de girmez
        # menüde Sinema ile Özgeçmiş arasında
        dosya(f"{K}/_index.md", dict(title=ad, **ortak, translationKey="ayrac", outputs=["HTML"], description=tanim, menus=dict(main=dict(name=ad, weight=38)), giris=giris, notu=notu, parcalar=karistir(parcalar)))
    print("Ayraç:", len(veri), "parça,", sayfa, "yazı sayfası")
