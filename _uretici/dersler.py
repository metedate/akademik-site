# Dersler sayfası (TR/EN). Kullanım: python3 -I _uretici/dersler.py SITE_DIR
# Her ders bir kart; "Notları Al" düğmesi yalnız o dersin notunu açar (okul e-postasına gelen kodla).
# Ders notları Mete açana kadar kapalıdır. Açmak için: NOTLAR_ACIK = True yapılır, zincir çalıştırılır ve
# Cloudflare Pages ayarlarına DERS_NOTLARI = acik değişkeni eklenir (functions/_lib/kod.js bakar).
# Not bağlantıları depoda değil, Cloudflare'deki NOTLAR değişkeninde durur: {"FEL207": "https://...", ...}
import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SITE = sys.argv[1]
from ayar import NOTLAR_ACIK
D = [  # kod, TR ad, EN ad, TR düzey, EN düzey, T+U, AKTS, eski/ikinci kod (izlence anahtarı)
 ("FEL207", "Varlık Felsefesi", "Philosophy of Being", "Lisans · 2. Sınıf · Zorunlu", "Undergraduate · 2nd Year · Compulsory", "3+0", 5, None),
 ("SD207", "Metin Okuma ve Anlama I", "Text Reading and Comprehension I", "Lisans · 2. Sınıf · Seçmeli", "Undergraduate · 2nd Year · Elective", "3+0", 4, None),
 ("FEL307", "Felsefe Semineri I", "Philosophy Seminar I", "Lisans · 3. Sınıf · Zorunlu", "Undergraduate · 3rd Year · Compulsory", "3+0", 5, None),
 ("FEL321", "Felsefede Ütopyalar ve Distopyalar", "Utopias and Dystopias in Philosophy", "Lisans · 3. Sınıf · Seçmeli", "Undergraduate · 3rd Year · Elective", "3+0", 5, "SD307"),
 ("FEL403", "Bitirme Projesi I", "Graduation Project I", "Lisans · 4. Sınıf · Zorunlu", "Undergraduate · 4th Year · Compulsory", "0+2", 6, None),
 ("FEL423", "Teknoloji ve Felsefe", "Technology and Philosophy", "Lisans · 4. Sınıf · Seçmeli", "Undergraduate · 4th Year · Elective", "3+0", 6, "SD417"),
 ("FEL709", "Bilimsel Araştırma Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", "Yüksek Lisans · Zorunlu", "MA · Compulsory", "3+0", 5, None),
]
def kodyaz(k, k2): return f"{k} ({k2})" if k2 else k
T = {
 "tr": dict(slug="dersler", title="Dersler", akts="AKTS",
   lead="2026–2027 güz döneminde Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde verdiğim dersler aşağıda yer almaktadır. Dersin adına tıklayarak izlencesine, haftalık konularına ve kaynaklarına ulaşabilirsiniz.",
   lead_not="Her dersin notunu, kartındaki düğmeden okul e-posta adresinizle alabilirsiniz.",
   ek="Bu dönem yüksek lisans programında Uzmanlık Alan Dersi (FEL701) ile Tez Hazırlık Çalışması (FEL705, FEL707 ve FEL708) derslerini de yürütüyorum.",
   test="Konuları kendi kendinize yoklamak için [testlere](/testler/), kavramların kısa tanımları için [Kavram Sözlüğü](/sozluk/) sayfasına bakabilirsiniz. Makale yazarken [bir makalenin iskeletine](/ayrac/#makale-yapisi) de göz atabilirsiniz.",
   h_ders="2026–2027 Güz Dönemi Dersleri", h_not="Ders Notları Nasıl Alınır?", al="Notları Al", ayr="Dersin Ayrıntıları",
   nasil="Notlar yalnız AKÜ öğrencilerine açıktır. Dersin kartındaki **Notları Al** düğmesine basın, okul e-posta adresinizi (ad.soyad<span>@</span>usr.aku.edu.tr) yazın ve adresinize gelen 6 haneli kodu girin. Yalnız o dersin notları açılır. Kod 10 dakika geçerlidir; bu süre içinde başka bir dersin notunu yeniden kod istemeden açabilirsiniz.",
   hesap="Okul e-posta adresiniz yoksa [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/) adresinden alabilirsiniz. e-Devlet ile giriş yapıp formu doldurduğunuzda sistem ad.soyad<span>@</span>usr.aku.edu.tr biçiminde bir hesap açar; aynı adı taşıyan başka biri varsa adresin sonuna 1, 2 gibi bir sayı eklenir. Bu hesabı yalnız öğrenciliği süren öğrenciler alabilir.",
   m=dict(ornek="ad.soyad&#64;usr.aku.edu.tr", eposta="Okul E-posta Adresiniz", kodgonder="Kod Gönder", kod="Doğrulama Kodu", dogrula="Notları Aç", kapat="Kapat",
     ust="Notlar yalnız AKÜ öğrencilerine açıktır", alt="Okul e-posta adresinizi yazın, gelen 6 haneli kodla bu dersin notlarını açın.",
     gonderildi="Kod gönderildi. Birkaç dakika içinde gelmezse spam (gereksiz) klasörüne bakın.",
     alan="Yalnız @usr.aku.edu.tr uzantılı öğrenci adresleri kabul ediliyor.", yanlis="Girdiğiniz kod yanlış ya da kodun süresi doldu. Yeni bir kod isteyebilirsiniz.",
     kapali="Not bölümü hazırlanmaktadır.", hata="Bir sorun oluştu. Lütfen biraz sonra yeniden deneyin.", bos="Bu dersin notu henüz eklenmedi.",
     yedek="Kod hiç gelmezse {kutu} adresine okul e-postanızdan yazabilirsiniz.", kvkk="Adresiniz yalnız kod göndermek için kullanılır.", kvkk_ad="KVKK Aydınlatma Metni", kvkk_url="/kvkk/", dil="tr")),
 "en": dict(slug="courses", title="Courses", akts="ECTS",
   lead="The courses I teach in the Department of Philosophy at Afyon Kocatepe University in the 2026–2027 fall semester are listed below. Click a course title to see its syllabus, weekly topics and readings.",
   lead_not="Students can get the notes for each course from the button on its card, using their university e-mail address.",
   ek="This semester I also teach Supervised Research (FEL701) and Thesis Preparation (FEL705, FEL707 and FEL708) in the MA programme.",
   test="You can check your grasp of the topics with the [quizzes](/en/quizzes/), and the [Glossary of Concepts](/en/glossary/) has short definitions of the main concepts. When you write a paper, you may also find [the skeleton of a paper](/en/bookmark/#makale-yapisi) useful.",
   h_ders="2026–2027 Fall Semester Courses", h_not="How to Get the Lecture Notes", al="Get Notes", ayr="Course Details",
   nasil="The notes are open to AKÜ students only. Click the **Get Notes** button on the course card, enter your university e-mail address (name.surname<span>@</span>usr.aku.edu.tr) and type in the 6-digit code you receive. The code opens the notes for that course. It is valid for 10 minutes, and during that time you can open the notes for your other courses without requesting a new one.",
   hesap="If you do not have a university e-mail address yet, you can get one at [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/). Sign in with e-Devlet and fill in the form, and the system creates an address in the form name.surname<span>@</span>usr.aku.edu.tr. If someone with the same name already has one, a number such as 1 or 2 is added. Only currently enrolled students can get this account.",
   m=dict(ornek="name.surname&#64;usr.aku.edu.tr", eposta="University E-mail Address", kodgonder="Send Code", kod="Verification Code", dogrula="Open Notes", kapat="Close",
     ust="The notes are open to AKÜ students only", alt="Enter your university e-mail address and open this course's notes with the 6-digit code sent to it.",
     gonderildi="The code has been sent. If it does not arrive within a few minutes, check your spam folder.",
     alan="Only student addresses ending in @usr.aku.edu.tr are accepted.", yanlis="The code is wrong or has expired. You can request a new one.",
     kapali="The notes section is being prepared.", hata="Something went wrong. Please try again shortly.", bos="No notes have been added for this course yet.",
     yedek="If the code never arrives, write to {kutu} from your university e-mail.", kvkk="Your address is used only to send the code.", kvkk_ad="Privacy Notice", kvkk_url="/en/privacy/", dil="en")),
}
KILIT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'

def kartlar(lang, t):
    out = ['<div class="ders-grid">']
    for k, tr, en, lt, le, tu, a, k2 in D:
        ad = tr if lang == "tr" else en
        u = f"/dersler/{k.lower()}/" if lang == "tr" else f"/en/courses/{k.lower()}/"
        out.append(f'<div class="ders-kart"><span class="ders-kod">{kodyaz(k, k2)}</span><p class="ders-ad"><a href="{u}">{html.escape(ad)}</a></p>'
                   f'<p class="ders-alt">{lt if lang == "tr" else le}</p><p class="ders-alt ders-akts">{tu} · {a} {t["akts"]}</p>'
                   f'<div class="ders-dugmeler">' + (f'<button type="button" class="ders-not" data-kod="{k}" data-ad="{html.escape(ad)}">{KILIT}<span>{t["al"]}</span></button>' if NOTLAR_ACIK else "") +
                   f'<a class="ders-ayr" href="{u}">{t["ayr"]} →</a></div></div>')
    out.append('</div>')
    return "\n".join(out)

def pencere(m):
    M = {k: m[k] for k in ("gonderildi", "alan", "yanlis", "kapali", "hata", "bos", "dogrula")}
    return f"""
<dialog id="not-pencere" class="not-pencere">
<div class="np-ust"><p class="np-baslik" id="np-ad"></p><button type="button" class="np-kapat" aria-label="{m['kapat']}">&times;</button></div>
<p class="np-bilgi"><strong>{m['ust']}</strong><br>{m['alt']}</p>
<form id="f1" class="np-satir">
<input id="ep" type="email" required autocomplete="email" placeholder="{m['ornek']}" aria-label="{m['eposta']}">
<button type="submit">{m['kodgonder']}</button>
</form>
<form id="f2" class="np-satir" style="display:none">
<input id="kd" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="123456" aria-label="{m['kod']}" style="max-width:9rem;letter-spacing:.2em">
<button type="submit">{m['dogrula']}</button>
</form>
<p id="ms" role="status" class="np-mesaj"></p>
<ul id="ls" class="np-liste"></ul>
<p class="np-yedek">{m['yedek'].format(kutu=eposta.kutu(m['dil']))}</p>
<p class="np-yedek np-kvkk">{m['kvkk']} <a href="{m['kvkk_url']}">{m['kvkk_ad']}</a></p>
</dialog>
<script>
(function(){{
var M={json.dumps(M, ensure_ascii=False)},DIL="{m['dil']}";
var dl=document.getElementById('not-pencere'),f1=document.getElementById('f1'),f2=document.getElementById('f2'),ep=document.getElementById('ep'),kd=document.getElementById('kd'),ms=document.getElementById('ms'),ls=document.getElementById('ls'),ad=document.getElementById('np-ad'),ders=null;
function hata(h){{ms.textContent=M[h==='alan'?'alan':h==='kod'?'yanlis':h==='kapali'?'kapali':'hata'];}}
function sakla(e,k){{try{{sessionStorage.setItem('notkod',JSON.stringify({{e:e,k:k,t:Date.now()}}));}}catch(x){{}}}}
function oku(){{try{{var s=JSON.parse(sessionStorage.getItem('notkod')||'null');if(s&&Date.now()-s.t<9*60*1000)return s;}}catch(x){{}}return null;}}
function goster(d){{ms.textContent='';ls.innerHTML='';if(!d.notlar.length){{ms.textContent=M.bos;}}
 d.notlar.forEach(function(x){{var li=document.createElement('li'),a=document.createElement('a');a.href=x.url;a.textContent=x.ad||M.dogrula;a.target='_blank';a.rel='noopener';li.appendChild(a);ls.appendChild(li);}});
 f1.style.display='none';f2.style.display='none';}}
function dogrula(e,k,b){{return fetch('/api/dogrula',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify({{eposta:e,kod:k,ders:ders}})}})
 .then(function(r){{return r.json();}}).then(function(d){{if(!d.tamam){{if(b)hata(d.hata);return false;}}sakla(e,k);goster(d);return true;}});}}
function ac(kod,isim){{ders=kod;ad.textContent=kod+' · '+isim;ms.textContent='';ls.innerHTML='';f1.style.display='flex';f2.style.display='none';kd.value='';
 dl.showModal();var s=oku();if(s){{ep.value=s.e;dogrula(s.e,s.k,false).then(function(ok){{if(!ok)ep.focus();}}).catch(function(){{}});}}else ep.focus();}}
document.querySelectorAll('.ders-not').forEach(function(b){{b.addEventListener('click',function(){{ac(b.dataset.kod,b.dataset.ad);}});}});
dl.querySelector('.np-kapat').addEventListener('click',function(){{dl.close();}});
dl.addEventListener('click',function(e){{if(e.target===dl)dl.close();}});
f1.addEventListener('submit',function(e){{e.preventDefault();var v=ep.value.trim().toLowerCase();
 if(!/@usr\\.aku\\.edu\\.tr$/.test(v)){{hata('alan');return;}}
 var b1=f1.querySelector('button');if(b1.disabled)return;b1.disabled=true;ms.textContent='…';
 fetch('/api/kod',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify({{eposta:v,dil:DIL}})}})
 .then(function(r){{return r.json();}}).then(function(d){{if(d.tamam){{ms.textContent=M.gonderildi;f2.style.display='flex';kd.focus();}}else hata(d.hata);}}).catch(function(){{hata();}}).then(function(){{b1.disabled=false;}});}});
f2.addEventListener('submit',function(e){{e.preventDefault();var b2=f2.querySelector('button');if(b2.disabled)return;b2.disabled=true;
 dogrula(ep.value.trim().toLowerCase(),kd.value.trim(),true).catch(function(){{hata();}}).then(function(){{b2.disabled=false;}});}});
}})();
</script>
"""

import ders_sayfa, gecmis_dersler, eposta
for lang, t in T.items():
    ders_sayfa.yaz(SITE, lang, t, D, kodyaz, KILIT, pencere if NOTLAR_ACIK else None)
    notlar = f"## {t['h_not']}\n\n{t['nasil']}\n\n{t['hesap']}\n\n" if NOTLAR_ACIK else ""
    md = f"""---
title: "{t['title']}"
date: 2026-12-20
---

{t['lead'] + (' ' + t['lead_not'] if NOTLAR_ACIK else '')}

## {t['h_ders']}

{kartlar(lang, t)}

{t['ek']}

{t['test']}

""" + notlar + gecmis_dersler.bolum(lang) + (pencere(t["m"]) if NOTLAR_ACIK else "")
    p = os.path.join(SITE, f"content/{lang}/{t['slug']}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(md)
print("ok")
