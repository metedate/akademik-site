---
description: "Doç. Dr. Mete Han Arıtürk, Afyon Kocatepe Üniversitesi Felsefe Bölümü. Toplum ve siyaset felsefesi, eleştirel teori, teknoloji ve çocukluk felsefesi."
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
  - block: stats
    id: citations
    content:
      title: "Atıflar"
      text: "Sayılar Aralık 2026 itibarıyladır."
      items:
        - statistic: "142"
          description: "Toplam Atıf"
          icon: hero/chat-bubble-left-right
        - statistic: "7"
          description: "h-indeksi"
          icon: hero/chart-bar
        - statistic: "5"
          description: "i10-indeksi"
          icon: hero/chart-bar-square
        - statistic: "19"
          description: "Atıf Alan Yayın"
          icon: hero/document-text
    design:
      layout: compact
  - block: collection
    id: yayinlar
    content:
      title: "Son Yayınlar"
      count: 8
      filters:
        folders:
          - yayinlar
        tags:
          - "Makale"
          - "Kitap Bölümü"
      archive:
        enable: true
        text: "Tüm Yayınlar"
        link: yayinlar/
    design:
      view: citation
---
