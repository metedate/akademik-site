# Sayfa açıklamaları (meta description) — en son çalıştır.
# Kullanım: python3 -I _uretici/meta.py SITE_DIR
import os, re, sys, json
SITE = sys.argv[1]
C = os.path.join(SITE, "content")
D = {
 "tr/_index.md": "Doç. Dr. Mete Han Arıtürk, Afyon Kocatepe Üniversitesi Felsefe Bölümü. Toplum ve siyaset felsefesi, eleştirel teori, teknoloji ve çocukluk felsefesi.",
 "en/_index.md": "Assoc. Prof. Mete Han Arıtürk, Department of Philosophy, Afyon Kocatepe University. Social and political philosophy, critical theory, technology, childhood.",
 "tr/yayinlar/_index.md": "Mete Han Arıtürk'ün makaleleri, kitap bölümleri, çevirileri, bildirileri ve tezleri; özet, APA 7 künye ve PDF bağlantılarıyla.",
 "en/publications/_index.md": "Journal articles, book chapters, translations, conference papers and theses by Mete Han Arıtürk, with abstracts, APA 7 citations and PDFs.",
 "tr/atiflar/index.md": "Mete Han Arıtürk'ün yayınlarına gelen atıflar, yıllara göre APA 7 biçiminde listelenmiş tam liste.",
 "en/citations/index.md": "Full list of works citing Mete Han Arıtürk's publications, arranged by year in APA 7 style.",
 "tr/konusmalar.md": "Mete Han Arıtürk'ün davetli konuşmaları, panelleri ve seminerleri.",
 "en/talks.md": "Invited talks, panels and seminars by Mete Han Arıtürk.",
 "tr/ozgecmis.md": "Mete Han Arıtürk'ün özgeçmişi: eğitim, akademik görevler, yönetilen tezler, verilen dersler, bildiriler ve konuşmalar. PDF olarak indirilebilir.",
 "en/cv.md": "CV of Mete Han Arıtürk: education, academic positions, supervised theses, teaching, conference papers and talks. Available as a PDF.",
 "tr/dersler/index.md": "Mete Han Arıtürk'ün Afyon Kocatepe Üniversitesi'nde verdiği dersler, görüşme saatleri ve öğrencilere açık ders notları.",
 "en/courses/index.md": "Courses taught by Mete Han Arıtürk at Afyon Kocatepe University, office hours and lecture notes for students.",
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
print("ok")
# Bilgi sayfalarında tarih, okuma süresi ve paylaş düğmeleri olmasın
for rel in ("tr/iletisim/index.md", "en/contact/index.md", "tr/dersler/index.md", "en/courses/index.md",
            "tr/atiflar/index.md", "en/citations/index.md", "tr/konusmalar.md", "en/talks.md"):
    p = os.path.join(C, rel)
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"^(show_date|reading_time|share):.*\n", "", s, flags=re.M)
    s = s.replace("---\n", "---\nshow_date: false\nreading_time: false\nshare: false\n", 1)
    open(p, "w", encoding="utf-8").write(s)
