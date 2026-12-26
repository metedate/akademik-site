# Sayfa açıklamaları (meta description) — en son çalıştır.
# Kullanım: python3 -I _uretici/meta.py SITE_DIR
import os, re, sys, json
SITE = sys.argv[1]
C = os.path.join(SITE, "content")
D = {
 "tr/_index.md": "Doç. Dr. Mete Han Arıtürk, Afyon Kocatepe Üniversitesi Felsefe Bölümü. Toplum ve siyaset felsefesi, eleştirel teori, teknoloji ve çocukluk felsefesi.",
 "en/_index.md": "Assoc. Prof. Mete Han Arıtürk, Department of Philosophy, Afyon Kocatepe University. Social and political philosophy, critical theory, technology, childhood.",
 "tr/yayinlar/_index.md": "Mete Han Arıtürk'ün akademik faaliyetleri: makaleler, kitap çalışmaları, bildiriler, konuşmalar, editörlük, çeviriler, hakemlikler, yönetilen tezler, görevler ve tezler.",
 "en/publications/_index.md": "Academic work of Mete Han Arıtürk: articles, book chapters, conference papers, talks, editorial work, translations, peer review, supervised theses, service and theses.",
 "tr/atiflar/index.md": "Mete Han Arıtürk'ün yayınlarına gelen atıflar, yıllara göre APA 7 biçiminde listelenmiş tam liste.",
 "en/citations/index.md": "Full list of works citing Mete Han Arıtürk's publications, arranged by year in APA 7 style.",
 "tr/ozgecmis.md": "Mete Han Arıtürk'ün özgeçmişi: eğitim, akademik görevler, yönetilen tezler, verilen dersler, bildiriler ve konuşmalar. PDF olarak indirilebilir.",
 "en/cv.md": "CV of Mete Han Arıtürk: education, academic positions, supervised theses, teaching, conference papers and talks. Available as a PDF.",
 "tr/dersler/index.md": "Mete Han Arıtürk'ün Afyon Kocatepe Üniversitesi'nde verdiği dersler, izlenceleri ve öğrencilere açık ders notları.",
 "en/courses/index.md": "Courses taught by Mete Han Arıtürk at Afyon Kocatepe University, with syllabi and lecture notes for students.",
 "tr/iletisim/index.md": "Mete Han Arıtürk ile iletişim: kurum adresi, e-posta, görüşme saatleri ve akademik profiller.",
 "en/contact/index.md": "Contact Mete Han Arıtürk: institutional address, e-mail, office hours and academic profiles.",
}
def koy(path, desc):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"^description:.*\n", "", s, flags=re.M)
    s = s.replace("---\n", f"---\ndescription: {json.dumps(desc, ensure_ascii=False)}\n", 1)
    open(path, "w", encoding="utf-8").write(s)
for rel, d in D.items():
    p = os.path.join(C, rel)
    if os.path.exists(p): koy(p, d)
    else: print("yok:", rel)
# Arama sonuçlarındaki başlık (<title>); sayfadaki başlık ve menü değişmez
BASLIK = {
 "tr/yayinlar/_index.md": "Yayınlar ve Akademik Faaliyetler", "en/publications/_index.md": "Publications and Academic Work",
 "tr/dersler/index.md": "Verdiği Dersler ve İzlenceler", "en/courses/index.md": "Courses and Syllabi",
 "tr/atiflar/index.md": "Yayınlarına Gelen Atıflar", "en/citations/index.md": "Citations of Published Work",
 "tr/ayrac/_index.md": "Ayraç: Kitap, Film, Dizi ve Oyun Yazıları", "en/bookmark/_index.md": "Bookmark: Notes on Books, Films, Series and Games",
}
for rel, b in BASLIK.items():
    p = os.path.join(C, rel); s = open(p, encoding="utf-8").read()
    s = re.sub(r"^seo: .*\n", "", s, flags=re.M)
    open(p, "w", encoding="utf-8").write(s.replace("---\n", f"---\nseo: {json.dumps(dict(title=b + ' | {brand}'), ensure_ascii=False)}\n", 1))
# Yayın sayfaları: açıklama = özetin başı (o dilde varsa), yoksa kısaltılmış düz APA künyesi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ozetler import OZ
def kisalt(t, n=158):
    t = " ".join(t.split())
    if len(t) <= n: return t
    cut = t[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "…"
for lang, sec in (("tr", "yayinlar"), ("en", "publications")):
    base = os.path.join(C, lang, sec)
    for d in os.listdir(base):
        p = os.path.join(base, d, "index.md")
        if not os.path.exists(p): continue
        s = open(p, encoding="utf-8").read()
        oz = OZ.get(d, {}).get(lang)
        if oz:
            koy(p, kisalt(oz.split("\n\n")[0])); continue
        m = re.search(r'^apa: (".*")$', s, flags=re.M)
        apa_txt = re.sub(r"<[^>]+>", "", json.loads(m.group(1))) if m else ""
        if not apa_txt:  # künyesi olmayan kayıt (dergi görevi): başlık + görev
            t = re.search(r'^title: (".*")$', s, flags=re.M); n = re.search(r'^  name: (".*")$', s, flags=re.M)
            apa_txt = json.loads(t.group(1)) + (". " + json.loads(n.group(1)) if n else "")
        koy(p, kisalt(apa_txt))
# İki dönemi olan dergi görevinin açıklamaları birbirinin aynısı olmasın
for lang, sec, ekler in (("tr", "yayinlar", {"2017-2019": "Yayın kurulu üyeliği, 2017–2019. ", "2020-2022": "Yardımcı editörlük, 2020–2022. "}),
                        ("en", "publications", {"2017-2019": "Editorial board member, 2017–2019. ", "2020-2022": "Assistant editor, 2020–2022. "})):
    for d, ek in ekler.items():
        p = os.path.join(C, lang, sec, "deu-edebiyat-dergisi-" + d, "index.md")
        m = re.search(r'^description: (".*")$', open(p, encoding="utf-8").read(), flags=re.M)
        koy(p, kisalt(ek + json.loads(m.group(1)).rstrip("…")))
print("ok")
# Bilgi sayfalarında tarih, okuma süresi ve paylaş düğmeleri olmasın
for rel in ("tr/iletisim/index.md", "en/contact/index.md", "tr/dersler/index.md", "en/courses/index.md",
            "tr/atiflar/index.md", "en/citations/index.md"):
    p = os.path.join(C, rel)
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"^(show_date|reading_time|share):.*\n", "", s, flags=re.M)
    s = s.replace("---\n", "---\nshow_date: false\nreading_time: false\nshare: false\n", 1)
    open(p, "w", encoding="utf-8").write(s)
# Güncelleme günleri (en son, içerik tamamlandıktan sonra)
import tarih
tarih.yaz(SITE)
