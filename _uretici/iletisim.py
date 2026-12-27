# İletişim sayfası (TR/EN). Kullanım: python3 -I _uretici/iletisim.py SITE_DIR
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eposta, kvkk
SITE = sys.argv[1]
LAT, LON = 38.8097352, 30.534445
# Google Haritalar: Mete'nin verdiği resmî gömme kodu (Afyon Kocatepe Üniversitesi Fen Edebiyat Fakültesi kaydı)
GMAP = ("https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3108.9918798975505!2d30.531870075929312!3d38.80973935187044"
        "!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14cf17c539a6fd37%3A0x8f4bb325c1501606"
        "!2sAfyon%20Kocatepe%20%C3%9Cniversitesi%20Fen%20Edebiyat%20Fak%C3%BCltesi!5e0!3m2!1s{dil}!2str!4v1797876344690!5m2!1s{dil}!2str")
GLINK = "https://maps.google.com/?cid=10325543545415407110"
PROFILES = [  # (ad TR, ad EN, simge, alt yazı, adres)
 ("Kişisel Web Sitesi", "Personal Website", "custom/mha", "metehanariturk.com", "/"),
 ("ORCID", "ORCID", "academicons/orcid", "0000-0003-3773-9610", "https://orcid.org/0000-0003-3773-9610"),
 ("Google Akademik", "Google Scholar", "academicons/google-scholar", "", "https://scholar.google.com/citations?user=y1ERKLUAAAAJ"),
 ("ResearchGate", "ResearchGate", "academicons/researchgate", "", "https://www.researchgate.net/profile/Mete-Han-Ariturk"),
 ("Academia.edu", "Academia.edu", "academicons/academia", "", "https://afyonkocatepe.academia.edu/metehanariturk"),
 ("Knowledge Commons", "Knowledge Commons", "custom/kc", "@metehanariturk", "https://profile.hcommons.org/members/metehanariturk/"),
 ("PhilPeople", "PhilPeople", "academicons/philpapers", "PhilPapers", "https://philpeople.org/profiles/mete-han-ariturk"),
 ("Web of Science", "Web of Science", "academicons/researcherid", "R-9282-2018", "https://www.webofscience.com/wos/author/record/R-9282-2018"),
 ("Scopus", "Scopus", "academicons/scopus", "57194588795", "https://www.scopus.com/authid/detail.uri?authorId=57194588795"),
 ("YÖK Akademik", "YÖK Academic", "hero/building-library", "", "https://akademik.yok.gov.tr/academician-details?authorGuidId=290DCA069405659D"),
 ("AKÜ Akademik Sayfa", "AKÜ Academic Profile", "hero/academic-cap", ("Afyon Kocatepe Üniversitesi", "Afyon Kocatepe University"), "https://bys.aku.edu.tr/cv.php?cvGonder=90d3688f3fd76f8ce3abce6dc54666f22939d8de"),
 ("DergiPark", "DergiPark", "hero/book-open", "@metehanariturk", "https://dergipark.org.tr/tr/pub/@metehanariturk"),
 ("TR Dizin", "TR Dizin", "hero/document-magnifying-glass", "", "https://search.trdizin.gov.tr/tr/yazar/detay/858741"),
 ("OpenAlex", "OpenAlex", "academicons/open-data", "", "https://openalex.org/authors/A5077084680"),
 ("LinkedIn", "LinkedIn", "brands/linkedin", "", "https://www.linkedin.com/in/metehanariturk/"),
 ("Instagram", "Instagram", "brands/instagram", "@metehanariturk", "https://www.instagram.com/metehanariturk/"),
]
T = {
 "tr": dict(slug="iletisim", title="İletişim", oh="Görüşme Saatleri", hours=["Çarşamba 12.00–13.00", "Perşembe 12.00–13.00"],
   ohtext="Bu saatlerde 227 numaralı ofisime gelebilirsiniz. Başka bir saatte görüşmek için önceden e-posta göndermeniz yeterlidir.",
   foto="Ofis 227: pencerelerin önünde çalışma masası, solda kitaplık", foto_not="Ofisim, 227 numaralı oda. Görüşmeleri burada yapıyorum.",
   addr_t="Adres", addr=["Afyon Kocatepe Üniversitesi", "Ahmet Necdet Sezer Kampüsü", "Fen-Edebiyat Fakültesi, Felsefe Bölümü, Ofis 227", "Gazlıgöl Yolu, 03200 Afyonkarahisar"],
   mail_t="E-posta", map_t="Harita", map_link="Google Haritalar'da Aç", prof_t="Akademik Profiller", form_t="Mesaj Gönderin", form_not="Bu formla gönderdiğiniz mesaj doğrudan AKÜ e-posta {kutu} adresime ulaşır. Yanıtım yazdığınız adrese gelir."),
 "en": dict(slug="contact", title="Contact", oh="Office Hours", hours=["Wednesday 12:00–13:00", "Thursday 12:00–13:00"],
   ohtext="You are welcome to visit me in Office 227 at these times. For another time, please write to me by e-mail first.",
   foto="Office 227, with a desk in front of the windows and a bookcase on the left", foto_not="My office, room 227, where I hold my office hours.",
   addr_t="Address", addr=["Afyon Kocatepe University", "Ahmet Necdet Sezer Campus", "Faculty of Science and Letters, Department of Philosophy, Office 227", "Gazlıgöl Yolu, 03200 Afyonkarahisar, Türkiye"],
   mail_t="E-mail", map_t="Map", map_link="Open in Google Maps", prof_t="Academic Profiles", form_t="Send a Message", form_not="Messages sent with this form go directly to my university email address {kutu}, and I will reply to the address you enter."),
}
for lang, t in T.items():
    q = lambda x: '"' + x.replace('"', '\\"') + '"'
    profs = "profiller:\n" + "".join(f"  - ad: {q(p[0] if lang == 'tr' else p[1])}\n    icon: {p[2]}\n    alt: {q(p[3] if isinstance(p[3], str) else p[3][0 if lang == 'tr' else 1])}\n    url: {'/en/' if lang == 'en' and p[4] == '/' else p[4]}\n" for p in PROFILES)
    KUTU = eposta.kutu(lang)
    md = f"""---
title: "{t['title']}"
date: 2026-12-20
backlinks: false
{profs}---

<div class="iletisim-orta">

## {t['form_t']}

{t['form_not'].format(kutu=KUTU)}

{eposta.kopyala(lang)}

{{{{< iletisim-formu >}}}}

## {t['oh']}

{chr(10).join('- ' + h for h in t['hours'])}

{t['ohtext']}

{{{{< oda-foto {q(t['foto'])} {q(t['foto_not'])} >}}}}

## {t['addr_t']}

{'  '+chr(10).join(t['addr'])}

</div>

## {t['map_t']}

<iframe title="{t['map_t']}" src="{GMAP.format(dil=lang)}" style="width:100%;height:380px;border:0;border-radius:8px" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>

## {t['prof_t']}

{{{{< profiller >}}}}
"""
    md = md.replace("  "+chr(10).join(t['addr']), "  \n".join(t['addr']))
    p = os.path.join(SITE, f"content/{lang}/{t['slug']}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(md)
kvkk.yaz(SITE)
print("ok")
