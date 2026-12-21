---
show_date: false
reading_time: false
share: false
description: "Courses taught by Mete Han Arıtürk at Afyon Kocatepe University, office hours and lecture notes for students."
translationKey: dersler
title: "Courses"
date: 2026-12-20
---

These are the courses I teach in the Department of Philosophy at Afyon Kocatepe University in the 2026–2027 fall semester. Students can get the lecture notes below with their university e-mail address.

| Code | Course | Level | T+P | ECTS |
|---|---|---|---|---|
| FEL207 | Philosophy of Being | Undergraduate, 2nd Year, Compulsory | 3+0 | 5 |
| SD207 | Text Reading and Comprehension I | Undergraduate, Elective | 3+0 | 4 |
| FEL307 | Philosophy Seminar I | Undergraduate, Compulsory | 3+0 | 5 |
| FEL321 | Utopias and Dystopias in Philosophy | Undergraduate, Elective | 3+0 | 5 |
| FEL403 | Graduation Project I | Undergraduate, 4th Year, Compulsory | 0+2 | 6 |
| FEL423 | Technology and Philosophy | Undergraduate, Elective | 3+0 | 6 |
| FEL709 | Scientific Research Methods and Publication Ethics | MA, Compulsory | 3+0 | 5 |

## Office Hours

- Wednesday 12:00–13:00
- Thursday 12:00–13:00

You can visit my office (Room 209) at these times or write to mariturk@aku.edu.tr.

## Lecture Notes

The notes are open to AKÜ students only. Enter your university e-mail address (`name.surname@usr.aku.edu.tr`) and then the 6-digit code sent to it.

If you do not have a university e-mail address yet, you can get one at [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/). Sign in with e-Devlet and fill in the form, and the system creates an address in the form name.surname@usr.aku.edu.tr; if someone with the same name already has one, a number such as 1 or 2 is added. Only currently enrolled students can get this account.

<div id="notlar" class="not-kutu" style="max-width:32rem">
<form id="f1" style="display:flex;gap:.5rem;flex-wrap:wrap">
<input id="ep" type="email" required autocomplete="email" placeholder="ad.soyad@usr.aku.edu.tr" aria-label="University E-mail Address" style="flex:1;min-width:14rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">Send Code</button>
</form>
<form id="f2" style="display:none;gap:.5rem;flex-wrap:wrap;margin-top:.75rem">
<input id="kd" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="123456" aria-label="Verification Code" style="width:9rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit;letter-spacing:.2em">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">Open Notes</button>
</form>
<p id="ms" role="status" style="margin-top:.75rem"></p>
<ul id="ls"></ul>
<p style="font-size:.9em;opacity:.8">If the code never arrives, write to mariturk@aku.edu.tr from your university e-mail.</p>
</div>
<script>
(function(){
var M={"gonderildi": "The code has been sent. If it does not arrive within a few minutes, check your spam folder.", "alan": "Only student addresses ending in @usr.aku.edu.tr are accepted.", "yanlis": "The code is wrong or has expired. You can request a new one.", "kapali": "The notes section is being prepared.", "hata": "Something went wrong. Please try again shortly.", "bos": "No notes have been added yet."};
var f1=document.getElementById('f1'),f2=document.getElementById('f2'),ep=document.getElementById('ep'),kd=document.getElementById('kd'),ms=document.getElementById('ms'),ls=document.getElementById('ls');
function hata(h){ms.textContent=M[h==='alan'?'alan':h==='kod'?'yanlis':h==='kapali'?'kapali':'hata'];}
f1.addEventListener('submit',function(e){e.preventDefault();var v=ep.value.trim().toLowerCase();
 if(!/@usr\.aku\.edu\.tr$/.test(v)){hata('alan');return;}
 var b1=f1.querySelector('button');if(b1.disabled)return;b1.disabled=true;
 ms.textContent='…';
 fetch('/api/kod',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({eposta:v,dil:'en'})})
 .then(function(r){return r.json();}).then(function(d){if(d.tamam){ms.textContent=M.gonderildi;f2.style.display='flex';kd.focus();}else hata(d.hata);}).catch(function(){hata();}).then(function(){b1.disabled=false;});});
f2.addEventListener('submit',function(e){e.preventDefault();
 var b2=f2.querySelector('button');if(b2.disabled)return;b2.disabled=true;
 fetch('/api/dogrula',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({eposta:ep.value.trim().toLowerCase(),kod:kd.value.trim()})})
 .then(function(r){return r.json();}).then(function(d){if(!d.tamam){hata(d.hata);return;}
  ms.textContent='';ls.innerHTML='';if(!d.notlar.length){ms.textContent=M.bos;}
  d.notlar.forEach(function(x){var li=document.createElement('li'),a=document.createElement('a');a.href=x.url;a.textContent=x.ders;a.target='_blank';a.rel='noopener';li.appendChild(a);ls.appendChild(li);});
  f1.style.display='none';f2.style.display='none';}).catch(function(){hata();}).then(function(){b2.disabled=false;});});
})();
</script>
