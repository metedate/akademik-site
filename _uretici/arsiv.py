# Açık Arşiv sayfalarını (yalnız TR) arsiv_veri.json'dan üretir. Kullanım: python3 -I _uretici/arsiv.py SITE_DIR
# Yeni eser: veriye kayıt ekle, PDF'i static/arsiv/KISA-AD/KISA-AD.pdf olarak koy (5 MB altı, yazar/başlık bilgisi doğru), betiği çalıştır.
# Kaldırma: kaydı veriden ve PDF klasörünü static/arsiv'den sil, betiği çalıştır.
import os, sys, json, shutil
SITE = sys.argv[1]; URL = "https://metehanariturk.com"
V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arsiv_veri.json"), encoding="utf-8"))
K = os.path.join(SITE, "content/tr/arsiv")
j = lambda x: json.dumps(x, ensure_ascii=False)
def kisalt(t, n=158):
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
def yaz(yol, alan):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8").write("---\n" + "\n".join(f"{a}: {j(b)}" for a, b in alan.items()) + "\n---\n")
shutil.rmtree(K, ignore_errors=True)
yaz(f"{K}/_index.md", dict(title="Açık Arşiv", seo=dict(title="Açık Arşiv | {brand}"), outputs=["HTML"],
    description="Yayınlarıma atıf yapan tezlerin tam metinleri."))
for k, m in V.items():
    pdf = f"static/arsiv/{k}/{k}.pdf"
    boy = os.path.getsize(os.path.join(SITE, pdf))
    assert boy < 5_000_000, k
    yaz(f"{K}/{k}/index.md", dict(title=m["baslik"], seo=dict(title=m["baslik"]), date=f'{m["yil"]}-01-01', show_date=False,
        build=dict(list="local"),  # RSS ve genel listelere girmez; site haritasına sitemapindex.xml ekler
        description=kisalt(m["ozet"][0]), yazar=f'{m["ad"]} {m["soyad"]}', eser=m, pdf=f"/arsiv/{k}/{k}.pdf", boy=f"{boy/1e6:.1f} MB".replace(".", ","),
        # yalnız "scholar" alanı akademik-meta.html ile citation_* etiketlerine dönüşür
        scholar=[["citation_title", m["baslik"]], ["citation_author", f'{m["soyad"]}, {m["ad"]}'], ["citation_publication_date", str(m["yil"])],
                 ["citation_dissertation_institution", m["kurum"]], ["citation_pdf_url", f"{URL}/arsiv/{k}/{k}.pdf"]]))
print(len(V), "eser")
