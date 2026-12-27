import html
import os, sys, shutil, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pubs import PUBS, ME
import etkinlik, haber, konu, yurtdisi
from ozetler import OZ
from apa import apa, scholar, own, pdf_url, AD, kitap_bas
SITE = sys.argv[1]
def w(path, text):
    p = os.path.join(SITE, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text.lstrip("\n"))
def q(s): return json.dumps(s, ensure_ascii=False)

# demo içeriği temizle
for d in ["content", "static/uploads"]:
    shutil.rmtree(os.path.join(SITE, d), ignore_errors=True)
for f in ["assets/media/authors/me.png"]:
    try: os.remove(os.path.join(SITE, f))
    except FileNotFoundError: pass

CAT = {
 "tr": dict(makale="Makale", bolum="Kitap Bölümü", editorluk="Editörlük", ceviri="Çeviri", bildiri="Bildiri", tez="Tez"),
 "en": dict(makale="Article", bolum="Book Chapter", editorluk="Edited Volume", ceviri="Translation", bildiri="Conference Paper", tez="Thesis"),
}
PTYPE = dict(makale="article-journal", bolum="chapter", editorluk="book", ceviri="chapter", bildiri="paper-conference", tez="thesis")

def venue(p, lang):
    pg = "ss." if lang == "tr" else "pp."
    if p["cat"] == "makale":
        issue = p.get("issue_"+lang, p.get("issue", ""))
        pages = p.get("pages_"+lang, p.get("pages", ""))
        d = {"name": p.get("kisa", p["venue"])}  # kisa: sitede görünen ad; künye ve arama verisi resmî adı kullanır
        if p.get("volume"): d["volume"] = p["volume"]
        if issue: d["issue"] = issue
        if pages: d["pages"] = pages
        return d
    if p["cat"] == "bolum":
        book = p.get("book_"+lang, p["book"]) if lang == "en" else p["book"]
        ed = ("Ed." if lang == "tr" else ("Ed." if p.get("single_ed") else "Eds."))
        pages = p.get("pages_"+lang) or f"{pg} {p['pp']}"
        return {"name": f"{book} ({p['eds']}, {ed})", "pages": f"{pages}, {p['publisher']}"}
    if p["cat"] == "bildiri":
        name = p.get("venue_en", p["venue"]) if lang == "en" else p["venue"]
        pages = f"{'s.' if lang=='tr' and '–' not in p['pp'] else pg} {p['pp']}"
        if lang == "en" and "–" not in p["pp"]: pages = f"p. {p['pp']}"
        tail = pages + (f", {p['publisher']}" if p.get("publisher") else "")
        return {"name": name, "pages": tail}
    return {"name": p["venue_"+lang]}

# DOI'si olmayan yayınların Zenodo DOI'leri (OpenAlex/ORCID kaydından, Aralık 2026) ve dergi sayfaları
ZDOI = {"plato-cave-tyranny": "25460850", "hegelian-roots-honneth": "25460872", "platon-kadin": "7419891", "habermas-gadamer": "25460869", "feyerabend-demokratiklesme": "25460865",
  "rousseau-freedom-art": "25460855", "tocqueville-demokrasi-egitim": "25460863", "doktora-tezi-honneth": "25460899",
  "yuksek-lisans-tezi-machiavelli": "25460897", "human-emancipation-technology-abstract": "25460915",
  "honneth-taninma-kavrami-2018": "25460913", "revisiting-kuhn": "25460891", "cocukluk-felsefesi": "25460879",
  "bulut-atlasi": "25460883", "normatif-felsefeden-real-politige": "25460889", "cocukluk-kavraminin-dusunsel-temelleri": "25460881",
  "hoover-machiavelli-mansfield": "25460887", "machine-ethics-utilitarianism": "25460911", "normative-reconstruction-freedom": "25460917",
  "honneth-taninma-ugruna-mucadele": "25460921", "eros-thanatos-state": "25460919", "ekofeminist-teori": "25460894",
  "bilimsel-devrimler-politik-devrimler": "25460927", "edebiyatin-felsefi-yuzleri": "25460935", "machiavelli-prens-soylevler": "25460929",
  "toplum-sozlesmesi-leviathan": "25460933", "pogge-rawls": "25460877", "ibn-haldun-toplum-sozlesmesi": "25460885",
  "rousseau-ozgurlugun-boyutlari": "25460923"}
JURL = {"wmde-omelas": "https://link.springer.com/article/10.1007/s43681-026-01356-0", "plato-cave-tyranny": "https://seer.ucp.br/seer/index.php/synesis/article/view/3359",
        "habermas-gadamer": "https://dergipark.org.tr/tr/pub/deuefad/issue/84180/1401631",
  "feyerabend-demokratiklesme": "https://dergipark.org.tr/tr/pub/kilikya/issue/87815/1493961",
  "rousseau-freedom-art": "https://dergipark.org.tr/en/pub/kilikya/article/1772285",
  "foucault-kendilik-kaygisi": "https://dergipark.org.tr/en/pub/karadearas/article/1678947",
  "politics-of-being": "https://dergipark.org.tr/en/pub/flsf/article/1730320",
  "marcuse-mefisto": "https://dergipark.org.tr/en/pub/sinefilozofi/article/1758306",
  "critical-theory-legacy": "https://dergipark.org.tr/en/pub/deuefad/article/1687669",
  "player-piano": "https://dergipark.org.tr/tr/pub/sefad/issue/85274/1343482",
  "teknoloji-caginda-rasyonalite": "https://dergipark.org.tr/tr/pub/kaygi/issue/16207/169809",
  "human-emancipation-technology": "https://hrcak.srce.hr/179895"}

# Derginin yayın yılındaki künyesinden ve Web of Science kayıtlarından (Drive: Editör Listesi, Endeks Çıktısı, Kapak)
ENDEKS = {
 "wmde-omelas": ["INSPEC", "DBLP", "EBSCO", "ProQuest", "Norwegian Register for Scientific Journals"],
 "bauer-marx-emancipation": ["ESCI", "TR Dizin", "ERIH PLUS", "The Philosopher's Index"],
 "plato-cave-tyranny": ["ESCI", "DOAJ"],
 "foucault-kendilik-kaygisi": ["TR Dizin", "MLA International Bibliography", "CEEOL"],
 "politics-of-being": ["TR Dizin", "The Philosopher's Index", "EBSCO Humanities Source"],
 "rousseau-freedom-art": ["TR Dizin", "The Philosopher's Index", "SOBİAD"],
 "feyerabend-demokratiklesme": ["TR Dizin", "The Philosopher's Index", "SOBİAD"],
 "critical-theory-legacy": ["TR Dizin", "MLA International Bibliography", "SOBİAD"],
 "habermas-gadamer": ["TR Dizin", "MLA International Bibliography", "SOBİAD"],
 "marcuse-mefisto": ["TR Dizin", "ERIH PLUS", "The Philosopher's Index"],
 "tocqueville-demokrasi-egitim": ["TR Dizin", "The Philosopher's Index", "EBSCO Humanities International Index"],
 "player-piano": ["ESCI", "TR Dizin"],
 "hegelian-roots-honneth": ["TR Dizin"],
 "platon-kadin": ["The Philosopher's Index"],
 "human-emancipation-technology": ["AHCI", "Scopus", "ERIH PLUS", "The Philosopher's Index"],
 "teknoloji-caginda-rasyonalite": ["TR Dizin", "The Philosopher's Index", "MLA International Bibliography", "Index Copernicus"],
}
# Kitap ve bölümler: basılı ISBN (yayın PDF'lerinin künye sayfalarından; Pogge: Drive ana klasördeki tam dosya)
ISBN = {"bulut-atlasi": "978-625-427-728-3", "edebiyatin-felsefi-yuzleri": "978-625-427-728-3",
        "cocukluk-felsefesi": "978-605-9278-01-0", "cocukluk-kavraminin-dusunsel-temelleri": "978-975-06-4124-4",
        "ekofeminist-teori": "978-625-393-389-0", "iklim-krizindeki-etik-guclukler": "978-625-393-389-0",
        "hoover-machiavelli-mansfield": "978-625-8365-78-8", "ibn-haldun-toplum-sozlesmesi": "978-625-439-429-4",
        "klu-ansiklopedi-maddeleri": "978-625-8393-52-1", "neden-dusunmeliyiz": "978-625-7952-94-1",
        "normatif-felsefeden-real-politige": "978-625-7906-09-8", "pogge-rawls": "978-625-8393-54-5",
        "revisiting-kuhn": "978-3-631-78129-6"}
# Kitabın kütüphane kataloğu kaydı (ISBN satırının altında): slug -> (adres, kaynak adı)
EISBN = {"cocukluk-kavraminin-dusunsel-temelleri"}  # künyesinde yalnız E-ISBN bulunanlar
# slug: (adres, TR katalog adı, EN katalog adı); kayıt künyedekinden başka bir baskıya aitse KATALOG_BASKI'ya da yazılır
MK = lambda no: (f"https://kasif.mkutup.gov.tr/SonucDetay.aspx?MakId={no}&MatTip=1639", "Millî Kütüphane", "National Library of Türkiye")
KATALOG = {"revisiting-kuhn": ("https://search.worldcat.org/title/1105199867", "WorldCat", "WorldCat"),
           "edebiyatin-felsefi-yuzleri": MK(2841316), "bulut-atlasi": MK(2841316),
           "cocukluk-felsefesi": MK(2150793),
           "hoover-machiavelli-mansfield": MK(2865687),
           "ibn-haldun-toplum-sozlesmesi": MK(2687188), "klu-ansiklopedi-maddeleri": MK(3496230),
           "neden-dusunmeliyiz": MK(3159052),
           "normatif-felsefeden-real-politige": MK(2700727), "pogge-rawls": MK(2850476),
           "ekofeminist-teori": MK(3108752), "iklim-krizindeki-etik-guclukler": MK(3108752)}
# Kütüphane kataloğu yerine başka bir dizindeki kayıt: (adres, TR etiket, EN etiket)
DIZIN = {"cocukluk-kavraminin-dusunsel-temelleri": ("https://bookcites.com/books/wlihGKABAtLz9tQ7nWBu/%C3%A7ocukluk-sosyolojisi", "BookCites Dizinindeki Kaydı", "BookCites Index Record")}
KATALOG_BASKI = {"ibn-haldun-toplum-sozlesmesi": (" (1. Baskı)", " (1st Edition)")}
# Yalnız yayının kendi sayfasında görünen ek bağlantılar: (TR etiket, EN etiket, adres, simge)
EK = {"klu-ansiklopedi-maddeleri": [
  ("Aydınlanma", "Aydınlanma (Enlightenment)", "https://www.klufelsefe.com/kelime/aydinlanma/", "hero/book-open"),
  ("Berlin, Isaiah", "Berlin, Isaiah", "https://www.klufelsefe.com/kelime/berlin-isaiah/", "hero/book-open"),
  ("Frankfurt Okulu", "Frankfurt Okulu (Frankfurt School)", "https://www.klufelsefe.com/kelime/frankfurt-okulu/", "hero/book-open"),
  ("Ansiklopedi Sitesi", "Encyclopedia Website", "https://www.klufelsefe.com/", "hero/globe-alt")]}
# Her maddesinin ayrı DOI'si olan kayıt
MADDE_DOI = {"klu-ansiklopedi-maddeleri": [("Aydınlanma", "10.5281/zenodo.25460905"), ("Berlin, Isaiah", "10.5281/zenodo.25460907"), ("Frankfurt Okulu", "10.5281/zenodo.25460909")]}
CEVIRMEN = {"neden-dusunmeliyiz": ["N. P. Boyacı", "Kurtul Gülenç", "Mete Han Arıtürk"], "iklim-krizindeki-etik-guclukler": ["Mete Han Arıtürk"]}
def ld(p, lang, d):
    """schema.org kaydı: makale ScholarlyArticle, bölüm Chapter, kitap Book, tez Thesis, dergi görevi Periodical."""
    kisi = lambda a: ({"@type": "Person", "@id": "https://metehanariturk.com/#mete", "name": "Mete Han Arıtürk", "url": "https://metehanariturk.com/" + ("" if lang == "tr" else "en/")}
                      if a == ME else {"@type": "Person", "name": a})
    c, tr = p["cat"], own(p) == "tr"
    baslik = p.get("title") or p.get("title_" + lang)
    x = {"@context": "https://schema.org", "@type": {"makale": "ScholarlyArticle", "bolum": "Chapter", "bildiri": "ScholarlyArticle", "tez": "Thesis"}.get(c, "Book"),
         "name": baslik, "headline": baslik, "datePublished": p["date"][:4], "inLanguage": "tr" if tr else "en"}
    if p.get("en_title"): x["alternateName"] = p["en_title"]
    sayfa = p.get("pages") or p.get("pp")
    if sayfa and c in ("makale", "bolum", "bildiri"): x["pagination"] = sayfa
    if d: x["sameAs"] = "https://doi.org/" + d
    isbn = ISBN.get(p["slug"])
    kitap = lambda ad, ed, yay: {k: v for k, v in {"@type": "Book", "name": ad, "isbn": isbn,
        "editor": [{"@type": "Person", "name": e.strip()} for e in ed.split("&")] if ed else None,
        "publisher": {"@type": "Organization", "name": yay} if yay else None}.items() if v}
    if p.get("dergi"):
        x["@type"] = "Periodical"; x["editor"] = [kisi(a) for a in p["authors"]]; x.pop("headline")
        return x
    if c == "editorluk":
        x["editor"] = [kisi(a) for a in p["authors"]]; x["publisher"] = {"@type": "Organization", "name": "Nobel Akademik Yayıncılık"}
        if isbn: x["isbn"] = isbn
        return x
    x["author"] = [kisi(a) for a in p["authors"]]
    if c == "makale":
        k = {"@type": "Periodical", "name": p["venue"]}
        if p.get("volume"): k = {"@type": "PublicationVolume", "volumeNumber": p["volume"], "isPartOf": k}
        sayi = p.get("issue") or p.get("issue_" + lang)
        if sayi: k = {"@type": "PublicationIssue", "issueNumber": sayi, "isPartOf": k}
        x["isPartOf"] = k
    elif c == "bolum":
        x["isPartOf"] = kitap(kitap_bas(p["book"])[0], p["eds"], p["publisher"])
    elif c == "bildiri":
        x["isPartOf"] = kitap(p.get("venue_en", p["venue"]) if lang == "en" else p["venue"], "", p.get("publisher"))
    elif c == "tez":
        lis = p.get("lisans")
        x["inSupportOf"] = (("Lisans" if lis else "Doktora" if "doktora" in p["slug"] else "Yüksek Lisans") if lang == "tr"
                            else ("BA" if lis else "PhD" if "doktora" in p["slug"] else "MA"))
        x["sourceOrganization"] = {"@type": "CollegeOrUniversity", "name": ("Ankara Üniversitesi" if lis else "Dokuz Eylül Üniversitesi") if lang == "tr"
                                   else ("Ankara University" if lis else "Dokuz Eylül University")}
    elif c == "ceviri":
        x["translator"] = [kisi(a) for a in CEVIRMEN[p["slug"]]]
        if p["slug"] == "iklim-krizindeki-etik-guclukler":
            x["@type"] = "Chapter"; x["isPartOf"] = kitap("İklim Krizi Üzerine Felsefi Yaklaşımlar", "E. Cengiz & C. A. Cengiz", "Nobel Bilimsel Eserler")
        elif isbn: x["isbn"] = isbn
    return x
def pub_page(p, lang):
    title = p.get("title_"+lang, p.get("title"))
    authors = "\n".join(f"  - {q(a)}" for a in p.get("goster", p["authors"]))
    v = venue(p, lang)
    pubyaml = "\n".join(f"  {k}: {q(val)}" for k, val in v.items())
    links = ""
    d = p.get("doi") or (("10.5281/zenodo." + ZDOI[p["slug"]]) if p["slug"] in ZDOI else None)
    # Kitap ve bölümlerde DOI düğmesinin yerini katalog kaydına giden ISBN düğmesi alır; DOI yayın sayfasında satır olarak durur
    kayit = KATALOG.get(p["slug"]) or DIZIN.get(p["slug"])
    if kayit:
        links = f"links:\n  - type: site\n    url: {q(kayit[0])}\n    label: ISBN\n    icon: hero/link\n"
    elif d:
        links = f"links:\n  - type: doi\n    url: https://doi.org/{d}\n"
    if p["slug"] in JURL:
        lab = "Dergi Sayfası" if lang == "tr" else "Journal Page"
        links = (links or "links:\n") + f"  - type: site\n    url: {JURL[p['slug']]}\n    label: {q(lab)}\n"
    pdf = os.path.join(SITE, "static", pdf_url(p).lstrip("/"))
    if os.path.exists(pdf):
        links = (links or "links:\n") + f"  - type: pdf\n    url: {pdf_url(p)}\n"
    for lt, le, u, ic in EK.get(p["slug"], []):
        links = (links or "links:\n") + f"  - type: site\n    url: {q(u)}\n    label: {q(lt if lang == 'tr' else le)}\n    icon: {ic}\n    contexts: [page]\n"
    # Google Akademik etiketleri yalnız eserin kendi dilindeki sayfada (aynı eser iki kez dizinlenmesin);
    # çeviri, editörlük ve yalnız özeti basılmış bildiri için hiç verilmez.
    dil = own(p)
    scholar_yaml = ""
    if lang == dil and p["cat"] not in ("ceviri", "editorluk") and not p.get("ozet") and not p.get("lisans"):
        scholar_yaml = "scholar:\n" + "".join(f"  - [{q(k)}, {q(v)}]\n" for k, v in scholar(p, os.path.exists(pdf), ISBN.get(p["slug"])))
    scholar_yaml += "ld: " + q(json.dumps(ld(p, lang, d), ensure_ascii=False)) + "\n"
    if lang == "en" and p.get("en_title"):  # İngilizce sayfada Türkçe eserin İngilizce adı (başlığın altında ve listelerde)
        scholar_yaml += f"en_title: {q(p['en_title'])}\nseo:\n  title: {q(p['en_title'] + ' | {brand}')}\n"
    elif p.get("ozet"):  # aynı adlı makaleyle arama sonuçlarında karışmasın
        scholar_yaml += f"seo:\n  title: {q(title + (' (Özet Bildiri, ' if lang == 'tr' else ' (Conference Abstract, ') + p['date'][:4] + ') | {brand}')}\n"
    body = []
    oz = OZ.get(p["slug"])
    if oz:
        # Sayfanın dilindeki özet önce gelir. Kitap ve dergi tanıtımlarında başlık "Tanıtım" / "Overview" olur.
        tan = oz.get("tur") == "tanitim"
        parts = {"tr": ("Tanıtım" if tan else "Özet", oz.get("tr"), "Anahtar Kelimeler", oz.get("kw_tr")),
                 "en": ("Overview" if tan else "Abstract", oz.get("en"), "Keywords", oz.get("kw_en"))}
        for k in (lang, "en" if lang == "tr" else "tr"):
            h, txt, kh, kw = parts[k]
            if txt:
                body.append(f"## {h}\n\n{txt}" + (f"\n\n*{kh}:* {kw}" if kw else ""))
    if p["slug"] in ENDEKS:
        body.insert(0, f"**{'Endeksler' if lang == 'tr' else 'Indexed in'}:** " + ", ".join(ENDEKS[p["slug"]]))
    if p["slug"] in ISBN:
        isbn = f"**{'E-ISBN' if p['slug'] in EISBN else 'ISBN'}:** {ISBN[p['slug']]}"
        if p["slug"] in KATALOG:
            u, ad_tr, ad_en = KATALOG[p["slug"]]
            b_tr, b_en = KATALOG_BASKI.get(p["slug"], ("", ""))
            isbn += "  \n" + (f"[{ad_tr} Kataloğundaki Kaydı{b_tr}]({u})" if lang == "tr" else f"[{ad_en} Catalogue Record{b_en}]({u})")
        if p["slug"] in DIZIN:
            u, d_tr, d_en = DIZIN[p["slug"]]
            isbn += f"  \n[{d_tr if lang == 'tr' else d_en}]({u})"
        if kayit and d:
            isbn += f"  \n**DOI:** [{d}](https://doi.org/{d})"
        if p["slug"] in MADDE_DOI:
            isbn += "".join(f"  \n**DOI ({ad}):** [{m}](https://doi.org/{m})" for ad, m in MADDE_DOI[p["slug"]])
        body.insert(0, isbn)
    if os.path.exists(pdf):
        body.append(f"[{'PDF Olarak İndir' if lang == 'tr' else 'Download PDF'}]({pdf_url(p)})")
    if p.get("ozet"):
        body.insert(0, "Bu çalışmanın yalnız özeti yayımlanmıştır (kongre özet kitabı)." if lang == "tr" else "Only the abstract of this paper was published (conference book of abstracts).")
    return f"""---
title: {q(title)}
authors:
{authors}
date: "{p['date']}"
publication_types: ["{p.get('pubtype', PTYPE[p['cat']])}"]
publication:
{pubyaml}
tags:
  - {q(CAT[lang][p['cat']])}
featured: {str(bool(p.get('featured'))).lower()}
apa: {q(apa(p, lang, True))}
{scholar_yaml}{links}---

{chr(10).join(x + chr(10) for x in body)}"""

AUTH_FULL = {ME: "Arıtürk, Mete Han", "Ahmet Göçen": "Göçen, Ahmet", "Mohannad Alhanahnah": "Alhanahnah, Mohannad",
  "Mehmet Büyüktuncay": "Büyüktuncay, Mehmet", "Kurtul Gülenç": "Gülenç, Kurtul", "Emine Cengiz": "Cengiz, Emine",
  "Sara Stanley": "Stanley, Sara", "Matheus de Vilhena Moraes": "Moraes, Matheus de Vilhena", "Ceren Boyacı": "Boyacı, Ceren"}
def bib(p):
    kind = {"makale":"article","bolum":"incollection","bildiri":"inproceedings","tez":"phdthesis" if "doktora" in p["slug"] else "mastersthesis","editorluk":"book","ceviri":"misc"}[p["cat"]]
    f = {"title": p.get("title", p.get("title_tr")), "year": p["date"][:4]}
    au = " and ".join(AUTH_FULL.get(a, a) for a in p["authors"])
    if p["cat"] == "editorluk": f["editor"] = au
    else: f["author"] = au
    if p["cat"] == "makale":
        f["journal"] = p["venue"]
        if p.get("volume"): f["volume"] = p["volume"]
        if p.get("issue") or p.get("issue_tr"): f["number"] = p.get("issue") or p.get("issue_tr")
        if p.get("pages") or p.get("pages_en"): f["pages"] = (p.get("pages") or p.get("pages_en")).replace("–","--")
    elif p["cat"] == "bolum":
        f["booktitle"] = p["book"]; f["editor"] = p["eds"].replace(" & ", " and "); f["publisher"] = p["publisher"]
        f["pages"] = (p.get("pp") or p.get("pages_tr","").replace("ss. ","")).replace("–","--")
    elif p["cat"] == "bildiri":
        f["booktitle"] = p["venue"]; f["pages"] = p["pp"].replace("–","--")
        if p.get("publisher"): f["publisher"] = p["publisher"]
    elif p["cat"] == "tez":
        f["school"] = "Ankara Üniversitesi" if p.get("lisans") else "Dokuz Eylül Üniversitesi"
    else:
        f["note"] = p["venue_tr"]
    if p.get("doi"): f["doi"] = p["doi"]
    key = "ariturk" + p["date"][:4] + p["slug"].replace("-","")[:12]
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f.items())
    return f"@{kind}{{{key},\n{body}\n}}\n"

T = {
 "tr": dict(
   alan="Çalışma Alanları",
   stats_title="Atıflar", stats_text="Sayılar Aralık 2026 itibarıyladır.",
   s1="Toplam Atıf", s2="h-indeksi", s3="i10-indeksi", s4="Atıf Alan Çalışma",
   haber="Öne Çıkanlar", all_pubs="Tüm Yayınlar",
   contact="İletişim", visit="Adres", connect="Bağlantılar",
   addr=["Afyon Kocatepe Üniversitesi", "Ahmet Necdet Sezer Kampüsü", "Fen-Edebiyat Fakültesi, Felsefe Bölümü, Ofis 227", "Gazlıgöl Yolu, 03200 Afyonkarahisar"],
   pubs_title="Akademik Faaliyetler", sec=dict(makale="Makaleler", bolum="Kitap Çalışmaları", editorluk="Editörlük", ceviri="Çeviriler", bildiri="Bildiriler", tez="Tezler"),
   ek=dict(konusma="Konuşmalar ve Etkinlikler", konusma_not="", hakem="Hakemlikler", hakem_n="{} değerlendirme", yonetilen="Yönetilen Tezler", gorev="Görevler", yurtdisi="Yurt Dışı Akademik Faaliyetler", odul="Ödüller ve Teşvikler"),
   cv_title="Özgeçmiş", awards="Ödüller", talks_title="Konuşmalar",
   menu=[("Ana Sayfa", "/", 10), ("Yayınlar", "yayinlar/", 20), ("Konuşmalar", "konusmalar/", 30), ("Özgeçmiş", "ozgecmis/", 40), ("İletişim", "iletisim/", 50)],
   pubs_slug="yayinlar", cv_slug="ozgecmis", talks_slug="konusmalar",
 ),
 "en": dict(
   alan="Research Areas",
   stats_title="Citations", stats_text="Figures as of December 2026.",
   s1="Total Citations", s2="h-index", s3="i10-index", s4="Cited Works",
   haber="Highlights", all_pubs="All Publications",
   contact="Contact", visit="Address", connect="Profiles",
   addr=["Afyon Kocatepe University", "Ahmet Necdet Sezer Campus", "Faculty of Science and Letters, Department of Philosophy, Office 227", "Gazlıgöl Yolu, 03200 Afyonkarahisar, Türkiye"],
   pubs_title="Academic Work", sec=dict(makale="Journal Articles", bolum="Book Chapters and Encyclopedia Entries", editorluk="Editorial Work", ceviri="Translations", bildiri="Conference Papers", tez="Theses"),
   ek=dict(konusma="Talks and Events", konusma_not="", hakem="Peer Review", hakem_n="{} reviews", yonetilen="Supervised Theses", gorev="Positions and Service", yurtdisi="Academic Activities Abroad", odul="Awards and Incentives"),
   cv_title="CV", awards="Awards", talks_title="Talks",
   menu=[("Home", "/", 10), ("Publications", "publications/", 20), ("Talks", "talks/", 30), ("CV", "cv/", 40), ("Contact", "contact/", 50)],
   pubs_slug="publications", cv_slug="cv", talks_slug="talks",
 ),
}

from faaliyet_veri import HAKEM, YONETILEN, GOREV, YURTDISI, ODUL
from simge import simge, simgeli
def liste(items):
    return "\n".join("- " + i for i in items)
def konusmalar(lang):
    """Konuşmalar: her satırda etkinliğin kendi afişi (assets/etkinlik/<ad>.jpg), layouts/_partials/dergi-etkinlik.html gösterir."""
    return [dict(foto=f"etkinlik/{e['ad']}.jpg", yil=e["yil"], baslik=e["baslik"], url=etkinlik.L[lang]["on"] + e["ad"] + "/", yer=f"{e['etkinlik']}, {e['tarih']}.") for e in etkinlik.oku(lang)]
def tum_yayinlar(lang, t):
    return f'<p class="secme-tum"><a href="/{"en/" if lang == "en" else ""}{t["pubs_slug"]}/">{html.escape(t["all_pubs"])} →</a></p>'
def md_block(id_, title, text, kartlar=None, kalan=None, say=0, etkinlikler=None):
    kart = f"      say: {say}\n" if say else ""
    if etkinlikler: kart += f"      etkinlikler: {json.dumps(etkinlikler, ensure_ascii=False)}\n"
    kart += f"      kartlar: {json.dumps(kartlar, ensure_ascii=False)}\n" if kartlar else ""
    if kalan: kart += f"      kalan: {json.dumps(kalan, ensure_ascii=False)}\n" + f"      ayrac_ilk: {json.dumps(haber.AYRAC_ILK)}\n"
    ind = "".join("        " + l + "\n" if l else "\n" for l in text.splitlines())
    return f"""  - block: markdown
    id: {id_}
    content:
      title: {q(title)}
      text: |-
{ind}{kart}    design:
      columns: '2'
"""

SOCIAL = [
  ("at-symbol", "/iletisim/"),
  ("academicons/orcid", "https://orcid.org/0000-0003-3773-9610"),
  ("academicons/google-scholar", "https://scholar.google.com/citations?user=y1ERKLUAAAAJ"),
  ("academicons/philpapers", "https://philpeople.org/profiles/mete-han-ariturk"),
  ("academicons/academia", "https://afyonkocatepe.academia.edu/metehanariturk"),
  ("academicons/researcherid", "https://www.webofscience.com/wos/author/record/R-9282-2018"),
  ("academicons/scopus", "https://www.scopus.com/authid/detail.uri?authorId=57194588795"),
]

for lang, t in T.items():
    cats = ["makale", "bolum", "bildiri", "editorluk", "ceviri"]  # tezler sayfanın en altında
    contact_id = "iletisim" if lang == "tr" else "contact"
    social = "\n".join(f"        - icon: {i}\n          url: {u}" for i, u in SOCIAL[1:])
    addr = "\n".join(f"          - {q(a)}" for a in t["addr"])
    w(f"content/{lang}/_index.md", f"""---
title: ''
summary: ''
date: 2026-12-20
type: landing

sections:
  - block: resume-biography-3
    content:
      username: me
      text: ''
      headings:
        about: ''
        education: ''
        interests: {q(t['alan'])}
      education: false  # eğitim, hemen alttaki kendi bölümünde
      konu_baglari: {json.dumps(konu.baglar(lang), ensure_ascii=False)}
    design:
      background:
        gradient_mesh:
          enable: true
      name:
        size: md
      avatar:
        size: medium
        shape: circle
  - block: egitim
    id: egitim
    content:
      username: me
  - block: atif-ozeti
    id: citations
    content:
      title: {q(t['stats_title'])}
      text: {q(t['stats_text'])}
      items:
        - statistic: "143"
          description: {q(t['s1'])}
          icon: hero/chat-bubble-left-right
        - statistic: "7"
          description: {q(t['s2'])}
          icon: hero/chart-bar
        - statistic: "5"
          description: {q(t['s3'])}
          icon: hero/chart-bar-square
        - statistic: "19"
          description: {q(t['s4'])}
          icon: hero/document-text
      link: {'atiflar/' if lang == 'tr' else 'citations/'}
{md_block("guncel", t["haber"], tum_yayinlar(lang, t), haber.kartlar(lang), haber.kalan(lang))}---
""")
    # Yayınlar sayfası
    blocks = ""
    def yayin_blok(c):
        return f"""  - block: collection
    id: {c}
    content:
      title: {q(t['sec'][c])}
      count: 0
      say: {sum(p["cat"] == c for p in PUBS)}
      filters:
        folders:
          - {t['pubs_slug']}
        tag: {q(CAT[lang][c])}
    design:
      view: citation
"""
    for c in cats:
        blocks += yayin_blok(c)
        if c == "bildiri":
            blocks += md_block("konusmalar", t["ek"]["konusma"], t["ek"]["konusma_not"], say=len(konusmalar(lang)), etkinlikler=konusmalar(lang))
    E = t["ek"]
    hk = [f"*{tr if lang == 'tr' else en}*" + (f" ({ek})" if (ek := "; ".join(x for x in (yil, (E["hakem_n"].format(n) if n != 1 or lang == "tr" else "1 review") if n else "", dz) if x)) else "")
          for tr, en, yil, n, dz in HAKEM]
    top = sum(h[3] for h in HAKEM)
    ozet = (f"{len(HAKEM)} dergide toplam {top} değerlendirme." if lang == "tr" else f"{top} reviews in total for {len(HAKEM)} journals.")
    blocks += md_block("hakemlik", E["hakem"], ozet + "\n\n" + liste(hk), say=len(hk))
    blocks += md_block("yonetilen", E["yonetilen"], liste([simge("tez") + x for x in YONETILEN[lang]]), say=len(YONETILEN[lang]))
    blocks += md_block("gorev", E["gorev"], liste([simgeli(x) for x in GOREV[lang]]), say=len(GOREV[lang]))
    blocks += md_block("yurtdisi", E["yurtdisi"], liste([simgeli(yurtdisi.bagla(x, lang)) for x in YURTDISI[lang]]), say=len(YURTDISI[lang]))
    blocks += yayin_blok("tez")
    # Görselli etkinlik kartları yalnız ana sayfadaki akışta (haber.py), burada küçük afişli liste var (Bildiriler'in altında)
    # Ödüller bu sayfadan kaldırıldı
    # blocks += md_block("odul", E["odul"], liste(ODUL[lang]))
    w(f"content/{lang}/{t['pubs_slug']}/_index.md", f"""---
title: {q(t['pubs_title'])}
type: landing
dergi: true
sections:
{blocks}---
""")
    for p in PUBS:
        w(f"content/{lang}/{t['pubs_slug']}/{p['slug']}/index.md", pub_page(p, lang))
    etkinlik.sayfalar(SITE, lang)
    yurtdisi.sayfalar(SITE, lang, YURTDISI[lang])
    konu.sayfalar(SITE, lang)
    # Özgeçmiş
    w(f"content/{lang}/{t['cv_slug']}.md", f"""---
title: {q(t['cv_title'])}
date: 2026-12-20
type: landing
design:
  spacing: '5rem'
sections:
  - block: resume-experience
    content:
      username: me
    design:
      date_format: 'January 2006'
      is_education_first: false
---
""")
    # Etiket ve yayın türü sayfaları yalnız iç süzme için: yayımlanmasın (sayfa nesnesi kalır, filtreler çalışır)
    for tax in ("tags", "publication_types"):
        w(f"content/{lang}/{tax}/_index.md", "---\ntitle: ''\nbuild:\n  render: never\ncascade:\n  build:\n    render: never\n---\n")
    # Yazar sayfaları tek kişilik sitede gereksiz: üretilmesin
    w(f"content/{lang}/authors/_index.md", "---\ntitle: ''\nbuild:\n  render: never\n  list: never\ncascade:\n  build:\n    render: never\n    list: never\n---\n")
print("ok")
