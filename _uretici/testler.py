# Testler: "Hangi Filozofsun?" ve iki ders testi (/testler/, /en/quizzes/). Sorular test_filozof.py ve test_ders.py'de durur.
# Cevaplar yalnız ziyaretçinin tarayıcısında hesaplanır, hiçbir yere gönderilmez (assets/js/test.js).
#
# Filozof testinin hesabı: her düşünür asıl düşünürü olduğu seçenekten 3, yakın olduğu seçenekten 1 puan alır. Her düşünür aynı sayıda
# seçenekte geçmediği için puan, rastgele cevaplayan birinin alacağı ortalamaya göre ölçülür: (puan - ort) / sapma. En yükseği sonuçtur.
# denetle() rastgele cevaplarda her sonucun aşağı yukarı eşit sıklıkta çıktığını sınar, dengesizse zincir durur.
import collections, json, os, random, shutil
import etkinlik, konu
from pubs import PUBS
from test_ders import DERS
from test_filozof import SONUC, SORU

UST = dict(tr=("testler", "/testler/"), en=("quizzes", "/en/quizzes/"))
FILOZOF = dict(tr="hangi-filozofsun", en="which-philosopher-are-you")
DERS_AD = {"fel321": ("Felsefede Ütopyalar ve Distopyalar", "Utopias and Dystopias in Philosophy"), "fel423": ("Teknoloji ve Felsefe", "Technology and Philosophy")}

def olcu():
    """Düşünür başına (ortalama, standart sapma, en yüksek puan)."""
    p = lambda o, k: 3 * (o[0] == k) + (o[1] == k)
    out = {}
    for k in SONUC:
        v = [[p(o, k) for o in s[2]] for s in SORU]
        ort = sum(sum(x) / 4 for x in v); var = sum(sum(a * a for a in x) / 4 - (sum(x) / 4) ** 2 for x in v)
        out[k] = (round(ort, 4), round(var ** .5, 4), sum(map(max, v)))
    return out

def denetle():
    o, r, n, say = olcu(), random.Random(1), 6000, collections.Counter()
    for _ in range(n):
        p = collections.Counter()
        for s in SORU:
            a = s[2][r.randrange(4)]; p[a[0]] += 3
            if a[1]: p[a[1]] += 1
        say[max(SONUC, key=lambda k: (p[k] - o[k][0]) / o[k][1])] += 1
    oran = {k: say[k] / n for k in SONUC}
    assert min(oran.values()) > .08 and max(oran.values()) < .145, f"Hangi Filozofsun? dengesiz: {oran}"
    for ad, d in DERS.items():
        for lang in ("tr", "en"):
            for soru, sec, _, _ in d[lang]:
                assert len(set(sec)) == 4, soru
                assert len(sec[0]) <= 1.3 * sum(map(len, sec[1:])) / 3, f"doğru seçenek çok uzun: {soru}"
            uzun = sum(len(sec[0]) > max(map(len, sec[1:])) for _, sec, _, _ in d[lang])
            assert uzun <= 5, f"{ad} {lang}: {uzun} soruda doğru seçenek en uzun olan"

def ders_adres(kod, lang):
    return UST[lang][1] + DERS[kod]["ad"][lang] + "/"

def yaz(site, lang):
    if lang == "tr": denetle()
    tr = lang == "tr"; n = 0 if tr else 1; j = lambda v: json.dumps(v, ensure_ascii=False)
    sec, on = UST[lang]; kok = os.path.join(site, "content", lang, sec)
    shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
    def koy(yol, alan):
        d = os.path.join(kok, yol); os.makedirs(d, exist_ok=True)
        ortak = dict(date="2026-12-27", show_date=False, reading_time=False, share=False)
        open(os.path.join(d, "index.md" if yol else "_index.md"), "w", encoding="utf-8").write("---\n" + "".join(f"{a}: {j(v)}\n" for a, v in {**alan, **ortak}.items()) + "---\n")
    P = {p["slug"]: p for p in PUBS}; K = {k["anahtar"]: k for k in konu.KONU}; E = {e["ad"]: e for e in etkinlik.oku(lang)}
    def baglar(s):
        out = []
        if s.get("konu"):
            k = K[s["konu"]]; out.append(dict(ad=k[lang]["title"], url=konu.SEC[lang][1] + k["ad"][lang] + "/"))
        for y in s["site"]:
            p = P[y]; out.append(dict(ad=(not tr and p.get("en_title")) or p.get("title") or p["title_" + lang], url=("/yayinlar/" if tr else "/en/publications/") + y + "/"))
        for e in s.get("etkinlik", []): out.append(dict(ad=E[e]["baslik"], url=etkinlik.L[lang]["on"] + e + "/"))
        return out
    olc = olcu()
    fil = dict(ad="Hangi Filozofsun?" if tr else "Which Philosopher Are You?", alt="Felsefi Yakınlık Haritası" if tr else "A Map of Philosophical Affinities",
               ozet="On iki soruda sana en yakın düşünürü ve ardından geleni gör." if tr else "Twelve questions that show which thinker is closest to you, and who comes next.", url=on + FILOZOF[lang] + "/")
    ders = [dict(kod=k.upper(), ad=DERS_AD[k][n], url=ders_adres(k, lang), ozet=("On soru, her cevabın kısa açıklaması ve kaynağıyla." if tr else "Ten questions, each answer with a short explanation and its source.")) for k in DERS]
    koy("", dict(title="Testler" if tr else "Quizzes", type="testler", translationKey="testler", seo=dict(title=("Felsefe Testleri" if tr else "Philosophy Quizzes") + " | {brand}"),
        description=("Hangi filozofa daha yakınsın? Bir düşünce testi ve iki dersin konularını yoklayan sorular." if tr else "Which philosopher is closest to you? A test of ideas, and questions on the topics of two courses."),
        giris=("Biri eğlenmek ve düşünmek, ikisi ders çalışmak için üç test. Cevaplar yalnız tarayıcında hesaplanır, hiçbir yere gönderilmez." if tr
               else "Three quizzes, one for thinking and enjoyment and two for study. Your answers are worked out in your browser and are not sent anywhere."),
        filozof=fil, dersler=ders))
    koy(FILOZOF[lang], dict(title=fil["ad"], alt=fil["alt"], tur="filozof", type="test", translationKey="test-filozof", seo=dict(title=("Hangi Filozofsun? Felsefe Testi" if tr else "Which Philosopher Are You? Quiz") + " | {brand}"),
        description=("Platon'dan Axel Honneth'e dokuz düşünür, on iki soru. Sana en yakın filozofu bul, nereden okumaya başlayacağını gör." if tr
                     else "Nine thinkers from Plato to Axel Honneth and twelve questions. Find the philosopher closest to you and see where to start reading."),
        giris=("On iki soruda dokuz düşünürden hangisine daha yakın durduğuna bak. Doğru ya da yanlış cevap yok, sana en yakın geleni seç." if tr
               else "Twelve questions show which of nine thinkers you stand closest to. There are no right or wrong answers. Choose the one that feels closest to you."),
        sorular=[dict(s=s[n], c=[dict(m=o[2 + n], a=o[0], y=o[1] or "") for o in s[2]]) for s in SORU],
        sonuclar={k: dict(ad=s["ad"][n], metin=s[lang], oku=s["oku"][n], bag=baglar(s), olcu=olc[k]) for k, s in SONUC.items()}, diger=ders))
    for k, d in DERS.items():
        ad = DERS_AD[k][n]
        koy(d["ad"][lang], dict(title=ad + (" Testi" if tr else " Quiz"), alt=k.upper(), tur="ders", type="test", translationKey="test-" + k,
            seo=dict(title=(f"{k.upper()} {ad} Testi" if tr else f"{k.upper()} {ad} Quiz") + " | {brand}"),
            description=(f"{k.upper()} {ad} dersinin konularından on soru. Her cevabın kısa açıklaması ve kaynağı var." if tr else f"Ten questions on the topics of {k.upper()} {ad}, with a short explanation and a source for each answer."),
            giris=("Dersin konularını kendi kendine yoklaman için on soru. Bunlar sınav soruları değildir, metinleri okumanın yerini de tutmaz." if tr
                   else "Ten questions for checking your own grasp of the course topics. They are not exam questions, and they do not replace reading the texts."),
            ders=dict(ad=ad, url=("/dersler/" if tr else "/en/courses/") + k + "/"),
            sorular=[dict(s=s, c=c, a=a, k=kay) for s, c, a, kay in d[lang]], diger=[dict(ad=fil["ad"], url=fil["url"], kod="")] + [x for x in ders if x["kod"] != k.upper()]))
