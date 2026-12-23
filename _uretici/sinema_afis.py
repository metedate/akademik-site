"""Eksik film afişlerini indirir, 400 piksel WebP yapar ve arsiv.json'daki afisler listesini yeniler.
Kullanım: python3 -I _uretici/sinema_afis.py   (Pillow ve curl gerekir; var olan afişe dokunmaz)
Bir afişi değiştirmek için static/sinema/afis/tt….webp dosyasını sil ve yeniden çalıştır ya da kendi görselini aynı adla koy."""
import io, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

KOK = Path(__file__).resolve().parents[1]
AFIS, ARSIV = KOK / "static/sinema/afis", KOK / "data/sinema/arsiv.json"

def al(kod):
    hedef = AFIS / f"{kod}.webp"
    if hedef.exists(): return None
    try:
        ham = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "20", f"https://images.metahub.space/poster/medium/{kod}/img"],
                             capture_output=True, check=True).stdout
        im = Image.open(io.BytesIO(ham)).convert("RGB")
        im.thumbnail((400, 640), Image.LANCZOS)
        im.save(hedef, "WEBP", quality=80, method=6)
    except Exception as hata:
        return f"{kod}: {type(hata).__name__}"

AFIS.mkdir(parents=True, exist_ok=True)
filmler = json.loads((KOK / "data/sinema/filmler.json").read_text(encoding="utf-8"))
with ThreadPoolExecutor(8) as havuz:
    sorun = [s for s in havuz.map(al, filmler) if s]
arsiv = json.loads(ARSIV.read_text(encoding="utf-8"))
arsiv["afisler"] = sorted(k for k in filmler if (AFIS / f"{k}.webp").exists())
ARSIV.write_text(json.dumps(arsiv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(arsiv['afisler'])}/{len(filmler)} afiş sitede")
fazla = sorted(p.stem for p in AFIS.glob("*.webp") if p.stem not in filmler)
if fazla: print("Seçkide olmayan afişler:", *fazla)
if sorun: sys.exit("İndirilemeyen: " + ", ".join(sorun))
