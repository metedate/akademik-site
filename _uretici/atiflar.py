# Atıflar sayfasını (TR/EN) atiflar_veri.py'den üretir. Kullanım: python3 -I _uretici/atiflar.py SITE_DIR
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atiflar_veri import W, R
SITE = sys.argv[1]
ORDER = "aâbcçdefgğhıiîjklmnoöprsştuüûvwxyzабвгдежзийклмнопрстуфхцчшщъыьэюя"
def key(s):
    s = s.lower()
    return [ORDER.index(ch) if ch in ORDER else 200 + ord(ch) for ch in s]
def linkify(t):
    t = html.escape(t, quote=False)
    return re.sub(r'(https?://[^\s<]+?)(?=[.,]?(?:\s|$))', lambda m: f'<a href="{m.group(1)}" target="_blank" rel="noopener">{m.group(1)}</a>', t)
# yıl -> {apa: [eser]}
years = {}
for y, w, apa in R:
    years.setdefault(y, {}).setdefault(apa, []).append(W[w])
total = len(R); pubs = sum(len(v) for v in years.values()); works = len({w for _, w, _ in R})
counts = {y: sum(len(v) for v in d.values()) for y, d in years.items()}
STATS = dict(h=7, i10=5)
T = {
 "tr": dict(slug="atiflar", title="Atıflar", lead="Yayınlarıma yapılan atıfları yıllara göre burada topluyorum. Her künyenin altında hangi çalışmama atıf yapıldığı yazıyor. Liste Aralık 2026 itibarıyladır.",
            s=["Toplam Atıf", "h-indeksi", "i10-indeksi", "Atıf Alan Çalışma", "Atıf Yapan Yayın"], peryear="Yıllara Göre Atıflar",
            cited="Atıf Yapılan Çalışma", n=lambda c: f"{c} atıf"),
 "en": dict(slug="citations", title="Citations", lead="This page lists the works that cite my publications, grouped by year. Under each reference you can see which of my works it cites. The list is current as of December 2026.",
            s=["Total Citations", "h-index", "i10-index", "Cited Works", "Citing Publications"], peryear="Citations by Year",
            cited="Cites", n=lambda c: f"{c} citation" + ("" if c == 1 else "s")),
}
CSS = """<style>
.cit-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:1rem;margin:1.5rem 0 2rem}
.cit-stats div{border:1px solid rgba(148,163,184,.3);border-radius:.75rem;padding:1rem}
.cit-stats b{display:block;font-size:2rem;line-height:1.1}
.cit-bars{margin:0 0 2.5rem}
.cit-bars .row{display:grid;grid-template-columns:3.5rem minmax(0,1fr) 2.5rem;gap:.75rem;align-items:center;margin:.3rem 0}
.cit-bars .bar{height:.8rem;border-radius:.4rem;background:rgb(var(--color-primary-500,59 130 246))}
.cit-list{list-style:none;padding-left:0}
.cit-list li{margin:0 0 1.1rem;padding-left:1.5rem;text-indent:-1.5rem;overflow-wrap:anywhere}
.cit-list .w{display:block;text-indent:0;font-size:.9em;opacity:.75;margin-top:.2rem}
</style>"""
for lang, t in T.items():
    out = [f'---\ntitle: "{t["title"]}"\ndate: 2026-12-20\n---\n', t["lead"], "", CSS, '<div class="cit-stats">']
    for lab, val in zip(t["s"], [total, STATS["h"], STATS["i10"], works, pubs]):
        out.append(f'<div><b>{val}</b>{lab}</div>')
    out.append('</div>')
    out.append(f'\n## {t["peryear"]}\n')
    mx = max(counts.values())
    out.append('<div class="cit-bars">')
    for y in sorted(counts, reverse=True):
        out.append(f'<div class="row"><a href="#y{y}">{y}</a><div class="bar" style="width:{counts[y]/mx*100:.0f}%"></div><span>{counts[y]}</span></div>')
    out.append('</div>')
    for y in sorted(years, reverse=True):
        out.append(f'\n## {y} <small>({t["n"](counts[y])})</small> {{#y{y}}}\n')
        out.append('<ul class="cit-list">')
        for apa in sorted(years[y], key=key):
            ws = "; ".join(html.escape(x, quote=False) for x in years[y][apa])
            out.append(f'<li>{linkify(apa)}<span class="w">{t["cited"]}: <em>{ws}</em></span></li>')
        out.append('</ul>')
    p = os.path.join(SITE, f"content/{lang}/{t['slug']}/index.md")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
print(total, pubs, works, counts)
