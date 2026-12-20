import { izinli, anahtar, kodDogru, json, temizle } from "../_lib/kod.js";

export async function onRequestPost({ request, env }) {
  if (!anahtar(env)) return json({ hata: "kapali" }, 503);
  let veri; try { veri = await request.json(); } catch { return json({ hata: "istek" }, 400); }
  const eposta = temizle(veri.eposta);
  const kod = String(veri.kod || "").replace(/\D/g, "");
  if (!izinli(env, eposta) || kod.length !== 6) return json({ hata: "kod" }, 400);
  if (!(await kodDogru(env, eposta, kod))) return json({ hata: "kod" }, 401);
  let notlar = [];
  try { notlar = JSON.parse(env.NOTLAR || "[]"); } catch { notlar = []; }
  return json({ tamam: true, notlar });
}
