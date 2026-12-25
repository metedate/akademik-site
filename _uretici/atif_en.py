# Türkçe APA terimlerini İngilizce sayfa için çevirir (künyenin kendisi, başlıklar ve yayın adları olduğu gibi kalır)
import re
U = "A-ZÇĞİÖŞÜÂÎÛ"
ED1 = rf"[{U}]\.(?:[ -]?[{U}]\.)*"           # baş harfler: "M. H." / "N. E."
ONE = rf"{ED1} [^,&()]+?"
EDS = rf"((?:{ONE}(?:, | & ))*{ONE})"
def en(s):
    s = s.replace("[Yüksek lisans tezi, ", "[Master's thesis, ").replace("[Doktora tezi, ", "[Doctoral dissertation, ")
    s = s.replace("[Ön baskı]", "[Preprint]")
    s = s.replace("[Tez, ", "[Thesis, ").replace("(Tez No. ", "(Thesis No. ")
    s = re.sub(r"\((\d{4}), (\d{1,2}) Şubat\)", r"(\1, February \2)", s)
    def ed(m):
        eds = m.group(1)
        many = "&" in eds or ", " in eds
        return f"In {eds} ({'Eds.' if many else 'Ed.'}), "
    s = re.sub(EDS + r" \(Ed\.\), ", ed, s).replace(" In In ", " In ")
    if " içinde" in s and " In " not in s:
        # editörsüz: "Başlık. Kitap içinde." -> "Başlık. In Kitap."
        m = re.match(r"^(.*?\(\d{4}[^)]*\)\. (?:.*?[.?!] )?)(.*? içinde)", s)
        if m:
            s = s[:len(m.group(1))] + "In " + s[len(m.group(1)):]
    s = s.replace(" içinde (", " (").replace(" içinde.", ".")
    s = re.sub(r"\(Cilt (\d+), ss\. ", r"(Vol. \1, pp. ", s)
    s = re.sub(r"\(ss\. ", "(pp. ", s).replace("(2. baskı)", "(2nd ed.)")
    return s
