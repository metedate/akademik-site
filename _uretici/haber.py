# Ana sayfadaki "Son Gelişmeler" listesi: en yeni beş kayıt. Konuşmalar talks_*.md dosyasından kendiliğinden gelir.
# Yayın ve görev haberleri aşağıdaki listeye elle eklenir (tarih: çevrimiçi yayım ya da göreve başlama günü).
import etkinlik
SAYI = 5
KAYIT = [  # (tarih, tr, en)
 ("2026-09-14", "[Human-Weighted Ethical Pluralism in AI Decision Support](/yayinlar/wmde-omelas/) başlıklı makale *AI and Ethics* dergisinde yayımlandı",
  "[Human-Weighted Ethical Pluralism in AI Decision Support](/en/publications/wmde-omelas/) was published in *AI and Ethics*"),
 ("2026-01-07", "Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde doçent kadrosuna atandı", "Appointed Associate Professor in the Department of Philosophy, Afyon Kocatepe University"),
]
AY = {"tr": "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(),
      "en": "January February March April May June July August September October November December".split()}

def liste(lang):
    on = etkinlik.L[lang]["on"]
    hepsi = [(e["iso"], f"[{e['baslik']}]({on}{e['ad']}/), {e['etkinlik']}") for e in etkinlik.oku(lang)]
    hepsi += [(t, tr if lang == "tr" else en) for t, tr, en in KAYIT]
    hepsi.sort(key=lambda x: x[0], reverse=True)
    return "\n".join(f"- **{AY[lang][int(t[5:7]) - 1]} {t[:4]}** {m}." for t, m in hepsi[:SAYI])
