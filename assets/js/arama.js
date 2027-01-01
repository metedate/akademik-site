// Site içi arama. Dizini Pagefind kurar, burada pencere, Türkçe harfsiz yazım ve sonuçların elenmesi var.
(function () {
  var kutu = document.getElementById("arama");
  if (!kutu || !kutu.showModal) return;
  var bul = function (s) { return kutu.querySelector(s); };
  var giris = bul("input"), durum = bul(".arama-durum"), liste = bul(".arama-liste"), daha = bul(".arama-daha");
  var konu = bul("[data-konu]"), sayfa = bul("[data-sayfa]"), turler = JSON.parse(kutu.dataset.turler);
  var motor, sira = 0, bekle, sonuclar = [], ADIM = 8;

  function yukle() {
    if (!motor) motor = import("/pagefind/pagefind.js").then(async function (m) { await m.options({ excerptLength: 24 }); await m.init(); return m; });
    motor.catch(function () { motor = null; });
    return motor;
  }
  // "Tanınma" ile "taninma" aynı sayılsın
  function sade(s) { return s.replace(/İ/g, "i").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i").replace(/[^a-z0-9]+/g, " ").trim(); }
  function terimler(q) { var t = sade(q).split(" ").filter(Boolean), u = t.filter(function (x) { return x.length > 2; }); return u.length ? u : t; }
  function var_mi(metin, t, tam) { return (" " + metin).includes(" " + (tam || t.length < 5 ? t : t.slice(0, Math.max(4, Math.ceil(t.length * 0.6))))); }
  // Türkçe klavyesi olmayan için: "kadin" yazana "kadın" da aranır
  function bicimler(q) {
    q = q.replace(/İ/g, "i").toLowerCase();
    var son = "", uyum = "";
    for (var h of q) {
      if (h === "i" && "aıou".includes(son || "-")) h = "ı";
      if ("aeıioöuü".includes(h)) son = h; else if (h === " ") son = "";
      uyum += h;
    }
    return Array.from(new Set([q, uyum, q.replace(/i/g, "ı")]));
  }
  function yol(u) { return new URL(u, location).pathname; }

  function satir(d) {
    var li = document.createElement("li"), tur = document.createElement("small"), a = document.createElement("a"), p = document.createElement("p");
    var par = yol(d.url).split("/").filter(Boolean); if (par[0] === "en") par.shift();
    tur.textContent = (par.length > 1 && turler[par[0]] || turler[""]) + (d.meta.yil ? " · " + d.meta.yil : "");
    if (d.meta.atif) {
      var label = par[0] === "yayinlar" ? "Atıf" : (Number(d.meta.atif) === 1 ? "Citation" : "Citations");
      tur.textContent += " · " + d.meta.atif + " " + label;
    }
    a.href = d.url; a.textContent = d.meta.title;
    li.append(tur, a);
    if (d.meta.ceviri) { var c = document.createElement("span"); c.className = "arama-ceviri"; c.lang = "en"; c.textContent = d.meta.ceviri; li.append(c); }
    p.innerHTML = d.excerpt; li.append(p);
    return li;
  }
  function goster() {
    var n = liste.children.length;
    sonuclar.slice(n, n + ADIM).forEach(function (d) { liste.append(satir(d)); });
    daha.hidden = liste.children.length >= sonuclar.length;
  }
  function kisayol(t) {
    var acik = [];
    konu.hidden = !!t.length;
    sayfa.querySelectorAll("li").forEach(function (li) {
      var a = li.firstElementChild, ad = sade(a.textContent + " " + (a.dataset.ek || ""));
      li.hidden = t.length ? !t.every(function (x) { return var_mi(ad, x, true); }) : li.classList.contains("alt");
      if (!li.hidden) acik.push(yol(a.href) + new URL(a.href).hash);
    });
    sayfa.hidden = !acik.length;
    return acik;
  }
  async function ara() {
    var no = ++sira, q = giris.value.trim(), t = q.length > 1 ? terimler(q) : [], acik = kisayol(t);
    if (!t.length) { sonuclar = []; liste.replaceChildren(); daha.hidden = true; durum.textContent = ""; return; }
    var ariyor = setTimeout(function () { if (no === sira) durum.textContent = kutu.dataset.ariyor; }, 200);
    try {
      var m = await yukle(), hepsi = new Map();
      for (var c of await Promise.all(bicimler(q).map(function (b) { return m.search(b); })))
        for (var r of c.results) { var e = hepsi.get(r.id); if (!e || e.score < r.score) hepsi.set(r.id, r); }
      if (no !== sira) return;
      var s = await Promise.all(Array.from(hepsi.values(), async function (r) {
        var d = await r.data(), bas = sade(d.meta.title + " " + (d.meta.ceviri || "")), metin = bas + " " + sade(d.content);
        if (acik.includes(yol(d.url)) || !t.every(function (x) { return var_mi(metin, x); })) return null;
        var baslikta = t.every(function (x) { return var_mi(bas, x); });
        return { d: d, puan: r.score * (baslikta ? (/\/(konular|topics|etiket|tag)\//.test(d.url) ? 3 : 1.6) : 1) };
      }));
      if (no !== sira) return;
      sonuclar = s.filter(Boolean).sort(function (a, b) { return b.puan - a.puan; }).map(function (x) { return x.d; });
      liste.replaceChildren(); goster(); kutu.querySelector(".arama-govde").scrollTop = 0;
      durum.textContent = sonuclar.length ? sonuclar.length + " " + (sonuclar.length === 1 ? kutu.dataset.tek : kutu.dataset.sonuc) : acik.length ? "" : kutu.dataset.yok;
    } catch (e) { if (no === sira) { liste.replaceChildren(); daha.hidden = true; durum.textContent = kutu.dataset.hata; } }
    finally { clearTimeout(ariyor); }
  }
  function ac() { if (kutu.open) return; kutu.showModal(); giris.focus(); giris.select(); if (!giris.value) kisayol([]); yukle().catch(function () {}); }

  document.querySelectorAll("[data-arama]").forEach(function (b) { b.addEventListener("click", ac); ["pointerenter", "touchstart", "focus"].forEach(function (o) { b.addEventListener(o, function () { yukle().catch(function () {}); }, { once: true, passive: true }); }); });
  document.addEventListener("keydown", function (e) { if ((e.ctrlKey || e.metaKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === "k") { e.preventDefault(); kutu.open ? kutu.close() : ac(); } });
  giris.addEventListener("input", function () { clearTimeout(bekle); bekle = setTimeout(ara, 160); });
  bul(".arama-kapat").addEventListener("click", function () { kutu.close(); });
  daha.addEventListener("click", function () { var n = liste.children.length; goster(); liste.children[n].querySelector("a").focus(); });
  kutu.addEventListener("click", function (e) { if (e.target === kutu || e.target.closest("a")) kutu.close(); });
  kutu.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); kutu.close(); return; }
    var asagi = e.key === "ArrowDown" || (e.key === "Enter" && e.target === giris);
    if (!asagi && e.key !== "ArrowUp") return;
    var l = Array.from(kutu.querySelectorAll("a")).filter(function (a) { return a.offsetParent; }), i = l.indexOf(document.activeElement);
    e.preventDefault();
    if (asagi) { if (l[i + 1]) l[i + 1].focus(); } else if (i > 0) l[i - 1].focus(); else giris.focus();
  });
})();
