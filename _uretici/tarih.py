# Sayfaların gerçek güncelleme günü (lastmod). Zincirin sonunda meta.py çağırır.
# Her sayfanın içerik özeti _uretici/tarih.json'da durur (Atıf penceresinin BibTeX ve RIS kaydı sayılmaz). İçerik değişmediyse eski tarih korunur, değiştiyse bugünün tarihi yazılır.
import os, re, json, hashlib, datetime
def yaz(site):
    kayit = os.path.join(site, "_uretici", "tarih.json")
    try: eski = json.load(open(kayit, encoding="utf-8"))
    except FileNotFoundError: eski = {}
    bugun = datetime.date.today().isoformat(); yeni = {}
    C = os.path.join(site, "content")
    for kok, _, dosyalar in os.walk(C):
        for d in sorted(dosyalar):
            if not d.endswith(".md"): continue
            p = os.path.join(kok, d); ad = os.path.relpath(p, C)
            s = re.sub(r"^lastmod:.*\n", "", open(p, encoding="utf-8").read(), flags=re.M)
            if re.search(r"^build:\n  render: never", s, flags=re.M): continue
            oz = hashlib.sha256(re.sub(r"^(bib|ris|dil): .*\n", "", s, flags=re.M).encode()).hexdigest()[:16]
            t = eski[ad][1] if ad in eski and eski[ad][0] == oz else bugun
            yeni[ad] = [oz, t]
            open(p, "w", encoding="utf-8").write(s.replace("---\n", f"---\nlastmod: {t}\n", 1))
    json.dump(dict(sorted(yeni.items())), open(kayit, "w", encoding="utf-8"), indent=0)
