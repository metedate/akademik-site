# APA 7 künyesinde makale, bölüm, kitap ve tez başlıkları cümle düzeninde yazılır (yalnız "Atıf" penceresinde;
# sitenin öteki yerlerinde başlıkların kelime baş harfleri büyük kalır). Dergi adlarına uygulanmaz.
import re
# Özel adlar ve hep büyük başlayan sözcükler (kesme işaretinden önceki kök, küçük harfle)
OZEL = {x.lower(): x for x in """
WMDE Omelas AI Bauer Marx Plato Foucault Rousseau Istvan István Szabo Szabó Mefisto Mephisto Herbert Marcuse Alexis Tocqueville
Feyerabend Kurt Vonnegut Habermas Gadamer Axel Honneth Platon KLÜ Aydınlanma Berlin Isaiah Frankfurt Okulu İbn Haldun Ibn Khaldun
Pogge Rawls Niccolò Machiavelli Harvey Mansfield Hoover Kuhn Thomas Hegel Hegelian Leviathan Eros Thanatos Jean-Jacques Locke Hobbes
Türkiye ABD Prens Söylevler Enstitüsünü Institution
""".split()}
# Küçük kalmaması gereken çok sözcüklü adlar ve eser adları (olduğu gibi yazılır)
KALIP = ["On the Jewish Question", "Player Piano", "Bulut Atlası", "Cloud Atlas", "Hermeneutics of the Subject",
         "Öznenin Yorumbilgisi", "KLÜ Felsefe Ansiklopedisi", "The Prince", "The Discourses", "Hoover Enstitüsü", "Hoover Institution",
         "Frankfurt Okulu", "Aydınlanma", "Prens", "Söylevler", "Leviathan", "Mefisto",
         "Jean-Jacques", "Eleştirel Teori'de", "Weighted Meta-Decision Engine"]
ROMEN = re.compile(r"^[IVX]+$")
TR_HARF = re.compile(r"[çğışÇĞİŞ]")

def _kucuk(s, tr):
    if tr: s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()

def cumle(s, tr=None):
    """Başlığı cümle düzenine çevirir. tr: başlığın dili Türkçe mi."""
    if tr is None: tr = bool(TR_HARF.search(s))
    sakla = []
    def koy(m):
        sakla.append(m.group(0)); return f"\x00{len(sakla) - 1}\x00"
    for k in sorted(KALIP, key=len, reverse=True):
        s = re.sub(r"(?<!\w)" + re.escape(k) + r"(?=\W|\w*'|$)", koy, s)
    out, ilk = [], True
    for tok in re.split(r"(\s+)", s):
        if not tok or tok.isspace(): out.append(tok); continue
        if "\x00" in tok:
            out.append(tok)
        else:
            def parca(p, bas):
                m = re.match(r"^([\"“'‘(\[]*)(.*)$", p, re.S); on, kel = m.groups()
                if not kel: return p
                kok = re.split(r"['’.,:;?!\"”)\]]", kel, maxsplit=1)[0]
                if _kucuk(kok, tr) in OZEL or kok.lower() in OZEL: return p
                if (len(kok) > 1 and kok.isupper()) or ROMEN.match(kok): return p
                return on + (kel[0] + _kucuk(kel[1:], tr) if bas else _kucuk(kel, tr))
            out.append("-".join(parca(p, ilk and i == 0) for i, p in enumerate(tok.split("-"))))
        ilk = tok.rstrip("\"”'’)").endswith((":", "?", "!", "."))  and not re.search(r"\b(vs)\.$", tok)
    s = "".join(out)
    return re.sub("\x00(\\d+)\x00", lambda m: sakla[int(m.group(1))], s)
