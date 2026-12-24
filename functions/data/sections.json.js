// Serves the latest saved sections from KV; falls back to the bundled data/sections.json.
export async function onRequestGet({ env, next }) {
  const saved = await env.DB.get("sections");
  if (!saved) return next();
  return new Response(saved, {
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}
