# BibTeX ve RIS kayıtları (Atıf penceresindeki iki düğme). Alanlar apa.py ile aynı veriden gelir (pubs.py).
# Buradaki DOI, APA künyesinde olduğu gibi yalnız yayıncının DOI'sidir. DOI yoksa yayının bu sitedeki adresi yazılır.
import re, unicodedata
from pubs import ME
from apa import AD, kitap_bas, own
from cumle import cumle

SITE = "https://metehanariturk.com"
# Künyede "E. Cengiz" biçiminde duran kitap editörleri: ad başında kalır, soyadı virgülle öne alınır
SOYAD2 = {"Yolsal Murteza", "Arlı Çil"}  # iki sözcüklü soyadları

def _ters(ad):
    """'T. T. Gözütok' -> 'Gözütok, T. T.'"""
    p = ad.strip().split(" ")
    n = 2 if " ".join(p[-2:]) in SOYAD2 else 1
    return " ".join(p[-n:]) + ", " + " ".join(p[:-n])

def alanlar(p, isbn=None):
    """Yayının iki biçime de giden alanları."""
    c, tr, slug = p["cat"], own(p) == "tr", p["slug"]
    x = dict(slug=slug, tur=c, baslik=p.get("title") or p.get("title_tr"), yil=p["date"][:4], yazar=[AD.get(a, a) for a in p["authors"]],
             editor=[], cevirmen=[], dil="tr" if tr else "en", doi=p.get("doi"), isbn=isbn,
             url=f"{SITE}{'/yayinlar/' if tr else '/en/publications/'}{slug}/")
    if c == "makale":
        x.update(dergi=p["venue"], cilt=p.get("volume"), sayi=p.get("issue") or p.get("issue_tr"), sayfa=p.get("pages"))
        if not x["sayfa"] and p.get("pages_en"): x["makale_no"] = re.sub(r"\D", "", p["pages_en"])  # "Article 513"
    elif c == "bolum":
        kitap, bas = kitap_bas(p["book"])
        x.update(kitap=kitap, baski=re.sub(r"\D", "", bas), editor=[_ters(e) for e in p["eds"].split(" & ")], yayinci=p["publisher"],
                 sayfa=p.get("pp") or p["pages_tr"].replace("ss. ", ""))
    elif c == "bildiri":
        x.update(kitap=re.sub(r" \((tam metin|full paper)\)$", "", p["venue"]), sayfa=p["pp"], yayinci=p.get("publisher"))
    elif c == "tez":
        x.update(kurum="Ankara Üniversitesi" if p.get("lisans") else "Dokuz Eylül Üniversitesi",
                 derece="Lisans bitirme tezi" if p.get("lisans") else "Doktora tezi" if "doktora" in slug else "Yüksek lisans tezi")
    elif c == "editorluk":
        x.update(editor=x["yazar"], yazar=[], yayinci="Nobel Akademik Yayıncılık")
    elif slug == "neden-dusunmeliyiz":
        x.update(cevirmen=["Boyacı, N. P.", "Gülenç, Kurtul", AD[ME]], yayinci="Dinozor Çocuk")
    elif slug == "iklim-krizindeki-etik-guclukler":
        x.update(cevirmen=[AD[ME]], kitap="İklim Krizi Üzerine Felsefi Yaklaşımlar", editor=["Cengiz, E.", "Cengiz, C. A."], sayfa="275–291", yayinci="Nobel Bilimsel Eserler")
    else:
        raise ValueError(f"kunye.py: {slug} için kayıt yok")
    return x

def _bib_baslik(x):
    """BibTeX biçemleri başlığı küçük harfe çevirir. Türkçe başlık bütünüyle, İngilizcede özel ad ve kısaltmalar ayraçla korunur."""
    if x["dil"] == "tr": return "{" + x["baslik"] + "}"
    ham, duz = x["baslik"].split(" "), cumle(x["baslik"], False).split(" ")
    def koru(i, h, d):
        ilk = not i or ham[i - 1].endswith((":", "?"))
        buyuk = d.strip('"(')[:1].isupper() and not ilk
        return re.sub(r"[\w'’.-]*\w", lambda m: "{" + m[0] + "}", h, count=1) if buyuk or re.search("[A-Z]{2}", h) else h
    return " ".join(koru(i, h, d) for i, (h, d) in enumerate(zip(ham, duz, strict=True)))

def bib(p, isbn=None):
    if p.get("dergi"): return ""
    x = alanlar(p, isbn)
    c = x["tur"]
    tur = {"makale": "article", "bolum": "incollection", "bildiri": "inproceedings", "editorluk": "book",
           "ceviri": "incollection" if x.get("kitap") else "book",
           "tez": "phdthesis" if x.get("derece") == "Doktora tezi" else "mastersthesis"}[c]
    kisi = lambda a: " and ".join(a)
    tire = lambda s: s and s.replace("–", "--")
    f = [("author", kisi(x["yazar"])), ("editor", kisi(x["editor"])), ("translator", kisi(x["cevirmen"])), ("title", _bib_baslik(x)),
         ("journal", x.get("dergi")), ("booktitle", x.get("kitap")), ("edition", x.get("baski")), ("school", x.get("kurum")),
         ("type", x["derece"] if x.get("derece") else None), ("publisher", x.get("yayinci")), ("year", x["yil"]),
         ("volume", x.get("cilt")), ("number", x.get("sayi")), ("pages", tire(x.get("sayfa") or x.get("makale_no"))),
         ("isbn", x["isbn"]), ("doi", x["doi"]), ("url", None if x["doi"] else x["url"]), ("language", "Turkish" if x["dil"] == "tr" else "English")]
    kac = lambda k, v: v if k in ("url", "doi") else re.sub(r"([&%#_])", r"\\\1", v)  # LaTeX'in özel imleri
    ilk = (x["yazar"] or x["editor"])[0].split(",")[0].replace("ı", "i")
    ilk = re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", ilk.lower()))
    anahtar = f"{ilk}{x['yil']}{''.join(x['slug'].split('-')[:2])}"
    return f"@{tur}{{{anahtar},\n" + ",\n".join(f"  {k} = {{{kac(k, v)}}}" for k, v in f if v) + "\n}"

def ris(p, isbn=None):
    if p.get("dergi"): return ""
    x = alanlar(p, isbn)
    tur = {"makale": "JOUR", "bolum": "CHAP", "bildiri": "CPAPER" if not x.get("yayinci") else "CONF", "tez": "THES", "editorluk": "BOOK",
           "ceviri": "CHAP" if x.get("kitap") else "BOOK"}[x["tur"]]
    sayfa = x.get("sayfa") or x.get("makale_no") or ""
    say = [sayfa] if "," in sayfa else sayfa.split("–")  # "58–60, 85–86" ilk ve son sayfaya bölünmez
    f = [("TY", tur)] + [("AU" if x["yazar"] else "ED", a) for a in x["yazar"] or x["editor"]] + [("A2", a) for a in x["editor"] if x["yazar"]]
    f += [("A4", a) for a in x["cevirmen"]]
    f += [("PY", x["yil"]), ("TI", x["baslik"]), ("T2", x.get("dergi") or x.get("kitap")), ("ET", x.get("baski")), ("M3", x.get("derece")),
          ("PB", x.get("yayinci") or x.get("kurum")), ("VL", x.get("cilt")), ("IS", x.get("sayi")), ("SP", say[0]),
          ("EP", say[-1] if len(say) > 1 else None), ("SN", x["isbn"]), ("DO", x["doi"]), ("UR", f"https://doi.org/{x['doi']}" if x["doi"] else x["url"]),
          ("LA", x["dil"])]
    return "\n".join(f"{k}  - {v}" for k, v in f if v) + "\nER  - "
