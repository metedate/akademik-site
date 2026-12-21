# E-posta adresini metin olarak değil, harf şekillerinden oluşan satır içi SVG olarak verir (botlar toplayamasın).
import os
_D = os.path.dirname(os.path.abspath(__file__))
def kutu(lang):
    svg = open(os.path.join(_D, "eposta.svg"), encoding="utf-8").read().strip()
    ad = "AKÜ e-posta adresi" if lang == "tr" else "University e-mail address"
    return f'<span class="eposta-kutu" role="img" aria-label="{ad}">{svg}</span>'
