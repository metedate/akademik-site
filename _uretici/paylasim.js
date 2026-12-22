// Sosyal medya paylaşım kartları (1200×630): assets/media/paylasim-tr.jpg ve paylasim-en.jpg. Ad ya da unvan değişirse yeniden çalıştır.
// Kullanım: node _uretici/paylasim.js SITE_DIR
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const SITE = path.resolve(process.argv[2] || '.');
const b64 = f => fs.readFileSync(path.join(SITE, f)).toString('base64');
const mha = fs.readFileSync(path.join(SITE, 'assets/media/icons/custom/mha.svg'), 'utf8');
const T = {
  tr: ['Doç. Dr.', 'Mete Han Arıtürk', 'Afyon Kocatepe Üniversitesi, Felsefe Bölümü', 'Toplum ve Siyaset Felsefesi · Eleştirel Teori<br>Teknoloji Felsefesi · Çocukluk Felsefesi'],
  en: ['Assoc. Prof.', 'Mete Han Arıtürk', 'Department of Philosophy, Afyon Kocatepe University', 'Social and Political Philosophy · Critical Theory<br>Philosophy of Technology · Philosophy of Childhood'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [l, [u, ad, kurum, alan]] of Object.entries(T)) {
    await p.setContent(`<html lang="${l}"><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Source+Sans+3:wght@400;600&display=swap"><style>
      body{margin:0;width:1200px;height:630px;box-sizing:border-box;padding:0 80px;display:flex;align-items:center;gap:64px;color:#f1f5f9;font-family:"Source Sans 3",sans-serif;background:radial-gradient(120% 140% at 0% 0%,#1e3a6e 0%,#13264a 45%,#0b1730 100%);position:relative;overflow:hidden}
      body::after{content:"";position:absolute;inset:0;opacity:.6;background:repeating-radial-gradient(circle at 90% 120%,transparent 0 58px,rgba(148,163,184,.08) 59px 61px)}
      img{width:300px;height:300px;border-radius:50%;object-fit:cover;border:6px solid rgba(255,255,255,.9);flex:none}
      .u{font-size:32px;color:#93c5fd;font-weight:600}h1{font:700 66px/1.12 "Playfair Display",serif;margin:6px 0 18px;white-space:nowrap}
      .k{font-size:31px;line-height:1.35}.a{font-size:25px;line-height:1.5;color:#cbd5e1;margin-top:26px}
      .s{position:absolute;left:80px;bottom:38px;display:flex;align-items:center;gap:14px;font-size:25px;color:#cbd5e1}.s svg{width:46px;height:46px}
      </style></head><body><img src="data:image/jpeg;base64,${b64('assets/media/authors/me.jpg')}"><div><div class="u">${u}</div><h1>${ad}</h1><div class="k">${kurum}</div><div class="a">${alan}</div></div><div class="s">${mha}metehanariturk.com</div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(SITE, `assets/media/paylasim-${l}.jpg`), type: 'jpeg', quality: 88 });
  }
  await b.close();
})();
