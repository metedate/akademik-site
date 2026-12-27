// Sinema sayfası. Veri ve özetler Hugo şablonundan gelir.
(() => {
  'use strict';
  const container = document.querySelector('[data-cinema]');
  const $ = (s) => container.querySelector(s);
  const {
    arsiv: archive,
    filmler,
    duzeltmeler,
    ozet_tr,
    ozet_en,
  } = JSON.parse($('#films').textContent);
  // Günlük döküm ve editoryal değişiklikler yalnızca IMDb kimliğiyle birleşir.
  const films = Object.entries(filmler).map(([id, data]) => {
    const f = { ...data, ...duzeltmeler[id] };
    return {
      id,
      o: f.ad,
      tr: f.tr || '',
      en: f.en,
      local: f.turkceFilm,
      d: f.yonetmen.join(', '),
      g: f.tur,
      y: String(f.yil),
      m: f.sure,
      s: f.puan,
      rank: f.imdbSira,
      notes: [ozet_tr[id], ozet_en[id]],
    };
  });
  const dlg = $('dialog'),
    grid = $('#grid'),
    search = $('#q');
  const dict = new Map(films.map((f) => [f.id, f]));
  const en = container.lang === 'en';
  let film = null,
    trigger = null,
    dialogEnglish = en;
  const t = (tr, eng) => (en ? eng : tr);
  function norm(v) {
    return v
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/ı/g, 'i')
      .replace(/[’']/g, '')
      .replace(/[^\p{L}\p{N}]+/gu, ' ')
      .trim();
  }
  const collator = new Intl.Collator('tr', {
    numeric: true,
    sensitivity: 'base',
    ignorePunctuation: false,
  });
  const sortSelect = $('#order');
  const choices = [
    ['random', 'Karışık', 'Shuffle'],
    ['az', 'Özgün ad (A–Z)', 'Original title (A–Z)'],
    ['latest', 'En yeni', 'Newest first'],
    ['oldest', 'En eski', 'Oldest first'],
    ['average', 'IMDb ortalaması', 'IMDb rating'],
  ];
  function orderLabels() {
    const key = sortSelect.value || 'random';
    label(sortSelect, t('Filmleri sırala', 'Sort films'));
    sortSelect.replaceChildren(
      ...choices.map(([code, tr, eng]) => {
        const o = span(t(tr, eng), '', 'option');
        o.value = code;
        return o;
      }),
    );
    sortSelect.value = key;
    const el = $('#orderNote');
    el.hidden = key !== 'average';
    el.textContent =
      t('IMDb ortalaması yüksekten düşüğe', 'IMDb rating, highest first') +
      ' · ' +
      new Intl.DateTimeFormat(t('tr-TR', 'en-GB'), { dateStyle: 'long', timeZone: 'UTC' }).format(
        new Date(archive.veriTarihi),
      );
    sortSelect.title = t('Filmleri sırala', 'Sort films');
  }
  function shuffleAtStart() {
    for (let i = films.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [films[i], films[j]] = [films[j], films[i]];
    }
    try {
      const key = 'mha-cinema-first';
      if (films.length > 1 && sessionStorage.getItem(key) === films[0].id) {
        const j = 1 + Math.floor(Math.random() * (films.length - 1));
        [films[0], films[j]] = [films[j], films[0]];
      }
      if (films.length) sessionStorage.setItem(key, films[0].id);
    } catch (e) {}
  }
  shuffleAtStart();
  function sorted(list) {
    const titleOrder = (a, b) =>
      collator.compare(a.o, b.o) || Number(a.y) - Number(b.y) || a.id.localeCompare(b.id);
    const comparators = {
      az: titleOrder,
      latest: (a, b) => b.y - a.y,
      oldest: (a, b) => a.y - b.y,
      average: (a, b) => a.rank - b.rank,
    };
    const comparator = comparators[sortSelect.value];
    return comparator ? list.sort((a, b) => comparator(a, b) || titleOrder(a, b)) : list;
  }
  sortSelect.onchange = () => {
    const key = sortSelect.value;
    $('#orderNote').hidden = key !== 'average';
    render();
  };

  const more = $('#more'),
    pageSize = 30;
  let matches = [],
    shown = 0,
    observer = null;

  const archiveCounts = archive.oylar;
  const genreNames = {
    Drama: 'Dram',
    Thriller: 'Gerilim',
    Comedy: 'Komedi',
    Crime: 'Suç',
    Romance: 'Romantik',
    Biography: 'Biyografi',
    Action: 'Aksiyon',
    Mystery: 'Gizem',
    Adventure: 'Macera',
    'Sci-Fi': 'Bilim kurgu',
    History: 'Tarih',
    War: 'Savaş',
    Fantasy: 'Fantastik',
    Music: 'Müzik',
    Documentary: 'Belgesel',
    Western: 'Western',
    Sport: 'Spor',
    Horror: 'Korku',
    Family: 'Aile',
    Musical: 'Müzikal',
    News: 'Haber',
  };
  for (const f of films) {
    f.index = norm([f.o, f.tr, f.en, f.d, f.y, ...f.g, ...f.g.map((g) => genreNames[g])].join(' '));
  }
  const genreLabel = (name) => (en ? name : genreNames[name] || name);
  const countBy = (values) => {
    const map = new Map();
    for (const name of values) map.set(name, (map.get(name) || 0) + 1);
    return [...map].sort((a, b) => b[1] - a[1] || collator.compare(a[0], b[0]));
  };
  const genres = countBy(films.flatMap((f) => f.g)),
    directors = countBy(films.flatMap((f) => f.d.split(', ')));
  const palette = ['#76a9f3', '#f5b452', '#6bd29b', '#e88bbd', '#ada1f6'];
  const total = (arr) => arr.reduce((s, v) => s + v, 0);
  const types = [archiveCounts.films, archiveCounts.series, archiveCounts.rest],
    topGenres = genres.slice(0, 4),
    tags = total(genres.map((g) => g[1]));
  const weights = [
    types,
    [...topGenres.map((g) => g[1]), total(genres.slice(4).map((g) => g[1]))],
    [1, 2, 3, 5].map(
      (v, k) => directors.filter(([name, n]) => n >= v && n < [2, 3, 5, Infinity][k]).length,
    ),
  ];
  const totals = [total(types), genres.length, directors.length];
  const fmt = (x) => x.toLocaleString(t('tr-TR', 'en-GB'));
  const statButtons = [...container.querySelectorAll('.metric')];
  let statsVisible = true,
    expanded = -1,
    pick = null;
  function ringGraphic(values) {
    const sum = total(values);
    let start = 0;
    return (
      'conic-gradient(' +
      values
        .map((n, i) => {
          const left = start;
          start += n;
          return palette[i] + ' ' + (left / sum) * 100 + '% ' + (start / sum) * 100 + '%';
        })
        .join(',') +
      ')'
    );
  }
  function ratingBreakdown(panel, legend) {
    const scores = Array.from({ length: 10 }, (_, i) => archive.puanlar[i + 1]);
    const peak = Math.max(...scores);
    const section = span('', 'ratingLayout', 'div');
    const intro = span('', 'ratingOverview', 'div');
    intro.append(
      panel.querySelector('h2'),
      legend,
      span(
        t(
          'Burada IMDb’de puan verdiğim ' +
            fmt(total(scores)) +
            ' eserin tamamı yer alıyor. Diğer eserler arasında kısa filmler, dizi bölümleri, televizyon filmleri ve oyunlar da var.',
          'These figures cover all ' +
            fmt(total(scores)) +
            ' titles I’ve rated on IMDb. Other titles include shorts, individual episodes, TV films and games.',
        ),
        '',
        'p',
      ),
      span(
        t(
          'Aşağıdaki seçkide ise animasyonlar hariç, 8 ve üzeri puan verdiğim ' +
            fmt(films.length) +
            ' film var.',
          'The collection below features ' +
            fmt(films.length) +
            ' films I’ve rated 8 or higher, excluding animation.',
        ),
        '',
        'p',
      ),
    );
    const rows = span('', 'ratingRows', 'ul');
    const title = span(t('Puan dağılımı', 'Rating distribution'), '', 'h3');
    title.id = 'ratingTitle';
    rows.setAttribute('aria-labelledby', title.id);
    scores.forEach((count, i) => {
      const row = span('', count === peak ? 'mostRated' : '', 'li');
      const track = span('', 'ratingTrack');
      track.setAttribute('aria-hidden', 'true');
      const bar = span('', 'ratingFill');
      bar.style.width = (peak ? (count * 100) / peak : 0) + '%';
      track.append(bar);
      const score = i + 1 + t(' puan', '/10');
      const titles = fmt(count) + t(' eser', count === 1 ? ' title' : ' titles');
      row.append(span(score, 'ratingLabel'), track, span(titles, 'ratingCount'));
      rows.append(row);
    });
    const chart = span('', 'ratingChart', 'div');
    chart.append(title, rows);
    section.append(intro, chart);
    panel.replaceChildren(section);
  }
  function displayStats() {
    const headings = [
      t('IMDb’deki oylarım', 'My IMDb ratings'),
      t('Film türleri', 'Genres'),
      t('Yönetmenler', 'Directors'),
    ];
    const brief = [
      [
        fmt(types[0]) + t(' film · ', ' films · ') + fmt(types[1]) + t(' dizi', ' series'),
        t('Puan dağılımı', 'Rating distribution'),
      ],
      topGenres.slice(0, 2).map(([g, n]) => genreLabel(g) + ' · ' + n + t(' film', ' films')),
      directors.slice(0, 2).map(([d, n]) => d + ' · ' + n + t(' film', ' films')),
    ];
    $('#summaryStats').hidden = !statsVisible;
    label($('#summaryStats'), t('Sinema istatistikleri', 'Film statistics'));
    $('#metricSwitch').setAttribute('aria-expanded', String(statsVisible));
    $('#metricSwitch span').textContent = statsVisible
      ? t('İstatistikleri gizle', 'Hide statistics')
      : t('İstatistikleri göster', 'Show statistics');
    for (const [k, b] of statButtons.entries()) {
      b.setAttribute('aria-expanded', String(expanded === k));
      const ring = span('', 'ring'),
        desc = span('', 'statCopy');
      ring.style.background = ringGraphic(weights[k]);
      ring.append(span(fmt(totals[k]), '', 'b'));
      desc.append(span(headings[k], '', 'b'), ...brief[k].map((txt) => span(txt, '')));
      b.replaceChildren(ring, desc);
      label(b, headings[k] + ', ' + fmt(totals[k]) + '. ' + brief[k].join('. '));
    }
    $('#drill').hidden = expanded === -1;
    label($('#drillClose'), t('Ayrıntıları kapat', 'Close breakdown'));
    if (expanded < 0) return;
    const panel = $('#breakdown');
    const headingsLong = [
      t('IMDb’de oy verdiğim yapımlar', 'Titles I’ve rated on IMDb'),
      t('Seçkideki film türleri', 'Genres in this collection'),
      t('Seçkide en çok filmi olan yönetmenler', 'Directors with the most films in this collection'),
    ];
    const legends = [
      [t('Film', 'Films'), t('Dizi ve mini dizi', 'Series and miniseries'), t('Diğer', 'Other')],
      [...topGenres.map(([g]) => genreLabel(g)), t('Diğer türler', 'Other genres')],
      [
        t('1 film', '1 film'),
        t('2 film', '2 films'),
        t('3–4 film', '3–4 films'),
        t('5 ve üzeri', '5 or more films'),
      ],
    ];
    const legend = span('', 'keys', 'div');
    const para = (txt) => span(txt, '', 'p');
    for (const [i, n] of weights[expanded].entries()) {
      const el = span('', ''),
        key = span('', '', 'i');
      key.setAttribute('aria-hidden', 'true');
      key.style.setProperty('--key', palette[i]);
      el.append(key, document.createTextNode(legends[expanded][i]), span(fmt(n), '', 'b'));
      legend.append(el);
    }
    panel.replaceChildren(span(headingsLong[expanded], '', 'h2'));
    if (expanded === 0) {
      ratingBreakdown(panel, legend);
      return;
    }
    if (expanded === 1)
      panel.append(
        para(
          t(
            'Seçkideki ' +
              films.length +
              ' filmin her biri birden fazla türe girebilir. Halka, ' +
              fmt(tags) +
              ' tür etiketinin dağılımını gösteriyor. Filmleri görmek için bir tür seçin.',
            'A film can belong to several genres. The ring shows how the ' +
              fmt(tags) +
              ' genre tags are distributed across ' +
              films.length +
              ' films. Select a genre to see its films.',
          ),
        ),
        legend,
      );
    if (expanded === 2)
      panel.append(
        para(
          t(
            'Halka, yönetmenlerin seçkideki film sayısına göre dağılımını gösteriyor. Birlikte yönettikleri filmleri her yönetmen için ayrı saydım.',
            'The ring groups directors by the number of films they have in the collection. A co-directed film counts once for each of its directors.',
          ),
        ),
        legend,
        para(
          t(
            'Aşağıda seçkide en az beş filmi olan yönetmenler var. Filmlerini görmek için bir isim seçin.',
            'Select a director with five or more films to explore their work.',
          ),
        ),
      );
    const choices = span('', 'subChoices' + (expanded === 2 ? ' directors' : ''), 'div');
    const group = expanded;
    const opts = group === 1 ? genres : directors.filter(([, n]) => n >= 5);
    for (const [value, n] of opts) {
      const action = span('', '', 'button'),
        name = group === 1 ? genreLabel(value) : value;
      action.append(span(name, ''), span(n, '', 'b'));
      label(action, name + ', ' + n + t(' film', ' films'));
      action.onclick = () => {
        pick = { group, value };
        search.value = '';
        expanded = -1;
        displayStats();
        render();
        $('#removeFilter').focus({ preventScroll: true });
        $('#applied').scrollIntoView({ block: 'start' });
      };
      choices.append(action);
    }
    panel.append(choices);
  }
  function chosen(f) {
    if (!pick) return true;
    return pick.group === 1 ? f.g.includes(pick.value) : f.d.split(', ').includes(pick.value);
  }
  function refreshPick() {
    $('#applied').hidden = !pick && !norm(search.value);
    $('#removeFilter').hidden = !pick;
    if (!pick) return;
    const txt = pick.group === 1 ? genreLabel(pick.value) : pick.value;
    $('#removeFilter span').textContent = txt;
    label($('#removeFilter'), t('Filtreyi kaldır, ', 'Clear filter, ') + txt);
  }
  $('#removeFilter').onclick = () => {
    pick = null;
    render();
    search.focus({ preventScroll: true });
    $('.intro').scrollIntoView({ block: 'start' });
  };
  $('#metricSwitch').onclick = () => {
    statsVisible = !statsVisible;
    expanded = -1;
    displayStats();
  };
  statButtons.forEach(
    (b, k) =>
      (b.onclick = () => {
        expanded = expanded === k ? -1 : k;
        displayStats();
      }),
  );
  function closeDetails() {
    if (expanded < 0) return;
    const n = expanded;
    expanded = -1;
    displayStats();
    statButtons[n].focus({ preventScroll: true });
  }
  $('#drillClose').onclick = closeDetails;
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !dlg.open && expanded !== -1) closeDetails();
  });

  function label(el, s) {
    el.setAttribute('aria-label', s);
  }
  function span(text, cls, tag = 'span') {
    let s = document.createElement(tag);
    s.textContent = text;
    s.className = cls;
    return s;
  }
  function updateSearchHint() {
    search.placeholder =
      window.innerWidth <= 450
        ? t('Film ara', 'Search films')
        : t('Film veya yönetmen ara', 'Film or director');
  }
  window.addEventListener('resize', updateSearchHint);
  function translate() {
    label($('#dismiss'), t('Kapat', 'Close'));
    label($('#clear'), t('Aramayı temizle', 'Clear search'));
    updateSearchHint();
    label(search, t('Film, yönetmen veya yıl ara', 'Search films, directors or years'));
    orderLabels();
    displayStats();
    updateLabels();
  }
  function picture(img, f) {
    const box = img.parentNode;
    img.hidden = false;
    box.classList.remove('blank');
    box.dataset.name = f.o;
    img.alt = '';
    img.referrerPolicy = 'no-referrer';
    const remote = (size) => 'https://images.metahub.space/poster/' + size + '/' + f.id + '/img';
    const size = img.id === 'cover' ? 'medium' : 'small';
    const options = [remote(size), remote(size === 'medium' ? 'small' : 'medium')];
    if (archive.afisler?.includes(f.id)) options.unshift('/sinema/afis/' + f.id + '.webp');
    img.onerror = () => {
      if (options.length) {
        img.src = options.shift();
        return;
      }
      img.hidden = true;
      box.classList.add('blank');
    };
    img.src = options.shift();
  }
  function tile(f, i) {
    const b = document.createElement('button');
    b.className = 'film';
    b.dataset.id = f.id;
    b.setAttribute('aria-haspopup', 'dialog');
    const frame = span('', 'pic'),
      img = document.createElement('img');
    // İlk sıradaki afişler hemen iner, ötekiler kaydırdıkça
    img.loading = !grid.children.length && i < 5 ? 'eager' : 'lazy';
    img.decoding = 'async';
    frame.append(img);
    picture(img, f);
    b.append(frame, span(f.o, 'name'), span(f.y, 'year'));
    b.onclick = () => openFilm(f, b);
    return b;
  }
  function updateLabels() {
    refreshPick();
    more.textContent = t('Daha fazla film göster', 'Show more films');
    $('#info').textContent = !matches.length
      ? t('Bu aramayla eşleşen film yok.', 'No films match this search.')
      : pick || norm(search.value)
        ? t(
            matches.length + ' film bulundu.',
            matches.length + ' ' + (matches.length === 1 ? 'match' : 'matches') + '.',
          )
        : '';
  }
  function appendFilms(manual = false) {
    if (shown >= matches.length) return;
    const start = shown;
    shown = Math.min(shown + pageSize, matches.length);
    grid.append(...matches.slice(start, shown).map(tile));
    more.hidden = shown === matches.length;
    if (observer && more.hidden) observer.disconnect();
    if (manual) grid.children[start]?.focus();
  }
  function render() {
    if (observer) observer.disconnect();
    const terms = norm(search.value).split(' ').filter(Boolean);
    matches = sorted(films.filter((f) => chosen(f) && terms.every((word) => f.index.includes(word))));
    $('#clear').hidden = !search.value;
    grid.replaceChildren();
    shown = 0;
    more.hidden = true;
    appendFilms();
    updateLabels();
    if (observer && !more.hidden) observer.observe(more);
  }
  function fill(f) {
    const en = dialogEnglish,
      t = (tr, eng) => (en ? eng : tr);
    dlg.lang = t('tr', 'en');
    $('#switch span').textContent = t('English', 'Türkçe');
    $('#switch span').lang = t('en', 'tr');
    label($('#dismiss'), t('Kapat', 'Close'));
    $('#title').textContent = f.o;
    const alt = f.local || en ? f.en : f.tr;
    $('#alt').hidden = !alt || norm(alt) === norm(f.o);
    $('#alt').textContent = $('#alt').hidden ? '' : alt;
    $('#director').textContent = f.d;
    $('#director').hidden = !f.d;
    $('#meta').replaceChildren(
      span(f.y + (f.m ? ' · ' + f.m + t(' dk', ' min') : ''), ''),
      span(t('Puanım ', 'My rating ') + f.s + '/10', '', 'b'),
    );

    const note = f.notes[en ? 1 : 0] || '';
    $('#summary').textContent = note;
    $('#note').hidden = !note;
    const link = $('#imdb');
    link.href = 'https://www.imdb.com/title/' + f.id + '/';
    link.textContent =
      (note ? t('IMDb’de aç', 'View on IMDb') : t('IMDb’de konusunu oku', 'Read plot on IMDb')) + ' ↗';
    picture($('#cover'), f);
  }

  // Geri düğmesi ayrıntıyı kapatır ve ızgaradaki konumu korur.
  function fromAddress() {
    const url = new URL(location.href);
    return dict.get(url.searchParams.get('film') || url.hash.slice(1));
  }
  function openFilm(f, btn, push = true) {
    film = f;
    trigger = btn;
    dialogEnglish = en;
    fill(f);
    if (!dlg.open) dlg.showModal();
    dlg.scrollTop = 0;
    if (push) {
      const u = new URL(location.href);
      u.hash = '';
      u.searchParams.set('film', f.id);
      history.pushState({ cinema: f.id }, '', u);
    }
  }
  function closeFilm() {
    if (history.state?.cinema === film?.id) {
      history.back();
      return;
    }
    const url = new URL(location.href);
    url.searchParams.delete('film');
    url.hash = '';
    history.replaceState(history.state, '', url);
    dlg.close();
  }
  $('#switch').onclick = () => {
    dialogEnglish = !dialogEnglish;
    fill(film);
  };
  $('#dismiss').onclick = closeFilm;
  dlg.onclick = (e) => {
    if (e.target === dlg) closeFilm();
  };
  dlg.oncancel = (e) => {
    e.preventDefault();
    closeFilm();
  };
  dlg.onclose = () => {
    if (trigger?.isConnected) trigger.focus({ preventScroll: true });
    film = null;
    trigger = null;
  };
  window.addEventListener('popstate', () => {
    const next = fromAddress();
    if (next) openFilm(next, grid.querySelector('[data-id="' + next.id + '"]'), false);
    else if (dlg.open) dlg.close();
  });
  search.oninput = render;
  $('#clear').onclick = () => {
    search.value = '';
    render();
    search.focus();
  };
  more.onclick = () => appendFilms(true);
  if ('IntersectionObserver' in window) {
    observer = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting) && !more.hidden) appendFilms();
      },
      { rootMargin: '0px 0px 760px 0px' },
    );
    more.classList.add('auto');
  }
  translate();
  render();
  const selected = fromAddress();
  if (selected) openFilm(selected, null, false);
})();
