# Kavram Sözlüğü (/sozluk/, /en/glossary/). Tanımlar Mete'nin kendi yayınlarından kısaltılmıştır, yayınlarda olmayan bir görüş eklenmez.
# Yeni kavram: KAVRAM listesine kayıt ekle. "yayin" ilgili yayının klasör adı, "konu" ilgili konu sayfasının anahtarıdır (yoksa None).
import json, os, shutil
import konu
from apa import own
from pubs import PUBS

KAYNAK_DIYALEKTIK = [["Julie E. Maybee, “Hegel’s Dialectics”, Stanford Encyclopedia of Philosophy", "https://plato.stanford.edu/archives/win2019/entries/hegel-dialectics/"],
     ["Gustav E. Mueller, “The Hegel Legend of ‘Thesis-Antithesis-Synthesis’”, Journal of the History of Ideas 19 (1958): 411–414", "https://doi.org/10.2307/2708045"]]

KAVRAM = [
 dict(ad="taninma", konu="honneth", yayin="doktora-tezi-honneth", dusunur="Axel Honneth",
   tr=dict(baslik="Tanınma", asil="Anerkennung", tanim=[
     "Honneth’e göre insan kendisiyle olumlu bir ilişkiyi ancak başkalarının onu tanımasıyla kurar. Tanınmanın üç biçimi vardır. Sevgi öz-güvenin, haklar öz-saygının, dayanışma öz-değerin temelidir.",
     "Bu tanınma esirgendiğinde kişi sayılmadığını yaşar. Taciz, haklardan yoksun bırakılma ve aşağılanma sayılmamanın biçimleridir. Honneth toplumsal çatışmaların arkasında çoğu zaman bu deneyimleri bulur."]),
   en=dict(baslik="Recognition", asil="Anerkennung", tanim=[
     "For Honneth, a person can have a positive relation to themselves only when others recognize them. Recognition takes three forms. Love is the basis of self-confidence, rights are the basis of self-respect, and solidarity is the basis of self-esteem.",
     "When recognition is withheld, the person experiences disrespect. Its forms are physical abuse, the denial of rights and humiliation. Honneth finds these experiences behind many social conflicts."])),
 dict(ad="diyalektik", konu=None, yayin="doktora-tezi-honneth", dusunur="G. W. F. Hegel",
   tr=dict(baslik="Diyalektik", asil="Dialektik", tanim=[
     "Hegel’de diyalektik, bir düşüncenin ya da bilinç biçiminin kendi içindeki gerilim yüzünden karşıtına dönmesi ve bu karşıtlığın daha kapsamlı bir kavrayışta aşılmasıdır. Aşılan şey çöpe atılmaz, hem ortadan kalkar hem korunur (Aufhebung). Tanınma tartışmalarında bunun en bilinen örneği efendi ile köle arasındaki mücadeledir. Honneth bu sahneden bir tanınma mücadelesi çıkarır.",
     "Diyalektik çoğu zaman tez, antitez ve sentez diye üç adımda anlatılır. Oysa Hegel kendi yöntemine bu adları vermez. Terimleri 1794’te Fichte kullanmıştı. Üçlünün Hegel’e yapışmasında da Heinrich Moritz Chalybäus’un 1837’de yayımlanan felsefe tarihi kitabının payı büyüktür. Kalıp kolay akılda kalır ama Hegel’in anlattığı hareketi dışarıdan uygulanan bir şemaya çevirebilir."], kaynaklar=KAYNAK_DIYALEKTIK),
   en=dict(baslik="Dialectic", asil="Dialektik", tanim=[
     "In Hegel, dialectic is the movement in which a thought or a form of consciousness turns into its opposite because of a tension within it, and the opposition is then overcome in a wider understanding. What is overcome is not thrown away. It is cancelled and preserved at once (Aufhebung). In debates on recognition the best known example is the struggle between master and slave. Honneth draws a struggle for recognition from this scene.",
     "Dialectic is often taught in three steps, as thesis, antithesis and synthesis. But Hegel does not give his own method these names. Fichte had used the terms in 1794, and Heinrich Moritz Chalybäus’s history of philosophy of 1837 did much to attach the triad to Hegel. The formula is easy to remember, but it can turn the movement that Hegel describes into a scheme applied from outside."], kaynaklar=KAYNAK_DIYALEKTIK)),
 dict(ad="virtu", konu="machiavelli", yayin="normatif-felsefeden-real-politige", dusunur="Niccolò Machiavelli",
   tr=dict(baslik="Virtù", asil="virtù", tanim=[
     "Sözcük “erdem” diye çevrilir ama Machiavelli onu birden çok anlamda kullanır. Bazı yerlerde bildiğimiz erdemi, bazı yerlerde siyasal yeteneği, yararlılığı ya da gücü anlatır.",
     "Virtù’yu anlamak için iki kavrama daha bakmak gerekir. Bunlar talih (fortuna) ve zorunluluktur (necessità). Virtù, yöneticinin talih karşısında ayakta kalmasını sağlar."]),
   en=dict(baslik="Virtù", asil="virtù", tanim=[
     "The word is usually translated as “virtue”, but Machiavelli uses it in more than one sense. In some passages it means virtue as we know it, in others political ability, usefulness or strength.",
     "Two further concepts are needed to understand it, namely fortune (fortuna) and necessity (necessità). Virtù is what allows a ruler to stand against fortune."])),
 dict(ad="kendilik-kaygisi", konu=None, yayin="foucault-kendilik-kaygisi", dusunur="Michel Foucault",
   tr=dict(baslik="Kendilik Kaygısı", asil="epimeleia heautou", tanim=[
     "Antik Yunan’da kişinin kendisiyle ilgilenmesi ve kendi üzerinde çalışması demektir. Foucault bu ilkenin “kendini tanı” (gnôthi seauton) buyruğundan önce geldiğini savunur ve onu en açık biçimde Platon’un Alkibiades diyaloğunda bulur.",
     "Kendilik kaygısında kişi hakikate ulaşmak için kendini dönüştürmek zorundadır. Foucault’nun “Kartezyen an” dediği kopuştan sonra bilmek yeterli sayılmış, bu dönüştürücü yön geri planda kalmıştır."]),
   en=dict(baslik="Care of the Self", asil="epimeleia heautou", tanim=[
     "In ancient Greece this was the practice of attending to oneself and working on oneself. Foucault argues that it comes before the command “know thyself” (gnôthi seauton), and he finds its clearest example in Plato’s Alcibiades.",
     "In the care of the self, people have to transform themselves in order to reach the truth. After the break that Foucault calls the “Cartesian moment”, knowing was held to be enough and this transformative side was pushed into the background."])),
 dict(ad="olumlayici-kultur", konu=None, yayin="marcuse-mefisto", dusunur="Herbert Marcuse",
   tr=dict(baslik="Olumlayıcı Kültür", asil="affirmative Kultur", tanim=[
     "Marcuse’ye göre burjuva toplumunda kültür, maddi yaşamdan ayrılmış yüksek bir değerler alanı hâline gelir. İnsana içsel bir özgürlük vaat eder ama dışarıdaki eşitsizliğe ve baskıya dokunmaz.",
     "Bu kültür başlangıçta bireyin özgürleşme talebini de taşır. Zamanla kitleleri seferber eden otoriter devletin işine yarar. Szabó’nun Mefisto filmindeki oyuncu Hendrik Höfgen, sanatı siyasetin dışında sanarak rejimin parçası olur."]),
   en=dict(baslik="Affirmative Culture", asil="affirmative Kultur", tanim=[
     "According to Marcuse, culture in bourgeois society becomes a realm of higher values that is separated from material life. It promises people an inner freedom and leaves the inequality and oppression outside untouched.",
     "At first this culture also carries the individual’s demand for liberation. In time it serves the authoritarian state that mobilizes the masses. The actor Hendrik Höfgen in Szabó’s film Mephisto believes that art stands outside politics, and in this way he becomes part of the regime."])),
 dict(ad="teknolojik-rasyonalite", konu="teknoloji", yayin="teknoloji-caginda-rasyonalite", dusunur="Herbert Marcuse",
   tr=dict(baslik="Teknolojik Rasyonalite", asil="technological rationality", tanim=[
     "Marcuse bu adı, teknolojinin yarattığı ve uysal bir verimliliğe dayanan akla verir. Böyle bir akıl eleştirel gücünü ve özerkliğini yitirir, var olan düzene uyum sağlar.",
     "Marcuse’nin Tek Boyutlu İnsan’da anlattığı toplumda üretim gibi düşünceler ve duygular da bu akla göre biçimlenir. Marcuse bu durumu tersine çevirebilecek güçlerin bulunduğunu söyler ama üzerlerinde az durur."]),
   en=dict(baslik="Technological Rationality", asil="technological rationality", tanim=[
     "This is Marcuse’s name for the kind of reason that technology creates and that rests on compliant efficiency. Such reason loses its critical power and its autonomy, and it adapts to the existing order.",
     "In the society that Marcuse describes in One-Dimensional Man, thoughts and feelings are shaped by this reason as much as production is. Marcuse says that there are forces which could reverse this situation, but he does not dwell on them."])),
 dict(ad="metodolojik-anarsizm", konu=None, yayin="feyerabend-demokratiklesme", dusunur="Paul Feyerabend",
   tr=dict(baslik="Metodolojik Anarşizm", asil="methodological anarchism", tanim=[
     "Feyerabend’e göre bilim, her yerde geçerli tek bir yönteme uyarak ilerlemez. Rastlantılar, sıçramalar ve beklenmedik olaylar da bilimin tarihindedir. Bu yüzden bilgi, yöntemlerin çoğulluğuyla gelişir.",
     "Feyerabend çoğu zaman bilim düşmanı diye anılır. Oysa eleştirisi bilimin kendisine değil, tek bir bilim yapma tarzının herkese dayatılmasına ve bilimin askerî, ekonomik ve siyasi güçlerin elinde kalmasına yöneliktir."]),
   en=dict(baslik="Methodological Anarchism", asil="methodological anarchism", tanim=[
     "According to Feyerabend, science does not progress by following a single method that is valid everywhere. Accidents, leaps and unexpected events also belong to its history, and knowledge grows through a plurality of methods.",
     "Feyerabend is often called an enemy of science. His criticism is directed at the way one style of doing science is imposed on everyone, and at the control of science by military, economic and political powers."])),
 dict(ad="cogunlugun-tiranligi", konu=None, yayin="tocqueville-demokrasi-egitim", dusunur="Alexis de Tocqueville",
   tr=dict(baslik="Çoğunluğun Tiranlığı", asil="tyrannie de la majorité", tanim=[
     "Bir demokraside çoğunluğun iradesi mutlak sayıldığında ortaya çıkan tehlikedir. Çoğunluk kendi çıkarını öne alır, azınlıkların haklarını ve özgürlüklerini çiğneyebilir.",
     "Tocqueville Amerika’da Demokrasi’de bu baskının düşünceye de uzandığını gösterir. Yerel yönetimlere katılmak, sivil toplum kuruluşları ve eleştirel düşünmeyi öğreten bir eğitim ona karşı güvence sağlar."]),
   en=dict(baslik="Tyranny of the Majority", asil="tyrannie de la majorité", tanim=[
     "This is the danger that arises in a democracy when the will of the majority is treated as absolute. The majority puts its own interests first and may violate the rights and freedoms of minorities.",
     "In Democracy in America, Tocqueville shows that this pressure extends to thought as well. Taking part in local government, civil associations and an education that teaches critical thinking offer protection against it."])),
 dict(ad="doga-durumu", konu=None, yayin="ibn-haldun-toplum-sozlesmesi", dusunur="Thomas Hobbes",
   tr=dict(baslik="Doğa Durumu", asil="state of nature", tanim=[
     "Toplum sözleşmesi kuramlarında devletten önceki durumu anlatır. Hobbes’ta herkesin her şeye hakkı vardır ve bu yüzden herkes herkesle savaş içindedir. İnsanlar kendilerini güvende hissetmedikleri için bir sözleşmeyle devleti kurar.",
     "Locke ve Rousseau da bu kavramla düşünür ama devletten önceki yaşamı başka türlü anlatır. Aralarındaki fark, kurulan devletin nasıl olması gerektiğini de değiştirir."]),
   en=dict(baslik="State of Nature", asil="state of nature", tanim=[
     "In social contract theories this is the condition before the state. In Hobbes everyone has a right to everything, and for this reason everyone is at war with everyone. Because people do not feel safe, they establish the state by a contract.",
     "Locke and Rousseau also think with this concept, but they describe life before the state differently. The difference between them also changes what kind of state should be founded."])),
 dict(ad="bengi-donus", konu=None, yayin="bulut-atlasi", dusunur="Friedrich Nietzsche",
   tr=dict(baslik="Bengi Dönüş", asil="ewige Wiederkunft", tanim=[
     "Nietzsche’nin, yaşanan her şeyin sonsuz kez yineleneceği düşüncesidir. Zaman burada ileriye giden bir çizgi olmaktan çıkar, bir döngü olur.",
     "David Mitchell’in Bulut Atlası romanı bu düşünceyle okunabilir. Altı öyküde insanlar birbirini ezmeyi sürdürür ama her yinelenen yaşam küçük farklarla geri gelir. Romanda umut bu farklardadır."]),
   en=dict(baslik="Eternal Recurrence", asil="ewige Wiederkunft", tanim=[
     "This is Nietzsche’s thought that everything we live through will be repeated an infinite number of times. Time is no longer a line that moves forward. It becomes a cycle.",
     "David Mitchell’s novel Cloud Atlas can be read with this thought. In its six stories people go on oppressing one another, but each repeated life returns with small differences, and the hope of the novel lies in them."])),
 dict(ad="agirlikli-meta-karar", konu="teknoloji", yayin="wmde-omelas", dusunur="Göçen, Arıtürk ve Alhanahnah", dusunur_en="Göçen, Arıtürk and Alhanahnah",
   tr=dict(baslik="Ağırlıklı Meta-Karar Motoru", asil="Weighted Meta-Decision Engine, WMDE", tanim=[
     "Etik kuramlar aynı olayda farklı eylemler önerebilir. Bu yöntemde yapay zekâ her kuram için ayrı bir öneri üretir, insanlar da önerileri değerlendirip ağırlıklarını belirler. Son karar bu ağırlıklarla oluşur.",
     "Makalede yöntem, Ursula K. Le Guin’in Omelas’ı Bırakıp Gidenler öyküsündeki ikilemle sınanır. Yöntem karar vermeye yardım etmek için tasarlanmıştır, ahlaki yetki insanda kalır."]),
   en=dict(baslik="Weighted Meta-Decision Engine", asil="WMDE", tanim=[
     "Ethical theories may recommend different actions in the same case. In this method the AI produces a separate proposal for each theory, and people evaluate the proposals and determine their weight. The final recommendation is formed with these weights.",
     "The article demonstrates the method on the dilemma in Ursula K. Le Guin’s story The Ones Who Walk Away from Omelas. The method is designed to support decisions, and moral authority stays with people."])),
 dict(ad="frankfurt-okulu", konu="honneth", yayin="klu-ansiklopedi-maddeleri", ayrac="frankfurt-okulu", dusunur="Max Horkheimer",
   tr=dict(baslik="Frankfurt Okulu", asil="Frankfurter Schule", tanim=[
     "1923’te Frankfurt’ta kurulan Toplumsal Araştırmalar Enstitüsü ile ilişkilendirilen felsefi ve toplumsal teori geleneğidir. Zamanla “Eleştirel Teori” diye anılır. Temel hedefi tahakkümü azaltıp özgürlüğü artıran bir toplum felsefesi geliştirmektir."]),
   en=dict(baslik="Frankfurt School", asil="Frankfurter Schule", tanim=[
     "This is the tradition of philosophy and social theory associated with the Institute for Social Research, founded in Frankfurt in 1923. In time it came to be called “Critical Theory”. Its chief aim is to develop a philosophy of society that reduces domination and increases freedom."])),
 dict(ad="aydinlanma", konu=None, yayin="klu-ansiklopedi-maddeleri", ayrac="aydinlanma", dusunur="Immanuel Kant",
   tr=dict(baslik="Aydınlanma", asil="Aufklärung", tanim=[
     "18. yüzyıl düşünürlerinin kendi çağlarına verdikleri addır. Belirli öğretilerden çok bir düşünme biçimiyle tanınır. Merkezinde akıl vardır. Bu akıl hazır hakikatlerin deposu değil, verileri, gelenekleri ve otoriteleri çözümleyen bir güçtür. En bilinen tanım denemesi Kant’ın 1784 tarihli “Aydınlanma Nedir?” yazısıdır."]),
   en=dict(baslik="Enlightenment", asil="Aufklärung", tanim=[
     "This is the name that thinkers of the eighteenth century gave to their own age. It is marked by a way of thinking more than by particular doctrines. Reason stands at its centre, understood as a power that analyses data, traditions and authorities and not as a store of ready truths. The best known attempt to define it is Kant’s essay of 1784, “What Is Enlightenment?”."])),
 dict(ad="negatif-pozitif-ozgurluk", konu=None, yayin="klu-ansiklopedi-maddeleri", ayrac="isaiah-berlin", dusunur="Isaiah Berlin",
   tr=dict(baslik="Negatif ve Pozitif Özgürlük", asil="negative and positive liberty", tanim=[
     "Isaiah Berlin’in ayrımıdır. Negatif özgürlük, başkalarının kasıtlı müdahalesi olmadan hareket edebileceğimiz alandır. Pozitif özgürlük ise kişinin kendi kendisinin efendisi olma isteğidir. Berlin ikincisinin tiranlığa gerekçe yapılabildiğini düşünür ve siyasi ideal olarak ilkini daha güvenli bulur."]),
   en=dict(baslik="Negative and Positive Liberty", asil="negative and positive liberty", tanim=[
     "This is Isaiah Berlin’s distinction. Negative liberty is the area within which we can act without deliberate interference by others. Positive liberty is a person’s wish to be their own master. Berlin thinks that the second can be turned into a justification for tyranny, and he finds the first safer as a political ideal."])),
]
SAYFA = dict(
 tr=dict(ad="sozluk", on="/sozluk/", title="Kavram Sözlüğü", seo="Kavram Sözlüğü: Tanınma, Virtù, Kendilik Kaygısı ve Diğerleri",
   description="Tanınma, virtù, kendilik kaygısı, teknolojik rasyonalite ve on kavram daha. Mete Han Arıtürk'ün yayınlarından derlenen kısa tanımlar.",
   giris="Yayınlarımda sık geçen on dört kavramı burada kısaca açıkladım. Her tanımın altında kavramı ayrıntılı ele aldığım çalışmanın bağlantısı var."),
 en=dict(ad="glossary", on="/en/glossary/", title="Glossary of Concepts", seo="Glossary: Recognition, Virtù, Care of the Self and More",
   description="Recognition, virtù, care of the self, technological rationality and ten more concepts. Short definitions drawn from publications by Mete Han Arıtürk.",
   giris="Here I explain fourteen concepts that often appear in my publications. Below each definition there is a link to the work in which I discuss the concept in detail."))

# Alfabe sırası: Türkçede ç, ğ, ı, ö, ş, ü kendi yerinde durur
HARF = {h: i for i, h in enumerate("abcçdefgğhıijklmnoöpqrsştuüvwxyz")}
def _sira(s, lang):
    s = s.replace("İ", "i").replace("I", "ı" if lang == "tr" else "i").lower()
    return [HARF.get(h, -1) for h in s.replace("ù", "u")]

def yaz(site, lang):
    s = SAYFA[lang]; j = lambda v: json.dumps(v, ensure_ascii=False)
    P = {p["slug"]: p for p in PUBS}; K = {k["anahtar"]: k for k in konu.KONU}
    liste = []
    for k in sorted(KAVRAM, key=lambda k: _sira(k[lang]["baslik"], lang)):
        p = P[k["yayin"]]; ko = K[k["konu"]] if k["konu"] else None
        liste.append(dict(ad=k["ad"], **k[lang], dusunur=k.get("dusunur_" + lang, k["dusunur"]), yil=p["date"][:4],
            yayin=p.get("title") or p.get("title_" + lang), yayin_en=p.get("en_title", "") if lang == "en" else "", yayin_dil=own(p),
            url=("/yayinlar/" if lang == "tr" else "/en/publications/") + k["yayin"] + "/",
            devam=("/ayrac/" if lang == "tr" else "/en/bookmark/") + k["ayrac"] + "/" if k.get("ayrac") else "",
            konu=dict(ad=ko[lang]["title"], url=konu.SEC[lang][1] + ko["ad"][lang] + "/") if ko else None))
    d = os.path.join(site, "content", lang, s["ad"]); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": s["title"], "inLanguage": lang, "url": "https://metehanariturk.com" + s["on"],
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": x["baslik"], "description": " ".join(x["tanim"]), "url": f"https://metehanariturk.com{s['on']}#{x['ad']}"} for x in liste]}
    open(os.path.join(d, "index.md"), "w", encoding="utf-8").write(
        f"---\ntitle: {j(s['title'])}\nseo: {j(dict(title=s['seo'] + ' | {brand}'))}\ndescription: {j(s['description'])}\ntranslationKey: sozluk\ntype: sozluk\ndate: 2026-12-27\n"
        f"show_date: false\nreading_time: false\nshare: false\ngiris: {j(s['giris'])}\nkavramlar: {j(liste)}\nld: {j(json.dumps(ld, ensure_ascii=False))}\n---\n")
