// İletişim formu: ziyaretçi mesajını Resend ile Mete'nin AKÜ adresine iletir.
import { json, kendiSitesi } from "../_lib/kod.js";

const EPOSTA = /^[^\s@<>"]{1,64}@[^\s@<>"]+\.[a-z]{2,}$/i;
const kirp = (s, n) => String(s || "").replace(/\r/g, "").trim().slice(0, n);

export async function onRequestPost({ request, env }) {
  if (!env.RESEND_API_KEY) return json({ hata: "kapali" }, 503);
  if (!kendiSitesi(request)) return json({ hata: "istek" }, 403);
  let v; try { v = await request.json(); } catch { return json({ hata: "istek" }, 400); }
  // Bot tuzakları: gizli alan dolu ya da form çok hızlı gönderilmiş
  if (v.web || !(Number(v.sure) > 3000)) return json({ tamam: true });
  const ad = kirp(v.ad, 100).replace(/\n/g, " "), eposta = kirp(v.eposta, 200).toLowerCase();
  const konu = kirp(v.konu, 150).replace(/\n/g, " "), mesaj = kirp(v.mesaj, 5000);
  if (!ad || !konu || !mesaj || !EPOSTA.test(eposta)) return json({ hata: "eksik" }, 400);
  const ulke = (request.cf && request.cf.country) || "?";
  const govde = `${mesaj}\n\n---\nGönderen: ${ad} <${eposta}>\nmetehanariturk.com iletişim formu (${v.dil === "en" ? "EN" : "TR"}, ${ulke})`;
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "authorization": `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({
      from: `metehanariturk.com İletişim Formu <${((env.GONDEREN || "").match(/<([^>]+)>/) || [, env.GONDEREN || "notlar@metehanariturk.com"])[1].trim()}>`,
      to: [env.MESAJ_ALICI || "mariturk@aku.edu.tr"],
      reply_to: eposta,
      subject: `[Site] ${konu}`,
      text: govde,
    }),
  });
  if (!r.ok) return json({ hata: "gonderim" }, 502);
  return json({ tamam: true });
}
