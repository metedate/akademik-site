# APA 7 künye üretici (sitede "Atıf" düğmesi bunu gösterir ve kopyalar)
import re
from pubs import ME
from cumle import cumle

AD = {ME: "Arıtürk, Mete Han", "Ahmet Göçen": "Göçen, Ahmet", "Mohannad Alhanahnah": "Alhanahnah, Mohannad",
  "Mehmet Büyüktuncay": "Büyüktuncay, Mehmet", "Kurtul Gülenç": "Gülenç, Kurtul", "Emine Cengiz": "Cengiz, Emine",
  "Sara Stanley": "Stanley, Sara", "Matheus de Vilhena Moraes": "Moraes, Matheus de Vilhena", "Ceren Boyacı": "Boyacı, Ceren"}

def kisa(full):
    soy, ad = full.split(", ", 1)
    parca = [w if w.islower() else w[0] + "." for w in ad.split()]
    return f"{soy}, {' '.join(parca)}"

def yazarlar(lst):
    a = [kisa(AD.get(x, x)) for x in lst]
    if len(a) == 1: return a[0]
    if len(a) == 2: return f"{a[0]}, & {a[1]}"
    return ", ".join(a[:-1]) + f", & {a[-1]}"

def nokta(s):
    return s if s[-1] in ".?!" else s + "."

def doi(p):
    return f" https://doi.org/{p['doi']}" if p.get("doi") else ""

def kitap_bas(book):
    m = re.match(r"^(.*?) \((.*)\)$", book)
    return (m.group(1), m.group(2)) if m else (book, "")

def own(p):
    """Eserin kendi dili: tr ya da en."""
    return "tr" if (p.get("en_title") or p.get("title_tr")) else "en"

def pdf_url(p):
    """Yayın PDF'i, eserin kendi dilindeki sayfayla aynı klasörde durur (Google Akademik'in koşulu)."""
    return ("/yayinlar/" if own(p) == "tr" else "/en/publications/") + f"{p['slug']}/{p['slug']}.pdf"

def apa(p, lang, duzen=False):
    """duzen=True: makale, bölüm, kitap ve tez başlıkları APA 7'deki gibi cümle düzeninde (Atıf penceresi)."""
    tr = lang == "tr"
    yil = p["date"][:4]
    au = yazarlar(p["authors"])
    title = p.get("title") or p.get("title_" + lang)
    otr = own(p) == "tr"
    C = (lambda s, t: cumle(s, t)) if duzen else (lambda s, t: s)
    if p.get("dergi"): return ""  # dergi görevi: künye düğmesi yok
    title = C(title, otr)
    c = p["cat"]
    # APA 7: İngilizce künyede Türkçe başlığın ardından köşeli ayraç içinde İngilizce karşılığı
    ek = f" [{C(p['en_title'], False)}]" if (not tr and p.get("en_title")) else ""
    t_ = f"{title}{ek}." if ek else nokta(title)
    if c == "makale":
        s = f"{au} ({yil}). {t_} <i>{p['venue']}</i>"
        if p.get("volume"): s += f", <i>{p['volume']}</i>"
        issue = p.get("issue_" + lang, p.get("issue", ""))
        if issue: s += f"({issue})" if p.get("volume") else f", ({issue})"
        pages = p.get("pages_" + lang, p.get("pages", ""))
        if pages: s += f", {pages}"
        return s + "." + doi(p)
    if c == "bolum":
        kitap, bas = kitap_bas(p["book"])
        kitap = C(kitap, otr)
        if not tr and p.get("book_en"): bas = kitap_bas(p["book_en"])[1]
        pg = p.get("pages_" + lang) or (("ss. " if tr else "pp. ") + p["pp"])
        ic = f"{bas}, {pg}" if bas else pg
        ed = "Ed." if tr or p.get("single_ed") else "Eds."
        if tr:
            return f"{au} ({yil}). {t_} {p['eds']} ({ed}), <i>{kitap}</i> içinde ({ic}). {p['publisher']}." + doi(p)
        return f"{au} ({yil}). {t_} In {p['eds']} ({ed}), <i>{kitap}</i> ({ic}). {p['publisher']}." + doi(p)
    if c == "bildiri":
        if p.get("ozet"):  # yalnız özeti basılmış bildiri
            t_ = f"{title} [{'Özet' if tr else 'Abstract'}]."
        venue = re.sub(r" \((tam metin|full paper)\)$", "", p["venue"])
        tek = "–" not in p["pp"]
        pg = ("s. " if tek else "ss. ") if tr else ("p. " if tek else "pp. ")
        pub = f" {p['publisher']}." if p.get("publisher") else ""
        if tr:
            return f"{au} ({yil}). {t_} <i>{venue}</i> içinde ({pg}{p['pp']}).{pub}" + doi(p)
        return f"{au} ({yil}). {t_} In <i>{venue}</i> ({pg}{p['pp']}).{pub}" + doi(p)
    if c == "tez" and p.get("lisans"):
        tur = "Lisans bitirme tezi" if tr else "Bachelor's thesis"
        uni = "Ankara Üniversitesi" if tr else "Ankara University"
        return f"{au} ({yil}). <i>{title}</i>{ek} [{tur}, {uni}]."
    if c == "tez":
        doktora = "doktora" in p["slug"]
        tur = ("Doktora tezi" if doktora else "Yüksek lisans tezi") if tr else ("Doctoral dissertation" if doktora else "Master's thesis")
        uni = "Dokuz Eylül Üniversitesi" if tr else "Dokuz Eylül University"
        return f"{au} ({yil}). <i>{title}</i>{ek} [{tur}, {uni}]."
    if c == "editorluk":
        ed = "Ed." if tr else "Eds."
        return f"{au} ({ed}). ({yil}). <i>{title}</i>{ek}. Nobel Akademik Yayıncılık."
    if p["slug"] == "neden-dusunmeliyiz":
        if tr:
            return (f"{au} ({yil}). <i>{title}</i> (N. P. Boyacı, K. Gülenç & M. H. Arıtürk, Çev.). "
                    "Dinozor Çocuk. (Özgün eser 2012)")
        return (f"{au} ({yil}). <i>{title}</i>{ek} (N. P. Boyacı, K. Gülenç, & M. H. Arıtürk, Trans.). "
                "Dinozor Çocuk. (Original work published 2012)")
    if p["slug"] == "iklim-krizindeki-etik-guclukler":
        if tr:
            return (f"{au} ({yil}). {title} (M. H. Arıtürk, Çev.). E. Cengiz & C. A. Cengiz (Ed.), "
                    f"<i>{C('İklim Krizi Üzerine Felsefi Yaklaşımlar', True)}</i> içinde (ss. 275–291). Nobel Bilimsel Eserler.")
        return (f"{au} ({yil}). {title}{ek} (M. H. Arıtürk, Trans.). In E. Cengiz & C. A. Cengiz (Eds.), "
                f"<i>{C('İklim Krizi Üzerine Felsefi Yaklaşımlar', True)}</i> (pp. 275–291). Nobel Bilimsel Eserler.")
    raise ValueError(p["slug"])

def scholar(p, has_pdf, isbn=None):
    """Google Akademik için citation_* alanları: [(ad, değer), ...]"""
    title = p.get("title") or p.get("title_tr")
    out = [("citation_title", title)]
    for a in p["authors"]:
        out.append(("citation_author", AD.get(a, a)))
    out.append(("citation_publication_date", p["date"][:4]))
    c = p["cat"]
    if c == "makale":
        out.append(("citation_journal_title", p["venue"]))
        if p.get("volume"): out.append(("citation_volume", p["volume"]))
        sayi = p.get("issue") or p.get("issue_tr")
        if sayi: out.append(("citation_issue", sayi))
        pg = p.get("pages") or re.sub(r"\D*(\d+)$", r"\1", p.get("pages_en", ""))  # "Article 513": makale numarası
    elif c == "bolum":
        out.append(("citation_inbook_title", kitap_bas(p["book"])[0]))
        out.append(("citation_publisher", p["publisher"]))
        if isbn: out.append(("citation_isbn", isbn))
        pg = p.get("pp", "")
    elif c == "bildiri":
        out.append(("citation_conference_title", re.sub(r" \((tam metin|full paper)\)$", "", p["venue"])))
        if p.get("publisher"): out.append(("citation_publisher", p["publisher"]))
        pg = p.get("pp", "")
    elif c == "tez":
        out.append(("citation_dissertation_institution", "Dokuz Eylül Üniversitesi"))
        pg = ""
    else:
        pg = ""
    if pg and re.fullmatch(r"\d+–\d+", pg):
        a, b = pg.split("–"); out += [("citation_firstpage", a), ("citation_lastpage", b)]
    elif pg and pg.isdigit():
        out.append(("citation_firstpage", pg))
    if p.get("doi"): out.append(("citation_doi", p["doi"]))
    if has_pdf: out.append(("citation_pdf_url", "https://metehanariturk.com" + pdf_url(p)))
    return out
