# Değişen sayfaları Bing'e (ve IndexNow kullanan öteki arama motorlarına) bildirir. Yayın canlıda doğrulandıktan sonra çalıştırılır.
# Kullanım: python3 -I _uretici/indexnow.py          -> site haritasında bugün ya da dün güncellenmiş görünen sayfalar
#           python3 -I _uretici/indexnow.py --hepsi  -> bütün sayfalar
# Anahtar gizli değildir: IndexNow, sitenin sahibini kökteki bu herkese açık dosyayla doğrular (static/<anahtar>.txt).
# Google IndexNow kullanmaz, değişiklikleri site haritasındaki lastmod tarihinden görür.
import sys, re, json, datetime, urllib.request
ALAN, ANAHTAR = "metehanariturk.com", "86427104c64294eae8efa2fc86d67264"
def iste(url, veri=None):
    b = {"User-Agent": "Mozilla/5.0 (compatible; site-bildirim)"}
    if veri: b["Content-Type"] = "application/json; charset=utf-8"
    with urllib.request.urlopen(urllib.request.Request(url, data=veri, headers=b), timeout=60) as r:
        return r.status, r.read().decode("utf-8")
assert iste(f"https://{ALAN}/{ANAHTAR}.txt")[1].strip() == ANAHTAR, "anahtar dosyası canlıda yok"
harita = iste(f"https://{ALAN}/sitemap.xml")[1]
sinir = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
adresler = []
for u in re.findall(r"<url>(.*?)</url>", harita, flags=re.S):
    t = re.search(r"<lastmod>(.*?)</lastmod>", u)
    if "--hepsi" in sys.argv or (t and t[1] >= sinir): adresler.append(re.search(r"<loc>(.*?)</loc>", u)[1])
if not adresler: sys.exit("bildirilecek sayfa yok")
kod, _ = iste("https://api.indexnow.org/indexnow", json.dumps(dict(host=ALAN, key=ANAHTAR,
    keyLocation=f"https://{ALAN}/{ANAHTAR}.txt", urlList=adresler)).encode())
print(len(adresler), "sayfa bildirildi, yanıt", kod)  # 200 ya da 202: kabul edildi
