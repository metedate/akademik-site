"""Sinema seçkisini denetle. İsteğe bağlı özel IMDb dökümüyle varsayılan olarak farkları göster."""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sinema"

def oku(dosya):
    def benzersiz(ciftler):
        veri = dict(ciftler)
        kontrol(len(veri) == len(ciftler), f"Yinelenen JSON anahtarı {dosya}")
        return veri
    return json.loads((DATA / (dosya + ".json")).read_text(encoding="utf-8"),
                      object_pairs_hook=benzersiz)


def kontrol(kosul, mesaj):
    if not kosul:
        raise ValueError(mesaj)


def secim(dosya):
    with dosya.open(encoding="utf-8-sig", newline="") as kaynak:
        okuyucu = csv.DictReader(kaynak)
        alanlar = {"Const", "Title Type", "Your Rating", "Genres"}
        eksik = alanlar.difference(okuyucu.fieldnames or [])
        kontrol(not eksik, f"Eksik CSV alanları {sorted(eksik)}")
        alinan, tumu, dagilim = {}, set(), Counter()
        for satir in okuyucu:
            kimlik = satir["Const"].strip()
            kontrol(re.fullmatch(r"tt[0-9]+", kimlik) and kimlik not in tumu,
                    f"Geçersiz veya tekrarlanan kimlik, satır {okuyucu.line_num}")
            tumu.add(kimlik)
            puan = int(satir["Your Rating"])
            kontrol(1 <= puan <= 10, f"Geçersiz puan {kimlik}")
            dagilim[str(puan)] += 1
            if satir["Title Type"].strip() != "Movie" or puan < 8:
                continue
            turler = {tur.strip() for tur in satir["Genres"].split(",")}
            kontrol(any(turler), f"Türü inceleyin {kimlik}")
            if "Animation" not in turler:
                alinan[kimlik] = puan
    kontrol(tumu, "Boş döküm")
    return alinan, len(tumu), {str(i): dagilim[str(i)] for i in range(1, 11)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?", help="Depo dışındaki IMDb puan dökümü")
    parser.add_argument("--eksikler", action="store_true", help="Eksik özet ve adları kimlikle listele")
    parser.add_argument("--puanlari-uygula", action="store_true",
                        help="Yalnızca aynı seçki içindeki 8, 9, 10 puanlarını güncelle")
    args = parser.parse_args()
    if args.puanlari_uygula and not args.csv:
        parser.error("Güncel CSV gerekli")
    arsiv = oku("arsiv")
    filmler, adlar = oku("filmler"), oku("duzeltmeler")
    tr, en = oku("ozet_tr"), oku("ozet_en")
    kontrol(filmler.keys() == adlar.keys(), "Düzeltme ve film kimliklerini eşleştirin")
    kontrol(tr.keys() == en.keys() and tr.keys() <= filmler.keys(), "Özet kimliklerini eşleştirin")
    puanlar = {}
    for kod, film in filmler.items():
        kontrol(not (adlar[kod].keys() - {"ad", "tr", "en", "turkceFilm", "yonetmen", "tur"}),
                f"Düzeltme alanı {kod}")
        bilgi = {**film, **adlar[kod]}
        if args.eksikler:
            if kod not in tr:
                print("Özet", kod, bilgi["ad"])
            if not bilgi.get("tr"):
                print("Türkçe ad", kod, bilgi["ad"])
            if kod not in arsiv.get("afisler", []):
                print("Afiş", kod, bilgi["ad"], "→ sinema_afis.py")
        kontrol(re.fullmatch(r"tt[0-9]+", kod) and kod not in puanlar, f"Kimlik {kod}")
        kontrol(film["puan"] in (8, 9, 10), f"Puan {kod}")
        kontrol(film["tur"] and "Animation" not in film["tur"], f"Tür {kod}")
        kontrol(film["ad"].strip() and film["yil"] and film["yonetmen"], f"Künye {kod}")
        kontrol(isinstance(film.get("imdbSira"), (int, float)), f"IMDb sırası {kod}")
        puanlar[kod] = film["puan"]
    kontrol(puanlar, "Film seçkisi boş")
    for kod in tr:
        kontrol(tr[kod].strip() and en[kod].strip(), f"Eksik özet {kod}")
    toplam = sum(arsiv["oylar"].values())
    dagilim = arsiv["puanlar"]
    kontrol(set(dagilim) == {str(i) for i in range(1, 11)} and
            all(type(n) is int and n >= 0 for n in dagilim.values()) and
            sum(dagilim.values()) == toplam, "Puan dağılımı eksik veya hatalı")
    print(f"{len(puanlar)} film · {len(tr)} iki dilli özet · {toplam} oy")
    print("Dağılım", dict(sorted(Counter(puanlar.values()).items(), reverse=True)))
    if not args.csv:
        return 0
    yeni, adet, guncel = secim(args.csv)
    if guncel != dagilim:
        print("Yeni dağılım", guncel)
    fark = sorted(k for k in puanlar.keys() | yeni.keys() if puanlar.get(k) != yeni.get(k))
    for kod in fark:
        print(f"{kod}   {puanlar.get(kod, '–')} → {yeni.get(kod, '–')}")
    print(f"Seçkide {len(fark)} fark · toplam oy {toplam} → {adet}")
    if args.puanlari_uygula:
        kontrol(yeni.keys() == puanlar.keys() and toplam == adet,
                "Seçki veya toplam değişti. Eklenen ve çıkan kayıtları elle inceleyin. Dosya yazılmadı.")
        if fark:
            for kod in fark:
                filmler[kod]["puan"] = yeni[kod]
            satirlar = [f'  "{kod}": ' + json.dumps(filmler[kod], separators=(",", ":"), ensure_ascii=False)
                        for kod in sorted(filmler)]
            hedef = DATA / "filmler.json"
            gecici = hedef.with_suffix(".tmp")
            gecici.write_text("{\n" + ",\n".join(satirlar) + "\n}\n", encoding="utf-8")
            gecici.replace(hedef)
            print(f"{len(fark)} puan güncellendi. Döküm tarihini arsiv.json içinde kontrol edin.")
        if guncel != dagilim:
            arsiv["puanlar"] = guncel
            hedef = DATA / "arsiv.json"
            gecici = hedef.with_suffix(".tmp")
            gecici.write_text(json.dumps(arsiv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            gecici.replace(hedef)
            print("Puan dağılımı güncellendi. Döküm tarihini kontrol edin.")
        return 0
    return 1 if fark or toplam != adet or guncel != dagilim else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError, csv.Error) as hata:
        sys.exit(f"Denetim durdu. {hata}")
