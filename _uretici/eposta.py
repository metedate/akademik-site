# E-posta adresini metin olarak değil, harf şekillerinden oluşan satır içi SVG olarak verir (botlar toplayamasın).
import os
ADRES = "@".join(("mariturk", "aku.edu.tr"))
_D = os.path.dirname(os.path.abspath(__file__))
def kutu(lang):
    svg = open(os.path.join(_D, "eposta.svg"), encoding="utf-8").read().strip()
    # Ekran okuyucuya adres okunmaz, nasıl alınacağı söylenir
    ad = ("AKÜ e-posta adresi, görsel olarak yazılı. Adresi Kopyala düğmesiyle panoya alabilirsiniz" if lang == "tr"
          else "University email address, shown as an image. Use the Copy Address button to copy it")
    return f'<span class="eposta-kutu" role="img" aria-label="{ad}">{svg}</span>'
def kopyala(lang):
    """Adresi panoya kopyalayan düğme. Adres sayfada yazı olarak geçmez, tıklanınca sayılardan kurulur (sayı = harf kodu * 3 + sırası)."""
    tr = lang == "tr"
    sayi = ",".join(str(ord(h) * 3 + n) for n, h in enumerate(ADRES))
    ilk, son = ("Adresi Kopyala", "Adres Kopyalandı") if tr else ("Copy Address", "Address Copied")
    return f'''<button type="button" class="eposta-kopyala" data-k="{sayi}" data-ilk="{ilk}" data-son="{son}" aria-live="polite">{ilk}</button>
<script>
document.querySelector(".eposta-kopyala").addEventListener("click", function () {{
  var b = this, a = b.dataset.k.split(",").map(function (k, n) {{ return String.fromCharCode((k - n) / 3); }}).join("");
  function bitti() {{ b.textContent = b.dataset.son; setTimeout(function () {{ b.textContent = b.dataset.ilk; }}, 2500); }}
  function eski() {{
    var g = document.createElement("textarea"); g.value = a; g.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(g);
    g.select(); if (document.execCommand("copy")) bitti(); g.remove(); b.focus();
  }}
  if (navigator.clipboard) navigator.clipboard.writeText(a).then(bitti, eski); else eski();
}});
</script>'''
