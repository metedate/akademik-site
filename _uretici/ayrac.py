# Ayraç sayfasını (TR /ayrac/, EN /en/bookmark/) ayrac_veri.json'dan üretir. arsiv.py çağırır, zincire ayrıca eklenmez.
# Yeni parça: listeye bir kayıt ekle, zinciri çalıştır. Sayfa ve menü bağlantısı ilk kayıtla birlikte kendiliğinden açılır.
#   {"id": "kisa-ad", "tarih": "2026-12-23", "tur": "soz | sinema | infografik | not",
#    "gorsel": "dosya.png",      (isteğe bağlı, assets/ayrac/ içinde; infografikte zorunlu. İki dilde ayrı görsel gerekiyorsa tr ve en içine yazılır)
#    "film": "tt0405094",        (yalnız sinema; afiş ve ad Sinema sayfasının verisinden gelir)
#    "tr": {"baslik": "", "metin": "", "kaynak": "", "alt": "görselin sözlü karşılığı"}, "en": {aynı alanlar}}
# Dili olmayan kayıt o dilin sayfasında görünmez. Metinde Markdown kullanılabilir. En yeni kayıt en üstte durur.
import os, json, shutil, datetime
BURA = os.path.dirname(os.path.abspath(__file__))
TURLER = ("soz", "sinema", "infografik", "not")
DIL = {
 "tr": ("ayrac", "Ayraç",
        "Ayraç, sonra dönmek istediğimiz sayfayı unutmamak için kitabın arasına konur. Ben de dönüp yeniden bakmak istediğim sözleri, film notlarını, infografikleri ve kısa yazıları burada ayırıyorum.",
        "Mete Han Arıtürk'ün dönüp yeniden bakmak için ayırdığı sözler, film notları, infografikler ve kısa yazılar."),
 "en": ("bookmark", "Bookmark",
        "We slip a bookmark into a book so that we can find our way back to a page. This is where I keep the quotes, film notes, infographics and short pieces I want to come back to.",
        "Quotes, film notes, infographics and short pieces that Mete Han Arıtürk has set aside to come back to."),
}
j = lambda x: json.dumps(x, ensure_ascii=False)

def denetle(site, veri):
    filmler = json.load(open(os.path.join(site, "data/sinema/filmler.json"), encoding="utf-8"))
    gorulen = set()
    for k in veri:
        ad = k["id"]
        assert ad not in gorulen, f"Ayraç: {ad} iki kez var"
        gorulen.add(ad)
        assert k["tur"] in TURLER, f"Ayraç: {ad} türü tanınmıyor"
        datetime.date.fromisoformat(k["tarih"])
        assert "tr" in k or "en" in k, f"Ayraç: {ad} için metin yok"
        if k.get("film"): assert k["film"] in filmler, f"Ayraç: {k['film']} Sinema seçkisinde yok"
        for dil in DIL:
            if dil not in k: continue
            assert k["tur"] == "infografik" or k[dil].get("metin"), f"Ayraç: {ad} ({dil}) metni boş"
            assert k["tur"] != "soz" or k[dil].get("kaynak"), f"Ayraç: {ad} ({dil}) sözün kaynağı yok"
            gorsel = k[dil].get("gorsel") or k.get("gorsel")
            assert gorsel or k["tur"] != "infografik", f"Ayraç: {ad} ({dil}) görseli yok"
            if gorsel:
                assert os.path.exists(os.path.join(site, "assets/ayrac", gorsel)), f"Ayraç: {gorsel} assets/ayrac içinde yok"
                assert k[dil].get("alt"), f"Ayraç: {ad} ({dil}) görselin sözlü karşılığı (alt) yok"

def yaz(site):
    veri = json.load(open(os.path.join(BURA, "ayrac_veri.json"), encoding="utf-8"))
    denetle(site, veri)
    veri.sort(key=lambda k: k["tarih"], reverse=True)
    for dil, (bolum, ad, giris, tanim) in DIL.items():
        K = os.path.join(site, "content", dil, bolum)
        shutil.rmtree(K, ignore_errors=True)
        parca = [{a: k[a] for a in ("id", "tur", "gorsel", "film") if k.get(a)} | k[dil] for k in veri if dil in k]
        if not parca: continue  # boş sayfa yayımlanmaz, menüye de girmez
        os.makedirs(K)
        alan = dict(title=ad, type="ayrac", translationKey="ayrac", description=tanim, show_date=False, reading_time=False, share=False,
                    menus=dict(main=dict(name=ad, weight=38)), giris=giris, parcalar=parca)  # menüde Sinema ile Özgeçmiş arasında
        open(os.path.join(K, "index.md"), "w", encoding="utf-8").write("---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n")
    print("Ayraç:", len(veri), "parça")
