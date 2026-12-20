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
      title: "Research"
      text: |-
        I work on social and political philosophy. Since my doctoral dissertation, most of my work has dealt with Axel Honneth's theory of recognition and with the Hegelian roots of critical theory. My writing on Machiavelli, Hobbes and Rousseau takes up the problems of legitimacy and freedom in modern political thought. Philosophy of technology and philosophy of childhood are two further fields I have been writing in since 2014.

        I spent twelve years (2012–2024) at the Department of Philosophy of Dokuz Eylül University, first as a research assistant and then as an assistant professor. I have been at Afyon Kocatepe University since 2024.
    design:
      columns: '1'
  - block: stats
    id: citations
    content:
      title: "Citations"
      text: "I keep track of the citations to my work myself. Figures as of December 2026."
      items:
        - statistic: "142"
          description: "Total citations"
          icon: hero/chat-bubble-left-right
        - statistic: "7"
          description: "h-index"
          icon: hero/chart-bar
        - statistic: "5"
          description: "i10-index"
          icon: hero/chart-bar-square
        - statistic: "19"
          description: "Cited works"
          icon: hero/document-text
    design:
      layout: compact
  - block: collection
    id: featured
    content:
      title: "Selected publications"
      filters:
        folders:
          - publications
        featured_only: true
    design:
      view: citation
  - block: collection
    content:
      title: "Recent publications"
      count: 6
      filters:
        folders:
          - publications
        tag: "Article"
      archive:
        enable: true
        text: "All publications"
        link: publications/
    design:
      view: citation
  - block: contact-info
    id: contact
    content:
      title: "Contact"
      visit_title: "Address"
      connect_title: "Profiles"
      address:
        lines:
          - "Department of Philosophy"
          - "Faculty of Science and Letters"
          - "Afyon Kocatepe University"
          - "Ahmet Necdet Sezer Campus, Gazlıgöl Yolu"
          - "03200 Afyonkarahisar, Türkiye"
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
