# Açık Arşiv sayfalarını (TR /acikarsiv/, EN /en/openarchive/) arsiv_veri.json'dan üretir. Kullanım: python3 -I _uretici/arsiv.py SITE_DIR
# Yeni eser: veriye kayıt ekle, PDF'i static/acikarsiv/KISA-AD/KISA-AD.pdf olarak koy (5 MB altı, yazar/başlık bilgisi doğru), betiği çalıştır.
# Kaldırma: kaydı veriden ve PDF klasörünü static/acikarsiv'den sil, betiği çalıştır.
import os, sys, json, shutil
SITE = sys.argv[1]; URL = "https://metehanariturk.com"
V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arsiv_veri.json"), encoding="utf-8"))
DIL = {"tr": ("acikarsiv", "Açık Arşiv", "Yayınlarıma atıf yapan tezlerin tam metinleri."),
       "en": ("openarchive", "Open Archive", "Full texts of theses that cite my publications.")}
# arama sonuçlarında görünen açıklama
ACIKLAMA = {"tr": "Mete Han Arıtürk'ün yayınlarına atıf yapan yüksek lisans ve doktora tezleri. Her tezin künyesi, özeti ve PDF olarak tam metni.",
            "en": "Master's and PhD theses that cite the publications of Mete Han Arıtürk, each with its details, abstract and full text as a PDF."}
j = lambda x: json.dumps(x, ensure_ascii=False)
def kisalt(t, n=158):
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
def yaz(yol, alan):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8").write("---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n")
for dil, (bolum, ad, tanim) in DIL.items():
    tr = dil == "tr"; K = os.path.join(SITE, "content", dil, bolum)
    shutil.rmtree(K, ignore_errors=True)
    # type: arsiv -> layouts/arsiv
    yaz(f"{K}/_index.md", dict(title=ad, type="arsiv", translationKey="acikarsiv", seo=dict(title=ad + " | {brand}"), outputs=["HTML"], description=ACIKLAMA[dil]))
    for k, m in V.items():
        pdf = f"/acikarsiv/{k}/{k}.pdf"
        boy = os.path.getsize(os.path.join(SITE, "static" + pdf))
        assert boy < 5_000_000, k
        mb = f"{boy/1e6:.1f} MB"; baslik = m["baslik"] if tr else m["en"]
        a = dict(title=baslik, type="arsiv", translationKey="acikarsiv-" + k, seo=dict(title=baslik), date=f'{m["yil"]}-01-01', show_date=False,
                 build=dict(list="local"),  # RSS ve genel listelere girmez; site haritasına sitemapindex.xml ekler
                 description=kisalt((m["ozet" if tr else "abstract"] or m["abstract"])[0]), yazar=f'{m["ad"]} {m["soyad"]}', eser=m, pdf=pdf, boy=mb.replace(".", ",") if tr else mb)
        # "scholar" alanı akademik-meta.html ile citation_* etiketlerine dönüşür. Aynı tez Akademik'te iki kayıt olmasın diye yalnız Türkçe sayfada var
        if tr:
            a["scholar"] = [["citation_title", m["baslik"]], ["citation_author", f'{m["soyad"]}, {m["ad"]}'], ["citation_publication_date", str(m["yil"])],
                            ["citation_dissertation_institution", m["kurum"]], ["citation_pdf_url", URL + pdf], ["citation_language", m.get("dil", "tr")]]
        yaz(f"{K}/{k}/index.md", a)
print(len(V), "eser")
# Ayraç sayfası da burada üretilir (veri: ayrac_veri.json)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayrac
ayrac.yaz(SITE)
# Konuşma videolarının sayfaları (veri: data/video.yaml)
import video
video.yaz(SITE)
# Etiket sayfaları (veri: etiket_veri.py). Bütün öteki sayfalar hazır olduktan sonra, en sonda
import etiket
etiket.yaz(SITE)
