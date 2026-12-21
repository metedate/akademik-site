# Önceki dönemlerde verilen dersler (Dersler sayfasının alt bölümü).
# Kaynak: YÖK Akademik ders listesi (Aralık 2026), DEÜ Edebiyat Fakültesi'nin 2012–2024 ders belgesi
# (13.10.2025; kayıtlı dersler 2022–2023'te başlar) ve AKÜ ders yükü bildirim formları (Drive 10 - Verilen Dersler).
# Lisansüstü Uzmanlık Alan Dersi, Seminer ve Tez Çalışması listeye ayrı ayrı yazılmadı; altta tek notla anılır.
# Düzey: L lisans, YL yüksek lisans, D doktora. Parantez içi not, felsefe dışındaki program.

AKU = ("Afyon Kocatepe Üniversitesi", "Afyon Kocatepe University")
DEU = ("Dokuz Eylül Üniversitesi", "Dokuz Eylül University")

G = [
 ("2025–2026", "2025–2026", AKU, [
  ("L", "FEL207", "Varlık Felsefesi", "Philosophy of Being", None),
  ("L", "SD207", "Metin Okuma ve Anlama I", "Text Reading and Comprehension I", None),
  ("L", "SD208", "Metin Okuma ve Anlama II", "Text Reading and Comprehension II", None),
  ("L", "SD104", "Felsefe Metinleri II", "Philosophical Texts II", None),
  ("L", "FEL307", "Felsefe Semineri I", "Philosophy Seminar I", None),
  ("L", "FEL306", "Felsefe Semineri II", "Philosophy Seminar II", None),
  ("L", "FEL314", "Siyaset Felsefesi", "Political Philosophy", None),
  ("L", "FEL423 (SD417)", "Teknoloji ve Felsefe", "Technology and Philosophy", None),
  ("L", "FEL403", "Bitirme Projesi I", "Graduation Project I", None),
  ("L", "FEL404", "Bitirme Projesi II", "Graduation Project II", None),
  ("L", "PF302", "Özel Öğretim Yöntemleri", "Special Teaching Methods", None),
  ("L", "PF401", "Öğretmenlik Uygulaması", "Teaching Practice", None),
  ("YL", "FEL709", "Bilimsel Araştırma Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", None),
  ("YL", "SOS709", "Bilimsel Araştırma ve Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", ("Sosyoloji", "Sociology")),
 ]),
 ("2024–2025", "2024–2025", AKU, [
  ("L", "FEL103", "İlkçağ Felsefe Tarihi I", "History of Ancient Philosophy I", None),
  ("L", "FEL102", "İlkçağ Felsefe Tarihi II", "History of Ancient Philosophy II", None),
  ("L", "FMB103 · OMB103 · TSMB103", "Eğitim Felsefesi", "Philosophy of Education", ("Eğitim Fakültesi", "Faculty of Education")),
  ("L", "MBG209", "Eğitim Antropolojisi", "Anthropology of Education", ("Eğitim Fakültesi", "Faculty of Education")),
  ("YL", "SOS709", "Bilimsel Araştırma ve Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", ("Sosyoloji", "Sociology")),
  ("D", "SOS817", "Sosyal Bilimlerde Araştırma Yöntemleri ve Yayın Etiği", "Research Methods and Publication Ethics in the Social Sciences", ("Sosyoloji", "Sociology")),
 ]),
 ("2023–2024 Bahar", "2023–2024 Spring", AKU, [
  ("L", "FEL102", "İlkçağ Felsefe Tarihi II", "History of Ancient Philosophy II", None),
  ("YL", "SOS709", "Bilimsel Araştırma ve Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", ("Sosyoloji", "Sociology")),
 ]),
 ("2023–2024 Güz", "2023–2024 Fall", DEU, [
  ("L", "FEL1001", "Felsefeye Giriş", "Introduction to Philosophy", None),
  ("L", "FEL1011", "Klasik Mantık", "Classical Logic", None),
  ("L", "FEL4001", "Bilim Felsefesi", "Philosophy of Science", None),
  ("L", "FEL1009", "Felsefeye Giriş", "Introduction to Philosophy", ("Sosyoloji", "Sociology")),
  ("L", "FEL2007", "Klasik Mantık", "Classical Logic", ("Sosyoloji", "Sociology")),
  ("L", "FEL3005", "Çağdaş Felsefe Teorileri", "Contemporary Philosophical Theories", ("Sosyoloji", "Sociology")),
  ("D", "FEL6093", "Doğa, İnsan ve Teknoloji", "Nature, Human and Technology", None),
  ("D", "SBE6027", "Bilim Tarihi ve Felsefe", "History of Science and Philosophy", ("Tıp Eğitimi", "Medical Education")),
 ]),
 ("2022–2023", "2022–2023", DEU, [
  ("L", "FEL1006", "Modern Mantık", "Modern Logic", None),
  ("L", "FEL1009", "Felsefeye Giriş", "Introduction to Philosophy", ("Sosyoloji", "Sociology")),
  ("L", "FEL1010", "Felsefe Tarihi", "History of Philosophy", ("Sosyoloji", "Sociology")),
  ("L", "FEL2008", "Sembolik Mantık", "Symbolic Logic", ("Sosyoloji", "Sociology")),
  ("L", "FEL3005", "Çağdaş Felsefe Teorileri", "Contemporary Philosophical Theories", ("Sosyoloji", "Sociology")),
  ("YL", "SBE5000", "Bilimsel Araştırma Teknikleri ve Yayın Etiği", "Scientific Research Techniques and Publication Ethics", None),
  ("YL", "STR5013", "Felsefede Yöntem Sorunu", "The Problem of Method in Philosophy", ("Stratejik Araştırmalar", "Strategic Studies")),
  ("D", "SBE6000", "Bilim Felsefesi ve Etiği", "Philosophy of Science and Ethics", None),
 ]),
]

DUZEY = {"tr": {"L": "Lisans", "YL": "Yüksek Lisans", "D": "Doktora"},
         "en": {"L": "Undergraduate", "YL": "MA", "D": "PhD"}}
METIN = {
 "tr": dict(h="Önceki Dönemlerde Verilen Dersler",
   lead="2022'den bu yana Dokuz Eylül Üniversitesi'nde ve Afyon Kocatepe Üniversitesi'nde verdiğim dersler, yıllara göre. Parantez içinde felsefe dışındaki programlar belirtilmiştir.",
   not_="Bunlara ek olarak her yıl yüksek lisans ve doktora programlarında Uzmanlık Alan Dersi, Seminer ve Tez Çalışması derslerini yürüttüm."),
 "en": dict(h="Courses Taught in Previous Semesters",
   lead="Courses I have taught at Dokuz Eylül University and Afyon Kocatepe University since 2022, by year. Programmes other than philosophy are given in brackets.",
   not_="In addition, every year I have taught the Specialisation Course, Seminar and Thesis courses in the MA and PhD programmes."),
}

def bolum(lang):
    import html
    i = 0 if lang == "tr" else 1
    m = METIN[lang]
    out = [f"## {m['h']}", "", m["lead"], "", '<div class="gecmis-ders">']
    for ytr, yen, kurum, dersler in G:
        out.append(f'<section class="gd-yil"><h3>{ytr if lang == "tr" else yen} <span class="gd-kurum">· {kurum[i]}</span></h3>')
        for d in ("L", "YL", "D"):
            s = [x for x in dersler if x[0] == d]
            if not s: continue
            out.append(f'<p class="gd-duzey">{DUZEY[lang][d]}</p><ul class="gd-liste">')
            for _, kod, tr, en, prg in s:
                ek = f' <span class="gd-prg">({prg[i]})</span>' if prg else ""
                out.append(f'<li><span class="ders-kod">{kod}</span> {html.escape(tr if lang == "tr" else en)}{ek}</li>')
            out.append("</ul>")
        out.append("</section>")
    out += ["</div>", "", m["not_"], ""]
    return "\n".join(out)
