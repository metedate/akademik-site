// Testler (layouts/test/single.html). Cevaplar yalnız bu sayfada tutulur, hiçbir yere gönderilmez.
(function () {
  var ana = document.querySelector('.test'), form = ana.querySelector('.test-form'), sonuc = ana.querySelector('.test-sonuc');
  var veri = JSON.parse(document.getElementById('test-veri').textContent), filozof = ana.dataset.tur === 'filozof';
  var sorular = [].slice.call(form.querySelectorAll('.test-soru')), geri = form.querySelector('.test-geri'), ileri = form.querySelector('.test-ileri');
  var ilerleme = form.querySelector('.test-ilerleme'), gez = form.querySelector('.test-gez'), sira = 0;

  function karistir() {
    sorular.forEach(function (s) {
      var kutu = s.querySelector('.test-sec'), l = [].slice.call(kutu.children);
      for (var i = l.length - 1; i > 0; i--) { var n = Math.floor(Math.random() * (i + 1)), t = l[i]; l[i] = l[n]; l[n] = t; }
      l.forEach(function (x) { kutu.appendChild(x); });
    });
  }
  function secili(s) { var i = s.querySelector('input:checked'); return i ? +i.value : -1; }
  function goster(n, odak) {
    sira = n;
    sorular.forEach(function (s, i) { s.hidden = i !== n; });
    ilerleme.querySelector('span').textContent = veri.soru + ' ' + (n + 1) + ' / ' + sorular.length;
    ilerleme.querySelector('progress').value = n + 1;
    geri.disabled = n === 0;
    ileri.disabled = secili(sorular[n]) < 0;
    ileri.textContent = n === sorular.length - 1 ? ileri.dataset.son : ileri.dataset.ilk;
    if (odak) { sorular[n].focus({ preventScroll: true }); form.scrollIntoView({ block: 'nearest' }); }
  }
  // Ders testinde ilk cevap kesindir: doğru seçenek işaretlenir, açıklama açılır
  function acikla(s) {
    var c = secili(s), kutu = s.querySelector('.test-aciklama');
    s.querySelectorAll('label').forEach(function (l) {
      var i = l.querySelector('input'); i.disabled = true;
      l.classList.toggle('dogru', i.value === '0');
      l.classList.toggle('yanlis', i.checked && i.value !== '0');
    });
    kutu.querySelector('b').textContent = c === 0 ? veri.dogru : veri.yanlis;
    kutu.hidden = false;
  }
  function filozofSonuc() {
    var puan = {}, liste;
    Object.keys(veri.sonuclar).forEach(function (k) { puan[k] = 0; });
    sorular.forEach(function (s, i) { var c = veri.sorular[i].c[secili(s)]; puan[c.a] += 3; if (c.y) puan[c.y] += 1; });
    liste = Object.keys(puan).map(function (k) { var o = veri.sonuclar[k].olcu; return { k: k, z: (puan[k] - o[0]) / o[1] }; }).sort(function (a, b) { return b.z - a.z; });
    var bir = veri.sonuclar[liste[0].k], iki = veri.sonuclar[liste[1].k], ust = liste[0].z, alt = liste[liste.length - 1].z;
    sonuc.querySelector('h2').textContent = bir.ad;
    sonuc.querySelector('.test-metin').textContent = bir.metin;
    sonuc.querySelector('.test-oku').textContent = bir.oku;
    sonuc.querySelector('.test-iki').textContent = iki.ad;
    sonuc.querySelector('.test-iki-metin').textContent = iki.metin;
    sonuc.querySelector('.test-bag').replaceChildren.apply(sonuc.querySelector('.test-bag'), bir.bag.map(function (b) {
      var li = document.createElement('li'), a = document.createElement('a'); a.href = b.url; a.textContent = b.ad; li.appendChild(a); return li;
    }));
    var ol = sonuc.querySelector('.test-sira');
    ol.replaceChildren.apply(ol, liste.map(function (x) {
      var li = document.createElement('li'), ad = document.createElement('span'), cubuk = document.createElement('i');
      ad.textContent = veri.sonuclar[x.k].ad; cubuk.style.width = Math.round(6 + 94 * (x.z - alt) / (ust - alt || 1)) + '%'; cubuk.setAttribute('aria-hidden', 'true');
      li.append(ad, cubuk); return li;
    }));
  }
  function dersSonuc() {
    var yanlis = sorular.filter(function (s) { return secili(s) !== 0; }), metin = sonuc.querySelector('.test-metin'), ul = sonuc.querySelector('.test-yanlis');
    sonuc.querySelector('h2').textContent = (sorular.length - yanlis.length) + ' / ' + sorular.length;
    metin.textContent = yanlis.length ? metin.dataset.eksik : metin.dataset.tam;
    ul.replaceChildren.apply(ul, yanlis.map(function (s) {
      var li = document.createElement('li'), sp = document.createElement('span'), k = document.createElement('small');
      sp.textContent = s.querySelector('legend').textContent; k.textContent = s.querySelector('.test-kaynak').textContent; sp.appendChild(k); li.appendChild(sp); return li;
    }));
  }
  function bitir() {
    if (filozof) filozofSonuc(); else dersSonuc();
    form.hidden = true; sonuc.hidden = false;
    sonuc.focus({ preventScroll: true }); ana.scrollIntoView({ behavior: 'instant' });
  }
  form.addEventListener('change', function () { if (!filozof) acikla(sorular[sira]); ileri.disabled = false; });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  geri.addEventListener('click', function () { goster(sira - 1, true); });
  ileri.addEventListener('click', function () { if (sira === sorular.length - 1) bitir(); else goster(sira + 1, true); });
  function basla(odak) {
    form.reset(); karistir();
    sorular.forEach(function (s) {
      s.querySelectorAll('label').forEach(function (l) { l.classList.remove('dogru', 'yanlis'); l.querySelector('input').disabled = false; });
      var a = s.querySelector('.test-aciklama'); if (a) a.hidden = true;
    });
    sonuc.hidden = true; form.hidden = false;
    goster(0, odak);
  }
  sonuc.querySelector('.test-yeniden').addEventListener('click', function () { basla(true); });
  ilerleme.hidden = gez.hidden = false;
  basla(false);
})();
