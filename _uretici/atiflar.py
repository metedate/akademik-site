# Atıflar sayfasını (TR/EN) atiflar_veri.py'den üretir. Kullanım: python3 -I _uretici/atiflar.py SITE_DIR
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atiflar_veri import W, R
from atif_en import en as apa_en
from pubs import PUBS
from baslik import kunye
import json
KAYIT, SRC = {}, {}
NIT = [0] * 8  # atif_kayit.json "nit": Atıf Takibi tablosundaki Endeks / Tür sütunundan
def nk(a): return re.sub(r"\W", "", a.lower())[:120]
for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "atif_kayit.json"), encoding="utf-8")):
    NIT[r["nit"]] += 1
    if r.get("src"):
        SRC.setdefault(nk(r["apa"]), r["src"])
    if os.path.exists(os.path.join(sys.argv[1], "static/atif", r["k"] + ".pdf")):
        KAYIT.setdefault(nk(r["apa"]), []).append(r["k"])
SITE = sys.argv[1]
ORDER = "aâbcçdefgğhıiîjklmnoöprsştuüûvwxyzабвгдежзийклмнопрстуфхцчшщъыьэюя"
def key(s):
    s = s.lower()
    return [ORDER.index(ch) if ch in ORDER else 200 + ord(ch) for ch in s]
def linkify(t):
    t = html.escape(t, quote=False)
    return re.sub(r'(https?://[^\s<]+?)(?=[.,]?(?:\s|$))', lambda m: f'<a href="{m.group(1)}" target="_blank" rel="noopener">{m.group(1)}</a>', t)
LANGS = {"tr": ["Türkçe", "İngilizce", "Portekizce", "Endonezce", "Rusça"],
         "en": ["Turkish", "English", "Portuguese", "Indonesian", "Russian"]}
TYPES = {"tr": ["Makale", "Yüksek Lisans Tezi", "Doktora Tezi", "Kitap ve Kitap Bölümü", "Bildiri", "Web Sitesi", "Ön Baskı"],
         "en": ["Articles", "Master's Theses", "PhD Theses", "Books and Chapters", "Conference Papers", "Websites", "Preprint"]}
# Atıf yapan yayının tür simgesi (TYPES sırasıyla; Lucide çizimleri, ISC lisansı)
TEKIL = {"tr": ["Makale", "Yüksek Lisans Tezi", "Doktora Tezi", "Kitap ya da Kitap Bölümü", "Bildiri", "Web Sitesi", "Ön Baskı"],
         "en": ["Article", "Master's Thesis", "PhD Thesis", "Book or Chapter", "Conference Paper", "Website", "Preprint"]}
SIMGE = [
    '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',  # file-text
    '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',  # graduation-cap
    '<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/>',  # award
    '<path d="M12 5v16"/><path d="M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"/>',  # book-open
    '<g fill="currentColor" stroke="none"><circle cx="12" cy="4" r="3.3"/><path d="M6.4 12.6v-.4a4.2 4.2 0 0 1 3.8-4L12 10l1.8-1.8a4.2 4.2 0 0 1 3.8 4v.4z"/><path d="M3.6 13.7h16.8a.6.6 0 0 1 .6.75l-.7 2.6a.6.6 0 0 1-.6.45h-.9V23h-1.5v-6.8H6.7V23H5.2v-5.5h-.9a.6.6 0 0 1-.6-.45l-.7-2.6a.6.6 0 0 1 .6-.75z"/><path d="M8.6 18.2h6.8v1.3H8.6zM8.6 21.3h6.8v1.3H8.6z"/></g>',  # kürsüde konuşan biri (kendi çizimimiz)
    '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',  # globe
    '<path d="M14.364 13.634a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506l4.013-4.009a1 1 0 0 0-3.004-3.004z"/><path d="M14.487 7.858A1 1 0 0 1 14 7V2"/><path d="M20 19.645V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l2.516 2.516"/><path d="M8 18h1"/>',  # file-pen-line
]
SIMGELER = '<svg class="cit-simgeler" width="0" height="0" aria-hidden="true">' + "".join(f'<symbol id="ct{i}" viewBox="0 0 24 24">{x}</symbol>' for i, x in enumerate(SIMGE)) + '</svg>'
def simge(i, renk=None, ad=""):
    # "Türe Göre" dağılımında simge dilimin rengindedir. Künye listesinde renk verilmez, hepsi Akademik Faaliyetler'deki
    # vurgu mavisidir (Mete, 27 Aralık 2026). Ad verilmezse simge yalnız süstür
    et = f' role="img" aria-label="{html.escape(ad)}" title="{html.escape(ad)}"' if ad else ' aria-hidden="true"'
    stil = f' style="--tur:{renk}"' if renk else ""
    return f'<span class="cit-tur"{stil}{et}><svg><use href="#ct{i}"/></svg></span>'
# Dillerin bayrakları (LANGS sırasıyla), kareyi kenarına kadar doldurur (Mete, 28 Aralık 2026). flag-icons çizimleri, MIT lisansı. Portekiz'inki küçük boy için sadeleştirildi
BAYRAK = [
    '<path fill="#e30a17" d="M0 0h512v512H0z"/><circle cx="212" cy="256" r="128" fill="#fff"/><circle cx="244" cy="256" r="102.4" fill="#e30a17"/><path fill="#fff" d="M312.2 256 428 218.4l-71.5 98.5V195.1l71.5 98.5z"/>',  # Türkçe
    '<path fill="#012169" d="M0 0h512v512H0z"/><path fill="#fff" d="M0 0h72.4L512 439.6V512h-72.4L0 72.4Zm439.6 0H512v72.4L72.4 512H0v-72.4Z"/><path fill="#c8102e" d="M304.3 256 512 463.7V512L256 256ZM256 304.3 48.3 512H0l256-256ZM0 0l256 256h-48.3L0 48.3Zm463.7 0H512L256 256v-48.3Z"/><path fill="#fff" d="M170.7 0v512h170.7V0zM0 170.7v170.7h512V170.7z"/><path fill="#c8102e" d="M204.8 0v512h102.4V0zM0 204.8v102.4h512V204.8z"/>',  # İngilizce
    '<path fill="#da291c" d="M0 0h512v512H0z"/><path fill="#046a38" d="M0 0h205v512H0z"/><circle cx="205" cy="256" r="104" fill="#ffe900"/><path fill="#fff" d="M141 188h128v76a64 64 0 0 1-128 0z"/><path fill="#da291c" fill-rule="evenodd" d="M141 188h128v76a64 64 0 0 1-128 0zm28 26v50a36 36 0 0 0 72 0v-50z"/>',  # Portekizce
    '<path fill="#e70011" d="M0 0h512v512H0z"/><path fill="#fff" d="M0 256h512v256H0Z"/>',  # Endonezce
    '<path fill="#fff" d="M0 0h512v512H0z"/><path fill="#0039a6" d="M0 170.7h512V512H0z"/><path fill="#d52b1e" d="M0 341.3h512V512H0z"/>',  # Rusça
]
# "En Çok Atıf Alan Çalışmalar" simgeleri: çalışmanın filozofu (static/simge/<ad>.webp, _uretici/atif_portre.py keser) ya da konusunu anlatan çizim (Lucide)
ESER_PORTRE = {"pla": "platon", "tek": "herbert-marcuse", "dr": "axel-honneth", "ihe": "herbert-marcuse", "cf": "gareth-matthews",
               "yl": "niccolo-machiavelli", "hab": "jurgen-habermas", "heg": "georg-wilhelm-friedrich-hegel"}
ESER_CIZIM = {None: '<path d="m16 6 4 14"/><path d="M12 6v14"/><path d="M8 8v12"/><path d="M4 4v16"/>'}  # None: kalan çalışmalar
def bayrak(i):
    return f'<span class="cit-tur cit-bayrak" aria-hidden="true"><svg viewBox="0 0 512 512">{BAYRAK[i]}</svg></span>'
def eser_simge(x, renk):
    if x in ESER_CIZIM:
        return f'<span class="cit-tur" style="--tur:{renk}" aria-hidden="true"><svg viewBox="0 0 24 24">{ESER_CIZIM[x]}</svg></span>'
    ad = ESER_PORTRE.get(x)
    if not ad or not os.path.exists(os.path.join(SITE, "static/simge", ad + ".webp")):
        raise SystemExit(f"atiflar.py: listeye giren '{x}' çalışmasının simgesi yok. ESER_PORTRE'ye (portre için atif_portre.py) ya da ESER_CIZIM'e ekle.")
    return f'<span class="cit-tur cit-portre" style="--tur:{renk}" aria-hidden="true"><img src="/simge/{ad}.webp" width="112" height="112" alt="" loading="lazy" decoding="async"></span>'
NITS = {"tr": ["SSCI / AHCI", "ESCI", "Scopus", "TR Dizin", "Doktora Tezi", "Yüksek Lisans Tezi", "Kitap ve Kitap Bölümü", "Diğer"],
        "en": ["SSCI / AHCI", "ESCI", "Scopus", "TR Dizin", "PhD Theses", "Master's Theses", "Books and Chapters", "Other"]}
def sirala(adlar, sayilar):
    # Dağılım listeleri çoktan aza doğru dizilir
    return zip(*sorted(zip(adlar, sayilar), key=lambda x: -x[1]))
def kisa(t):
    # Her başlığa boşluk dahil 16 karakter; uzunsa kesilip "…" eklenir
    return t if len(t) <= 16 else t[:16].rstrip(" ,:;") + "…"
def dil(a):
    if re.search(r"[А-Яа-я]", a): return 4
    if re.search(r"Racionalidades|Papel do Design", a, re.I): return 2
    if re.search(r"Budaya konsumerisme", a, re.I): return 3
    m = re.match(r"^.*?\(\d{4}[^)]*\)\. (.*?)(?:[.?] [A-ZÇĞİÖŞÜ]|\[| \(Tez)", a)
    ti = m.group(1) if m else a
    if re.search(r"\b(the|of)\b", ti, re.I): return 1  # İngilizce başlıkta Türkçe harfli özel ad geçebilir (Yusuf Atılgan)
    if re.search(r"[çğıöşüÇĞİÖŞÜâî]", ti) or re.search(r"\b(ve|bir|üzerine|bağlamında)\b", ti, re.I): return 0
    if re.search(r"\b(the|of|and|in|on|for|a)\b", ti, re.I): return 1
    return 0
def tur(a):
    if re.search(r"Vikipedi|filmhafizasi|tesadernegi", a, re.I): return 5
    if re.search(r"\[(Preprint|Ön baskı)\]", a, re.I): return 6
    if re.search(r"Doktora tezi|doctoral|Doctoral dissertation|doutorado", a, re.I): return 2
    if re.search(r"tezi,|thesis|\[Tez,|mestrado|dissertation", a, re.I): return 1
    if re.search(r"Kongre|Congress|Sempozyum|bildiri|Vikipedi|Conference", a, re.I): return 4
    if re.search(r" içinde|\(Eds?\.\)|\(Ed\.\)", a): return 3
    if re.search(r", \(?\d+\)?(\(\d+\))?, (e?\d|\d+–)", a) or re.search(r", \(\d+\), ", a): return 0
    if re.search(r"Dergisi|Journal|Review|, \d+, Article \d+", a): return 0
    return 3
# yıl -> {apa: [eser]}
years = {}
for y, w, apa in R:
    years.setdefault(y, {}).setdefault(apa, []).append(w)
total = len(R); pubs = sum(len(v) for v in years.values()); works = len({w for _, w, _ in R})
WC = sorted(((x, sum(1 for _, w, _ in R if w == x)) for x in W), key=lambda z: -z[1])
counts = {y: sum(len(v) for v in d.values()) for y, d in years.items()}
APAS = [a for d in years.values() for a in d]
DIL = [0] * 5; TUR = [0] * 7
for a in APAS:
    DIL[dil(a)] += 1; TUR[tur(a)] += 1
PAL = ["#60a5fa", "#f59e0b", "#34d399", "#f472b6", "#a78bfa", "#ef4444", "#eab308", "#22d3ee", "#94a3b8"]
def yuzde(x, tr): return f"%{x:.0f}" if tr else f"{x:.0f}%"
PAL8 = ["#ef4444", "#f59e0b", "#eab308", "#34d399", "#60a5fa", "#a78bfa", "#f472b6", "#94a3b8"]
TUR_SIRA = sorted(range(7), key=lambda i: -TUR[i])  # sirala() ile aynı sıra
TUR_RENK = {i: PAL[n] for n, i in enumerate(TUR_SIRA)}
def pasta(baslik, adlar, sayilar, PAL=PAL, tr=True, simgeler=None):
    tot = sum(sayilar); acc = 0; seg = []
    for i, n in enumerate(sayilar):
        if not n: continue
        seg.append(f"{PAL[i]} {acc/tot*360:.1f}deg {(acc+n)/tot*360:.1f}deg"); acc += n
    leg = "".join(f'<li>{simgeler[i] if simgeler else f'<i style="background:{PAL[i]}"></i>'}{adlar[i]} <b>{n}</b> <span>({yuzde(n/tot*100, tr)})</span></li>' for i, n in enumerate(sayilar) if n)
    return f'<figure class="cit-pie"><div class="d" style="background:conic-gradient({", ".join(seg)})"><span>{tot}</span></div><figcaption><strong>{baslik}</strong><ul>{leg}</ul></figcaption></figure>'

# Tam metnine ulaşılamayan yayınlar: belge, atıf sayfasının değil dizin kaydının görüntüsü
DIZIN = set("A076".split())
# Künyedeki adresi açılmayan yayınların çalışan adresi
YENI = {"https://doi.org/10.18491/beytulhikme.1950": "https://isamveri.org/pdfdrg/G00008/2022_3/2022_3_CENGIZ_GOKALP.pdf",
        "https://doi.org/10.21798/kadem.2020162323": "https://dergipark.org.tr/tr/pub/kademkad/article/879821",
        # Alan adı kapanmış siteler: bağlantı verilmez, atıf sayfasının PDF'i kalır
        "https://www.tesadernegi.org/modern-oncesi-donem-ile-aydinlanma-doneminde-kadinlarin-politik-temsiline-iliskin-dusunceler.html": None,
        "https://www.undv2019vietnam.com/Subtheme-01/en/33.pdf#page=1": None}
STATS = dict(h=7, i10=5)
# atıf alan eser -> yayın sayfası
SLUG = dict(fey="feyerabend-demokratiklesme", pob="politics-of-being", ayd="klu-ansiklopedi-maddeleri", mef="marcuse-mefisto", cf="cocukluk-felsefesi", hab="habermas-gadamer",
  dr="doktora-tezi-honneth", ihe="human-emancipation-technology", fou="foucault-kendilik-kaygisi", pla="platon-kadin",
  pog="pogge-rawls", yl="yuksek-lisans-tezi-machiavelli", pp="player-piano", tek="teknoloji-caginda-rasyonalite",
  toc="tocqueville-demokrasi-egitim", bul="bulut-atlasi", eko="ekofeminist-teori", heg="hegelian-roots-honneth",
  ibn="ibn-haldun-toplum-sozlesmesi", ckd="cocukluk-kavraminin-dusunsel-temelleri", hoo="hoover-machiavelli-mansfield")
SLUGS = {p["slug"] for p in PUBS}
assert set(SLUG) == set(W) and set(SLUG.values()) <= SLUGS
T = {
 "tr": dict(slug="atiflar", title="Atıflar", lead="Yayınlarıma yapılan atıfları yıllara göre burada topluyorum. Her künyenin altında hangi çalışmama atıf yapıldığı yazıyor. Liste Ocak 2027 itibarıyladır.",
            s=["Toplam Atıf", "h-indeksi", "i10-indeksi", "Atıf Alan Çalışma", "Atıf Yapan Yayın"], peryear="Yıllara Göre Atıflar",
            cited="Atıf Yapılan Çalışma", pdf="Atıf Sayfası (PDF)", dizin="SOBİAD Dizin Kaydı (PDF)", src="Kaynak", dist="Atıf Yapan Yayınların Dağılımı", bylang="Dile Göre", bytype="Türe Göre", bynit="Niteliğe Göre", bywork="En Çok Atıf Alan Çalışmalar", rest="Diğer {} Çalışma", n=lambda c: f"{c} atıf"),
 "en": dict(slug="citations", title="Citations", lead="This page lists the works that cite my publications, grouped by year. Under each reference you can see which of my works it cites. The list is current as of January 2027.",
            s=["Total Citations", "h-index", "i10-index", "Cited Works", "Citing Publications"], peryear="Citations by Year",
            cited="Cites", pdf="Citing Pages (PDF)", dizin="SOBİAD Index Record (PDF)", src="Source", dist="Citing Publications at a Glance", bylang="By Language", bytype="By Type", bynit="By Index and Type", bywork="Most Cited Works", rest="{} Other Works", n=lambda c: f"{c} citation" + ("" if c == 1 else "s")),
}
CSS = """<style>
.cit-stats{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1rem;margin:1.5rem 0 2rem}
@media (max-width:52rem){.cit-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.cit-stats div:last-child{grid-column:1/-1}}
.cit-stats div{border:1px solid rgba(148,163,184,.3);border-radius:.75rem;padding:1rem}
.cit-stats b{display:block;font-size:2rem;line-height:1.1}
.cit-bars{margin:0 0 2.5rem}
.cit-bars .row{display:grid;grid-template-columns:3.5rem minmax(0,1fr) 2.5rem;gap:.75rem;align-items:center;margin:.3rem 0}
.cit-bars .row a{display:inline-block;padding:.15rem 0;line-height:1.5}
.cit-bars .bar{height:.8rem;border-radius:.4rem;background:var(--color-primary-500,#3b82f6)}
.cit-list{list-style:none;padding-left:0}
.cit-list li{position:relative;margin:0 0 1.35rem;padding-left:2.9rem;min-height:2rem;overflow-wrap:anywhere}
.cit-simgeler{position:absolute}
.cit-pie li .cit-tur{width:1.75rem;height:1.75rem}
.cit-pie .cit-bayrak{overflow:hidden;position:relative;background:none}.cit-pie .cit-bayrak svg{width:100%!important;height:100%!important;stroke:none}.cit-pie .cit-bayrak::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px rgba(15,23,42,.16)}
.cit-pie .cit-portre{overflow:hidden;background:color-mix(in srgb,var(--tur) 42%,#fff)}
.cit-pie .cit-portre img{display:block;width:100%;height:100%;margin:0;border-radius:0}
.cit-list .cit-tur{--vurgu:#2563eb;position:absolute;left:0;top:.15rem;width:2rem;height:2rem;border-radius:.5rem;color:var(--vurgu);background:color-mix(in srgb,var(--vurgu) 11%,transparent)}
.dark .cit-list .cit-tur{--vurgu:#8ab8ff;color:var(--vurgu);background:color-mix(in srgb,var(--vurgu) 11%,transparent)}
.cit-list .cit-tur svg{width:1.2rem!important;height:1.2rem!important}
.cit-pies{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2rem 1.75rem;margin:1rem 0 2.5rem;align-items:start}
@media (max-width:52rem){.cit-pies{grid-template-columns:minmax(0,1fr)}}
.cit-pie{display:flex;flex-direction:column;gap:1rem;align-items:center;margin:0}
.cit-pie li{white-space:nowrap}
.cit-pie{min-width:0}.cit-pie figcaption,.cit-pie ul{max-width:100%;min-width:0}.cit-pie li{max-width:100%}
.cit-pie li a{text-decoration:none;color:inherit;font-weight:inherit;overflow:hidden;text-overflow:ellipsis;min-width:0}
.cit-pie li a{line-height:1.75rem}
.cit-pie li a:hover{text-decoration:underline}
.cit-pie .d{width:8.5rem;height:8.5rem;border-radius:50%;display:grid;place-items:center;flex:none;-webkit-mask:radial-gradient(circle,transparent 52%,#000 53%);mask:radial-gradient(circle,transparent 52%,#000 53%)}
.cit-pie .d span{display:none}
.cit-pie figcaption strong{display:block;text-align:center}
.cit-pie ul{list-style:none;padding:0;margin:.4rem 0 0;font-size:.92em}
.cit-pie li{margin:0;min-height:2.05rem;display:flex;align-items:center;gap:.45rem}
.cit-pie li i{width:.75rem;height:.75rem;border-radius:.2rem;display:inline-block}
.cit-pie li span{opacity:1}
.cit-list .lnk{white-space:nowrap}
.cit-list .lnk svg{display:inline-block!important;width:.95em!important;height:.95em!important;vertical-align:-.12em;margin:0 .25em 0 0!important}
.cit-list .ln{display:block;font-size:.9em;margin-top:.15rem;line-height:1.9}
.cit-list .w{display:block;font-size:.9em;opacity:.75;margin-top:.2rem}
</style>"""
# Tek kaynaktan hem genel liste hem yayın sayfaları üretilir.
adet = dict(WC)
veri = {"simgeler": SIMGELER}
for lang, t in T.items():
    eserler = veri[lang] = {}
    out = [f'---\ntitle: "{t["title"]}"\ndate: 2026-12-20\n---\n', CSS, SIMGELER, '<div class="cit-stats">']
    for lab, val in zip(t["s"], [total, STATS["h"], STATS["i10"], works, pubs]):
        out.append(f'<div><b>{val}</b>{lab}</div>')
    out.append('</div>')
    out.append(f'\n## {t["peryear"]}\n')
    mx = max(counts.values())
    out.append('<div class="cit-bars">')
    for y in sorted(counts, reverse=True):
        out.append(f'<div class="row"><a href="#y{y}">{y}</a><div class="bar" style="width:{counts[y]/mx*100:.0f}%"></div><span>{counts[y]}</span></div>')
    out.append('</div>')
    out.append(f'\n## {t["dist"]}\n')
    base = "/yayinlar/" if lang == "tr" else "/en/publications/"
    top = [(x, n) for x, n in WC if n >= 4]; rest = [n for x, n in WC if n < 4]
    wn = [f'<a href="{base}{SLUG[x]}/" title="{html.escape(W[x])}" aria-label="{html.escape(kisa(W[x]) + ": " + W[x])}">{html.escape(kisa(W[x]), quote=False)}</a>' for x, _ in top] + [t["rest"].format(len(rest))]
    # Sıra: çalışmalar, tür, dil (Mete, 28 Aralık 2026)
    out.append('<div class="cit-pies">' + pasta(t["bywork"], wn, [n for _, n in top] + [sum(rest)], tr=lang == "tr", simgeler=[eser_simge(x, PAL[n]) for n, x in enumerate([x for x, _ in top] + [None])])
               + pasta(t["bytype"], *sirala(TYPES[lang], TUR), tr=lang == "tr", simgeler=[simge(i, TUR_RENK[i]) for i in TUR_SIRA])
               + pasta(t["bylang"], *sirala(LANGS[lang], DIL), tr=lang == "tr", simgeler=[bayrak(i) for i in sorted(range(5), key=lambda i: -DIL[i])]) + '</div>')
    for y in sorted(years, reverse=True):
        out.append(f'\n## {y} ({t["n"](counts[y]).title() if lang == "en" else t["n"](counts[y]).replace("atıf", "Atıf")}) {{#y{y}}}\n')
        out.append('<ul class="cit-list">')
        for apa in sorted(years[y], key=key):
            base = "/yayinlar/" if lang == "tr" else "/en/publications/"
            ws = "; ".join(
                f'<a href="{base}{SLUG[x]}/">{html.escape(W[x], quote=False)}</a> '
                f'<a href="{base}{SLUG[x]}/#atiflar">({t["n"](adet[x])})</a>'
                for x in years[y][apa])
            ref = apa if re.match(r"[А-Яа-я]", apa) else kunye(apa)
            ref = ref if lang == "tr" else apa_en(ref)
            ks = list(dict.fromkeys(KAYIT.get(nk(apa), [])))
            mu = re.search(r"\s*(https?://\S+?)\.?$", ref)
            u = mu.group(1) if mu else SRC.get(nk(apa))
            if mu: ref = ref[:mu.start()].rstrip()
            u = YENI.get(u, u)
            etiket = "DOI" if u and "doi.org/" in u else t["src"]
            ZN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>'
            kay = f'<a class="lnk" href="{html.escape(u)}" target="_blank" rel="noopener">{ZN}{etiket}</a>' if u else ""
            pdfs = [f'<a href="/atif/{k}.pdf" target="_blank" rel="noopener">{t["dizin" if k in DIZIN else "pdf"]}</a>' for k in ks[:1]]
            parts = ([kay] if kay else []) + pdfs
            pdf = ('</span><span class="ln">' + " · ".join(parts)) if parts else ""
            satir = simge(tur(apa), ad=TEKIL[lang][tur(apa)]) + linkify(ref)
            kaynak = '<span class="ln">' + " · ".join(parts) + '</span>' if parts else ""
            for x in years[y][apa]:
                eserler.setdefault(SLUG[x], []).append(satir + kaynak)
            out.append(f'<li>{satir}<span class="w">{t["cited"]}: <em>{ws}</em>{pdf}</span></li>')
        out.append('</ul>')
    out.append('\n<p class="arsiv-baglanti">' + ('<a href="/acikarsiv/">Açık Arşiv</a>' if lang == "tr" else '<a href="/en/openarchive/">Open Archive</a>') + '</p>')
    p = os.path.join(SITE, f"content/{lang}/{t['slug']}/index.md")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")

    assert all(len(eserler.get(SLUG[x], [])) == n for x, n in WC)
with open(os.path.join(SITE, "data", "atiflar.json"), "w", encoding="utf-8") as dosya:
    json.dump(veri, dosya, ensure_ascii=False, indent=1)
print(total, pubs, works, counts)
