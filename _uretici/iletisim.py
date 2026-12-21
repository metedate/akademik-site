# İletişim sayfası (TR/EN). Kullanım: python3 -I _uretici/iletisim.py SITE_DIR
import os, sys
SITE = sys.argv[1]
LAT, LON = 38.8097352, 30.534445
BB = f"{LON-0.006}%2C{LAT-0.004}%2C{LON+0.006}%2C{LAT+0.004}"
EMBED = f"https://www.openstreetmap.org/export/embed.html?bbox={BB}&layer=mapnik&marker={LAT}%2C{LON}"
OSM = f"https://www.openstreetmap.org/?mlat={LAT}&mlon={LON}#map=17/{LAT}/{LON}"
PROFILES = [  # (ad TR, ad EN, simge, alt yazı, adres)
 ("ORCID", "ORCID", "academicons/orcid", "0000-0003-3773-9610", "https://orcid.org/0000-0003-3773-9610"),
 ("Google Akademik", "Google Scholar", "academicons/google-scholar", "", "https://scholar.google.com/citations?user=y1ERKLUAAAAJ"),
 ("ResearchGate", "ResearchGate", "academicons/researchgate", "", "https://www.researchgate.net/profile/Mete-Han-Ariturk"),
 ("Academia.edu", "Academia.edu", "academicons/academia", "", "https://afyonkocatepe.academia.edu/metehanariturk"),
 ("PhilPeople", "PhilPeople", "academicons/philpapers", "PhilPapers", "https://philpeople.org/profiles/mete-han-ariturk"),
 ("Web of Science", "Web of Science", "academicons/researcherid", "R-9282-2018", "https://www.webofscience.com/wos/author/record/R-9282-2018"),
 ("Scopus", "Scopus", "academicons/scopus", "57194588795", "https://www.scopus.com/authid/detail.uri?authorId=57194588795"),
 ("YÖK Akademik", "YÖK Academic", "hero/building-library", "", "https://akademik.yok.gov.tr/academician-details?authorGuidId=290DCA069405659D"),
 ("DergiPark", "DergiPark", "hero/book-open", "@metehanariturk", "https://dergipark.org.tr/tr/pub/@metehanariturk"),
 ("TR Dizin", "TR Dizin", "hero/document-magnifying-glass", "", "https://search.trdizin.gov.tr/tr/yazar/detay/858741"),
 ("OpenAlex", "OpenAlex", "academicons/open-data", "", "https://openalex.org/authors/A5077084680"),
 ("LinkedIn", "LinkedIn", "brands/linkedin", "", "https://www.linkedin.com/in/metehanariturk/"),
]
T = {
 "tr": dict(slug="iletisim", title="İletişim", oh="Görüşme Saatleri", hours=["Çarşamba 12.00–13.00", "Perşembe 12.00–13.00"],
   ohtext="Bu saatlerde 209 numaralı odama gelebilirsiniz. Başka bir saat için önceden e-posta ile yazmanız yeterli.",
   addr_t="Adres", addr=["Afyon Kocatepe Üniversitesi", "Fen-Edebiyat Fakültesi, Felsefe Bölümü", "Ahmet Necdet Sezer Kampüsü, Eğitim Binası 2, Oda 209", "Gazlıgöl Yolu, 03200 Afyonkarahisar"],
   mail_t="E-posta", map_t="Harita", map_link="Haritayı Büyük Aç", prof_t="Akademik Profiller", form_t="Mesaj Gönderin", form_not="Bu formla gönderdiğiniz mesaj doğrudan AKÜ e-posta adresime ulaşır; yanıtım yazdığınız adrese gelir."),
 "en": dict(slug="contact", title="Contact", oh="Office Hours", hours=["Wednesday 12:00–13:00", "Thursday 12:00–13:00"],
   ohtext="You are welcome to visit my office (Room 209) at these times. For another time, please write to me by e-mail first.",
   addr_t="Address", addr=["Department of Philosophy", "Faculty of Science and Letters", "Afyon Kocatepe University", "Education Building 2, Room 209", "Ahmet Necdet Sezer Campus, Gazlıgöl Yolu", "03200 Afyonkarahisar, Türkiye"],
   mail_t="E-mail", map_t="Map", map_link="Open a Larger Map", prof_t="Academic Profiles", form_t="Send a Message", form_not="Messages sent with this form go directly to my university email address, and I will reply to the address you enter."),
}
for lang, t in T.items():
    q = lambda x: '"' + x.replace('"', '\\"') + '"'
    profs = "profiller:\n" + "".join(f"  - ad: {q(p[0] if lang == 'tr' else p[1])}\n    icon: {p[2]}\n    alt: {q(p[3])}\n    url: {p[4]}\n" for p in PROFILES)
    md = f"""---
title: "{t['title']}"
date: 2026-12-20
{profs}---

## {t['addr_t']}

{'  '+chr(10).join(t['addr'])}

## {t['mail_t']}

[mariturk@aku.edu.tr](mailto:mariturk@aku.edu.tr)

## {t['form_t']}

{t['form_not']}

{{{{< iletisim-formu >}}}}

## {t['oh']}

{chr(10).join('- ' + h for h in t['hours'])}

{t['ohtext']}

## {t['map_t']}

<iframe title="{t['map_t']}" src="{EMBED}" style="width:100%;height:360px;border:0;border-radius:8px" loading="lazy"></iframe>

[{t['map_link']}]({OSM})

## {t['prof_t']}

{{{{< profiller >}}}}
"""
    md = md.replace("  "+chr(10).join(t['addr']), "  \n".join(t['addr']))
    p = os.path.join(SITE, f"content/{lang}/{t['slug']}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(md)
print("ok")
