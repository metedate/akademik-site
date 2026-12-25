# Ayrıntılı özgeçmiş (Özgeçmiş/CV sayfasının altına açılır bölümler + PDF).
# Kaynak: YÖKSİS özgeçmişi (Kasım 2026). Amartya Sen bildirisi bilerek yok.
# Kullanım: python3 -I _uretici/cv_detay.py SITE_DIR  (gen.py'den sonra; ozgecmis.md / cv.md'ye ekler, PDF üretir)
import os, sys, subprocess, tempfile, html
SITE = sys.argv[1]
S = {
 "tr": dict(baslik="Ayrıntılı Özgeçmiş", pdf="Özgeçmişi PDF Olarak İndir", dosya="Mete_Han_Ariturk_Ozgecmis.pdf", bolumler=[
  ("Akademik Görevler", [
    "Doçent, Afyon Kocatepe Üniversitesi, Fen-Edebiyat Fakültesi, Felsefe Bölümü (2026–)",
    "Doktor Öğretim Üyesi, Afyon Kocatepe Üniversitesi, Fen-Edebiyat Fakültesi, Felsefe Bölümü (2024–2026)",
    "Doktor Öğretim Üyesi, Dokuz Eylül Üniversitesi, Edebiyat Fakültesi, Felsefe Bölümü (2022–2024)",
    "Araştırma Görevlisi, Dokuz Eylül Üniversitesi, Edebiyat Fakültesi, Felsefe Bölümü (2012–2022)"]),
  ("Yurt Dışı Akademik Faaliyetler", [
    "Bildiri Sunumu, 35. Uluslararası Hegel Kongresi, International Hegel Society, Tiflis, Gürcistan (2024)",
    "Misafir Araştırmacı, Batum Shota Rustaveli Devlet Üniversitesi, Felsefe Bölümü ve Kütüphanesi, Batum, Gürcistan (2021)",
    "Misafir Araştırmacı, Ruhr-Universität Bochum, Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv, Bochum, Almanya (2018)",
    "Misafir Araştırmacı, Universität Stuttgart, Institut für Philosophie, Stuttgart, Almanya (2018)",
    "Misafir Araştırmacı, Immunity and Modernity: Picturing Threat and Protection Konferansı, KU Leuven, Belçika (2015)",
    "Bildiri Sunumu, 23rd Days of Frane Petrić, The Man-Made World Symposium, Cres, Hırvatistan (2014)"]),
  ("İdari Görevler ve Editörlük", [
    "Dekan Yardımcısı ve Fakülte Yönetim Kurulu Üyesi, Dokuz Eylül Üniversitesi Edebiyat Fakültesi (2022–2023)",
    "Bologna Koordinatörü (2017–2022) ve Erasmus Koordinatörü (2012–2017), Dokuz Eylül Üniversitesi Felsefe Bölümü",
    "Dokuz Eylül Üniversitesi Edebiyat Fakültesi Dergisi, Yayın Kurulu Üyesi ve Yardımcı Editör",
    "I. Uluslararası Sosyal Bilimler Kongresi, Düzenleme Kurulu Üyesi, Dokuz Eylül Üniversitesi (2022)",
    "Journal of Applied Philosophy of Education (JOAPOE), Yayın Kurulu Üyesi"]),
  ("Yönetilen Tezler", [
    "Ceren Boyacı, *Dijitalleşme Ekseninde Ebeveynlik Stilleri ve Çocuğun Kimlik Gelişimi Üzerine Bir İnceleme*, Yüksek Lisans, Afyon Kocatepe Üniversitesi Sosyoloji (2026)",
    "Betül Zehra Akkoç, *Çocukluk Felsefesi Çerçevesinde Bilişsel Gelişim ve Dil İlişkisi: Matthews ve Piaget'nin Perspektifleriyle Bir Analiz*, Yüksek Lisans, Afyon Kocatepe Üniversitesi Felsefe (Sürüyor)",
    "Yücel Emre Er, *Merleau-Ponty'nin Felsefesinde Diyalektik İnsan ve Diyalektik Doğa: İnsan-Doğa İlişkisi*, Yüksek Lisans, Afyon Kocatepe Üniversitesi Felsefe (Sürüyor)"]),
  ("Verilen Dersler", [
    "Lisans: Varlık Felsefesi; Felsefede Ütopyalar ve Distopyalar; Teknoloji ve Felsefe; Siyaset Felsefesi; İlkçağ Felsefe Tarihi I–II; Metin Okuma ve Anlama I–II; Felsefe Metinleri II; Felsefe Semineri I–II; Bitirme Projesi I–II",
    "Öğretmenlik ve Pedagojik Formasyon: Eğitim Felsefesi; Eğitim Antropolojisi; Özel Öğretim Yöntemleri; Öğretmenlik Uygulaması",
    "Lisansüstü: Bilimsel Araştırma Yöntemleri ve Yayın Etiği; Uzmanlık Alan Dersi; Seminer; Sosyal Bilimlerde Araştırma Yöntemleri ve Yayın Etiği (Doktora)"]),
  ("Bildiriler", [
    "Eleştirel Teori ve Sosyal Eşitsizlikler: Zorunlu Göçün Kapitalizm Tarafından Derinleştirilmesi (Ceren Boyacı ile), 3. Uluslararası Sosyal Bilimler Kongresi (2026)",
    "Bilimsel Devrimleri Politik Devrimlerin Gölgesinde Yeniden Düşünmek, Efes International Scientific Research and Innovation Congress-III (2025)",
    "Axel Honneth, Eleştirel Teori ve Tanınma Uğruna Mücadele, VII. Bilsel Uluslararası Sümela Bilimsel Araştırmalar Kongresi (2025)",
    "Eros, Thanatos, and the State: The Inevitable Tragedy of Political Life, 16th International \"Başkent\" Congress (2025)",
    "Machiavelli'yi Yeniden Değerlendirmek: Prens ve Söylevler Ekseninde Siyaset, Ahlak ve Erdem, II. Uluslararası Rabat Bilimsel Araştırmalar ve İnovasyon Kongresi (2025)",
    "Toplum Sözleşmesi Teorisinin Dünü ve Bugünü: Leviathan'dan Minimal Devlete Meşruiyet Arayışı, Cumhuriyet 15. Uluslararası Sosyal Bilimler Kongresi (2025)",
    "Jean-Jacques Rousseau'da Özgürlüğün Politik ve Estetik Boyutları, 11. Çağdaş Siyaset Felsefesi Sempozyumu (2025)",
    "The Normative Reconstruction of Freedom: Honneth's Dialogue with Hegel on the Ethical State, 35th International Hegel Congress, Tiflis (2024)",
    "Machine Ethics and Utilitarianism: Social and Philosophical Implications of Artificial Intelligence, Latin American International Congress on Social Sciences and Humanities V (2023)",
    "Axel Honneth'in Toplum ve Politika Felsefesinde Tanınma Kavramı, 2. Ulusal Çağdaş Siyaset Felsefesi Sempozyumu (2018)",
    "Is Human Emancipation Through Technology Possible? (Kurtul Gülenç ile), 23rd Days of Frane Petrić, Cres (2014)"]),
  ("Konuşmalar, Seminerler ve Atölyeler", [
    "Çocuk ve Toplum: Çocuk, Politika ve Hukuk, Çocukluğun 100 Yılı Çalıştayı, Sakarya Üniversitesi (2026) — Çalıştay",
    "P4C ile Düşünen Sınıflar, Okul Öncesi Öğretmenlerine Hizmet İçi Eğitim Semineri, Afyonkarahisar İl Millî Eğitim Müdürlüğü (2026) — Seminer",
    "Mutlak Ötekiden Trajik Öncüye: Honneth'in Hobbes Okumasında Conatus ve Tanınma Diyalektiği, Politik Felsefe Günleri 6: Çağımız ve Thomas Hobbes, MSGSÜ ve İstanbul Üniversitesi (2026) — Konuşma",
    "Yapay Zekâ, Etik ve Felsefeye Düşen Görev, 14. Tıp Bilişimi Kongresi, İzmir Ekonomi Üniversitesi (2023) — Panel",
    "Toplum Sözleşmesi Kuramının Dünü ve Bugünü, Afyon Kocatepe Üniversitesi Fen-Edebiyat Fakültesi (2023) — Konferans",
    "Felsefede Yeni Yaklaşımlar, Dokuz Eylül Üniversitesi Kariyer Koordinatörlüğü (2023) — Konuşma",
    "Social Media in the Context of the Relationship between Democracy and Technology, Yale Global Justice Program Annual Conference \"Justice and Technology\" (çevrimiçi) (2022) — Konuşma",
    "Toplumsal Patolojiler ve Sayılmama Deneyimleri Işığında Tanınma, 10. İzmir Felsefe Günleri (2022) — Konuşma",
    "Teknoloji Felsefesi: Temel Problemler ve Tartışmalar, Conatus Academy (2022) — Seminer",
    "Antikçağdan Günümüze Politika Felsefesi, Ege 3. Yaş Üniversitesi (2022) — Konuşma",
    "Joel Feinberg'in Nowheresville'i Üzerinden Bir Adalet Tartışması, Karşıyaka 3. Yaş Üniversitesi (2022) — Konuşma",
    "Hegelian Roots of Axel Honneth's Theory of Recognition, Problems of Modern Philosophy, Batumi Shota Rustaveli State University (çevrimiçi) (2021) — Konuşma",
    "Öznelerarasılık Bağlamında Axel Honneth'in Tanınma Kuramı, 9. İzmir Felsefe Günleri (2021) — Konuşma",
    "Axel Honneth'in Tanınma Teorisi ve Hegelci Kökenleri, Dokuz Eylül Üniversitesi Felsefe Bölümü (çevrimiçi) (2021) — Seminer",
    "Hayata Felsefeyle Bakmak, TED İzmir Koleji (2019) — Konuşma",
    "Machiavelli'nin Politika Felsefesinde Güvenlik ve Özgürlük Dikotomisi, 2. Aeneas Sanat ve Felsefe Günleri (2018) — Konuşma",
    "İnsan Hakları Bildirgesi'nin Felsefi Temelleri, Tevfik Fikret Okulları (2018) — Atölye",
    "Meslek Etiği, DSİ 2. Bölge Müdürlüğü (2016) — Konuşma",
    "Bir Masalla Düşünmek: Omelas'ı Bırakıp Gidenler, 82. Dil Bayramı (2014) — Konuşma",
    "Machiavelli'de Virtù Kavramı, Dokuz Eylül Üniversitesi Yüksek Lisans Seminerleri (2014) — Seminer"]),
  ("Diller", [
    "İngilizce: YDS 96,25 (2022)",
    "Almanca: Akademik Okuma Düzeyi (Altı Yarıyıl Dil Eğitimi)",
    "Latince: Temel Düzey (İki Yarıyıl Dil Eğitimi)"]),
 ]),
 "en": dict(baslik="Detailed CV", pdf="Download the CV (PDF)", dosya="Mete_Han_Ariturk_CV.pdf", bolumler=[
  ("Academic Positions", [
    "Associate Professor, Afyon Kocatepe University, Faculty of Science and Letters, Department of Philosophy (2026–)",
    "Assistant Professor, Afyon Kocatepe University, Faculty of Science and Letters, Department of Philosophy (2024–2026)",
    "Assistant Professor, Dokuz Eylül University, Faculty of Letters, Department of Philosophy (2022–2024)",
    "Research Assistant, Dokuz Eylül University, Faculty of Letters, Department of Philosophy (2012–2022)"]),
  ("Academic Activities Abroad", [
    "Paper Presentation, 35th International Hegel Congress, International Hegel Society, Tbilisi, Georgia (2024)",
    "Visiting Scholar, Batumi Shota Rustaveli State University, Department of Philosophy and Library, Batumi, Georgia (2021)",
    "Visiting Scholar, Ruhr-Universität Bochum, Forschungszentrum für Klassische Deutsche Philosophie / Hegel-Archiv, Bochum, Germany (2018)",
    "Visiting Scholar, Universität Stuttgart, Institut für Philosophie, Stuttgart, Germany (2018)",
    "Visiting Scholar, Immunity and Modernity: Picturing Threat and Protection Conference, KU Leuven, Belgium (2015)",
    "Paper Presentation, 23rd Days of Frane Petrić, The Man-Made World Symposium, Cres, Croatia (2014)"]),
  ("Administrative and Editorial Roles", [
    "Vice Dean and Member of the Faculty Executive Board, Faculty of Letters, Dokuz Eylül University (2022–2023)",
    "Bologna Coordinator (2017–2022) and Erasmus Coordinator (2012–2017), Department of Philosophy, Dokuz Eylül University",
    "Editorial Board Member and Assistant Editor, *Dokuz Eylül University Journal of Humanities*",
    "Organising Committee Member, 1st International Social Sciences Congress, Dokuz Eylül University (2022)",
    "Editorial Board Member, *Journal of Applied Philosophy of Education* (JOAPOE)"]),
  ("Supervised Theses", [
    "Ceren Boyacı, *An Inquiry into Parenting Styles and Children's Identity Development in the Context of Digitalisation*, MA, Afyon Kocatepe University, Sociology (2026)",
    "Betül Zehra Akkoç, *Cognitive Development and Language in the Philosophy of Childhood: An Analysis through Matthews and Piaget*, MA, Afyon Kocatepe University, Philosophy (In Progress)",
    "Yücel Emre Er, *Dialectical Human and Dialectical Nature in Merleau-Ponty's Philosophy: The Human–Nature Relation*, MA, Afyon Kocatepe University, Philosophy (In Progress)"]),
  ("Teaching", [
    "Undergraduate: Philosophy of Being; Utopias and Dystopias in Philosophy; Technology and Philosophy; Political Philosophy; History of Ancient Philosophy I–II; Text Reading and Comprehension I–II; Philosophical Texts II; Philosophy Seminar I–II; Graduation Project I–II",
    "Teacher Education: Philosophy of Education; Anthropology of Education; Special Teaching Methods; Teaching Practice",
    "Graduate: Scientific Research Methods and Publication Ethics; Supervised Research (Uzmanlık Alan Dersi); Seminar; Research Methods and Publication Ethics in Social Sciences (PhD)"]),
  ("Conference Papers", [
    "Critical Theory and Social Inequalities: The Deepening of Forced Migration by Capitalism (with Ceren Boyacı), 3rd International Congress of Social Sciences (2026)",
    "Rethinking Scientific Revolutions in the Shadow of Political Revolutions, Efes International Scientific Research and Innovation Congress-III (2025)",
    "Axel Honneth, Critical Theory and the Struggle for Recognition, 7th Bilsel International Sümela Scientific Research Congress (2025)",
    "Eros, Thanatos, and the State: The Inevitable Tragedy of Political Life, 16th International \"Başkent\" Congress (2025)",
    "Re-evaluating Machiavelli: Politics, Morality, and Virtue in the Axis of The Prince and The Discourses, 2nd International Rabat Scientific Research and Innovation Congress (2025)",
    "The Past and Present of Social Contract Theory: The Search for Legitimacy from Leviathan to the Minimal State, Cumhuriyet 15th International Social Sciences Congress (2025)",
    "The Political and Aesthetic Dimensions of Freedom in Jean-Jacques Rousseau, 11th Contemporary Political Philosophy Symposium (2025)",
    "The Normative Reconstruction of Freedom: Honneth's Dialogue with Hegel on the Ethical State, 35th International Hegel Congress, Tbilisi (2024)",
    "Machine Ethics and Utilitarianism: Social and Philosophical Implications of Artificial Intelligence, Latin American International Congress on Social Sciences and Humanities V (2023)",
    "The Concept of Recognition in Axel Honneth's Social and Political Philosophy, 2nd National Contemporary Political Philosophy Symposium (2018)",
    "Is Human Emancipation Through Technology Possible? (with Kurtul Gülenç), 23rd Days of Frane Petrić, Cres (2014)"]),
  ("Talks, Seminars and Workshops", [
    "Child and Society: The Child, Politics and Law, Workshop on 100 Years of Childhood, Sakarya University (2026) — Workshop",
    "Thinking Classrooms with P4C, In-Service Training Seminar for Preschool Teachers, Afyonkarahisar Provincial Directorate of National Education (2026) — Seminar",
    "From Absolute Other to Tragic Precursor: The Dialectic of Conatus and Recognition in Honneth's Reading of Hobbes, Political Philosophy Days 6: Our Age and Thomas Hobbes, MSGSÜ and Istanbul University (2026) — Talk",
    "Artificial Intelligence, Ethics and the Task of Philosophy, 14th Medical Informatics Congress, Izmir University of Economics (2023) — Panel",
    "Social Contract Theory: Past and Present, Faculty of Science and Letters, Afyon Kocatepe University (2023) — Lecture",
    "New Approaches in Philosophy, Career Office, Dokuz Eylül University (2023) — Talk",
    "Social Media in the Context of the Relationship between Democracy and Technology, Yale Global Justice Program Annual Conference \"Justice and Technology\" (online) (2022) — Talk",
    "Recognition in the Light of Social Pathologies and Experiences of Disregard, 10th Izmir Philosophy Days (2022) — Talk",
    "Philosophy of Technology: Basic Problems and Debates, Conatus Academy (2022) — Seminar",
    "Political Philosophy from Antiquity to the Present, Aegean University of the Third Age (2022) — Talk",
    "A Discussion of Justice through Joel Feinberg's Nowheresville, Karşıyaka University of the Third Age (2022) — Talk",
    "Hegelian Roots of Axel Honneth's Theory of Recognition, Problems of Modern Philosophy, Batumi Shota Rustaveli State University (online) (2021) — Talk",
    "Axel Honneth's Theory of Recognition in the Context of Intersubjectivity, 9th Izmir Philosophy Days (2021) — Talk",
    "Axel Honneth's Theory of Recognition and Its Hegelian Origins, Department of Philosophy, Dokuz Eylül University (online) (2021) — Seminar",
    "Looking at Life with Philosophy, TED Izmir College (2019) — Talk",
    "The Dichotomy of Security and Freedom in Machiavelli's Political Philosophy, 2nd Aeneas Art and Philosophy Days (2018) — Talk",
    "The Philosophical Foundations of the Universal Declaration of Human Rights, Tevfik Fikret Schools (2018) — Workshop",
    "Professional Ethics, State Hydraulic Works, 2nd Regional Directorate (2016) — Talk",
    "Thinking with a Tale: The Ones Who Walk Away from Omelas, 82nd Turkish Language Day (2014) — Talk",
    "The Concept of Virtù in Machiavelli, MA Seminars, Dokuz Eylül University (2014) — Seminar"]),
  ("Languages", [
    "English: 96.25/100 in YDS, the National Foreign Language Exam of Türkiye (2022)",
    "German: Academic Reading Proficiency (Six Semesters of Language Study)",
    "Latin: Basic (Two Semesters of Language Study)"]),
 ]),
}
# Yalnız PDF'e giren bölümler: eğitim (sayfada zaman çizelgesi olarak zaten var; kaynağı data/authors/me.yaml) ve
# yayınlar (pubs.py'den APA 7 künyesiyle; yeni yayın kendiliğinden girer). Bildiriler ayrı bölümde.
EGITIM = {
 "tr": ("Eğitim", [
    "Doktora, Felsefe, Dokuz Eylül Üniversitesi (2015–2022). Tez: *Eleştirel Teori'de Normatif ve Metodolojik Arayışlar: Axel Honneth ve Tanınma Tartışmaları*. Danışman: Prof. Dr. Kubilay Aysevener",
    "Yüksek Lisans, Felsefe, Dokuz Eylül Üniversitesi (2012–2015). Tez: *Siyaset, Erdem ve Özgürlük İlişkisi Bağlamında Niccolò Machiavelli*. Danışman: Doç. Dr. Kurtul Gülenç",
    "Lisans, Felsefe, Ankara Üniversitesi (2008–2012). Bitirme tezi: *Machiavelli, Locke, Hobbes ve Rousseau'nun Devlet ve Toplum Anlayışları Üzerine Karşılaştırmalı Bir İnceleme*. Danışman: Doç. Dr. Eyüp Ali Kılıçaslan",
    "İkinci Lisans, Çocuk Gelişimi, İstanbul Üniversitesi (2018–2022)",
    "Lisans, Ekonomi, Orta Doğu Teknik Üniversitesi (2005–2008, Tamamlanmadı)",
    "Ortaokul ve Lise, Orhan Dengiz Anadolu Lisesi, Uşak (1997–2004)"]),
 "en": ("Education", [
    "PhD in Philosophy, Dokuz Eylül University (2015–2022). Dissertation: *Normative and Methodological Quest in the Critical Theory: Axel Honneth and the Debates on Recognition*. Advisor: Prof. Dr. Kubilay Aysevener",
    "MA in Philosophy, Dokuz Eylül University (2012–2015). Thesis: *Niccolò Machiavelli in the Context of Politics, Virtue and Liberty*. Advisor: Assoc. Prof. Kurtul Gülenç",
    "BA in Philosophy, Ankara University (2008–2012). BA thesis: *A Comparative Study of the Conceptions of State and Society in Machiavelli, Locke, Hobbes and Rousseau*. Advisor: Assoc. Prof. Eyüp Ali Kılıçaslan",
    "Second BA, Child Development, Istanbul University (2018–2022)",
    "BA, Economics, Middle East Technical University (2005–2008, Not Completed)",
    "Middle and High School, Orhan Dengiz Anatolian High School, Uşak (1997–2004)"]),
}
YAYIN = {"tr": [("makale", "Makaleler"), ("bolum", "Kitap Bölümleri ve Ansiklopedi Maddeleri"), ("editorluk", "Kitap Editörlüğü"), ("ceviri", "Çeviriler")],
         "en": [("makale", "Journal Articles"), ("bolum", "Book Chapters and Encyclopedia Entries"), ("editorluk", "Edited Books"), ("ceviri", "Translations")]}
def yayinlar(lang):
    sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import re; from pubs import PUBS; from apa import apa
    out = []
    for cat, ad in YAYIN[lang]:
        ps = sorted((p for p in PUBS if p["cat"] == cat and not p.get("dergi")), key=lambda p: p["date"], reverse=True)
        out.append((ad, [re.sub(r"(https://\S+)$", r"<\1>", re.sub(r"</?i>", "*", apa(p, lang))) for p in ps]))
    return out
TR_FILE = {"tr": "content/tr/ozgecmis.md", "en": "content/en/cv.md"}
for lang, s in S.items():
    # 1) Sayfaya açılır bölümler
    tr = lang == "tr"
    # Yayınların altındaki PDF bağlantısıyla aynı görünüm (simge + PDF)
    simge = ('<svg style="height:1em" class="inline-block" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" '
             'd="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9"/></svg>')
    parts = [f"\n## {s['baslik']}\n", f"\n<p class=\"cv-pdf\"><a class=\"hb-attachment-link hb-attachment-link-small hb-pdf\" href=\"/cv/{s['dosya']}\" title=\"{s['pdf']}\" aria-label=\"{s['pdf']}\">{simge} PDF</a></p>\n\n"]
    EK = {"Bildiriler": "Bildirilerin tam listesi ve PDF'leri [Akademik Faaliyetler](/yayinlar/#bildiri) sayfasındadır.",
          "Conference Papers": "The full list of papers, with PDFs, is on the [Academic Work](/en/publications/#bildiri) page.",
          "Konuşmalar, Seminerler ve Atölyeler": "Ayrıntılar [Akademik Faaliyetler](/yayinlar/#konusmalar) sayfasındadır.",
          "Talks, Seminars and Workshops": "Details are on the [Academic Work](/en/publications/#konusmalar) page."}
    for h, items in s["bolumler"]:
        ek = f"\n\n{EK[h]}" if h in EK else ""
        parts.append(f"<details class=\"cv-detay\"><summary>{html.escape(h)}</summary>\n\n" + "\n".join("- " + i for i in items) + ek + "\n\n</details>\n")
    md = "".join(parts)
    p = os.path.join(SITE, TR_FILE[lang]); t = open(p, encoding="utf-8").read()
    # landing sayfası: blokların sonuna markdown bloğu ekle
    block = "  - block: markdown\n    id: ayrintili\n    content:\n      title: ''\n      text: |-\n" + "".join("        " + l + "\n" if l else "\n" for l in md.splitlines()) + "    design:\n      columns: '1'\n"
    head, sep, rest = t.partition("---\n")
    fm, sep2, body = rest.partition("\n---\n")
    i = fm.find("  - block: markdown\n    id: ayrintili\n")  # eski bloğu (ve ardından gelen kopyaları) at
    if i >= 0: fm = fm[:i]
    fm = fm.rstrip("\n") + "\n" + block.rstrip("\n")
    open(p, "w", encoding="utf-8").write(head + sep + fm + "\n---\n" + body)
    # 2) PDF
    name = "Mete Han Arıtürk"
    doc = [f"# {name}", "Doç. Dr., Felsefe Bölümü, Afyon Kocatepe Üniversitesi" if lang == "tr" else "Associate Professor of Philosophy, Afyon Kocatepe University",
           "", f"![]({os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eposta.png')}){{width=1.461in height=0.140in}} · metehanariturk.com · ORCID 0000-0003-3773-9610", ""]  # e-posta resim olarak (botlar okumasın)
    for h, items in s["bolumler"][:1] + [EGITIM[lang]] + yayinlar(lang) + s["bolumler"][1:]:
        doc.append(f"## {h}"); doc += ["- " + i for i in items]; doc.append("")
    out = os.path.join(SITE, "static", "cv"); os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        mdf = os.path.join(d, "cv.md"); open(mdf, "w", encoding="utf-8").write("\n".join(doc))
        docx = os.path.join(d, "cv.docx")
        subprocess.run(["pandoc", mdf, "-o", docx], check=True)
        # satır içi resmin (e-posta) yan boşluklarını sıfırla; LibreOffice yoksa ~3 mm ekliyor
        import zipfile, shutil
        tmp = docx + ".tmp"
        with zipfile.ZipFile(docx) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zo:
            for it in zi.infolist():
                b = zi.read(it.filename)
                if it.filename == "word/document.xml":
                    b = b.replace(b"<wp:inline>", b'<wp:inline distT="0" distB="0" distL="0" distR="0">')
                    # kâğıt A4, kenarlar 2,2 cm (varsayılan ABD letter)
                    import re
                    b, n = re.subn(rb"<w:sectPr\s*/>|<w:sectPr\b[^>]*>.*?</w:sectPr>", b'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1247" w:right="1247" w:bottom="1247" w:left="1247" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr>', b, flags=re.S)
                    assert n == 1, "sectPr bulunamadı"
                zo.writestr(it, b)
        shutil.move(tmp, docx)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", d, docx], check=True, capture_output=True)
        os.replace(os.path.join(d, "cv.pdf"), os.path.join(out, s["dosya"]))
print("ok")
