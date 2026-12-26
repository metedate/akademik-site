# Özgeçmiş PDF'inin tasarımı (Mete seçti, 26 Aralık 2026): Garamond, solda mavi yıllar, sağ üstte yuvarlak profil fotoğrafı.
# cv_detay.py çağırır. Sayfayı HTML olarak kurar, Chromium ile A4 PDF'e basar.
import glob, html, os, re, shutil, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__))
FOTO = os.path.join(D, "..", "assets", "media", "authors", "me.jpg")
# e-posta harf şekli olarak (metin değil, botlar okumasın)
EPOSTA = open(os.path.join(D, "eposta_cv.svg"), encoding="utf-8").read()
ARALIK = {"latin-ext": "U+0100-02BA,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20C0",
          "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212"}

def font():
    return "".join(f"@font-face{{font-family:Garamond;font-style:{st};font-weight:400 800;unicode-range:{ur};"
                   f"src:url(file://{D}/yazitipi/eb-garamond-{alt}-wght-{st}.woff2)}}" for st in ("normal", "italic") for alt, ur in ARALIK.items())

CSS = """
@page { size: 210mm 297mm; margin: 17mm 20mm 18mm;
  @bottom-left { content: "Mete Han Arıtürk"; font: 400 9.5pt Garamond; color: #64748b; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 400 9.5pt Garamond; color: #64748b; } }
@page:first { @bottom-left { content: ""; } }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font: 400 11pt/1.34 Garamond; color: #1e293b; font-variant-numeric: lining-nums; -webkit-print-color-adjust: exact; }
a { color: inherit; text-decoration: none; }
p { overflow-wrap: break-word; }
header { position: relative; min-height: 33mm; padding: 3.5mm 38mm 0 0; margin-bottom: 1mm; }
.foto { position: absolute; right: 0; top: 0; width: 31mm; height: 31mm; border-radius: 50%; object-fit: cover; }
h1 { font-size: 33pt; font-weight: 500; letter-spacing: -.005em; line-height: 1.05; color: #0f172a; }
.unvan { margin-top: 2mm; font-size: 13pt; color: #475569; }
.iletisim { margin-top: 3mm; display: flex; gap: 8mm; font-size: 11pt; color: #1d4ed8; }
.eposta-svg { height: 1.3em; width: auto; vertical-align: -.3em; margin-left: -.05em; }
h2 { position: relative; margin-bottom: 2.6mm; padding: 5mm 0 0 27mm; font-size: 16pt; line-height: 1.2; font-weight: 600; color: #0f172a; }
h2::before { content: ""; position: absolute; left: 0; bottom: 2.4mm; width: 21mm; height: .3mm; background: #1d4ed8; }
.bas, .kayit, .cift { break-inside: avoid; }
.kayit { display: grid; grid-template-columns: 22mm 1fr; column-gap: 5mm; margin-bottom: 1.75mm; }
.kayit > div { min-width: 0; }
.yil { color: #1d4ed8; font-weight: 500; }
.ad { font-weight: 600; color: #0f172a; }
.alt { color: #526077; font-size: 10.6pt; text-wrap: pretty; }
.yayin .ad { font-weight: 400; color: #1e293b; }
.yayin b { font-weight: 600; }
.yayin a { color: #1d4ed8; }
.cift { display: grid; grid-template-columns: 1fr 1fr; column-gap: 7mm; padding-left: 27mm; }
.cift .kayit { grid-template-columns: 1fr; font-size: 10.6pt; line-height: 1.3; margin-bottom: 1.6mm; }
.cift .alt { font-size: 10pt; }
"""

def yaz(x):
    """Veri satırındaki *eğik*, "tırnak" ve <bağlantı> işaretlerini HTML'e çevirir, Mete'nin adını koyu yapar."""
    x = html.escape(x, quote=False)
    x = re.sub(r'"([^"]*)"', r"“\1”", x).replace("'", "’")
    x = re.sub(r"\*(.+?)\*", r"<i>\1</i>", x)
    x = re.sub(r"&lt;(https?://\S+?)&gt;", lambda m: f'<a href="{m[1]}">{re.sub("^https?://", "", m[1])}</a>', x)
    return re.sub(r"(Arıtürk, M\. H\.)", r"<b>\1</b>", x)

def kayit(ad, alt="", yil=None):
    satirlar = alt if isinstance(alt, list) else [alt]
    return ('<div class="kayit">' + (f'<span class="yil">{yil}</span>' if yil is not None else "") + f'<div><p class="ad">{yaz(ad)}</p>'
            + "".join(f'<p class="alt">{yaz(a)}</p>' for a in satirlar if a) + "</div></div>")

def bolum(baslik, kayitlar, sinif=""):
    """Başlık ilk kayıttan ayrılıp sayfa sonunda tek kalmasın diye ikisi aynı kutudadır."""
    return f'<section class="{sinif}"><div class="bas"><h2>{yaz(baslik)}</h2>{kayitlar[0]}</div>{"".join(kayitlar[1:])}</section>'

def chromium():
    adaylar = ["/opt/pw-browsers/chromium", *sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome")), "chromium", "google-chrome",
               "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for a in adaylar:
        if (y := shutil.which(a)): return y
    raise SystemExit("cv_pdf: Chromium bulunamadı, PDF üretilemedi")

def uret(lang, bolumler, cikti):
    tr = lang == "tr"
    unvan = "Doç. Dr., Felsefe Bölümü, Afyon Kocatepe Üniversitesi" if tr else "Associate Professor of Philosophy<br>Department of Philosophy, Afyon Kocatepe University"
    with tempfile.TemporaryDirectory() as d:
        foto = os.path.join(d, "foto.jpg")
        subprocess.run(["convert", FOTO, "-resize", "640x640", "-quality", "90", foto], check=True)
        sayfa = (f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>Mete Han Arıtürk, {"Özgeçmiş" if tr else "Curriculum Vitae"}</title>'
                 f'<style>{font()}{CSS}</style><header><img class="foto" src="foto.jpg" alt="Mete Han Arıtürk"><h1>Mete Han Arıtürk</h1><p class="unvan">{unvan}</p>'
                 f'<p class="iletisim"><span>{EPOSTA}</span><a href="https://metehanariturk.com">metehanariturk.com</a>'
                 f'<a href="https://orcid.org/0000-0003-3773-9610">ORCID 0000-0003-3773-9610</a></p></header>' + "".join(bolumler))
        h, p = os.path.join(d, "cv.html"), os.path.join(d, "cv.pdf")
        open(h, "w", encoding="utf-8").write(sayfa)
        subprocess.run([chromium(), "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", f"--user-data-dir={d}/profil",
                        "--no-pdf-header-footer", f"--print-to-pdf={p}", "file://" + h], check=True, capture_output=True, timeout=120)
        shutil.copyfile(p, cikti)
