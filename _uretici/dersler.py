# Dersler sayfası (TR/EN). Kullanım: python3 -I _uretici/dersler.py SITE_DIR
import os, sys
SITE = sys.argv[1]
D = [  # kod, TR ad, EN ad, düzey, T+U, AKTS
 ("FEL207", "Varlık Felsefesi", "Philosophy of Being", "Lisans, 2. sınıf, zorunlu", "Undergraduate, 2nd year, compulsory", "3+0", 5),
 ("SD207", "Metin Okuma ve Anlama I", "Text Reading and Comprehension I", "Lisans, seçmeli", "Undergraduate, elective", "3+0", 4),
 ("FEL307", "Felsefe Semineri I", "Philosophy Seminar I", "Lisans, zorunlu", "Undergraduate, compulsory", "3+0", 5),
 ("FEL321", "Felsefede Ütopyalar ve Distopyalar", "Utopias and Dystopias in Philosophy", "Lisans, seçmeli", "Undergraduate, elective", "3+0", 5),
 ("FEL403", "Bitirme Projesi I", "Graduation Project I", "Lisans, 4. sınıf, zorunlu", "Undergraduate, 4th year, compulsory", "0+2", 6),
 ("FEL423", "Teknoloji ve Felsefe", "Technology and Philosophy", "Lisans, seçmeli", "Undergraduate, elective", "3+0", 6),
 ("FEL-709", "Bilimsel Araştırma Yöntemleri ve Yayın Etiği", "Scientific Research Methods and Publication Ethics", "Yüksek lisans, zorunlu", "MA, compulsory", "3+0", 5),
]
T = {
 "tr": ("dersler", "Dersler", "2026–2027 güz döneminde Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde verdiğim dersler aşağıda. Ders notları yalnız öğrencilerin girebileceği bir bölümde olacak.",
        ["Kod", "Ders", "Düzey", "T+U", "AKTS"], "Görüşme saatleri", ["Pazartesi 09.30–10.30", "Çarşamba 12.00–13.00", "Perşembe 12.00–13.00"],
        "Görüşme için bu saatlerde odama gelebilir ya da mariturk@aku.edu.tr adresine yazabilirsiniz."),
 "en": ("courses", "Courses", "These are the courses I teach in the Department of Philosophy at Afyon Kocatepe University in the 2026–2027 fall semester. Lecture notes will be available in a section open to students only.",
        ["Code", "Course", "Level", "T+P", "ECTS"], "Office hours", ["Monday 09:30–10:30", "Wednesday 12:00–13:00", "Thursday 12:00–13:00"],
        "You can visit my office at these times or write to mariturk@aku.edu.tr."),
}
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
"""
    p = os.path.join(SITE, f"content/{lang}/{slug}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(md)
print("ok")
