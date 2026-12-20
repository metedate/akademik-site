---
title: ''
summary: ''
date: 2026-12-20
type: landing

sections:
  - block: resume-biography-3
    content:
      username: me
      text: ''
      headings:
        about: ''
        education: ''
        interests: ''
    design:
      background:
        gradient_mesh:
          enable: true
      name:
        size: md
      avatar:
        size: medium
        shape: circle
  - block: markdown
    id: research
    content:
      title: "Çalışmalarım"
      text: |-
        Toplum ve siyaset felsefesi üzerine çalışıyorum. Doktora tezimden bu yana en çok Axel Honneth'in tanınma kuramıyla ve eleştirel teorinin Hegel'e uzanan kökleriyle uğraşıyorum. Machiavelli, Hobbes ve Rousseau üzerine yazdıklarım modern siyaset düşüncesinin meşruiyet ve özgürlük sorunlarına bağlanır. Teknoloji felsefesi ve çocukluk felsefesi de 2014'ten beri yazdığım iki alan.

        Dokuz Eylül Üniversitesi Felsefe Bölümü'nde on iki yıl (2012–2024) araştırma görevlisi ve doktor öğretim üyesi olarak çalıştım. 2024'ten beri Afyon Kocatepe Üniversitesi Felsefe Bölümü'ndeyim.
    design:
      columns: '1'
  - block: stats
    id: citations
    content:
      title: "Atıflar"
      text: "Yayınlarıma gelen atıfları kendim izliyorum. Sayılar Aralık 2026 itibarıyladır."
      items:
        - statistic: "142"
          description: "Toplam atıf"
          icon: hero/chat-bubble-left-right
        - statistic: "7"
          description: "h-indeksi"
          icon: hero/chart-bar
        - statistic: "5"
          description: "i10-indeksi"
          icon: hero/chart-bar-square
        - statistic: "19"
          description: "Atıf alan yayın"
          icon: hero/document-text
    design:
      layout: compact
  - block: collection
    id: featured
    content:
      title: "Öne çıkan yayınlar"
      filters:
        folders:
          - yayinlar
        featured_only: true
    design:
      view: citation
  - block: collection
    content:
      title: "Son yayınlar"
      count: 6
      filters:
        folders:
          - yayinlar
        tag: "Makale"
      archive:
        enable: true
        text: "Tüm yayınlar"
        link: yayinlar/
    design:
      view: citation
  - block: contact-info
    id: iletisim
    content:
      title: "İletişim"
      visit_title: "Adres"
      connect_title: "Bağlantılar"
      address:
        lines:
          - "Afyon Kocatepe Üniversitesi"
          - "Fen-Edebiyat Fakültesi, Felsefe Bölümü"
          - "Ahmet Necdet Sezer Kampüsü, Eğitim Binası 2"
          - "Gazlıgöl Yolu, 03200 Afyonkarahisar"
      email: mariturk@aku.edu.tr
      social:
        - icon: academicons/orcid
          url: https://orcid.org/0000-0003-3773-9610
        - icon: academicons/google-scholar
          url: https://scholar.google.com/citations?user=y1ERKLUAAAAJ
        - icon: academicons/philpapers
          url: https://philpeople.org/profiles/mete-han-ariturk
        - icon: academicons/academia
          url: https://afyonkocatepe.academia.edu/metehanariturk
        - icon: academicons/researcherid
          url: https://www.webofscience.com/wos/author/record/R-9282-2018
        - icon: academicons/scopus
          url: https://www.scopus.com/authid/detail.uri?authorId=57194588795
      show_form: false
---
