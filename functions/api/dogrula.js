import { kendiSitesi, izinli, anahtar, kodDogru, json, temizle } from "../_lib/kod.js";

// NOTLAR (Cloudflare gizli değişkeni), ders koduna göre:
//   {"FEL207": "https://drive.google.com/drive/folders/...", "FEL423": [{"ad": "1. Hafta", "url": "..."}]}
// Anahtar ders koduyla başlıyorsa yeter: "FEL207 Varlık Felsefesi" ve "FEL-709 ..." de olur.
// Eski biçim (dizi: [{"ders": "...", "url": "...", "kod": "FEL207"}]) de okunur.
function dersNotlari(env, ders) {
  let v; try { v = JSON.parse(env.NOTLAR || "{}"); } catch { return []; }
  if (Array.isArray(v)) return v.filter(x => x && x.kod === ders).map(x => ({ ad: x.ad || x.ders, url: x.url }));
  const anahtar = Object.keys(v || {}).find(k => k.toUpperCase().replace(/^([A-Z]+)[\s-]*(\d+)[\s\S]*$/, "$1$2") === ders);
  const n = anahtar && v[anahtar];
  if (!n) return [];
  if (typeof n === "string") return [{ url: n }];
  return Array.isArray(n) ? n.filter(x => x && x.url).map(x => ({ ad: x.ad, url: x.url })) : [];
}

export async function onRequestPost({ request, env }) {
  if (!anahtar(env)) return json({ hata: "kapali" }, 503);
  if (!kendiSitesi(request)) return json({ hata: "istek" }, 403);
  let veri; try { veri = await request.json(); } catch { return json({ hata: "istek" }, 400); }
  const eposta = temizle(veri.eposta);
  const kod = String(veri.kod || "").replace(/\D/g, "");
  const ders = String(veri.ders || "").toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 12);
  if (!izinli(env, eposta) || kod.length !== 6 || !ders) return json({ hata: "kod" }, 400);
  if (!(await kodDogru(env, eposta, kod))) return json({ hata: "kod" }, 401);
  return json({ tamam: true, notlar: dersNotlari(env, ders) });
}
