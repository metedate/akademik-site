import { kendiSitesi, izinli, anahtar, kodUret, json, temizle } from "../_lib/kod.js";

const METIN = {
  tr: { konu: "Ders notları için doğrulama kodu",
        govde: k => `Merhaba,\n\nmetehanariturk.com ders notları için doğrulama kodun: ${k}\n\nKod 10 dakika geçerli. Bu kodu sen istemediysen bu e-postayı silebilirsin.\n\nMete Han Arıtürk` },
  en: { konu: "Verification code for lecture notes",
        govde: k => `Hello,\n\nYour verification code for the lecture notes on metehanariturk.com is: ${k}\n\nThe code is valid for 10 minutes. If you did not request it, you can delete this e-mail.\n\nMete Han Arıtürk` },
};

export async function onRequestPost({ request, env }) {
  if (!anahtar(env)) return json({ hata: "kapali" }, 503);
  if (!kendiSitesi(request)) return json({ hata: "istek" }, 403);
  let veri; try { veri = await request.json(); } catch { return json({ hata: "istek" }, 400); }
  const eposta = temizle(veri.eposta);
  const dil = veri.dil === "en" ? "en" : "tr";
  if (!izinli(env, eposta)) return json({ hata: "alan" }, 400);
  const kod = await kodUret(env, eposta);
  const m = METIN[dil];
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "authorization": `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({ from: env.GONDEREN || "Mete Han Arıtürk <notlar@metehanariturk.com>", to: [eposta], subject: m.konu, text: m.govde(kod) }),
  });
  if (!r.ok) return json({ hata: "gonderim" }, 502);
  return json({ tamam: true });
}
