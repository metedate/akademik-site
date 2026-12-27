// Konuşma videolarının altyazıları (/altyazi/<video adı>.<dil>.vtt). Dosyalar depoda değil, Cloudflare R2'deki dışarıya kapalı
// konusma-altyazilari deposundadır (Pages bağlaması: ALTYAZI). Aramaya da kapalıdır.
export async function onRequestGet({ params, env }) {
  const ad = String(params.ad);
  const dosya = /^[a-z0-9-]+\.(tr|en)\.vtt$/.test(ad) ? await env.ALTYAZI.get(ad) : null;
  if (!dosya) return new Response("Bulunamadı", { status: 404, headers: { "X-Robots-Tag": "noindex", "Cache-Control": "no-store" } });
  return new Response(dosya.body, {
    headers: {
      "Content-Type": "text/vtt; charset=utf-8",
      "Cache-Control": "public, max-age=3600",
      ETag: dosya.httpEtag,
      "X-Robots-Tag": "noindex",
      "X-Content-Type-Options": "nosniff",
    },
  });
}
