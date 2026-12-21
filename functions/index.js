// Ana sayfa (/) için dil seçimi: Türkiye dışından gelen ziyaretçi İngilizce sürüme (/en/) yönlenir.
// Arama motoru botları, site içinden gelen tıklamalar (dil seçici) ve daha önce Türkçeyi seçenler yönlenmez.
const BOT = /bot|google-inspectiontool|crawl|spider|slurp|bingpreview|facebookexternalhit|embedly|preview|lighthouse|pagespeed/i;

export async function onRequestGet(context) {
  const { request } = context;
  const url = new URL(request.url);
  const cerez = request.headers.get("cookie") || "";
  const ua = request.headers.get("user-agent") || "";
  const ref = request.headers.get("referer") || "";
  const icerden = ref && new URL(ref, url).host === url.host;

  // Dil seçiciden Türkçeye geçen ziyaretçi: Türkçe kalsın ve bu tercih hatırlansın
  if (icerden) {
    const yanit = await context.next();
    const r = new Response(yanit.body, yanit);
    r.headers.append("Set-Cookie", "dil=tr; Path=/; Max-Age=31536000; SameSite=Lax; Secure");
    return r;
  }
  if (/(?:^|;\s*)dil=tr\b/.test(cerez) || BOT.test(ua) || url.searchParams.has("tr")) {
    return context.next();
  }
  const ulke = request.cf && request.cf.country;
  if (ulke && ulke !== "TR") {
    return new Response(null, { status: 302, headers: { Location: "/en/", "Cache-Control": "no-store", Vary: "Cookie" } });
  }
  return context.next();
}
