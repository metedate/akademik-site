// Tek kullanımlık kod: depolama yok. Kod = HMAC(anahtar, e-posta + 10 dakikalık zaman dilimi).
export const ALAN = /^[a-z0-9][a-z0-9._-]*@usr\.aku\.edu\.tr$/;
const DILIM = 600; // saniye

async function hmac(anahtar, metin) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(anahtar),
    { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const imza = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(metin)));
  const n = ((imza[0] << 24) | (imza[1] << 16) | (imza[2] << 8) | imza[3]) >>> 0;
  return String(n % 1000000).padStart(6, "0");
}

export function anahtar(env) {
  if (!env.RESEND_API_KEY) return null;
  return "ders-notlari-kod:" + env.RESEND_API_KEY;
}

export async function kodUret(env, eposta, kayma = 0) {
  const d = Math.floor(Date.now() / 1000 / DILIM) - kayma;
  return hmac(anahtar(env), eposta + "|" + d);
}

export async function kodDogru(env, eposta, kod) {
  for (const k of [0, 1]) if ((await kodUret(env, eposta, k)) === kod) return true;
  return false;
}

export const json = (veri, durum = 200) =>
  new Response(JSON.stringify(veri), { status: durum, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

export function temizle(e) { return String(e || "").trim().toLowerCase(); }

// TEST_EPOSTA ortam değişkenindeki tek adres deneme için kabul edilir.
export function izinli(env, e) { return ALAN.test(e) || (!!env.TEST_EPOSTA && e === env.TEST_EPOSTA.trim().toLowerCase()); }
