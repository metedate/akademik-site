# Machiavelli, teknoloji ve yapay zekâ, çocukluk ve P4C konu sayfalarının metinleri. Biçim konu.py'deki Honneth kaydıyla aynıdır.
# Metinler ilgili yayının ya da konuşmanın kendi özetinden kısaltılmıştır, yeni bir görüş eklenmez.
Y, E, P, V = "/yayinlar/", "/etkinlik/", "/en/publications/", "/en/event/"
MACHIAVELLI = dict(
  anahtar="machiavelli", ad=dict(tr="machiavelli-siyaset-felsefesi", en="machiavelli-political-philosophy"),
  ilgi=dict(tr="Toplum ve Siyaset Felsefesi", en="Social and Political Philosophy"),
  yayinlar=["machiavelli-prens-soylevler", "hoover-machiavelli-mansfield", "normatif-felsefeden-real-politige", "yuksek-lisans-tezi-machiavelli", "lisans-tezi-devlet-toplum"],
  ilgili=["toplum-sozlesmesi-leviathan", "plato-cave-tyranny", "rousseau-freedom-art", "bauer-marx-emancipation", "politics-of-being", "tocqueville-demokrasi-egitim", "pogge-rawls", "ibn-haldun-toplum-sozlesmesi", "platon-kadin"],
  konusmalar=["machiavelli-guvenlik-ozgurluk", "machiavelli-virtu", "toplum-sozlesmesi-kurami", "antikcagdan-gunumuze-politika-felsefesi", "nowheresville-adalet"], bildiriler=[],
  tr=dict(
    title="Machiavelli ve Siyaset Felsefesi",
    description="Machiavelli'de siyaset, ahlak ve özgürlük: kısa bir giriş ve Mete Han Arıtürk'ün siyaset felsefesi üzerine yayınları ve konuşmaları.",
    tanitim="*Prens* kötülüğü mü öğretir? Bu sayfada Machiavelli'de siyaset, ahlak ve özgürlük üzerine yayınlarımı ve konuşmalarımı bulabilirsiniz.",
    pdf=("Yüksek Lisans Tezi (PDF)", Y + "yuksek-lisans-tezi-machiavelli/yuksek-lisans-tezi-machiavelli.pdf"),
    giris_baslik="Kısaca Machiavelli Tartışması",
    giris=["Niccolò Machiavelli modern siyaset felsefesinin kurucularından kabul edilir. Ölümünün üzerinden beş yüz yıla yakın zaman geçti ama eserleri üzerine tartışma dinmedi.",
           "Tartışmada iki soru öne çıkar. *Prens* ile *Söylevler* birbiriyle çelişir mi? Siyaseti ahlaktan Machiavelli mi ayırdı? Bu sayfadaki çalışmalar iki soruya da onu bir bütün olarak ve kendi tarihi içinde okuyarak cevap arar."],
    bicim_baslik="Üç Temel Kavram", bicim_var="Anlamı", bicim_yok="Yönetici İçin",
    bicimler=[("Virtù", "Erdem, siyasal yetenek, yararlılık ve güç", "Talih karşısında ayakta kalmasını sağlar"),
              ("Fortuna", "Talih", "Değişir, ona hazırlıklı olmak gerekir"),
              ("Necessità", "Zorunluluk", "Başka türlü davranmayı gerektirebilir")],
    sorular=[
      ("*Prens* ile *Söylevler* Çelişir mi?", "Bölüm, iki eserde iki ayrı öğreti bulunmadığını savunur. Machiavelli prenslikleri ve cumhuriyetleri olgulara dayanan tarihsel bir çözümlemeyle inceler. Tercihi cumhuriyetten yanadır.", Y + "normatif-felsefeden-real-politige/", "Normatif Felsefeden Real-Politiğe: Machiavelli (2020)"),
      ("Siyaseti Ahlaktan Machiavelli mi Ayırdı?", "Bildiriye göre Machiavelli var olan bir bağı koparmadı. Siyaset ile ahlak arasında tözsel bir bağın hiç bulunmadığını gösterdi ve siyaseti olduğu gibi inceledi.", Y + "machiavelli-prens-soylevler/", "Machiavelli'yi Yeniden Değerlendirmek (2025)"),
      ("Güvenlik mi, Özgürlük mü?", "Prenslikte güven içinde yaşanır (*vivere sicuro*), cumhuriyette ise özgür yaşanır (*vivere libero*). Machiavelli'nin tercihi özgür yaşamdan yanadır.", E + "machiavelli-guvenlik-ozgurluk/", "Güvenlik ve Özgürlük Dikotomisi (2018)"),
      ("Machiavelli Otoriteyi Savunmak İçin Kullanılabilir mi?", "Harvey Mansfield, Leo Strauss'un izinden giderek onu yürütme gücünü artırmak için kullanır. Bölüm buna karşı çıkar. Özgürlüğü güvenlik adına daraltan uygulamalar Machiavelli'ye dayanarak savunulamaz.", Y + "hoover-machiavelli-mansfield/", "Hoover Enstitüsünü Machiavelli ve Mansfield Üzerinden Okumak (2022)")],
    basla=[
      ("Kısa Özet", Y + "machiavelli-prens-soylevler/", "Machiavelli'yi Yeniden Değerlendirmek", "Türkçe bildiri özeti, 2 sayfa"),
      ("Giriş Metni", Y + "normatif-felsefeden-real-politige/", "Normatif Felsefeden Real-Politiğe: Machiavelli", "Türkçe kitap bölümü, 27 sayfa"),
      ("Ayrıntılı İnceleme", Y + "yuksek-lisans-tezi-machiavelli/", "Yüksek Lisans Tezi: Siyaset, Erdem ve Özgürlük", "Türkçe, 123 sayfa")],
    yayin_baslik="Machiavelli Üzerine Yayınlar", ilgili_baslik="Siyaset Felsefesi Üzerine Seçilmiş Yayınlar"),
  en=dict(
    title="Machiavelli and Political Philosophy",
    description="Politics, morality and freedom in Machiavelli: a short introduction with publications and talks on political philosophy by Mete Han Arıtürk.",
    tanitim="Does *The Prince* teach evil? Publications and talks on politics, morality and freedom in Machiavelli.",
    pdf=("Master's Thesis in Turkish (PDF)", Y + "yuksek-lisans-tezi-machiavelli/yuksek-lisans-tezi-machiavelli.pdf"),
    giris_baslik="The Debate on Machiavelli in Brief",
    giris=["Niccolò Machiavelli is considered one of the founders of modern political philosophy. Nearly five hundred years have passed since his death, and the debate on his works has not died down.",
           "Two questions stand out in this debate. Do *The Prince* and the *Discourses* contradict each other? Was it Machiavelli who separated politics from morality? The works on this page look for an answer to both by reading him as a whole and in his own historical context."],
    bicim_baslik="Three Basic Concepts", bicim_var="Meaning", bicim_yok="For the Ruler",
    bicimler=[("Virtù", "Virtue, political ability, usefulness and strength", "Helps the ruler stand against fortune"),
              ("Fortuna", "Fortune", "Changes, and the ruler has to be prepared for it"),
              ("Necessità", "Necessity", "May require a different way of acting")],
    sorular=[
      ("Do *The Prince* and the *Discourses* Contradict Each Other?", "The chapter argues that there are no two separate doctrines in the two works. Machiavelli examines principalities and republics in a historical analysis that is based on facts, and he sides with the republic.", P + "normatif-felsefeden-real-politige/", "From Normative Philosophy to Realpolitik: Machiavelli (2020)"),
      ("Did Machiavelli Separate Politics from Morality?", "According to the paper, Machiavelli did not break an existing bond. He showed that a substantial bond between politics and morality never existed, and he studied politics as it is.", P + "machiavelli-prens-soylevler/", "Re-evaluating Machiavelli (2025)"),
      ("Security or Freedom?", "In a principality people live in security (*vivere sicuro*), in a republic they live in freedom (*vivere libero*). Machiavelli's own preference is for the free life.", V + "machiavelli-guvenlik-ozgurluk/", "Security and Freedom in Machiavelli (2018)"),
      ("Can Machiavelli Be Used to Defend Authority?", "Harvey Mansfield follows Leo Strauss and uses him to argue for a stronger executive. The chapter disagrees. Practices that restrict freedom in the name of security cannot be defended by an appeal to Machiavelli.", P + "hoover-machiavelli-mansfield/", "Reading the Hoover Institution through Machiavelli and Mansfield (2022)")],
    basla=[
      ("Short Summary", P + "machiavelli-prens-soylevler/", "Re-evaluating Machiavelli", "Conference abstract, 2 pages, in Turkish with an English abstract"),
      ("Introduction", P + "normatif-felsefeden-real-politige/", "From Normative Philosophy to Realpolitik: Machiavelli", "Book chapter in Turkish, 27 pages. English abstract on its page"),
      ("In Detail", P + "yuksek-lisans-tezi-machiavelli/", "Master's Thesis: Politics, Virtue and Liberty", "In Turkish, 123 pages. English abstract on its page")],
    yayin_baslik="Publications on Machiavelli", ilgili_baslik="Selected Publications on Political Philosophy"))

TEKNOLOJI = dict(
  anahtar="teknoloji", ad=dict(tr="teknoloji-yapay-zeka", en="technology-ai-ethics"),
  ilgi=dict(tr="Teknoloji Felsefesi ve Yapay Zekâ Etiği", en="Philosophy of Technology and AI Ethics"),
  yayinlar=["wmde-omelas", "player-piano", "machine-ethics-utilitarianism", "human-emancipation-technology", "human-emancipation-technology-abstract", "teknoloji-caginda-rasyonalite"],
  konusmalar=["yapay-zeka-etik-felsefe", "teknoloji-felsefesi", "social-media-democracy-technology"], bildiriler=[],
  tr=dict(
    title="Teknoloji Felsefesi ve Yapay Zekâ Etiği",
    description="Teknoloji özgürleştirir mi, makine ahlaki karar verebilir mi? Kısa bir giriş ve Mete Han Arıtürk'ün bu konudaki yayınları ve konuşmaları.",
    tanitim="Teknoloji özgürleştirir mi, makine ahlaki karar verebilir mi? Bu sayfada teknoloji felsefesi ve yapay zekâ etiği üzerine yayınlarımı ve konuşmalarımı bulabilirsiniz.",
    pdf=("AI and Ethics Makalesi (PDF)", P + "wmde-omelas/wmde-omelas.pdf"),
    giris_baslik="Kısaca Teknoloji Felsefesi",
    giris=["Teknoloji üzerine düşünmek *technē* kavramına kadar gider ama teknoloji felsefesi ayrı bir alan olarak 19. yüzyılda doğdu. Yirminci yüzyılda teknolojinin olumsuz yanlarını ele alan en etkili filozoflar Martin Heidegger ve Herbert Marcuse'dir.",
           "Bu sayfadaki ilk çalışmalar onların eleştirisini tartışır ve teknolojinin özgürleştirici biçimde de kullanılıp kullanılamayacağını sorar. Sonraki yayınlar yapay zekâya yönelir ve etik sonuçları olan kararların nasıl verileceğini inceler."],
    bicim_baslik="Teknolojiye Üç Bakış", bicim_var="Ana Kavramı", bicim_yok="Vardığı Yer",
    bicimler=[("Martin Heidegger", "Çerçeveleme (*Gestell*)", "Modern teknolojiyi hiçbir insan topluluğu denetleyemez"),
              ("Herbert Marcuse", "Teknolojik rasyonalite", "Tek boyutlu bir toplum doğar"),
              ("Andrew Feenberg", "Demokratik rasyonalizasyon", "Teknoloji demokratik biçimde de kullanılabilir")],
    sorular=[
      ("Teknoloji Özgürleştirir mi?", "Heidegger ve Marcuse'nin teknolojiye bakışı neredeyse bütünüyle karamsardır. Makale, güncel ayaklanmalar ile internet arasındaki ilişkiden yola çıkarak teknolojinin olumlu bir rolü olup olamayacağını sorar.", Y + "human-emancipation-technology/", "Is Human Emancipation through Technology Possible? (2016)"),
      ("Makineye Ahlak Öğretilebilir mi?", "Asimov'un robot yasaları zararın kaçınılmaz olduğu durumda yetmez. Bildiri, Moral Machine deneyini tartışır ve soruna Jeremy Bentham'ın faydacılığında bir cevap arar.", Y + "machine-ethics-utilitarianism/", "Machine Ethics and Utilitarianism (2023)"),
      ("Etik Kuramlar Çatışınca Ağırlığı Kim Belirler?", "Makale, Ağırlıklı Meta-Karar Motoru'nu (WMDE) önerir. Kuramların ağırlığını yapay zekâ ya da geliştiricisi değil, insanlar belirler. Çerçeve karar desteği için tasarlanmıştır.", Y + "wmde-omelas/", "Human-Weighted Ethical Pluralism in AI Decision Support (2026)"),
      ("Makineler Her İşi Yaparsa İnsana Ne Kalır?", "Kurt Vonnegut'un *Otomatik Piyano* romanında teknokratik devlet insanı işlevsiz kılar. Makale romanı Marcuse ve Habermas'la birlikte okur, teknolojinin değerden bağımsız olduğu görüşüne karşı çıkar.", Y + "player-piano/", "Technological a priori and Communicative Action in Player Piano (2024)")],
    basla=[
      ("Giriş Metni", Y + "teknoloji-caginda-rasyonalite/", "Teknoloji Çağında Rasyonalite, Deneyim ve Bilgi", "Türkçe makale, 19 sayfa"),
      ("Arka Plan", Y + "human-emancipation-technology/", "Is Human Emancipation through Technology Possible?", "İngilizce makale, 21 sayfa"),
      ("Güncel Tartışma", Y + "wmde-omelas/", "Human-Weighted Ethical Pluralism in AI Decision Support", "İngilizce makale, 13 sayfa")]),
  en=dict(
    title="Philosophy of Technology and AI Ethics",
    description="Can technology set people free, and can a machine make moral decisions? A short introduction with publications and talks by Mete Han Arıtürk.",
    tanitim="Can technology set people free, and can a machine make moral decisions? Publications and talks on the philosophy of technology and AI ethics.",
    pdf=("Article in AI and Ethics (PDF)", P + "wmde-omelas/wmde-omelas.pdf"),
    giris_baslik="The Philosophy of Technology in Brief",
    giris=["Thinking about technology goes back to the concept of *technē*, but the philosophy of technology became a separate field in the nineteenth century. In the twentieth century, Martin Heidegger and Herbert Marcuse were the most influential philosophers who wrote on the negative aspects of technology.",
           "The earlier works on this page discuss their criticism and ask whether technology can also be used in an emancipatory way. The later ones turn to artificial intelligence and examine how decisions with ethical consequences should be made."],
    bicim_baslik="Three Views of Technology", bicim_var="Main Concept", bicim_yok="Where It Leads",
    bicimler=[("Martin Heidegger", "Enframing (*Gestell*)", "No group of people can control modern technology"),
              ("Herbert Marcuse", "Technological rationality", "Society becomes one-dimensional"),
              ("Andrew Feenberg", "Democratic rationalization", "Technology can also be used in a democratic way")],
    sorular=[
      ("Can Technology Set People Free?", "Heidegger and Marcuse are almost entirely pessimistic about technology. The article starts from the relation between recent uprisings and the internet and asks whether technology can have a positive role.", P + "human-emancipation-technology/", "Is Human Emancipation through Technology Possible? (2016)"),
      ("Can Machines Be Taught Morality?", "Asimov's laws of robotics are not enough when harm is unavoidable. The paper discusses the Moral Machine experiment and looks for an answer in the utilitarianism of Jeremy Bentham.", P + "machine-ethics-utilitarianism/", "Machine Ethics and Utilitarianism (2023)"),
      ("Who Weighs Ethical Theories When They Conflict?", "The article introduces the Weighted Meta-Decision Engine (WMDE). The weight of each theory is set by human beings and not by the AI system or its developer. The framework is intended for decision support.", P + "wmde-omelas/", "Human-Weighted Ethical Pluralism in AI Decision Support (2026)"),
      ("What Is Left for People If Machines Do All the Work?", "In Kurt Vonnegut's novel *Player Piano*, the technocratic state uses technology to disempower the masses. The article reads the novel with Marcuse and Habermas and disputes the view that technology is value-free.", P + "player-piano/", "Technological a priori and Communicative Action in Player Piano (2024)")],
    basla=[
      ("Background", P + "human-emancipation-technology/", "Is Human Emancipation through Technology Possible?", "Article in English, 21 pages"),
      ("Through a Novel", P + "player-piano/", "Technological a priori and Communicative Action in Player Piano", "Article in English, 20 pages"),
      ("Current Debate", P + "wmde-omelas/", "Human-Weighted Ethical Pluralism in AI Decision Support", "Article in English, 13 pages")]))

P4C = dict(
  anahtar="p4c", ad=dict(tr="cocukluk-felsefesi-p4c", en="philosophy-of-childhood-p4c"),
  ilgi=dict(tr="Çocukluk Felsefesi ve P4C", en="Philosophy of Childhood and P4C"),
  yayinlar=["neden-dusunmeliyiz", "cocukluk-kavraminin-dusunsel-temelleri", "cocukluk-felsefesi"],
  konusmalar=["p4c-ile-dusunen-siniflar", "cocuk-ve-toplum", "hayata-felsefeyle-bakmak", "insan-haklari-bildirgesi", "omelas"], bildiriler=[],
  tr=dict(
    title="Çocukluk Felsefesi ve P4C",
    description="Küçük çocuklarla felsefe yapılabilir mi? Çocukluk kavramı ve çocuklarla felsefe (P4C) üzerine kısa bir giriş, yayınlar, atölyeler ve öğretmen eğitimi.",
    tanitim="Küçük çocuklarla felsefe yapılabilir mi? Bu sayfada çocukluk kavramı ve çocuklarla felsefe üzerine yayınlarımı, atölyelerimi ve verdiğim öğretmen eğitimini bulabilirsiniz.",
    pdf=("Ders Kitabı Bölümü (PDF)", Y + "cocukluk-kavraminin-dusunsel-temelleri/cocukluk-kavraminin-dusunsel-temelleri.pdf"),
    giris_baslik="Kısaca Çocukluk Felsefesi",
    giris=["Çocukluk felsefesi, çocuklarla yapılan felsefeden (P4C) ayrı bir alandır. İlki çocukluğun ne olduğunu ve bu kavramın çağdan çağa nasıl değiştiğini sorar. İkincisinde çocuklar öykü, oyun ve sorularla kendileri düşünür.",
           "Bu sayfadaki çalışmalar iki alana da uzanır. Kitap bölümleri çocukluk kavramını, çeviri ile öğretmen eğitimi ise sınıftaki uygulamayı ele alır."],
    adim_baslik="Bir Felsefe Oturumunun Yedi Öğesi", adimlar=["Uyarıcı", "Düşünme Zamanı", "Kavramsal Analiz", "Sorular", "Diyalog", "Kapanış", "Değerlendirme"],
    adim_not="Bu sıra Sara Stanley'nin oturum düzenidir. Afyonkarahisar'daki öğretmen eğitimi de bu sırayı izledi.",
    sorular=[
      ("Küçük Çocuklarla Felsefe Yapılabilir mi?", "Sara Stanley bu soruya oyunla cevap verir. Üç yaşındaki bir çocuk da oyun, öykü ve resimli kitaplar aracılığıyla büyük fikirler üzerine düşünebilir.", Y + "neden-dusunmeliyiz/", "Neden Düşünmeliyiz? 3 Yaştan 11 Yaşa Kadar Felsefi Oyunlar (2025)"),
      ("Bir Oturum Nasıl Yürür?", "Beş altı yaşındaki çocuklarla oturum yaklaşık yirmi beş dakika sürer. Seminerin örnek oturumu \"Ağustos Böceği ile Karınca\" masalı üzerine kuruldu.", E + "p4c-ile-dusunen-siniflar/", "P4C ile Düşünen Sınıflar (2026)"),
      ("Çocukluk Her Çağda Aynı mıydı?", "Çocuk her çağda vardı ama çocukluktan ne anlaşıldığı değişti. Philippe Ariès Orta Çağ'da çocukluğun ayrı bir dönem olarak görülmediğini ileri sürer. Bölüm bu tezi ve eleştirmenlerini tartışır.", Y + "cocukluk-kavraminin-dusunsel-temelleri/", "Çocukluk Kavramının Düşünsel Temelleri (2020)"),
      ("Çocuk Eksik Bir Yetişkin mi?", "Felsefe çocuğun düşüncelerini ve resimlerini eksik bir yetişkinliğin işaretleri olarak değil, kendi içinde tamamlanmış ürünler olarak görmeyi önerir. Böyle bir bakış yetişkini de özgürleştirir.", Y + "cocukluk-felsefesi/", "Çocukluk Felsefesi (2015)")],
    basla=[
      ("Öğretmenler ve Ebeveynler İçin", Y + "neden-dusunmeliyiz/", "Neden Düşünmeliyiz?", "Çeviri kitap, Dinozor Çocuk"),
      ("Öğrenciler İçin", Y + "cocukluk-kavraminin-dusunsel-temelleri/", "Çocukluk Kavramının Düşünsel Temelleri", "Ders kitabı bölümü, 22 sayfa"),
      ("Ayrıntılı Okuma", Y + "cocukluk-felsefesi/", "Çocukluk Felsefesi", "Kitap bölümü, 17 sayfa")],
    konusma_baslik="Eğitim, Atölye ve Konuşmalar", konusma_sayi="Etkinlik", diger_baslik="Diğer Etkinlikler"),
  en=dict(
    title="Philosophy of Childhood and P4C",
    description="Is it possible to do philosophy with young children? A short introduction to childhood and P4C with publications, workshops and teacher training.",
    tanitim="Is it possible to do philosophy with young children? Publications, workshops and teacher training on the concept of childhood and on philosophy for children.",
    pdf=("Textbook Chapter in Turkish (PDF)", Y + "cocukluk-kavraminin-dusunsel-temelleri/cocukluk-kavraminin-dusunsel-temelleri.pdf"),
    giris_baslik="The Philosophy of Childhood in Brief",
    giris=["The philosophy of childhood is a separate field from philosophy for children (P4C). The first asks what childhood is and how the concept has changed from one age to the next. In the second, children think for themselves through stories, play and questions.",
           "The works on this page belong to both fields. The book chapters deal with the concept of childhood, and the translation and the teacher training deal with practice in the classroom."],
    adim_baslik="Seven Elements of a Philosophy Session", adimlar=["Stimulus", "Thinking Time", "Conceptual Analysis", "Questions", "Dialogue", "Closure", "Evaluation"],
    adim_not="The order is Sara Stanley's. The teacher training in Afyonkarahisar followed it.",
    sorular=[
      ("Is It Possible to Do Philosophy with Young Children?", "Sara Stanley answers this question with play. Even a three-year-old can think about big ideas through play, stories and picture books.", P + "neden-dusunmeliyiz/", "Why Think? Philosophical Play from 3 to 11 (Turkish translation, 2025)"),
      ("How Does a Session Run?", "A session lasts about twenty-five minutes with children aged five and six. The sample session of the seminar was built on the fable of the ant and the grasshopper.", V + "p4c-ile-dusunen-siniflar/", "Thinking Classrooms with P4C (2026)"),
      ("Was Childhood the Same in Every Age?", "There have been children in every age, but what was understood by childhood changed. Philippe Ariès claims that childhood was not seen as a separate stage of life in the Middle Ages. The chapter discusses his thesis and its critics.", P + "cocukluk-kavraminin-dusunsel-temelleri/", "The Intellectual Foundations of the Concept of Childhood (2020)"),
      ("Is a Child an Incomplete Adult?", "Philosophy proposes to see the thoughts and drawings of children as complete in themselves and not as signs of an incomplete adulthood. Such a view also frees the adult.", P + "cocukluk-felsefesi/", "Philosophy of Childhood (2015)")],
    basla=[
      ("For Teachers and Parents", P + "neden-dusunmeliyiz/", "Why Think? Philosophical Play from 3 to 11", "Book, Turkish translation"),
      ("For Students", P + "cocukluk-kavraminin-dusunsel-temelleri/", "The Intellectual Foundations of the Concept of Childhood", "Textbook chapter in Turkish, 22 pages. English abstract on its page"),
      ("Further Reading", P + "cocukluk-felsefesi/", "Philosophy of Childhood", "Book chapter in Turkish, 17 pages. English abstract on its page")],
    konusma_baslik="Training, Workshops and Talks", konusma_sayi="Events", diger_baslik="Other Events"))
