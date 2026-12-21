# Atıf künyelerinde başlık ve kitap adlarının kelime baş harflerini büyütür (bağlaç ve kısa edatlar küçük kalır)
import re
KUCUK = {"ve", "ile", "veya", "ya", "da", "de", "ki", "mi", "ya da",
         "and", "or", "nor", "but", "of", "the", "a", "an", "in", "on", "at", "to", "for", "by", "with", "as", "vs", "vs.", "from", "into",
         "von", "van", "du", "des", "do", "da", "dos", "em", "via", "в", "и", "на", "с", "к", "о", "dan", "pada", "dalam", "di", "und", "der", "die", "das", "et", "la", "le", "les", "y", "el", "e", "o"}
TR = re.compile(r"[çğıöşüÇĞİÖŞÜâîû]")
def _up(w, tr):
    for i, ch in enumerate(w):
        if ch.isdigit():
            return w
        if ch.isalpha():
            if not ch.islower():
                return w
            u = "İ" if (ch == "i" and tr) else ("I" if ch == "ı" else ch.upper())
            return w[:i] + u + w[i+1:]
    return w
def tc(s):
    tr = bool(TR.search(s))
    out, first = [], True
    for tok in re.split(r"(\s+)", s):
        if not tok or tok.isspace():
            out.append(tok); continue
        core = tok.strip("“”\"'‘’()[]").lower()
        if not first and core in KUCUK:
            out.append(tok)
        else:
            out.append("/".join("-".join(_up(p, tr) for p in q.split("-")) for q in tok.split("/")))
        first = tok.endswith((":", "?", "!", "—", "–")) or tok in ("–", "—")
    return "".join(out)
BAS = re.compile(r"^(.*?\(\d{4}[^)]*\)\. )")
def kunye(s):
    w = re.match(r"^([^,()]+?)(\. \(\d{4})", s)
    if w:   # yazarsız kayıt (ör. Vikipedi): başlık başta
        return tc(w.group(1)) + s[w.end(1):]
    m = BAS.match(s)
    if not m:
        return s
    i = m.end()
    rest = s[i:]
    END = re.compile(r" \(Tez No\.| \[|(?<![ .][A-ZÇĞİÖŞÜ])[.?!](?= [A-ZÇĞİÖŞÜ0-9(“\"])")
    j, pos = len(rest), 0
    while True:
        e = END.search(rest, pos)
        if not e:
            break
        j = e.start()
        if rest[j] == "?":   # art arda soru cümleleri başlığın parçası olabilir
            n = END.search(rest, j + 1)
            if n and rest[n.start()] == "?":
                pos = j + 1; j = len(rest); continue
        break
    s = s[:i] + tc(rest[:j]) + rest[j:]
    # kitap adı: "(Ed.), Kitap içinde" / "(Ed.), Kitap (ss."
    s = re.sub(r"(\((?:Ed|Eds|Ed\. ve Çev|Haz)\.\), )(.+?)(?= içinde| \((?:ss|pp|Cilt|Vol)\.)",
               lambda m: m.group(1) + tc(m.group(2)), s)
    return s
