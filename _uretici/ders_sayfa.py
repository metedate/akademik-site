# Her ders için ayrı sayfa (TR /dersler/<kod>/, EN /en/courses/<kod>/): ders bilgileri, izlence, not düğmesi.
# Seminer (FEL307) ve Bitirme Projesi (FEL403) sayfalarında bölümün yazım kılavuzları (PDF ve içerik).
import os, json, html
import testler
from izlence import I

L = {
 "tr": dict(sec="ders", geri="Tüm Dersler", geri_u="/dersler/", yariyil="Yarıyıl", duzey="Düzey", tu="T+U", akts="AKTS", dil="Dil", dil_v="Türkçe",
   kod="Ders Kodu", amac="Dersin Amacı", icerik="Dersin İçeriği", cikti="Öğrenme Çıktıları", cikti_on="Bu dersi başarıyla tamamlayan öğrenci:",
   hafta="Haftalık Konular", h="Hafta", konu="Konu", deg="Değerlendirme", ara="Ara Sınav", fin="Yarıyıl Sonu Sınavı", kaynak="Kaynaklar",
   form="Bilgiler, Afyon Kocatepe Üniversitesi Ders Tanıtım Formu'ndan alınmıştır.",
   not_metin="Bu dersin notlarını okul e-posta adresinize gelen kodla açabilirsiniz.",
   ikikod="Bu ders, sistemdeki teknik bir nedenle iki kodla görünür: {k} ve {k2}. İkisi de aynı derstir."),
 "en": dict(sec="course", geri="All Courses", geri_u="/en/courses/", yariyil="Semester", duzey="Level", tu="Hours (T+P)", akts="ECTS", dil="Language", dil_v="Turkish",
   kod="Course Code", amac="Aims", icerik="Course Content", cikti="Learning Outcomes", cikti_on="Students who complete the course successfully:",
   hafta="Weekly Topics", h="Week", konu="Topic", deg="Assessment", ara="Midterm Exam", fin="Final Exam", kaynak="Readings",
   form="Based on the Afyon Kocatepe University course description form. Readings are listed as in the form (mostly Turkish editions).",
   not_metin="Students can open the notes for this course with a code sent to their university e-mail address.",
   ikikod="Because of a technical issue in the university system, this course appears under two codes: {k} and {k2}. Both refer to the same course."),
}

PDF = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 12v6m-3-3 3 3 3-3"/></svg>'

# --- Yazım kılavuzları (Felsefe Bölümü Akademik Kurulu, 01.08.2019, karar no. 5) ---
ORNEK = """<details class="kilavuz-ornek"><summary>{baslik}</summary>

**Kitap**

1. Tek yazarlı kitap: TURHAN, Kasım. (2003), *Kelam ve Felsefe Açısından İnsan Fiilleri*, 2. Baskı, İstanbul: Marmara Üniversitesi İlahiyat Fakültesi Yayınları. — {mi}: (Turhan, 2003: 40-51)
2. İki yazarlı kitap: SEN, Amartya and FOSTER, James. (1997), *On Economic Inequality*, Oxford: Clarendon Press. — {mi}: (Sen ve Foster, 1997: 40)
3. İkiden çok yazarlı kitap: PETERSON, Michael, HASKER, William, REICHENBACH, Bruce ve BASINGER, David. (2009), *Akıl ve İnanç*, Çev. Rahim Acar, 2. Baskı, İstanbul: Küre Yayınları. — {mi}: (Peterson vd., 2009: 89)
4. Derleme kitap: İNALCIK, Halil. (2000), "Tarihsel Bağlamda Sivil Toplum ve Tarikatlar", Ed. E. Fuat Keyman ve A. Yaşar Sarıbay, *Global Yerel Eksende Türkiye*, İstanbul: Alfa Yayınları, ss. 593-616. — {mi}: (İnalcık, 2000: 594)

**Makale**

1. Tek yazarlı makale: KAYA, Mustafa. (2014) "Leibniz'de Kötülük Problemi ve Mümkün Dünyaların En İyisi Teodisesi", *Doğu Batı Düşünce Dergisi*, Sayı 70, ss. 53-78. — {mi}: (Kaya, 2014: 53-54)
2. Çok yazarlı makale: KETENCİ, Taşkıner ve TOPUZ, Metin. (2013), "Aristoteles ve Augustinus'un İnsan Anlayışları Üzerine", *Kaygı Felsefe Dergisi*, Sayı 20, ss. 1-18. — {mi}: (Ketenci ve Topuz, 2013: 5)

**Diğer**

1. Aynı yazarın aynı yıl yayımlanmış eserleri a, b, c diye ayrılır: ROUSSEAU, J-Jacques. (2018a), *İnsanlar Arasındaki Eşitsizliğin Kaynağı*, Çev. R. Nuri İleri, İstanbul: Say Yayınları. — {mi}: (Rousseau, 2018a: 59) · ROUSSEAU, J-Jacques. (2018b), *Toplum Sözleşmesi*, Çev. Vedat Günyol, İstanbul: Türkiye İş Bankası Kültür Yayınları. — {mi}: (Rousseau, 2018b: 19)
2. Çeviri eser: LEWIS, Bernard. (1991), *Modern Türkiye'nin Doğuşu*, Çev. Metin Kıratlı, Ankara: Türk Tarih Kurumu Yayınları. — {mi}: (Lewis, 1991: 120)
3. Tez: KARAKAŞ, Mehmet. (1997), *Ziya Gökalp ve Yusuf Akçura'nın Türkçülük Görüşlerinin Karşılaştırılması*, İstanbul Üniversitesi Sosyal Bilimler Enstitüsü, Yayınlanmamış Doktora Tezi, İstanbul. — {mi}: (Karakaş, 1997: 145)
4. Yazarı belli olmayan resmî yayın ve raporlar: TÜSİAD. (1994), *Türkiye'de ve Dünyada Yükseköğretim, Bilim ve Teknoloji*, İstanbul: TÜSİAD Yayınları. — {mi}: (TÜSİAD, 1994: 81)
5. İnternet kaynağı: YILDIRIM, Engin. "İktidar, Üniversite ve Aydınlar", *Bilgi: Sosyal Bilimler Dergisi*, Cilt 1, Sayı 2, Yıl 2000, ss. 1-11, https://dergipark.org.tr/tr/pub/bilgisosyal/article/311447 (22.12.2026). — {mi}: (Yıldırım, 2000: 2)
6. Başka bir eserdeki alıntıyı aktarma: PLANT, Raymond (1973), *Hegel*, Taylor and Francis. — {mi}: (akt. iç. Hegel, 1855)

</details>"""

BICIM_TR = """- Metin **Times New Roman** yazı tipiyle, **12 punto** ve **1,5** satır aralığıyla yazılır.
- Paragraflar **1,25 cm** içeriden başlar, aralarında **önce 6 nk ve sonra 6 nk** boşluk bırakılır, metin **iki yana yaslanır**.
- Kenar boşlukları: **üst 3 cm, alt 3 cm, sol {sol}, sağ 2 cm**.
- Üç satırı ya da 40 kelimeyi aşan doğrudan alıntılar **11 punto**, **tek satır aralığıyla**, sağdan ve soldan **1 cm** daraltılmış paragraf olarak yazılır.
- {icindekiler}
- Sayfa numaraları ön sözden başlayarak 1, 2, 3… diye verilir; bütün bölümlerde sayfanın **altında ve ortasında** durur, yanında başka işaret bulunmaz.
- Türkçe yazımda Türk Dil Kurumu'nun **Yazım Kılavuzu** esas alınır."""
BICIM_EN = """- **Times New Roman**, **12 pt**, **1.5** line spacing.
- First-line indent **1.25 cm**; **6 pt before and after** each paragraph; text **justified**.
- Margins: **top 3 cm, bottom 3 cm, left {sol}, right 2 cm**.
- Direct quotations longer than three lines or 40 words are set in **11 pt**, **single-spaced**, indented **1 cm** on both sides.
- {icindekiler}
- Pages are numbered 1, 2, 3… from the preface onwards, **centred at the bottom** of every page, with no other marks.
- Turkish spelling follows the Turkish Language Association's **Yazım Kılavuzu**."""
ATIF_TR = "Bütün atıflar metin içinde, **APA alıntı sistemiyle** (yazar, yıl: sayfa) yapılır. Bir kavramı açıklamak ya da örnek vermek için dipnot kullanılabilir. Metinde atıf yapılan bütün eserler, çalışmanın sonunda **Kaynakça** başlığı altında yazarın soyadına göre alfabetik olarak sıralanır; kaynakçaya yalnız yararlanılan eserler girer."
ATIF_EN = "All references are given in the text with the **APA citation system** (author, year: page). Footnotes may be used to explain a concept or give an example. Every work cited is listed at the end under **Bibliography**, in alphabetical order of the author's surname; only works actually used are listed."

KILAVUZ = {
 "FEL307": dict(
  pdf="/belge/felsefe-seminer-yazim-kilavuzu.pdf",
  tr=dict(baslik="Seminer Yazım Kılavuzu", dugme="Seminer Yazım Kılavuzu (PDF)",
   giris="Felsefe Bölümü'nde hazırlanan Seminer I ve Seminer II çalışmaları, Bölüm Akademik Kurulu'nun 01.08.2019 tarihli ve 5 sayılı kararıyla kabul edilen yazım kılavuzuna uygun olmalıdır. Kılavuzun tamamını, kapak örneğiyle birlikte PDF olarak indirebilirsiniz; ana kuralları aşağıda bulabilirsiniz.",
   ozel="""### Seminerin Niteliği

- Her seminer bir **makale** olarak hazırlanır ve her dönem için ayrı bir seminer yazılır.
- Seminer, öteki öğrencilerin önünde sınıfta **sunulur**.
- Seminer **10 sayfadan az olamaz**; **kapak** ve **kaynakça** eklenir. Gerekirse ekler, tablolar listesi ve şekiller listesi de eklenir.

### Seminerin Bölümleri

- Yazım **Giriş, Gelişme, Sonuç** sırasını izler.
- **Girişte** seminerin konusu bir felsefe problemi olarak ortaya konur.
- **Gelişmede** konu, birincil kaynaklara ulaşılarak ikincil kaynaklarla birlikte ayrıntılı biçimde ele alınır.
- **Sonuç**, yapılan tartışmadan çıkarılır.""",
   sol="3 cm", icindekiler="Danışman isterse içindekiler tablosu eklenir; içindekiler ve öteki listeler Word gibi yazılımlarla otomatik hazırlanır, elle yazılmaz.",
   puan=[("İçerik", 25), ("Yöntem ve Yazım Kılavuzuna Uygunluk", 25), ("Kaynakça", 25), ("Sunum", 25)], teslim=None),
  en=dict(baslik="Seminar Writing Guide", dugme="Seminar Writing Guide (PDF, Turkish)",
   giris="Seminar I and Seminar II papers in the Department of Philosophy follow the writing guide adopted by the Department's Academic Board (decision no. 5, 1 August 2019). The full guide, with a sample cover page, can be downloaded as a PDF (in Turkish); its main rules are summarised below.",
   ozel="""### The Seminar Paper

- Each seminar is written as an **article**, and a separate paper is written for each semester.
- The paper is **presented** in class to the other students.
- It must be **at least 10 pages** long, with a **cover page** and a **bibliography**; appendices and lists of tables or figures are added if needed.

### Structure

- The paper follows the order **Introduction, Body, Conclusion**.
- The **introduction** sets out the topic as a philosophical problem.
- The **body** discusses it in detail, using primary sources together with secondary literature.
- The **conclusion** is drawn from the discussion.""",
   sol="3 cm", icindekiler="A table of contents may be added if the supervisor asks for one; the table of contents and other lists are generated automatically (e.g. in Word), not typed by hand.",
   puan=[("Content", 25), ("Method and Conformity to the Guide", 25), ("Bibliography", 25), ("Presentation", 25)], teslim=None)),
 "FEL403": dict(
  pdf="/belge/felsefe-bitirme-tezi-yazim-kilavuzu.pdf",
  tr=dict(baslik="Bitirme Tezi Yazım Kılavuzu", dugme="Bitirme Tezi Yazım Kılavuzu (PDF)",
   giris="Felsefe Bölümü'nde hazırlanan lisans bitirme tezleri (projeleri), Bölüm Akademik Kurulu'nun 01.08.2019 tarihli ve 5 sayılı kararıyla kabul edilen yazım kılavuzuna uygun olmalıdır. Kılavuzun tamamını, kapak, içindekiler ve kısaltmalar örnekleriyle birlikte PDF olarak indirebilirsiniz; ana kuralları aşağıda bulabilirsiniz. Tezler “biçimleriyle kabul, içerikleriyle takdir olunur”; tezin bu kurallara uygunluğunu sağlamak öğrencinin sorumluluğundadır.",
   ozel="""### Tezin Bölümleri

Tez iki ya da üç bölümden oluşur ve şu sırayı izler:

1. Dış kapak ve iç kapak
2. Ön söz
3. İçindekiler
4. Simgeler ya da kısaltmalar
5. Giriş
6. Birinci bölüm ve ikinci bölüm (gerekirse üçüncü bölüm), alt bölümleriyle birlikte
7. Sonuç
8. Kaynakça
9. Gerekirse ekler, tablolar listesi ve şekiller listesi""",
   sol="3,5 cm", icindekiler="İçindekiler ve öteki listeler Word gibi yazılımlarla otomatik hazırlanır, elle yazılmaz.",
   puan=[("İçerik", 25), ("Yöntem (Sorgulama, Tartışma) ve Yazım Kılavuzuna Uygunluk", 35), ("Birincil Kaynaklara Ulaşım", 20), ("Kaynakça", 20)],
   teslim=["Tez, danışmanın denetimi ve düzeltmesi için en geç **bahar dönemi ara sınavlarında** danışmana teslim edilir.",
           "Danışman onayından sonra tez A4 olarak yazdırılır, A5 boyutunda çoğaltılır ve ciltlenir.",
           "Biri danışman, biri bölüm için olmak üzere **iki nüsha** danışmana teslim edilir."]),
  en=dict(baslik="Graduation Thesis Writing Guide", dugme="Graduation Thesis Writing Guide (PDF, Turkish)",
   giris="Undergraduate graduation theses (projects) in the Department of Philosophy follow the writing guide adopted by the Department's Academic Board (decision no. 5, 1 August 2019). The full guide, with sample cover, contents and abbreviations pages, can be downloaded as a PDF (in Turkish); its main rules are summarised below. It is the student's responsibility to make sure the thesis meets these rules.",
   ozel="""### Structure of the Thesis

The thesis has two or three chapters and follows this order:

1. Outer cover and title page
2. Preface
3. Table of contents
4. Symbols or abbreviations
5. Introduction
6. Chapters one and two (and three if needed), with their sections
7. Conclusion
8. Bibliography
9. Appendices and lists of tables or figures, if needed""",
   sol="3.5 cm", icindekiler="The table of contents and other lists are generated automatically (e.g. in Word), not typed by hand.",
   puan=[("Content", 25), ("Method (Inquiry, Argument) and Conformity to the Guide", 35), ("Use of Primary Sources", 20), ("Bibliography", 20)],
   teslim=["The thesis is submitted to the supervisor for review and correction by the **spring semester midterm exams** at the latest.",
           "Once the supervisor approves it, the thesis is printed on A4, reproduced in A5 format and bound.",
           "**Two copies**, one for the supervisor and one for the department, are handed to the supervisor."])),
}

ORNEK_EN = [("**Kitap**", "**Books**"), ("**Makale**", "**Articles**"), ("**Diğer**", "**Other Sources**"),
 ("1. Tek yazarlı kitap:", "1. Book with one author:"), ("2. İki yazarlı kitap:", "2. Book with two authors:"),
 ("3. İkiden çok yazarlı kitap:", "3. Book with more than two authors:"), ("4. Derleme kitap:", "4. Chapter in an edited book:"),
 ("1. Tek yazarlı makale:", "1. Article with one author:"), ("2. Çok yazarlı makale:", "2. Article with more than one author:"),
 ("1. Aynı yazarın aynı yıl yayımlanmış eserleri a, b, c diye ayrılır:", "1. Works by the same author from the same year are marked a, b, c:"),
 ("2. Çeviri eser:", "2. Translated work:"), ("3. Tez:", "3. Thesis:"),
 ("4. Yazarı belli olmayan resmî yayın ve raporlar:", "4. Official publications and reports without a named author:"),
 ("5. İnternet kaynağı:", "5. Online source:"), ("6. Başka bir eserdeki alıntıyı aktarma:", "6. Quotation taken from another work:")]
def ornek(tr):
    s = ORNEK
    if not tr:
        for a, b in ORNEK_EN:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
    return s.format(baslik="Kılavuzdaki Kaynak Gösterme Örnekleri" if tr else "Citation Examples from the Guide (Turkish Sources)",
                    mi="Metin içinde" if tr else "In text")
def kilavuz(kod, lang):
    k = KILAVUZ[kod]; g = k[lang]; tr = lang == "tr"
    b = [f"## {g['baslik']}", "", g["giris"], "",
         f'<p><a class="kilavuz-pdf" href="{k["pdf"]}" target="_blank" rel="noopener">{PDF}<span>{g["dugme"]}</span></a></p>', "",
         g["ozel"], "", "### " + ("Sayfa Düzeni" if tr else "Page Layout"), "",
         (BICIM_TR if tr else BICIM_EN).format(sol=g["sol"], icindekiler=g["icindekiler"]), "",
         "### " + ("Atıf ve Kaynakça" if tr else "Citations and Bibliography"), "", ATIF_TR if tr else ATIF_EN, "",
         ornek(tr), "",
         "### " + ("Değerlendirme" if tr else "Assessment"), "",
         "| " + ("Ölçüt" if tr else "Criterion") + " | " + ("Puan" if tr else "Points") + " |", "|---|---:|"]
    b += [f"| {a} | {p} |" for a, p in g["puan"]]
    b += ["| **" + ("Toplam" if tr else "Total") + "** | **100** |", ""]
    if g["teslim"]:
        b += ["### " + ("Teslim Esasları" if tr else "Submission"), ""] + [f"{i}. {x}" for i, x in enumerate(g["teslim"], 1)] + [""]
    return "\n".join(b)

def yaz(SITE, lang, t, D, kodyaz, KILIT, pencere):
    l = L[lang]; tr = lang == "tr"
    for k, ad_tr, ad_en, lt, le, tu, a, k2 in D:
        ad = ad_tr if tr else ad_en
        z = I.get(k2 or k)
        bilgi = [(l["kod"], kodyaz(k, k2)), (l["duzey"], lt if tr else le)]
        if z: bilgi.insert(1, (l["yariyil"], str(z["yariyil"])))
        bilgi += [(l["tu"], tu), (l["akts"], str(a)), (l["dil"], l["dil_v"])]
        dl = "".join(f"<div><dt>{x}</dt><dd>{html.escape(y)}</dd></div>" for x, y in bilgi)
        ust = (f'<p class="ders-geri"><a href="{l["geri_u"]}">← {l["geri"]}</a></p>\n'
               f'<div class="ders-sayfa-ust"><dl class="ders-bilgi">{dl}</dl>\n'
               + (f'<div class="ders-sayfa-not"><p>{l["not_metin"]}</p><button type="button" class="ders-not" data-kod="{k}" data-ad="{html.escape(ad)}">{KILIT}<span>{t["al"]}</span></button></div>' if pencere else "") + '</div>')
        govde = [ust, ""]
        if k.lower() in testler.DERS:
            govde += [f'<p class="ders-test"><a class="kilavuz-pdf" href="{testler.ders_adres(k.lower(), lang)}"><span>{"Bu Dersin Testi" if tr else "Quiz for This Course"}</span></a></p>', ""]
        if k2: govde += [f'<p class="ders-ikikod">{l["ikikod"].format(k=k, k2=k2)}</p>', ""]
        if z:
            s = lambda n: z[f"{n}_{lang}"]
            govde += [f"## {l['amac']}", "", s("amac"), "", f"## {l['icerik']}", "", s("icerik"), "",
                      f"## {l['cikti']}", "", l["cikti_on"], ""] + [f"{i}. {x}" for i, x in enumerate(s("cikti"), 1)] + ["",
                      f"## {l['hafta']}", "", f"| {l['h']} | {l['konu']} |", "|---:|---|"]
            govde += [f"| {i} | {x.replace('|', '/')} |" for i, x in enumerate(s("hafta"), 1)]
            ar, fi = z["deg"]
            govde += ["", f"## {l['deg']}", "", f"| | % |", "|---|---:|", f"| {l['ara']} | {ar} |", f"| {l['fin']} | {fi} |", "",
                      f"## {l['kaynak']}", ""] + [f"- {x}" for x in z["kaynak"]] + ["", f'<p class="ders-form">{l["form"]}</p>', ""]
        if k in KILAVUZ: govde += [kilavuz(k, lang), ""]
        aciklama = (f"{kodyaz(k, k2)} {ad}: Afyon Kocatepe Üniversitesi Felsefe Bölümü'nde Mete Han Arıtürk'ün verdiği dersin {'izlencesi, kaynakları ve ders notları' if pencere else 'izlencesi, haftalık konuları ve kaynakları'}."
                    if tr else f"{kodyaz(k, k2)} {ad}: {'syllabus, readings and lecture notes' if pencere else 'syllabus, weekly topics and readings'} for the course taught by Mete Han Arıtürk at Afyon Kocatepe University.")
        if k in KILAVUZ and not z:
            aciklama = (f"{kodyaz(k, k2)} {ad}: Felsefe Bölümü {'yazım kılavuzu, değerlendirme ölçütleri ve ders notları' if pencere else 'yazım kılavuzu ve değerlendirme ölçütleri'}." if tr
                        else f"{kodyaz(k, k2)} {ad}: the Department of Philosophy {'writing guide, assessment criteria and lecture notes' if pencere else 'writing guide and assessment criteria'}.")
        fm = ["---", f"title: {json.dumps(ad, ensure_ascii=False)}", f"seo: {{title: {json.dumps(k + ' ' + ad + ' | {brand}', ensure_ascii=False)}}}", f"description: {json.dumps(aciklama, ensure_ascii=False)}",
              f"translationKey: ders-{k.lower()}", f"url: {l['geri_u']}{k.lower()}/", "date: 2026-12-20",
              "show_date: false", "reading_time: false", "share: false", "---", ""]
        p = os.path.join(SITE, f"content/{lang}/{l['sec']}/{k.lower()}/index.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write("\n".join(fm + govde) + (pencere(t["m"]) if pencere else ""))
    # bölüm sayfasının kendisi oluşturulmasın; alt sayfalar listelerde görünmesin
    p = os.path.join(SITE, f"content/{lang}/{l['sec']}/_index.md")
    open(p, "w", encoding="utf-8").write(f"---\ntitle: {json.dumps('Dersler' if lang == 'tr' else 'Courses')}\nkirinti: {l['geri_u']}\nbuild:\n  render: never\n  list: never\ncascade:\n  build:\n    list: local\n---\n")
