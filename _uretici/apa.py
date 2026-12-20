# APA 7 künye üretici (sitede "Atıf" düğmesi bunu gösterir ve kopyalar)
import re
from pubs import ME

AD = {ME: "Arıtürk, Mete Han", "Ahmet Göçen": "Göçen, Ahmet", "Mohammad Alhanahnah": "Alhanahnah, Mohammad",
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

def apa(p, lang):
    tr = lang == "tr"
    yil = p["date"][:4]
    au = yazarlar(p["authors"])
    title = p.get("title") or p.get("title_" + lang)
    c = p["cat"]
    if c == "makale":
        s = f"{au} ({yil}). {nokta(title)} <i>{p['venue']}</i>"
        if p.get("volume"): s += f", <i>{p['volume']}</i>"
        issue = p.get("issue_" + lang, p.get("issue", ""))
        if issue: s += f"({issue})" if p.get("volume") else f", ({issue})"
        pages = p.get("pages_" + lang, p.get("pages", ""))
        if pages: s += f", {pages}"
        return s + "." + doi(p)
    if c == "bolum":
        kitap, bas = kitap_bas(p["book"])
        if not tr and p.get("book_en"): bas = kitap_bas(p["book_en"])[1]
        pg = p.get("pages_" + lang) or (("ss. " if tr else "pp. ") + p["pp"])
        ic = f"{bas}, {pg}" if bas else pg
        ed = "Ed." if tr or p.get("single_ed") else "Eds."
        if tr:
            return f"{au} ({yil}). {nokta(title)} {p['eds']} ({ed}), <i>{kitap}</i> içinde ({ic}). {p['publisher']}." + doi(p)
        return f"{au} ({yil}). {nokta(title)} In {p['eds']} ({ed}), <i>{kitap}</i> ({ic}). {p['publisher']}." + doi(p)
    if c == "bildiri":
        venue = re.sub(r" \((tam metin|full paper)\)$", "", p["venue"])
        tek = "–" not in p["pp"]
        pg = ("s. " if tek else "ss. ") if tr else ("p. " if tek else "pp. ")
        pub = f" {p['publisher']}." if p.get("publisher") else ""
        if tr:
            return f"{au} ({yil}). {nokta(title)} <i>{venue}</i> içinde ({pg}{p['pp']}).{pub}" + doi(p)
        return f"{au} ({yil}). {nokta(title)} In <i>{venue}</i> ({pg}{p['pp']}).{pub}" + doi(p)
    if c == "tez":
        doktora = "doktora" in p["slug"]
        tur = ("Doktora tezi" if doktora else "Yüksek lisans tezi") if tr else ("Doctoral dissertation" if doktora else "Master's thesis")
        uni = "Dokuz Eylül Üniversitesi" if tr else "Dokuz Eylül University"
        return f"{au} ({yil}). <i>{title}</i> [{tur}, {uni}]."
    if c == "editorluk":
        ed = "Ed." if tr else "Eds."
        return f"{au} ({ed}). ({yil}). <i>{title}</i>. Nobel Akademik Yayıncılık."
    if p["slug"] == "neden-dusunmeliyiz":
        if tr:
            return (f"{au} ({yil}). <i>{title}</i> (N. P. Boyacı, K. Gülenç & M. H. Arıtürk, Çev.). "
                    "Dinozor Çocuk. (Özgün eser 2012)")
        return (f"{au} ({yil}). <i>{title}</i> (N. P. Boyacı, K. Gülenç, & M. H. Arıtürk, Trans.). "
                "Dinozor Çocuk. (Original work published 2012)")
    if p["slug"] == "iklim-krizindeki-etik-guclukler":
        if tr:
            return (f"{au} ({yil}). {title} (M. H. Arıtürk, Çev.). E. Cengiz & C. A. Cengiz (Ed.), "
                    "<i>İklim Krizi Üzerine Felsefi Yaklaşımlar</i> içinde (ss. 275–291). Nobel Bilimsel Eserler.")
        return (f"{au} ({yil}). {title} (M. H. Arıtürk, Trans.). In E. Cengiz & C. A. Cengiz (Eds.), "
                "<i>İklim Krizi Üzerine Felsefi Yaklaşımlar</i> (pp. 275–291). Nobel Bilimsel Eserler.")
    raise ValueError(p["slug"])
