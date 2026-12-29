# Etiketler: bir düşünür, alan, kavram ya da yazar üzerine sitede ne varsa tek sayfada toplanır (TR /etiket/<ad>/, EN /en/tag/<ad>/). etiket.py okur.
# Bir etiket iki yoldan dolar:
#   kw: yayınların Türkçe anahtar kelimeleri (ozetler.py, kw_tr). Benzerleri aynı etikette toplanır, küçük harfle yazılır.
#   ek: anahtar kelimesinde geçmeyen ama konuyu ele alan içerik. "y" yayın, "e" konuşma ve etkinlik, "d" ders, "a" Ayraç yazısı ya da söz kartı, "t" Açık Arşiv'deki tez, "g" yurt dışı deneyimi (yurtdisi.py).
# Yeni yayın eklenince anahtar kelimesi burada yoksa etiket.py uyarır: kelime var olan bir etikete eklenir ya da yeni etiket açılır.
# gravur: Gravür Galerisi'ndeki dosya adı. Galerideki portre bu etikete bağlanır, portre hazırsa etiket sayfasında da görünür.
# SOZLUK (en altta): Kavram Sözlüğü'ndeki maddenin bağlanacağı kavram etiketi. Düşünürlerinki adlarından kendiliğinden bulunur.
# konu: ilgili konu sayfasının anahtarı (konu.py).
def E(grup, tr, en, ad_tr, ad_en, kw="", gravur=None, konu=None, **ek):
    return dict(grup=grup, slug=dict(tr=tr, en=en), ad=dict(tr=ad_tr, en=ad_en), kw=[k.strip() for k in kw.split("|") if k.strip()],
                gravur=gravur, konu=konu, ek={t: v.split() for t, v in ek.items()})
GRUP = {"alan": ("Alanlar", "Fields", "Alan", "Field"), "dusunur": ("Düşünürler", "Thinkers", "Düşünür", "Thinker"),
        "kavram": ("Kavramlar", "Concepts", "Kavram", "Concept"), "yazar": ("Yazarlar", "Writers", "Yazar", "Writer")}
ALAN = [
 E("alan", "toplum-ve-siyaset-felsefesi", "social-and-political-philosophy", "Toplum ve Siyaset Felsefesi", "Social and Political Philosophy",
   "siyaset felsefesi|karşılaştırmalı siyaset felsefesi|siyaset|politika|toplum|siyaset ve ahlak|modern siyaset", konu="machiavelli",
   y="bauer-marx-emancipation plato-cave-tyranny politics-of-being tocqueville-demokrasi-egitim pogge-rawls hoover-machiavelli-mansfield toplum-sozlesmesi-leviathan lisans-tezi-devlet-toplum honneth-taninma-kavrami-2018",
   e="antikcagdan-gunumuze-politika-felsefesi toplum-sozlesmesi-kurami machiavelli-guvenlik-ozgurluk machiavelli-virtu nowheresville-adalet insan-haklari-bildirgesi social-media-democracy-technology cocuk-ve-toplum",
   d="fel321 sd207", a="populizm-kotu-soz guc-ve-adalet", g="leuven-2015", t="ataie-2019 kokerer-2020 irkin-2023 berber-2020 hallac-2021 celep-2018 celik-2026 subasi-2025 turkeli-2025"),
 E("alan", "elestirel-teori", "critical-theory", "Eleştirel Teori ve Frankfurt Okulu", "Critical Theory and the Frankfurt School",
   "eleştirel teori|frankfurt okulu|eleştiri", konu="honneth", y="marcuse-mefisto player-piano human-emancipation-technology normative-reconstruction-freedom hegelian-roots-honneth",
   e="toplumsal-patolojiler-taninma oznelerarasilik-honneth honneth-hegelci-kokenler mutlak-otekiden-trajik-oncuye", d="fel423", a="disco-elysium frankfurt-okulu", t="dalkilic-2024 teker-2018 turkeli-2025 keskin-2024"),
 E("alan", "teknoloji-felsefesi", "philosophy-of-technology", "Teknoloji Felsefesi", "Philosophy of Technology", "teknoloji|internet|çerçeveleme",
   konu="teknoloji", y="player-piano machine-ethics-utilitarianism wmde-omelas", e="teknoloji-felsefesi social-media-democracy-technology yapay-zeka-etik-felsefe", d="fel423", a="ghost-in-the-shell yapay-zeka-ve-deger",
   t="hamut-2019 parmaksiz-2023 keskin-2024 dalkilic-2024 serdar-tekeli-2020 urfali-2024 kilic-2022", g="cres-2014"),
 E("alan", "yapay-zeka-etigi", "ai-ethics", "Yapay Zekâ Etiği", "AI Ethics", "yapay zekâ etiği|yapay zekâ|makine etiği|moral machine|insan–yz karar desteği|ağırlıklı karar verme|ağırlıklı meta-karar motoru|wmde",
   konu="teknoloji", e="yapay-zeka-etik-felsefe", d="fel423", a="ghost-in-the-shell yapay-zeka-ve-deger", t="gargalik-2025 risso-2025"),
 E("alan", "etik", "ethics", "Etik", "Ethics", "etik|etik kuramlar|faydacılık|özgecilik|negatif ödev|sosyal iş birliği", y="pogge-rawls",
   e="meslek-etigi omelas yapay-zeka-etik-felsefe", d="fel709 sd207", a="algernona-cicekler", t="yumlu-2025 kiziltunc-2020 muhtaroglu-2025"),
 E("alan", "bilim-felsefesi", "philosophy-of-science", "Bilim Felsefesi", "Philosophy of Science", "bilim düşmanı|bağlamsal kurallar|bilimsel devrim|politik devrim|metodolojik anarşizm",
   y="revisiting-kuhn", d="fel709", a="imkansiz"),
 E("alan", "varlik-felsefesi", "ontology", "Varlık Felsefesi", "Ontology", "politik ontoloji|yeni ontolojiler|ontolojik dönüş|spekülatif gerçekçilik|yeni materyalizm", d="fel207", t="yumlu-2025"),
 E("alan", "hermeneutik", "hermeneutics", "Hermeneutik", "Hermeneutics", "hermeneutik|gelenek", y="foucault-kendilik-kaygisi", t="yuksel-2025 sengun-2025 palanci-2024"),
 E("alan", "cocukluk-felsefesi", "philosophy-of-childhood", "Çocukluk Felsefesi", "Philosophy of Childhood",
   "çocukluk felsefesi|çocukluk kavramı|orta çağ’da çocukluk|rönesans’ta çocukluk|postmodernizm ve çocuk|çocuk ve yetişkin", konu="p4c", e="cocuk-ve-toplum",
   t="vakif-2018 acar-2025 donmez-2019 boyaci-2026 ince-2021 cetin-2019 cakmakci-yildiz-2019 tuna-2022 yumlu-2025"),
 E("alan", "cocuklarla-felsefe-p4c", "philosophy-for-children-p4c", "Çocuklarla Felsefe (P4C)", "Philosophy for Children (P4C)",
   "çocuklarla felsefe (p4c)|felsefi oyun|öykü|kolaylaştırıcı|okul öncesi|resimli kitap", konu="p4c", y="cocukluk-kavraminin-dusunsel-temelleri",
   e="p4c-ile-dusunen-siniflar insan-haklari-bildirgesi hayata-felsefeyle-bakmak omelas", t="muhtaroglu-2025"),
 E("alan", "felsefe-ve-edebiyat", "philosophy-and-literature", "Felsefe ve Edebiyat", "Philosophy and Literature", "felsefe ve edebiyat|edebiyat felsefesi|roman|tragedya",
   y="bulut-atlasi player-piano wmde-omelas", e="omelas", d="fel321", a="algernona-cicekler", t="ince-2019 saylak-2025 agar-2024 yumlu-2025"),
 E("alan", "sanat-ve-kultur", "art-and-culture", "Sanat ve Kültür", "Art and Culture", "sanat|olumlayıcı kültür|faşist sanat|mefisto", a="usakli-kiz", t="teker-2018 dalkilic-2024 tutucu-2025"),
 E("alan", "cevre-felsefesi", "environmental-philosophy", "Çevre Felsefesi ve İklim Krizi", "Environmental Philosophy and the Climate Crisis",
   "çevre felsefesi|iklim krizi|iklim değişikliği|kadın ve doğa", y="politics-of-being", t="muhtaroglu-2025"),
 E("alan", "feminizm", "feminism", "Feminizm ve Kadın", "Feminism and Women", "feminizm|kadın hakları|mizojini|ekofeminizm|kültürel ekofeminizm|tahakküm",
   t="hallac-2021 savas-asik-2020 urfali-2024 ergun-2021 gok-2019 berber-2020 kiziltunc-2020 teker-koksa-2023 hafizoglu-2020 aktan-2022 ustundag-2017"),
]
D = lambda tr, en, ad_tr, ad_en, kw="", gravur=None, **ek: E("dusunur", tr, en, ad_tr, ad_en, kw, gravur, **ek)
DUSUNUR = [
 D("platon", "plato", "Platon", "Plato", "platon|mağara alegorisi|bölünmüş çizgi analojisi|siyasal çöküş|platon’un devlet’i", "platon", y="foucault-kendilik-kaygisi", d="sd207 fel321 fel207", e="teknoloji-felsefesi", t="hallac-2021 kayali-2019 irkin-2023"),
 D("aristoteles", "aristotle", "Aristoteles", "Aristotle", y="cocukluk-kavraminin-dusunsel-temelleri", d="fel207", e="teknoloji-felsefesi", a="aristoteles-okulu pluribus"),
 D("seneca", "seneca", "Seneca", "Seneca", gravur="seneca", a="seneca"),
 D("marcus-aurelius", "marcus-aurelius", "Marcus Aurelius", "Marcus Aurelius", gravur="marcus-aurelius", a="marcus-aurelius"),
 D("ibn-haldun", "ibn-khaldun", "İbn Haldun", "Ibn Khaldun", "ibn haldun", "ibn-haldun"),
 D("machiavelli", "machiavelli", "Niccolò Machiavelli", "Niccolò Machiavelli", "machiavelli|niccolò machiavelli|prens|söylevler|real-politik|hoover enstitüsü", "niccolo-machiavelli", konu="machiavelli",
   y="yuksek-lisans-tezi-machiavelli lisans-tezi-devlet-toplum", e="machiavelli-guvenlik-ozgurluk machiavelli-virtu", a="guc-ve-adalet", t="celep-2018 celik-2026 subasi-2025 ataie-2019 unver-2021"),
 D("kopernik", "copernicus", "Nikolas Kopernik", "Nicolaus Copernicus", "copernicus", "nicolaus-copernicus"),
 D("francis-bacon", "francis-bacon", "Francis Bacon", "Francis Bacon", d="fel321", a="okumak-ve-bilmek guc-ve-adalet"),
 D("thomas-hobbes", "thomas-hobbes", "Thomas Hobbes", "Thomas Hobbes", "thomas hobbes", "thomas-hobbes", y="toplum-sozlesmesi-leviathan lisans-tezi-devlet-toplum", e="mutlak-otekiden-trajik-oncuye toplum-sozlesmesi-kurami"),
 D("john-locke", "john-locke", "John Locke", "John Locke", "john locke", "john-locke", y="toplum-sozlesmesi-leviathan lisans-tezi-devlet-toplum", e="toplum-sozlesmesi-kurami", a="aydinlanma"),
 D("jean-jacques-rousseau", "jean-jacques-rousseau", "Jean-Jacques Rousseau", "Jean-Jacques Rousseau", "rousseau", "jean-jacques-rousseau",
   y="toplum-sozlesmesi-leviathan lisans-tezi-devlet-toplum", e="toplum-sozlesmesi-kurami", a="aydinlanma"),
 D("immanuel-kant", "immanuel-kant", "Immanuel Kant", "Immanuel Kant", "kant", y="critical-theory-legacy pogge-rawls", a="felsefe-mimleri aydinlanma"),
 D("jeremy-bentham", "jeremy-bentham", "Jeremy Bentham", "Jeremy Bentham", gravur="jeremy-bentham", y="machine-ethics-utilitarianism"),
 D("hegel", "hegel", "G. W. F. Hegel", "G. W. F. Hegel", "hegel", "georg-wilhelm-friedrich-hegel", y="critical-theory-legacy doktora-tezi-honneth honneth-taninma-ugruna-mucadele honneth-taninma-kavrami-2018", e="hegelian-roots-batumi honneth-hegelci-kokenler", t="simsek-2025 sensoz-2023 uygun-2022", g="tiflis-2024 bochum-2018 stuttgart-2018 batum-2021"),
 D("alexis-de-tocqueville", "alexis-de-tocqueville", "Alexis de Tocqueville", "Alexis de Tocqueville", "tocqueville|bireysellik", "alexis-de-tocqueville"),
 D("bruno-bauer", "bruno-bauer", "Bruno Bauer", "Bruno Bauer", "bauer|yahudi sorunu", "bruno-bauer"),
 D("karl-marx", "karl-marx", "Karl Marx", "Karl Marx", "marx", "karl-marx", y="critical-theory-legacy"),
 D("friedrich-nietzsche", "friedrich-nietzsche", "Friedrich Nietzsche", "Friedrich Nietzsche", "nietzsche|bengi dönüş|güç istenci|döngüsel zaman", "friedrich-nietzsche", d="fel321", a="kendini-tanimak-ve-yol"),
 D("sigmund-freud", "sigmund-freud", "Sigmund Freud", "Sigmund Freud", "freud|bastırma", "sigmund-freud"),
 D("nicolai-hartmann", "nicolai-hartmann", "Nicolai Hartmann", "Nicolai Hartmann", gravur="nicolai-hartmann", y="politics-of-being", d="fel207"),
 D("martin-heidegger", "martin-heidegger", "Martin Heidegger", "Martin Heidegger", gravur="martin-heidegger", y="human-emancipation-technology human-emancipation-technology-abstract",
   e="social-media-democracy-technology teknoloji-felsefesi", d="fel423 fel207", g="cres-2014"),
 D("max-horkheimer", "max-horkheimer", "Max Horkheimer", "Max Horkheimer", gravur="max-horkheimer", y="klu-ansiklopedi-maddeleri critical-theory-legacy elestirel-teori-zorunlu-goc", a="frankfurt-okulu"),
 D("theodor-w-adorno", "theodor-w-adorno", "Theodor W. Adorno", "Theodor W. Adorno", gravur="theodor-w-adorno", y="critical-theory-legacy elestirel-teori-zorunlu-goc", a="frankfurt-okulu"),
 D("herbert-marcuse", "herbert-marcuse", "Herbert Marcuse", "Herbert Marcuse", "herbert marcuse", "herbert-marcuse",
   y="human-emancipation-technology human-emancipation-technology-abstract teknoloji-caginda-rasyonalite player-piano", e="social-media-democracy-technology teknoloji-felsefesi", t="keskin-2024", g="cres-2014", a="frankfurt-okulu"),
 D("hans-georg-gadamer", "hans-georg-gadamer", "Hans-Georg Gadamer", "Hans-Georg Gadamer", "gadamer", "hans-georg-gadamer", t="yuksel-2025"),
 D("jurgen-habermas", "jurgen-habermas", "Jürgen Habermas", "Jürgen Habermas", "habermas", "jurgen-habermas", y="player-piano critical-theory-legacy hegelian-roots-honneth", e="honneth-hegelci-kokenler oznelerarasilik-honneth", a="frankfurt-okulu"),
 D("axel-honneth", "axel-honneth", "Axel Honneth", "Axel Honneth", "honneth|axel honneth", "axel-honneth", konu="honneth", y="critical-theory-legacy honneth-taninma-kavrami-2018",
   e="mutlak-otekiden-trajik-oncuye toplumsal-patolojiler-taninma hegelian-roots-batumi honneth-hegelci-kokenler oznelerarasilik-honneth", t="uygun-2022 simsek-2025 sensoz-2023 turkeli-2025", g="tiflis-2024 batum-2021", a="frankfurt-okulu"),
 D("nancy-fraser", "nancy-fraser", "Nancy Fraser", "Nancy Fraser", "yeniden dağıtım", "nancy-fraser", y="honneth-taninma-ugruna-mucadele"),
 D("michel-foucault", "michel-foucault", "Michel Foucault", "Michel Foucault", "foucault|kendilik kaygısı|öznellik|kendilik teknolojileri|hakikat", "michel-foucault"),
 D("leo-strauss", "leo-strauss", "Leo Strauss", "Leo Strauss", "leo strauss", e="machiavelli-guvenlik-ozgurluk"),
 D("harvey-mansfield", "harvey-mansfield", "Harvey Mansfield", "Harvey Mansfield", "harvey mansfield", "harvey-mansfield", e="machiavelli-guvenlik-ozgurluk"),
 D("isaiah-berlin", "isaiah-berlin", "Isaiah Berlin", "Isaiah Berlin", "isaiah berlin", "isaiah-berlin", a="isaiah-berlin"),
 D("john-rawls", "john-rawls", "John Rawls", "John Rawls", "john rawls|hakkaniyet olarak adalet|halkların yasası", "john-rawls", y="toplum-sozlesmesi-leviathan", e="toplum-sozlesmesi-kurami"),
 D("thomas-pogge", "thomas-pogge", "Thomas Pogge", "Thomas Pogge", "thomas pogge|küresel yoksulluk", "thomas-pogge", y="iklim-krizindeki-etik-guclukler"),
 D("thomas-kuhn", "thomas-kuhn", "Thomas Kuhn", "Thomas Kuhn", "thomas kuhn|kuhn", "thomas-kuhn"),
 D("paul-feyerabend", "paul-feyerabend", "Paul Feyerabend", "Paul Feyerabend", "paul feyerabend", "paul-feyerabend"),
 D("brian-fay", "brian-fay", "Brian Fay", "Brian Fay", "brian fay", y="cocukluk-kavraminin-dusunsel-temelleri"),
 D("philippe-aries", "philippe-aries", "Philippe Ariès", "Philippe Ariès", "philippe ariès", y="cocukluk-kavraminin-dusunsel-temelleri"),
 D("gareth-matthews", "gareth-matthews", "Gareth Matthews", "Gareth Matthews", "gareth matthews|david kennedy", y="cocukluk-kavraminin-dusunsel-temelleri"),
]
K = lambda tr, en, ad_tr, ad_en, kw="", **ek: E("kavram", tr, en, ad_tr, ad_en, kw, **ek)
KAVRAM = [
 K("taninma", "recognition", "Tanınma", "Recognition", "tanınma|tanınma teorisi|mücadele|kendini koruma", konu="honneth",
   e="mutlak-otekiden-trajik-oncuye toplumsal-patolojiler-taninma hegelian-roots-batumi honneth-hegelci-kokenler oznelerarasilik-honneth", t="uygun-2022 simsek-2025 sensoz-2023 turkeli-2025 vorajee-2025", g="tiflis-2024 batum-2021"),
 K("oznelerarasilik", "intersubjectivity", "Öznelerarasılık", "Intersubjectivity", "öznelerarasılık|özneler-arasılık", e="oznelerarasilik-honneth hegelian-roots-batumi honneth-hegelci-kokenler", t="uygun-2022"),
 K("normatif-rekonstruksiyon", "normative-reconstruction", "Normatif Rekonstrüksiyon", "Normative Reconstruction", "normatif rekonstrüksiyon|etik yaşam (sittlichkeit)"),
 K("toplumsal-patolojiler", "social-pathologies", "Toplumsal Patolojiler", "Social Pathologies", "toplumsal patoloji|toplumsal patolojiler", e="toplumsal-patolojiler-taninma"),
 K("ozgurluk", "freedom", "Özgürlük", "Freedom", "özgürlük|negatif ve pozitif özgürlük|güvenlik ve özgürlük", e="machiavelli-guvenlik-ozgurluk social-media-democracy-technology", a="zaman-olum-ozgurluk isaiah-berlin",
   t="irkin-2023 turkeli-2025 uygun-2022"),
 K("ozgurlesme", "emancipation", "Özgürleşme", "Emancipation", "siyasal özgürleşme|insan özgürleşmesi|başkaldırı hareketleri", y="human-emancipation-technology human-emancipation-technology-abstract", e="social-media-democracy-technology", g="cres-2014"),
 K("virtu-ve-fortuna", "virtu-and-fortuna", "Virtù ve Fortuna", "Virtù and Fortuna", "virtù|erdem|talih|zorunluluk", e="machiavelli-virtu machiavelli-guvenlik-ozgurluk", t="celep-2018"),
 K("cumhuriyet-ve-ortak-iyi", "republic-and-common-good", "Cumhuriyet ve Ortak İyi", "Republic and the Common Good", "cumhuriyet|ortak iyi|yasa", e="machiavelli-guvenlik-ozgurluk"),
 K("devlet-akli-ve-makyavelizm", "reason-of-state-and-machiavellism", "Devlet Aklı ve Makyavelizm", "Reason of State and Machiavellism", "devlet aklı|makyavelizm", t="celep-2018 unver-2021 celik-2026"),
 K("toplum-sozlesmesi", "social-contract", "Toplum Sözleşmesi", "Social Contract", "toplum sözleşmesi|doğa durumu|genel istenç|özel mülkiyet", e="toplum-sozlesmesi-kurami", d="sd207"),
 K("devlet-ve-egemenlik", "state-and-sovereignty", "Devlet ve Egemenlik", "State and Sovereignty", "devlet|meşruiyet|egemenlik|otorite|yürütme gücü", e="toplum-sozlesmesi-kurami", t="celik-2026 subasi-2025 shirinzada-2021"),
 K("adalet", "justice", "Adalet", "Justice", "küresel adalet", y="iklim-krizindeki-etik-guclukler", e="nowheresville-adalet toplum-sozlesmesi-kurami", d="fel321", a="guc-ve-adalet"),
 K("insan-haklari", "human-rights", "İnsan Hakları", "Human Rights", y="elestirel-teori-zorunlu-goc", e="insan-haklari-bildirgesi nowheresville-adalet", t="ince-2021"),
 K("demokrasi", "democracy", "Demokrasi", "Democracy", "demokrasi|eşitlik", y="feyerabend-demokratiklesme", e="social-media-democracy-technology"),
 K("kapitalizm", "capitalism", "Kapitalizm", "Capitalism", "kapitalizm|kapitalist toplum|sosyal eşitsizlikler|zorunlu göç|mülteciler", y="player-piano human-emancipation-technology"),
 K("teknolojik-rasyonalite", "technological-rationality", "Teknolojik Rasyonalite", "Technological Rationality", "teknolojik rasyonalite|rasyonalite|amaçsal-rasyonel eylem|pratik|bilgi",
   e="social-media-democracy-technology", d="fel423", t="keskin-2024 ipekli-2026"),
 K("iletisimsel-eylem", "communicative-action", "İletişimsel Eylem", "Communicative Action", "iletişimsel eylem|yaşam-dünyasının sömürgeleştirilmesi", y="critical-theory-legacy"),
 K("ideoloji", "ideology", "İdeoloji", "Ideology", "ideoloji", y="player-piano", a="disco-elysium", t="teker-2018 bardakci-2025"),
 K("uygarlik-elestirisi", "critique-of-civilization", "Uygarlık Eleştirisi", "Critique of Civilization", "uygarlık|medeniyet eleştirisi|soylu vahşi", y="rousseau-freedom-art"),
 K("aydinlanma", "enlightenment", "Aydınlanma", "Enlightenment", "aydınlanma", y="rousseau-ozgurlugun-boyutlari", d="fel207", a="aydinlanma isaiah-berlin"),
 K("paradigma-ve-esolculemezlik", "paradigm-and-incommensurability", "Paradigma ve Eşölçülemezlik", "Paradigm and Incommensurability", "paradigma|eşölçülemezlik"),
 K("cogulculuk", "pluralism", "Çoğulculuk", "Pluralism", "bilimsel çoğulculuk|değer çoğulculuğu|normatif çoğulculuk", a="isaiah-berlin"),
 K("rolativizm-ve-perspektivizm", "relativism-and-perspectivism", "Rölativizm ve Perspektivizm", "Relativism and Perspectivism", "rölativizm|perspektivizm", y="cocukluk-kavraminin-dusunsel-temelleri", t="kokerer-2020"),
 K("cokkulturluluk", "multiculturalism", "Çokkültürlülük", "Multiculturalism", "çokkültürlülük", e="toplum-sozlesmesi-kurami", t="uygun-2022"),
 K("utopya-ve-distopya", "utopia-and-dystopia", "Ütopya ve Distopya", "Utopia and Dystopia", "distopya", y="player-piano", e="omelas", d="fel321", t="irkin-2023"),
 K("egitim", "education", "Eğitim", "Education", "eğitim", y="neden-dusunmeliyiz", e="p4c-ile-dusunen-siniflar", t="savas-asik-2020 sahinoglu-2021 parmaksiz-2023 ustundag-2017"),
 K("mutluluk", "happiness", "Mutluluk", "Happiness", e="omelas", a="pluribus algernona-cicekler"),
]
YAZAR = [
 E("yazar", "ursula-k-le-guin", "ursula-k-le-guin", "Ursula K. Le Guin", "Ursula K. Le Guin", y="wmde-omelas", e="omelas", d="fel321", a="ilk-satirlar-omelas"),
 E("yazar", "kurt-vonnegut", "kurt-vonnegut", "Kurt Vonnegut", "Kurt Vonnegut", "vonnegut", a="ilk-satirlar-2 ilk-cumleler"),
 E("yazar", "david-mitchell", "david-mitchell", "David Mitchell ve Bulut Atlası", "David Mitchell and Cloud Atlas", "david mitchell|bulut atlası", y="edebiyatin-felsefi-yuzleri", d="fel321", a="ilk-cumleler"),
]
ETIKET = ALAN + DUSUNUR + KAVRAM + YAZAR
# Aynı kelime başka anlamda kullanılmışsa: (yayın, kelime) -> yerine okunacak kelime. Platon yazılarındaki "Devlet" kitabın adıdır.
BASKA = {("plato-cave-tyranny", "devlet"): "platon’un devlet’i", ("platon-kadin", "devlet"): "platon’un devlet’i"}
# Tek başına etiket olmayacak kadar genel kelimeler
YOK = {"tarih"}
# Kavram Sözlüğü maddesi (sozluk.py, ad) -> kavram etiketi (Türkçe adresi)
SOZLUK = {"taninma": "taninma", "virtu": "virtu-ve-fortuna", "teknolojik-rasyonalite": "teknolojik-rasyonalite", "doga-durumu": "toplum-sozlesmesi",
          "olumlayici-kultur": "sanat-ve-kultur", "metodolojik-anarsizm": "bilim-felsefesi", "agirlikli-meta-karar": "yapay-zeka-etigi",
          "frankfurt-okulu": "elestirel-teori", "aydinlanma": "aydinlanma", "negatif-pozitif-ozgurluk": "ozgurluk"}
