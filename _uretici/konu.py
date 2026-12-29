# Konu sayfaları (TR /konular/<ad>/, EN /en/topics/<ad>/): bir konudaki yayınları ve konuşmaları kısa bir girişle bir araya getirir. gen.py çağırır.
# Yayın adı, yılı ve yeri yayının kendi sayfasından gelir (layouts/konu/single.html). Metinler Mete'nin özetlerinden ve tezinden kısaltılmıştır.
import os, json, shutil
import etkinlik
from konu_ek import MACHIAVELLI, TEKNOLOJI, P4C
SEC = {"tr": ("konular", "/konular/", "Akademik Faaliyetler", "/yayinlar/"), "en": ("topics", "/en/topics/", "Academic Work", "/en/publications/")}
# ilgi: ana sayfadaki çalışma alanı (data/authors/me.yaml ve data/tr/authors/me.yaml ile aynı yazım); o alan bu sayfaya bağlanır
KONU = [dict(
  anahtar="honneth", ad=dict(tr="honneth-taninma", en="honneth-recognition"),
  ilgi=dict(tr="Eleştirel Teori ve Tanınma Kuramı", en="Critical Theory and Recognition"),
  yayinlar=["critical-theory-legacy", "honneth-taninma-ugruna-mucadele", "normative-reconstruction-freedom", "doktora-tezi-honneth", "hegelian-roots-honneth", "honneth-taninma-kavrami-2018"],
  konusmalar=["mutlak-otekiden-trajik-oncuye", "toplumsal-patolojiler-taninma", "hegelian-roots-batumi", "honneth-hegelci-kokenler", "oznelerarasilik-honneth"],
  bildiriler=["normative-reconstruction-freedom"],  # konuşmaların yanında kartla da görünen kongre bildirileri
  tr=dict(
    title="Axel Honneth ve Tanınma",
    description="Axel Honneth'in tanınma kuramına kısa bir giriş, Mete Han Arıtürk'ün bu konudaki yayınları, konuşmaları ve doktora tezi.",
    tanitim="İnsan neden sayılmak ister, sayılmadığında ne olur? Bu sayfada Honneth'in tanınma kuramı üzerine yayınlarımı ve konuşmalarımı bulabilirsiniz.",
    pdf=("Doktora Tezi (PDF)", "/yayinlar/doktora-tezi-honneth/doktora-tezi-honneth.pdf"),
    giris_baslik="Kısaca Tanınma Kuramı",
    giris=["Axel Honneth, [Frankfurt Okulu](/ayrac/frankfurt-okulu/)'nun üçüncü kuşağının önde gelen ismidir. Tanınma düşüncesini Hegel'in Jena dönemi yazılarından alır ve metafizikten arındırmak için George Herbert Mead'in sosyal psikolojisine başvurur.",
           "Ona göre insan kendisiyle sağlıklı bir ilişkiyi ancak başkaları onu tanıdığında kurabilir. Toplumsal çatışmaların temelinde de bu beklentinin kırılması yatar. Sayılmama deneyimi ortaklaştığında bir tanınma mücadelesine dönüşebilir."],
    bicim_baslik="Tanınmanın Üç Biçimi", bicim_var="Kişiye Kazandırdığı", bicim_yok="Yokluğunda Yaşanan",
    bicimler=[("Sevgi", "Öz-güven", "Şiddet ve taciz"), ("Haklar", "Öz-saygı", "Haklardan yoksun bırakılma ve dışlanma"), ("Dayanışma", "Öz-değer", "Aşağılanma")],
    sorular=[
      ("Hegel Tanınma Düşüncesinden Vazgeçti mi?", "Habermas ve erken dönem Honneth böyle düşünür. Makale, tanınmanın ve öznelerarasılığın *Tinin Fenomenolojisi*'nde de gücünü koruduğunu savunur.", "/yayinlar/hegelian-roots-honneth/", "Hegelian Roots of Axel Honneth's Theory of Recognition (2021)"),
      ("Tanınma, Yeniden Dağıtımı da Kapsar mı?", "Nancy Fraser ile Honneth bu soruda uzlaşamaz. Tez, tanınmanın yeniden dağıtımı kapsayabileceği ama Honneth'in buna yeterince değinmediği sonucuna varır.", "/yayinlar/doktora-tezi-honneth/", "Doktora Tezi (2022)"),
      ("Honneth Metafizikten Kurtulabildi mi?", "Honneth toplumsal kurumlara belli bir rasyonalite atfeder. Bu yüzden felsefesinde \"metafizik bir tını\" kalır. Bildiri bunu Eleştirel Teori için zorunlu bir adım sayar.", "/yayinlar/honneth-taninma-ugruna-mucadele/", "Axel Honneth, Eleştirel Teori ve Tanınma Uğruna Mücadele (2025)"),
      ("Hobbes Tanınmanın Karşısında mı Durur?", "Hobbes'ta şan peşindeki insan başkalarının onayına muhtaçtır. Hobbes bu ihtiyacı gördüğü için bir tür trajik öncü sayılabilir.", "/etkinlik/mutlak-otekiden-trajik-oncuye/", "Mutlak Ötekiden Trajik Öncüye (2026)")],
    basla=[
      ("Kısa Özet", "/yayinlar/honneth-taninma-ugruna-mucadele/", "Axel Honneth, Eleştirel Teori ve Tanınma Uğruna Mücadele", "Türkçe bildiri özeti, 2 sayfa"),
      ("Arka Plan", "/yayinlar/critical-theory-legacy/", "The Intellectual Legacy of Critical Theory", "İngilizce makale, 23 sayfa"),
      ("Ayrıntılı İnceleme", "/yayinlar/doktora-tezi-honneth/", "Doktora Tezi: Axel Honneth ve Tanınma Tartışmaları", "Türkçe, 229 sayfa")]),
  en=dict(
    title="Axel Honneth and Recognition",
    description="A short introduction to Axel Honneth's theory of recognition, with publications, talks and the doctoral dissertation of Mete Han Arıtürk.",
    tanitim="Why do people want to be recognized, and what happens when they are not? Publications and talks on Honneth's theory of recognition.",
    pdf=("Dissertation in Turkish (PDF)", "/yayinlar/doktora-tezi-honneth/doktora-tezi-honneth.pdf"),
    giris_baslik="The Theory of Recognition in Brief",
    giris=["Axel Honneth is a leading figure of the third generation of the [Frankfurt School](/en/bookmark/frankfurt-okulu/). He takes the idea of recognition from Hegel's Jena writings and turns to George Herbert Mead's social psychology to free it from metaphysics.",
           "According to Honneth, people can have a sound relation to themselves only when others recognize them. Social conflicts have their basis in the violation of this expectation. When many people share the experience of disregard, it can turn into a struggle for recognition."],
    bicim_baslik="Three Forms of Recognition", bicim_var="What It Gives a Person", bicim_yok="What Its Absence Means",
    bicimler=[("Love", "Self-confidence", "Physical abuse"), ("Rights", "Self-respect", "Denial of rights and exclusion"), ("Solidarity", "Self-esteem", "Humiliation")],
    sorular=[
      ("Did Hegel Give Up the Idea of Recognition?", "Habermas and the early Honneth think so. The article argues that recognition and intersubjectivity keep their place in the *Phenomenology of Spirit*.", "/en/publications/hegelian-roots-honneth/", "Hegelian Roots of Axel Honneth's Theory of Recognition (2021)"),
      ("Does Recognition Include Redistribution?", "Nancy Fraser and Honneth do not agree on this question. The dissertation concludes that recognition can include redistribution but that Honneth does not say enough about it.", "/en/publications/doktora-tezi-honneth/", "Doctoral Dissertation (2022)"),
      ("Did Honneth Free Himself from Metaphysics?", "Honneth attributes a certain rationality to social institutions, and for this reason a \"metaphysical undertone\" remains in his philosophy. The paper regards this as a necessary step for Critical Theory.", "/en/publications/honneth-taninma-ugruna-mucadele/", "Axel Honneth, Critical Theory, and the Struggle for Recognition (2025)"),
      ("Does Hobbes Stand against Recognition?", "In Hobbes, those who seek glory need the approval of others. Because Hobbes saw this need, he can be regarded as a kind of tragic precursor.", "/en/event/mutlak-otekiden-trajik-oncuye/", "From Absolute Other to Tragic Precursor (2026)")],
    basla=[
      ("Short Summary", "/en/publications/normative-reconstruction-freedom/", "The Normative Reconstruction of Freedom", "Conference abstract in English, 1 page"),
      ("Background", "/en/publications/critical-theory-legacy/", "The Intellectual Legacy of Critical Theory", "Article in English, 23 pages"),
      ("In Detail", "/en/publications/hegelian-roots-honneth/", "Hegelian Roots of Axel Honneth's Theory of Recognition", "Article in English, 13 pages")]),
)]
KONU = [MACHIAVELLI] + KONU + [TEKNOLOJI, P4C]  # ana sayfadaki çalışma alanlarıyla aynı sıra

# Çalışma alanlarının simgeleri (Heroicons)
SIMGE = dict(machiavelli="building-library", honneth="users", teknoloji="cpu-chip", p4c="puzzle-piece")

def baglar(lang):
    """Ana sayfadaki çalışma alanlarından konu sayfalarına bağlantılar."""
    return [dict(ad=k["ilgi"][lang], url=SEC[lang][1] + k["ad"][lang] + "/", simge=SIMGE[k["anahtar"]]) for k in KONU]

def sayfalar(site, lang):
    sec, on, ust, ust_url = SEC[lang]; kok = os.path.join(site, "content", lang, sec); j = lambda s: json.dumps(s, ensure_ascii=False)
    shutil.rmtree(kok, ignore_errors=True); os.makedirs(kok)
    open(os.path.join(kok, "_index.md"), "w", encoding="utf-8").write(
        f"---\ntitle: {j(ust)}\nkirinti: {j(ust_url)}\nbuild:\n  render: never\n  list: never\n---\n")
    olay = {e["ad"]: e for e in etkinlik.oku(lang)}; kart = {k["url"].rstrip("/").split("/")[-1]: k for k in etkinlik.kartlar(lang)}
    for k in KONU:
        x = k[lang]; d = os.path.join(kok, k["ad"][lang]); os.makedirs(d)
        assert all(a in olay for a in k["konusmalar"]), k["anahtar"] + ": bilinmeyen konuşma"
        kartlar = [kart[a] for a in kart if a in k["konusmalar"] + k["bildiriler"]]
        diger = [dict(yil=olay[a]["yil"], ad=olay[a]["baslik"], url=etkinlik.L[lang]["on"] + a + "/", yer=olay[a]["etkinlik"]) for a in sorted(k["konusmalar"], key=lambda a: olay[a]["iso"], reverse=True) if a not in kart]
        ilgili = k.get("ilgili", [])
        alan = dict(tanitim=x["tanitim"], pdf=dict(ad=x["pdf"][0], url=x["pdf"][1]), sayi=dict(yayin=len(k["yayinlar"] + ilgili), konusma=len(k["konusmalar"])),
          giris_baslik=x["giris_baslik"], giris=x["giris"], bicimler=[dict(ad=a, var=b, yok=c) for a, b, c in x.get("bicimler", [])],
          ilgili=ilgili, konular=[dict(ad=o[lang]["title"], url=on + o["ad"][lang] + "/") for o in KONU if o is not k],
          **{a: x[a] for a in ("bicim_baslik", "bicim_var", "bicim_yok", "adim_baslik", "adimlar", "adim_not", "yayin_baslik", "ilgili_baslik", "konusma_baslik", "konusma_sayi", "diger_baslik") if a in x},
          sorular=[dict(soru=a, cevap=b, url=u, ad=c) for a, b, u, c in x["sorular"]],
          basla=[dict(etiket=a, url=u, ad=b, bilgi=c) for a, u, b, c in x["basla"]],
          yayinlar=k["yayinlar"], kartlar=kartlar, diger=diger)
        with open(os.path.join(d, "index.md"), "w", encoding="utf-8") as f:
            f.write(f"---\ntitle: {j(x['title'])}\ndescription: {j(x['description'])}\ntranslationKey: konu-{k['anahtar']}\ntype: konu\ndate: 2026-12-22\n"
                    "show_date: false\nreading_time: false\nshare: false\n" + "".join(f"{a}: {j(v)}\n" for a, v in alan.items()) + "---\n")
