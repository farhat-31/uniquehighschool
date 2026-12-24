// Admin API for Cloudflare Pages.
// Bindings: KV namespace DB; secrets ADMIN_PASSWORD and SESSION_KEY.
const KEYS = ["pre-primary", "primary", "high-school"];
const SESSION_TTL = 8 * 3600;
const MAX_UPLOAD = 8 * 1024 * 1024;
const TYPES = { jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif" };

const json = (code, obj) =>
  new Response(JSON.stringify(obj), { status: code, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(msg));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function safeEqual(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}
async function makeToken(env) {
  const exp = String(Math.floor(Date.now() / 1000) + SESSION_TTL);
  return exp + "." + (await hmac(env.SESSION_KEY, exp));
}
async function authed(request, env) {
  const tok = (request.headers.get("Authorization") || "").replace(/^Bearer /, "").trim();
  const [exp, sig] = tok.split(".");
  if (!exp || !sig || +exp < Date.now() / 1000) return false;
  return safeEqual(sig, await hmac(env.SESSION_KEY, exp));
}

const str = (v, n = 4000) => String(v ?? "").slice(0, n);
const img = (v) => {
  v = str(v, 300);
  return /^images\/[\w./-]+\.(jpe?g|png|webp|gif)$/i.test(v) && !v.includes("..") ? v : "";
};
function validate(data) {
  const out = {};
  for (const k of KEYS) {
    const s = (data && data[k]) || {};
    out[k] = {
      name: str(s.name, 80),
      grades: str(s.grades, 120),
      classes: (s.classes || []).slice(0, 20).map((c) => str(c, 40)),
      tagline: str(s.tagline, 200),
      description: str(s.description),
      highlights: (s.highlights || []).filter((h) => String(h).trim()).slice(0, 30).map((h) => str(h, 400)),
      timings: str(s.timings, 200),
      image: img(s.image),
      photos: (s.photos || []).map(img).filter(Boolean).slice(0, 200),
      updates: (s.updates || []).slice(0, 200).map((u) => ({
        id: str(u.id, 40) || crypto.randomUUID().slice(0, 8),
        title: str(u.title, 200),
        date: str(u.date, 20),
        text: str(u.text),
        image: img(u.image),
      })),
    };
  }
  return out;
}

export async function onRequest({ request, env, params }) {
  const path = (params.path || []).join("/");
  const method = request.method;

  if (path === "check" && method === "GET") return json((await authed(request, env)) ? 200 : 401, {});

  if (method !== "POST") return json(405, { error: "Method not allowed" });

  if (path === "login") {
    let body = {};
    try { body = await request.json(); } catch {}
    await new Promise((r) => setTimeout(r, 400)); // slow down guessing
    const given = await hmac(env.SESSION_KEY, str(body.password, 200));
    const real = await hmac(env.SESSION_KEY, env.ADMIN_PASSWORD || crypto.randomUUID());
    if (safeEqual(given, real)) return json(200, { token: await makeToken(env) });
    return json(401, { error: "Wrong password" });
  }

  if (!(await authed(request, env))) return json(401, { error: "Not logged in" });

  if (path === "logout") return json(200, { ok: true });

  if (path === "sections") {
    let body;
    try { body = await request.json(); } catch { return json(400, { error: "Invalid data" }); }
    await env.DB.put("sections", JSON.stringify(validate(body), null, 2));
    return json(200, { ok: true });
  }

  if (path === "upload") {
    const name = new URL(request.url).searchParams.get("name") || "";
    const ext = name.split(".").pop().toLowerCase();
    if (!TYPES[ext]) return json(400, { error: "Only JPG, PNG, WEBP or GIF images" });
    const buf = await request.arrayBuffer();
    if (buf.byteLength > MAX_UPLOAD) return json(400, { error: "Image larger than 8 MB" });
    if (!buf.byteLength) return json(400, { error: "Empty file" });
    const d = new Date().toISOString().replace(/[-:]/g, "").replace("T", "-").slice(0, 15);
    const fn = `${d}-${crypto.randomUUID().slice(0, 6)}.${ext}`;
    await env.DB.put("img:" + fn, buf, { metadata: { type: TYPES[ext] } });
    return json(200, { path: "images/uploads/" + fn });
  }

  return json(404, { error: "Not found" });
}
