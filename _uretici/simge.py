# Akademik Faaliyetler'deki tez, görev ve yurt dışı satırlarının simgeleri (Lucide çizimleri, ISC lisansı).
# Görünümü assets/css/custom.css içindeki .cit-tur kuralları verir, Atıflar sayfası da aynı kuralları kullanır.
# Hepsi tek renktir, sayfanın vurgu mavisi (Mete, 26 Aralık 2026). Yalnız Atıflar'dakiler istatistik halkasıyla uyumlu renklidir.
CIZIM = {
    'tez': '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',  # graduation-cap
    'bildiri': '<g fill="currentColor" stroke="none"><circle cx="12" cy="4" r="3.3"/><path d="M6.4 12.6v-.4a4.2 4.2 0 0 1 3.8-4L12 10l1.8-1.8a4.2 4.2 0 0 1 3.8 4v.4z"/><path d="M3.6 13.7h16.8a.6.6 0 0 1 .6.75l-.7 2.6a.6.6 0 0 1-.6.45h-.9V23h-1.5v-6.8H6.7V23H5.2v-5.5h-.9a.6.6 0 0 1-.6-.45l-.7-2.6a.6.6 0 0 1 .6-.75z"/><path d="M8.6 18.2h6.8v1.3H8.6zM8.6 21.3h6.8v1.3H8.6z"/></g>',  # kürsüde konuşan biri (kendi çizimimiz)
    'arastirma': '<path d="M6 20a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2"/><path d="M8 18V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v14"/><path d="M10 20h4"/><circle cx="16" cy="20" r="2"/><circle cx="8" cy="20" r="2"/>',  # luggage
    'dekan': '<path d="M10 18v-7"/><path d="M11.119 2.205a2 2 0 0 1 1.762 0l7.84 3.846A.5.5 0 0 1 20.5 7h-17a.5.5 0 0 1-.22-.949z"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M3 22h18"/><path d="M6 18v-7"/>',  # landmark
    'kurul': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><path d="M16 3.128a4 4 0 0 1 0 7.744"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><circle cx="9" cy="7" r="4"/>',  # users
    'duzenleme': '<path d="M8 2v3"/><path d="M16 2v3"/><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="m9 15 2 2 4-4"/>',  # calendar-check
    'bologna': '<path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"/><path d="m16 9-5.5 5.5L8 12"/>',  # badge-check
    'erasmus': '<path d="M21.54 15H17a2 2 0 0 0-2 2v4.54"/><path d="M7 3.34V5a3 3 0 0 0 3 3 2 2 0 0 1 2 2c0 1.1.9 2 2 2a2 2 0 0 0 2-2c0-1.1.9-2 2-2h3.17"/><path d="M11 21.95V18a2 2 0 0 0-2-2 2 2 0 0 1-2-2v-1a2 2 0 0 0-2-2H2.05"/><circle cx="12" cy="12" r="10"/>',  # earth
    'yayin': '<path d="M15 18h-5"/><path d="M18 14h-8"/><path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-4 0v-9a2 2 0 0 1 2-2h2"/><rect width="8" height="4" x="10" y="6" rx="1"/>',  # newspaper
}
# Satır bu sözlerden biriyle başlar (TR, EN)
GOREVLER = [
    ("dekan", "Dekan Yardımcısı", "Vice Dean"),
    ("kurul", "Fakülte Yönetim Kurulu Üyesi", "Member of the Faculty Executive Board"),
    ("duzenleme", "Düzenleme Kurulu Üyesi", "Organising Committee Member"),
    ("bologna", "Bologna Koordinatörü", "Bologna Coordinator"),
    ("erasmus", "Erasmus Koordinatörü", "Erasmus Coordinator"),
    ("yayin", "Yayın Kurulu Üyesi", "Editorial Board Member"),
    ("bildiri", "Bildiri Sunumu", "Paper Presentation"),
    ("arastirma", "Misafir Araştırmacı", "Visiting Scholar"),
]
def simge(ad):
    return f'<span class="cit-tur" aria-hidden="true"><svg viewBox="0 0 24 24">{CIZIM[ad]}</svg></span>'
def simgeli(satir):
    """Görev satırının başına simgesini koyar. Simgesi olmayan yeni bir görev derlemeyi durdurur."""
    for ad, *baslar in GOREVLER:
        if satir.startswith(tuple(baslar)):
            return simge(ad) + satir
    raise SystemExit(f"simge.py: bu satırın simgesi yok, GOREVLER listesine ekle: {satir}")
