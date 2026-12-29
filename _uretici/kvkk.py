# KVKK aydınlatma metni (TR: /kvkk/, EN: /en/privacy/). iletisim.py çağırır.
# Formların topladığı bilgi, gönderim hizmeti ya da çerezler değişirse bu metin de güncellenmeli
# (functions/api/mesaj.js, functions/api/kod.js, functions/index.js).
import os, re
from ayar import NOTLAR_ACIK
TR = """---
show_date: false
reading_time: false
share: false
description: "metehanariturk.com'da hangi kişisel verilerin neden işlendiğini, nereye aktarıldığını ve haklarınızı anlatan KVKK aydınlatma metni."
translationKey: gizlilik
title: "KVKK Aydınlatma Metni"
date: 2026-12-29
---

Bu metin, metehanariturk.com'u ziyaret ettiğinizde ya da sitedeki formları doldurduğunuzda hangi kişisel verilerinizi neden işlediğimi anlatır. 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun (KVKK) 10. maddesi uyarınca hazırlanmıştır.

## Veri Sorumlusu

Mete Han Arıtürk  
Afyon Kocatepe Üniversitesi  
Ahmet Necdet Sezer Kampüsü  
Fen-Edebiyat Fakültesi, Felsefe Bölümü, Ofis 227  
Gazlıgöl Yolu, 03200 Afyonkarahisar

## İşlenen Veriler

### İletişim Formu

Size yanıt verebilmek için adınızı, e-posta adresinizi, mesajınızın konusunu ve metnini alıyorum. Mesajla birlikte hangi ülkeden yazdığınız da iletilir. Mesajınız sitede saklanmaz, üniversite e-posta kutuma gelir ve yazışma için gerekli olduğu sürece orada kalır.

### Ders Notları

Notlar yalnız AKÜ öğrencilerine açık olduğu için okul e-posta adresinizi istiyorum ve bu adrese bir doğrulama kodu gönderiyorum. Adresiniz sitede saklanmaz. Adres ve kod, yeniden yazmanız gerekmesin diye yalnız kendi tarayıcınızda, sekmeyi kapatana kadar durur.

### Site Ziyareti

Site Cloudflare üzerinden yayımlanır. Cloudflare, sayfaları size ulaştırmak ve siteyi korumak için IP adresinizi işler. Ziyaret sayılarını çerez kullanmayan Cloudflare Web Analytics ile ölçüyorum. Yazı tipleri sitenin kendi sunucusundan gelir. İletişim sayfasındaki harita Google Haritalar'dan yüklenir. O sayfayı açtığınızda IP adresiniz Google'a ulaşır ve harita kendi çerezlerini kullanabilir. Bazı yazılardaki YouTube ve X videoları ancak oynat düğmesine bastığınızda yüklenir. O zaman IP adresiniz Google'a ya da X'e ulaşır ve bu şirketler kendi çerezlerini kullanabilir.

### Çerezler

Sitenin reklam ya da izleme çerezi yoktur. Site içinden Türkçe ana sayfaya geçtiğinizde dil tercihinizi bir yıl hatırlayan "dil" adlı bir çerez kaydedilir. Açık ya da koyu görünüm tercihiniz de tarayıcınızda tutulur.

## Toplama Yöntemi ve Hukuki Sebep

Verileriniz, doldurduğunuz formlar ve siteyi ziyaretiniz yoluyla elektronik ortamda toplanır. Mesajınızı yanıtlamak, ders notlarını yalnız öğrencilere açmak ve siteyi güvenli biçimde yayımlamak için KVKK'nın 5. maddesinin 2. fıkrasının (f) bendine, yani meşru menfaate dayanarak işlenir.

## Verilerin Aktarımı

Form mesajları ve doğrulama kodları Resend adlı e-posta hizmetiyle gönderilir. Resend gönderdiği e-postaların kaydını bir süre kendi sisteminde tutabilir. Resend, Cloudflare ve Google yurt dışında da sunucu kullandığından verileriniz bu hizmetler aracılığıyla yurt dışına aktarılabilir. Yasal bir zorunluluk olmadıkça verilerinizi başka kimseyle paylaşmam, reklam için de kullanmam.

## Haklarınız

KVKK'nın 11. maddesine göre şu haklara sahipsiniz:

- Verilerinizin işlenip işlenmediğini öğrenmek ve işlenmişse bilgi almak
- Verilerinizin hangi amaçla işlendiğini ve bu amaca uygun kullanılıp kullanılmadığını öğrenmek
- Verilerinizin yurt içinde ya da yurt dışında kimlere aktarıldığını bilmek
- Eksik ya da yanlış verilerin düzeltilmesini, koşulları varsa verilerin silinmesini ya da yok edilmesini ve bunun verilerin aktarıldığı kişilere bildirilmesini istemek
- Yalnız otomatik sistemlerle yapılan bir analiz sonucunda aleyhinize çıkan bir sonuca itiraz etmek
- Verilerinizin kanuna aykırı işlenmesi yüzünden uğradığınız zararın giderilmesini istemek

Başvurunuzu [iletişim formundan](/iletisim/) ya da yukarıdaki adrese yazarak yapabilirsiniz. En geç otuz gün içinde ücretsiz olarak yanıtlarım. Yanıtımı yeterli bulmazsanız Kişisel Verileri Koruma Kurulu'na şikâyette bulunabilirsiniz.

Son güncelleme: 27 Aralık 2026
"""
EN = """---
show_date: false
reading_time: false
share: false
description: "Privacy notice for metehanariturk.com: which personal data the site processes, why, where it goes, and your rights."
translationKey: gizlilik
title: "Privacy Notice"
date: 2026-12-29
---

This notice explains which personal data I process when you visit metehanariturk.com or fill in one of its forms, and why. It is given under Article 10 of the Turkish Personal Data Protection Law No. 6698 (KVKK).

## Data Controller

Mete Han Arıtürk  
Afyon Kocatepe University  
Ahmet Necdet Sezer Campus  
Faculty of Science and Letters, Department of Philosophy, Office 227  
Gazlıgöl Yolu, 03200 Afyonkarahisar, Türkiye

## Data Processed

### Contact Form

I ask for your name, your e-mail address, and the subject and text of your message so that I can reply to you. The country you are writing from is sent with the message. The site does not store your message. It arrives in my university mailbox and stays there for as long as our correspondence requires.

### Lecture Notes

The notes are open to AKÜ students only, so I ask for your university e-mail address and send a verification code to it. The site does not store the address. Your own browser keeps the address and the code until you close the tab, so that you do not have to type them again.

### Visiting the Site

The site is published through Cloudflare, which processes your IP address in order to deliver the pages and protect the site. I count visits with Cloudflare Web Analytics, which does not use cookies. Fonts are served from the site itself. The map on the Contact page is loaded from Google Maps. When you open that page, Google receives your IP address and the map may use its own cookies. YouTube and X videos in some posts are loaded only when you press play. Google or X then receives your IP address and may use its own cookies.

### Cookies

The site has no advertising or tracking cookies. If you move to the Turkish home page from within the site, a cookie named "dil" remembers your language choice for one year. Your choice of light or dark mode is also kept in your browser.

## Collection and Legal Basis

Your data is collected electronically, through the forms you fill in and your visit to the site. I process it on the basis of legitimate interest (Article 5(2)(f) of the KVKK) to answer your message, to open the lecture notes to students only, and to publish the site securely.

## Transfer of Data

Messages from the form and verification codes are sent through an e-mail service called Resend, which may keep a record of the e-mails it sends for some time. Resend, Cloudflare and Google also use servers outside Türkiye, so your data may be transferred abroad through these services. I do not share your data with anyone else unless the law requires it, and I do not use it for advertising.

## Your Rights

Article 11 of the KVKK gives you the right:

- to learn whether your data is processed and, if it is, to ask for information about it
- to learn the purpose of the processing and whether your data is used for that purpose
- to know to whom your data has been transferred, in Türkiye or abroad
- to have incomplete or incorrect data corrected, to have data erased or destroyed where the conditions are met, and to have those who received the data told of this
- to object to a result against you that comes solely from automated analysis
- to claim compensation if you suffer damage because your data was processed unlawfully

You can apply through the [contact form](/en/contact/) or by writing to the address above. I will reply free of charge within thirty days at the latest. If you are not satisfied with my reply, you may file a complaint with the Turkish Personal Data Protection Board (Kişisel Verileri Koruma Kurulu).

Last updated: 27 December 2026
"""
def notsuz(s):
    """Ders notları kapalıyken metinden o bölümü ve onu anan sözleri çıkarır."""
    for a, b in ((r"### (Ders Notları|Lecture Notes)\n\n.*?\n\n(?=### )", ""), (r"yanıtlamak, ders notlarını yalnız öğrencilere açmak ve", "yanıtlamak ve"),
                 (r"Form mesajları ve doğrulama kodları Resend adlı", "Form mesajları Resend adlı"), (r"answer your message, to open the lecture notes to students only, and to publish", "answer your message and to publish"),
                 (r"Messages from the form and verification codes are sent", "Messages from the form are sent")):
        s = re.sub(a, b, s, flags=re.S)
    assert not re.search("ders not|lecture note|doğrulama kod|verification code", s, re.I)
    return s
def yaz(site):
    for rel, s in (("tr/kvkk", TR), ("en/privacy", EN)):
        d = os.path.join(site, "content", rel); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.md"), "w", encoding="utf-8").write(s if NOTLAR_ACIK else notsuz(s))
