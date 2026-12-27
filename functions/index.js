// Ana sayfa (/) için dil seçimi: Türkiye dışından gelen ziyaretçi İngilizce sürüme (/en/) yönlenir.
// Arama motoru ve bağlantı önizleme botları, tarayıcısının ilk dili Türkçe olanlar, site içinden gelen tıklamalar (dil seçici) ve daha önce Türkçeyi seçenler yönlenmez.
const BOT = /bot|google-inspectiontool|googleother|whatsapp|chatgpt|claude|perplexity|zotero|crawl|spider|slurp|bingpreview|facebookexternalhit|embedly|preview|lighthouse|pagespeed/i;

// Bozuk bir Referer başlığı sayfayı düşürmesin
function ayniSite(ref, url) {
  try { return !!ref && new URL(ref, url).host === url.host; } catch { return false; }
}

export async function onRequest(context) {
  if (!["GET", "HEAD"].includes(context.request.method)) return context.next();
  const { request } = context;
  const url = new URL(request.url);
  const cerez = request.headers.get("cookie") || "";
  const ua = request.headers.get("user-agent") || "";
  const ref = request.headers.get("referer") || "";
  const icerden = ayniSite(ref, url);
  const turkce = /^\s*tr\b/i.test(request.headers.get("accept-language") || "");

  // Dil seçiciden Türkçeye geçen ziyaretçi: Türkçe kalsın ve bu tercih hatırlansın
  if (icerden) {
    const yanit = await context.next();
    const r = new Response(yanit.body, yanit);
    r.headers.append("Set-Cookie", "dil=tr; Path=/; Max-Age=31536000; SameSite=Lax; Secure");
    return r;
  }
  if (/(?:^|;\s*)dil=tr\b/.test(cerez) || BOT.test(ua) || turkce || url.searchParams.has("tr")) {
    return context.next();
  }
  const ulke = request.cf && request.cf.country;
  if (ulke && ulke !== "TR") {
    return new Response(null, { status: 302, headers: { Location: "/en/", "Cache-Control": "no-store", Vary: "Cookie, Accept-Language" } });
  }
  return context.next();
}
