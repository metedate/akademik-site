# Önceki dönemlerde verilen dersler (Dersler sayfasının alt bölümü), dönem dönem.
# Kaynak: YÖK Akademik ders listesi (27 Aralık 2026, 68 kayıt), DEÜ Edebiyat Fakültesi'nin 2012–2024 ders belgesi
# (13.10.2025; kayıtlı dersler 2022–2023'te başlar) ve AKÜ ders yükü bildirim formları (Drive 10 - Verilen Dersler).
# YÖK'te olmayıp belgelerde bulunanlar: 2023–2024 Güz FEL1009, FEL1011, FEL2007; 2025–2026 Bahar FEL706, SOS701, SOS803.
# YÖK'teki iki yazım hatası belgelere göre düzeltildi: 2024–2025 Bahar Seminer'in kodu SOS700, SOS709'un düzeyi yüksek lisans.
# Düzey: L lisans, YL yüksek lisans, D doktora. Parantez içi not, felsefe dışındaki program.

AKU = ("Afyon Kocatepe Üniversitesi", "Afyon Kocatepe University")
DEU = ("Dokuz Eylül Üniversitesi", "Dokuz Eylül University")
SOS = ("Sosyoloji", "Sociology")
YONTEM = ("Bilimsel Araştırma Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics")
UZMANLIK = ("Uzmanlık Alan Dersi", "Supervised Research")
SEMINER = ("Seminer", "Seminar")
HAZIRLIK = ("Tez Hazırlık Çalışması", "Thesis Preparation")
TEZ = ("Tez Çalışması", "Thesis Research")

G = [
 ("2025–2026 Bahar", "2025–2026 Spring", AKU, [
  ("L", "FEL306", "Felsefe Semineri II", "Philosophy Seminar II", None),
  ("L", "FEL314", "Siyaset Felsefesi", "Political Philosophy", None),
  ("L", "FEL404", "Bitirme Projesi II", "Graduation Project II", None),
  ("L", "SD104", "Felsefe Metinleri II", "Philosophical Texts II", None),
  ("L", "SD208", "Metin Okuma ve Anlama II", "Text Reading and Comprehension II", None),
  ("L", "PF302", "Özel Öğretim Yöntemleri", "Special Teaching Methods", None),
  ("L", "PF401", "Öğretmenlik Uygulaması", "Teaching Practice", None),
  ("YL", "FEL709", *YONTEM, None),
  ("YL", "FEL706", *HAZIRLIK, None),
  ("YL", "SOS701", *UZMANLIK, SOS),
  ("YL", "SOS803", *TEZ, SOS),
 ]),
 ("2025–2026 Güz", "2025–2026 Fall", AKU, [
  ("L", "FEL207", "Varlık Felsefesi", "Philosophy of Being", None),
  ("L", "FEL307", "Felsefe Semineri I", "Philosophy Seminar I", None),
  ("L", "FEL403", "Bitirme Projesi I", "Graduation Project I", None),
  ("L", "FEL423 (SD417)", "Teknoloji ve Felsefe", "Technology and Philosophy", None),
  ("L", "SD207", "Metin Okuma ve Anlama I", "Text Reading and Comprehension I", None),
  ("L", "PF401", "Öğretmenlik Uygulaması", "Teaching Practice", None),
  ("YL", "FEL709", *YONTEM, None),
  ("YL", "FEL700", *SEMINER, None),
  ("YL", "FEL701", *UZMANLIK, None),
  ("YL", "FEL705", *HAZIRLIK, None),
  ("YL", "SOS709", *YONTEM, SOS),
  ("YL", "SOS700", *SEMINER, SOS),
  ("YL", "SOS803", *TEZ, SOS),
 ]),
 ("2024–2025 Bahar", "2024–2025 Spring", AKU, [
  ("L", "FEL102", "İlkçağ Felsefe Tarihi II", "History of Ancient Philosophy II", None),
  ("YL", "FEL700", *SEMINER, None),
  ("YL", "FEL706", *HAZIRLIK, None),
  ("YL", "SOS709", *YONTEM, SOS),
  ("YL", "SOS700", *SEMINER, SOS),
  ("YL", "SOS701", *UZMANLIK, SOS),
  ("YL", "SOS803", *TEZ, SOS),
  ("D", "SOS817", "Sosyal Bilimlerde Araştırma Yöntemleri ve Yayın Etiği", "Research Methods and Publication Ethics in the Social Sciences", SOS),
 ]),
 ("2024–2025 Güz", "2024–2025 Fall", AKU, [
  ("L", "FEL103", "İlkçağ Felsefe Tarihi I", "History of Ancient Philosophy I", None),
  ("L", "FMB103", "Eğitim Felsefesi", "Philosophy of Education", ("Fen Bilgisi Eğitimi", "Science Education")),
  ("L", "OMB103", "Eğitim Felsefesi", "Philosophy of Education", ("Okul Öncesi Öğretmenliği", "Preschool Education")),
  ("L", "TSMB103", "Eğitim Felsefesi", "Philosophy of Education", ("Türkçe Eğitimi", "Turkish Language Education")),
  ("L", "MBG209", "Eğitim Antropolojisi", "Anthropology of Education", ("Eğitim Fakültesi", "Faculty of Education")),
  ("YL", "SOS709", *YONTEM, SOS),
  ("YL", "SOS700", *SEMINER, SOS),
  ("YL", "SOS701", *UZMANLIK, SOS),
  ("YL", "SOS802", *HAZIRLIK, SOS),
 ]),
 ("2023–2024 Bahar", "2023–2024 Spring", AKU, [
  ("L", "FEL102", "İlkçağ Felsefe Tarihi II", "History of Ancient Philosophy II", None),
  ("YL", "SOS709", *YONTEM, SOS),
  ("YL", "SOS701", *UZMANLIK, SOS),
  ("YL", "SOS803", *TEZ, SOS),
 ]),
 ("2023–2024 Güz", "2023–2024 Fall", DEU, [
  ("L", "FEL1001", "Felsefeye Giriş", "Introduction to Philosophy", None),
  ("L", "FEL1011", "Klasik Mantık", "Classical Logic", None),
  ("L", "FEL4001", "Bilim Felsefesi", "Philosophy of Science", None),
  ("L", "FEL1009", "Felsefeye Giriş", "Introduction to Philosophy", SOS),
  ("L", "FEL2007", "Klasik Mantık", "Classical Logic", SOS),
  ("L", "FEL3005", "Çağdaş Felsefe Teorileri", "Contemporary Philosophical Theories", SOS),
  ("D", "FEL6093", "Doğa, İnsan ve Teknoloji", "Nature, Human and Technology", None),
  ("D", "SBE6027", "Bilim Tarihi ve Felsefe", "History of Science and Philosophy", ("Tıp Eğitimi", "Medical Education")),
 ]),
 ("2022–2023 Bahar", "2022–2023 Spring", DEU, [
  ("L", "FEL1006", "Modern Mantık", "Modern Logic", None),
  ("L", "FEL1010", "Felsefe Tarihi", "History of Philosophy", SOS),
  ("L", "FEL2008", "Sembolik Mantık", "Symbolic Logic", SOS),
  ("YL", "SBE5000", "Bilimsel Araştırma Teknikleri ve Yayın Etiği", "Scientific Research Techniques and Publication Ethics", None),
  ("YL", "FEL5198", "Uzmanlık Alanı", "Supervised Research", None),
  ("YL", "FEL5099", *TEZ, None),
  ("D", "SBE6000", "Bilim Felsefesi ve Etiği", "Philosophy of Science and Ethics", None),
 ]),
 ("2022–2023 Güz", "2022–2023 Fall", DEU, [
  ("L", "FEL1009", "Felsefeye Giriş", "Introduction to Philosophy", SOS),
  ("L", "FEL3005", "Çağdaş Felsefe Teorileri", "Contemporary Philosophical Theories", SOS),
  ("YL", "STR5013", "Felsefede Yöntem Sorunu", "The Problem of Method in Philosophy", ("Stratejik Araştırmalar", "Strategic Studies")),
 ]),
]

DUZEY = {"tr": {"L": "Lisans", "YL": "Yüksek Lisans", "D": "Doktora"},
         "en": {"L": "Undergraduate", "YL": "MA", "D": "PhD"}}
METIN = {
 "tr": dict(h="Önceki Dönemlerde Verilen Dersler",
   lead="2022'den bu yana Dokuz Eylül Üniversitesi'nde ve Afyon Kocatepe Üniversitesi'nde verdiğim dersler en yeni dönemden başlayarak sıralanmıştır. Parantez içinde felsefe dışındaki programlar belirtilmiştir."),
 "en": dict(h="Courses Taught in Previous Semesters",
   lead="Courses I have taught at Dokuz Eylül University and Afyon Kocatepe University since 2022 are listed by semester, starting with the most recent. Programmes other than philosophy are given in parentheses."),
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
    out += ["</div>", ""]
    return "\n".join(out)
