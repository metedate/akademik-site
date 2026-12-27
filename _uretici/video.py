# Konuşma videolarının kendi sayfaları (TR /video/<ad>/, EN /en/video/<ad>/). arsiv.py çağırır.
# Google, video sonuçlarında yalnız asıl içeriği video olan sayfaları gösterdiği için her videoya ayrı sayfa açılır.
# Veri: data/video.yaml (dosya, kapak, ad), başlık ve özet konuşmanın ya da bildirinin kendi sayfasından.
# Yeni video data/video.yaml'a eklenince sayfası kendiliğinden oluşur.
import os, re, json, shutil
j = lambda x: json.dumps(x, ensure_ascii=False)
DIL = {"tr": dict(ad="Konuşma Videoları", ust="/yayinlar/#konusmalar", yer=(("etkinlik", "/etkinlik/"), ("yayinlar", "/yayinlar/")), ek="Video"),
       "en": dict(ad="Videos of Talks", ust="/en/publications/#konusmalar", yer=(("event", "/en/event/"), ("publications", "/en/publications/")), ek="Video")}

def videolar(site):
    """data/video.yaml'ı okur (Hugo'nun okuduğu sade düzen): [(sayfa adı, {alan: değer})]"""
    out, ad = [], None
    for s in open(os.path.join(site, "data/video.yaml"), encoding="utf-8"):
        if s.startswith("#") or not s.strip(): continue
        if m := re.match(r"(\S+):\s*$", s): ad = m[1]; continue
        m = re.match(r"  (- |  )(\w+): (.+?)\s*$", s); assert m, "video.yaml: " + s
        if m[1] == "- ": out.append((ad, {}))
        out[-1][1][m[2]] = m[3].strip('"')
    return out

def yaz(site):
    n = 0
    for dil, L in DIL.items():
        kok = os.path.join(site, "content", dil, "video")
        shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
        open(os.path.join(kok, "_index.md"), "w", encoding="utf-8").write(
            f"---\ntitle: {j(L['ad'])}\nkirinti: {j(L['ust'])}\nbuild:\n  render: never\n  list: never\n---\n")
        for ad, v in videolar(site):
            for bolum, on in L["yer"]:
                p = os.path.join(site, "content", dil, bolum, ad, "index.md")
                if os.path.exists(p): break
            else: raise SystemExit(f"video.py: {ad} sayfası yok")
            s = open(p, encoding="utf-8").read()
            al = lambda a: json.loads(re.search(rf'^{a}: (".*")$', s, flags=re.M)[1])
            baslik = al("title")
            if m := re.search(r'^en_title: (".*")$', s, flags=re.M): baslik = json.loads(m[1])
            yil = re.search(r"(\d{4})$", v[dil])[1]
            alan = dict(title=baslik, seo=dict(title=f"{baslik} (Video, {yil}) | {{brand}}"), description=None, translationKey="video-" + ad, type="video",
                        yayin=v["yayin"], show_date=False, reading_time=False, share=False, video=v, konusma=on + ad + "/")
            m = re.search(r'^description: (".*")$', s, flags=re.M)
            # yayın sayfasında açıklama sonradan yazılır (meta.py); oradaki özet gövdeden alınır
            oz = re.search(r"^## (?:Özet|Abstract)\n\n(.+?)\n", s, flags=re.M)
            ozet = oz[1] if oz else s.split("---\n", 2)[2].strip().split("\n\n")[0]
            d = " ".join(f"{'Konuşma videosu' if dil == 'tr' else 'Video of the talk'}, {v[dil]}. {ozet}".split())
            alan["description"] = d if len(d) <= 158 else d[:158].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
            yol = os.path.join(kok, ad); os.makedirs(yol)
            open(os.path.join(yol, "index.md"), "w", encoding="utf-8").write(
                "---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n\n" + ozet + "\n")
            n += 1
    print("Video:", n, "sayfa")
