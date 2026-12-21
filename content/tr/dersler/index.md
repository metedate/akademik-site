---
show_date: false
reading_time: false
share: false
description: "Mete Han Arıtürk'ün Afyon Kocatepe Üniversitesi'nde verdiği dersler, görüşme saatleri ve öğrencilere açık ders notları."
translationKey: dersler
title: "Dersler"
date: 2026-12-20
---

2026–2027 güz döneminde Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde verdiğim dersler aşağıda. Ders notlarını aşağıdaki bölümden, okul e-posta adresinizle alabilirsiniz.

| Kod | Ders | Düzey | T+U | AKTS |
|---|---|---|---|---|
| FEL207 | Varlık Felsefesi | Lisans, 2. Sınıf, Zorunlu | 3+0 | 5 |
| SD207 | Metin Okuma ve Anlama I | Lisans, Seçmeli | 3+0 | 4 |
| FEL307 | Felsefe Semineri I | Lisans, Zorunlu | 3+0 | 5 |
| FEL321 | Felsefede Ütopyalar ve Distopyalar | Lisans, Seçmeli | 3+0 | 5 |
| FEL403 | Bitirme Projesi I | Lisans, 4. Sınıf, Zorunlu | 0+2 | 6 |
| FEL423 | Teknoloji ve Felsefe | Lisans, Seçmeli | 3+0 | 6 |
| FEL709 | Bilimsel Araştırma Yöntemleri ve Yayın Etiği | Yüksek Lisans, Zorunlu | 3+0 | 5 |

## Görüşme Saatleri

- Çarşamba 12.00–13.00
- Perşembe 12.00–13.00

Görüşme için bu saatlerde 209 numaralı odama gelebilir ya da mariturk@aku.edu.tr adresine yazabilirsiniz.

## Ders Notları

Notlar yalnız AKÜ öğrencilerine açık. Okul e-posta adresinizi (`ad.soyad@usr.aku.edu.tr`) yazın, adresinize gelen 6 haneli kodu girin.

Okul e-posta adresiniz yoksa [usrpostakayit.aku.edu.tr](https://usrpostakayit.aku.edu.tr/) adresinden alabilirsiniz. e-Devlet ile giriş yapıp formu doldurduğunuzda sistem `ad.soyad@usr.aku.edu.tr` biçiminde bir hesap açar; aynı adı taşıyan başka biri varsa adresin sonuna 1, 2 gibi bir sayı eklenir. Bu hesabı yalnız öğrenciliği süren öğrenciler alabilir.

<div id="notlar" class="not-kutu" style="max-width:32rem">
<form id="f1" style="display:flex;gap:.5rem;flex-wrap:wrap">
<input id="ep" type="email" required autocomplete="email" placeholder="ad.soyad@usr.aku.edu.tr" aria-label="Okul E-posta Adresiniz" style="flex:1;min-width:14rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">Kod Gönder</button>
</form>
<form id="f2" style="display:none;gap:.5rem;flex-wrap:wrap;margin-top:.75rem">
<input id="kd" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="123456" aria-label="Doğrulama Kodu" style="width:9rem;padding:.5rem;border-radius:6px;border:1px solid #555;background:transparent;color:inherit;letter-spacing:.2em">
<button type="submit" style="padding:.5rem 1rem;border-radius:6px;background:#2563eb;color:#fff">Notları Aç</button>
</form>
<p id="ms" role="status" style="margin-top:.75rem"></p>
<ul id="ls"></ul>
<p style="font-size:.9em;opacity:.8">Kod hiç gelmezse mariturk@aku.edu.tr adresine okul e-postanızdan yazabilirsiniz.</p>
</div>
<script>
(function(){
var M={"gonderildi": "Kod gönderildi. Birkaç dakika içinde gelmezse spam (gereksiz) klasörüne bakın.", "alan": "Yalnız @usr.aku.edu.tr uzantılı öğrenci adresleri kabul ediliyor.", "yanlis": "Kod yanlış ya da süresi dolmuş. Yeni kod isteyebilirsiniz.", "kapali": "Not bölümü şu an hazırlanıyor.", "hata": "Bir sorun çıktı, biraz sonra yeniden deneyin.", "bos": "Henüz not eklenmedi."};
var f1=document.getElementById('f1'),f2=document.getElementById('f2'),ep=document.getElementById('ep'),kd=document.getElementById('kd'),ms=document.getElementById('ms'),ls=document.getElementById('ls');
function hata(h){ms.textContent=M[h==='alan'?'alan':h==='kod'?'yanlis':h==='kapali'?'kapali':'hata'];}
f1.addEventListener('submit',function(e){e.preventDefault();var v=ep.value.trim().toLowerCase();
 if(!/@usr\.aku\.edu\.tr$/.test(v)){hata('alan');return;}
 var b1=f1.querySelector('button');if(b1.disabled)return;b1.disabled=true;
 ms.textContent='…';
 fetch('/api/kod',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({eposta:v,dil:'tr'})})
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
