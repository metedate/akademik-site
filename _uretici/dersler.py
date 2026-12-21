# Dersler sayfası (TR/EN). Kullanım: python3 -I _uretici/dersler.py SITE_DIR
import os, sys
SITE = sys.argv[1]
D = [  # kod, TR ad, EN ad, düzey, T+U, AKTS
 ("FEL207", "Varlık Felsefesi", "Philosophy of Being", "Lisans, 2. Sınıf, Zorunlu", "Undergraduate, 2nd Year, Compulsory", "3+0", 5),
 ("SD207", "Metin Okuma ve Anlama I", "Text Reading and Comprehension I", "Lisans, Seçmeli", "Undergraduate, Elective", "3+0", 4),
 ("FEL307", "Felsefe Semineri I", "Philosophy Seminar I", "Lisans, Zorunlu", "Undergraduate, Compulsory", "3+0", 5),
 ("FEL321", "Felsefede Ütopyalar ve Distopyalar", "Utopias and Dystopias in Philosophy", "Lisans, Seçmeli", "Undergraduate, Elective", "3+0", 5),
 ("FEL403", "Bitirme Projesi I", "Graduation Project I", "Lisans, 4. Sınıf, Zorunlu", "Undergraduate, 4th Year, Compulsory", "0+2", 6),
 ("FEL423", "Teknoloji ve Felsefe", "Technology and Philosophy", "Lisans, Seçmeli", "Undergraduate, Elective", "3+0", 6),
 ("FEL709", "Bilimsel Araştırma Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", "Yüksek Lisans, Zorunlu", "MA, Compulsory", "3+0", 5),
]
T = {
 "tr": ("dersler", "Dersler", "2026–2027 güz döneminde Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde verdiğim dersler aşağıda. Ders notlarını aşağıdaki bölümden, okul e-posta adresinizle alabilirsiniz.",
        ["Kod", "Ders", "Düzey", "T+U", "AKTS"], "Görüşme Saatleri", ["Çarşamba 12.00–13.00", "Perşembe 12.00–13.00"],
        "Görüşme için bu saatlerde 209 numaralı odama gelebilir ya da mariturk@aku.edu.tr adresine yazabilirsiniz."),
 "en": ("courses", "Courses", "These are the courses I teach in the Department of Philosophy at Afyon Kocatepe University in the 2026–2027 fall semester. Students can get the lecture notes below with their university e-mail address.",
        ["Code", "Course", "Level", "T+P", "ECTS"], "Office Hours", ["Wednesday 12:00–13:00", "Thursday 12:00–13:00"],
        "You can visit my office (Room 209) at these times or write to mariturk@aku.edu.tr."),
}

NOTLAR = {
 "tr": dict(baslik="Ders Notları", aciklama="Notlar yalnız AKÜ öğrencilerine açık. Okul e-posta adresinizi (`ad.soyad@usr.aku.edu.tr`) yazın, adresinize gelen 6 haneli kodu girin.",
   eposta="Okul E-posta Adresiniz", kodgonder="Kod Gönder", kod="Doğrulama Kodu", dogrula="Notları Aç",
   gonderildi="Kod gönderildi. Birkaç dakika içinde gelmezse spam (gereksiz) klasörüne bakın.",
   alan="Yalnız @usr.aku.edu.tr uzantılı öğrenci adresleri kabul ediliyor.", yanlis="Kod yanlış ya da süresi dolmuş. Yeni kod isteyebilirsiniz.",
   kapali="Not bölümü şu an hazırlanıyor.", hata="Bir sorun çıktı, biraz sonra yeniden deneyin.", bos="Henüz not eklenmedi.",
   yedek="Kod hiç gelmezse mariturk@aku.edu.tr adresine okul e-postanızdan yazabilirsiniz.",
   hesap="Okul e-posta adresiniz yoksa [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/) adresinden alabilirsiniz. e-Devlet ile giriş yapıp formu doldurduğunuzda sistem `ad.soyad@usr.aku.edu.tr` biçiminde bir hesap açar; aynı adı taşıyan başka biri varsa adresin sonuna 1, 2 gibi bir sayı eklenir. Bu hesabı yalnız öğrenciliği süren öğrenciler alabilir.", dil="tr"),
 "en": dict(baslik="Lecture Notes", aciklama="The notes are open to AKÜ students only. Enter your university e-mail address (`name.surname@usr.aku.edu.tr`) and then the 6-digit code sent to it.",
   eposta="University E-mail Address", kodgonder="Send Code", kod="Verification Code", dogrula="Open Notes",
   gonderildi="The code has been sent. If it does not arrive within a few minutes, check your spam folder.",
   alan="Only student addresses ending in @usr.aku.edu.tr are accepted.", yanlis="The code is wrong or has expired. You can request a new one.",
   kapali="The notes section is being prepared.", hata="Something went wrong. Please try again shortly.", bos="No notes have been added yet.",
   yedek="If the code never arrives, write to mariturk@aku.edu.tr from your university e-mail.",
   hesap="If you do not have a university e-mail address yet, you can get one at [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/). Sign in with e-Devlet and fill in the form, and the system creates an address in the form name.surname@usr.aku.edu.tr; if someone with the same name already has one, a number such as 1 or 2 is added. Only currently enrolled students can get this account.", dil="en"),
}
def notlar_html(n):
    return f"""
## {n['baslik']}

{n['aciklama']}

{n['hesap']}

<div id="notlar" class="not-kutu" style="max-width:32rem">
<form id="f1" style="display:flex;gap:.5rem;flex-wrap:wrap">
<input id="ep" type="email" required autocomplete="email" placeholder="ad.soyad@usr.aku.edu.tr" aria-label="{n['eposta']}" style="flex:1;min-width:14rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">{n['kodgonder']}</button>
</form>
<form id="f2" style="display:none;gap:.5rem;flex-wrap:wrap;margin-top:.75rem">
<input id="kd" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="123456" aria-label="{n['kod']}" style="width:9rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit;letter-spacing:.2em">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">{n['dogrula']}</button>
</form>
<p id="ms" role="status" style="margin-top:.75rem"></p>
<ul id="ls"></ul>
<p style="font-size:.9em;opacity:.8">{n['yedek']}</p>
</div>
<script>
(function(){{
var M={json.dumps({k:n[k] for k in ('gonderildi','alan','yanlis','kapali','hata','bos')}, ensure_ascii=False)};
var f1=document.getElementById('f1'),f2=document.getElementById('f2'),ep=document.getElementById('ep'),kd=document.getElementById('kd'),ms=document.getElementById('ms'),ls=document.getElementById('ls');
function hata(h){{ms.textContent=M[h==='alan'?'alan':h==='kod'?'yanlis':h==='kapali'?'kapali':'hata'];}}
f1.addEventListener('submit',function(e){{e.preventDefault();var v=ep.value.trim().toLowerCase();
 if(!/@usr\\.aku\\.edu\\.tr$/.test(v)){{hata('alan');return;}}
 var b1=f1.querySelector('button');if(b1.disabled)return;b1.disabled=true;
 ms.textContent='…';
 fetch('/api/kod',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify({{eposta:v,dil:'{n['dil']}'}})}})
 .then(function(r){{return r.json();}}).then(function(d){{if(d.tamam){{ms.textContent=M.gonderildi;f2.style.display='flex';kd.focus();}}else hata(d.hata);}}).catch(function(){{hata();}}).then(function(){{b1.disabled=false;}});}});
f2.addEventListener('submit',function(e){{e.preventDefault();
 var b2=f2.querySelector('button');if(b2.disabled)return;b2.disabled=true;
 fetch('/api/dogrula',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify({{eposta:ep.value.trim().toLowerCase(),kod:kd.value.trim()}})}})
 .then(function(r){{return r.json();}}).then(function(d){{if(!d.tamam){{hata(d.hata);return;}}
  ms.textContent='';ls.innerHTML='';if(!d.notlar.length){{ms.textContent=M.bos;}}
  d.notlar.forEach(function(x){{var li=document.createElement('li'),a=document.createElement('a');a.href=x.url;a.textContent=x.ders;a.target='_blank';a.rel='noopener';li.appendChild(a);ls.appendChild(li);}});
  f1.style.display='none';f2.style.display='none';}}).catch(function(){{hata();}}).then(function(){{b2.disabled=false;}});}});
}})();
</script>
"""

import json
for lang, (slug, title, lead, cols, oh, hours, ohtext) in T.items():
    rows = "\n".join(f"| {k} | {(tr if lang=='tr' else en)} | {(lt if lang=='tr' else le)} | {tu} | {a} |" for k, tr, en, lt, le, tu, a in D)
    md = f"""---
title: "{title}"
date: 2026-12-20
---

{lead}

| {' | '.join(cols)} |
|---|---|---|---|---|
{rows}

## {oh}

{chr(10).join('- ' + h for h in hours)}

{ohtext}
""" + notlar_html(NOTLAR[lang])
    p = os.path.join(SITE, f"content/{lang}/{slug}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(md)
print("ok")
